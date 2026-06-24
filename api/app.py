"""API anti-spam + leads — Servicios Múltiples RC (EN1-ready)."""
import hashlib
import hmac
import json
import os
import re
import secrets
import smtplib
import time
import urllib.parse
import urllib.request
from collections import defaultdict, deque
from email.mime.text import MIMEText
from email.utils import parseaddr
from threading import Lock

from flask import Flask, jsonify, request

app = Flask(__name__)

SECRET_KEY = os.environ.get(
    "FLASK_SECRET_KEY", os.environ.get("SECRET_KEY", secrets.token_hex(32))
)
SMTP_HOST = os.environ.get("SMTP_HOST", "mail.biconsultingpma.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
SMTP_USER = os.environ.get("SMTP_USER", "")
SMTP_PASS = os.environ.get("SMTP_PASS", "")
DESTINATARIO = os.environ.get("DESTINATARIO", "info@easytech.services")

MIN_FORM_SECONDS = int(os.environ.get("LEAD_MIN_SECONDS", "6"))
MAX_PER_HOUR = int(os.environ.get("LEAD_MAX_PER_HOUR", "5"))
MAX_PER_DAY = int(os.environ.get("LEAD_MAX_PER_DAY", "15"))
MAX_DESC_LEN = int(os.environ.get("LEAD_MAX_DESC", "1500"))
RECAPTCHA_SECRET = os.environ.get("RECAPTCHA_SECRET_KEY", "").strip()
RECAPTCHA_SITE_KEY = os.environ.get("RECAPTCHA_SITE_KEY", "").strip()
RECAPTCHA_MIN_SCORE = float(os.environ.get("RECAPTCHA_MIN_SCORE", "0.4"))

ALLOWED_SERVICES = frozenset(
    {
        "plomeria",
        "destapes",
        "calentadores",
        "trituradores",
        "inspecciones",
        "mantenimiento",
        "reparacion-fugas",
        "instalacion",
        "emergencia",
        "otro",
    }
)
PHONE_RE = re.compile(r"^6\d{7}$")
EMAIL_RE = re.compile(r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$")
URL_RE = re.compile(r"https?://|www\.", re.I)

DISPOSABLE_DOMAINS = frozenset(
    d.strip().lower()
    for d in (
        "mailinator.com,guerrillamail.com,tempmail.com,10minutemail.com,"
        "throwaway.email,yopmail.com,trashmail.com,getnada.com"
    ).split(",")
    if d.strip()
)

SPAM_HINTS = (
    "viagra", "casino", "crypto", "bitcoin", "loan", "seo service",
    "click here", "buy now", "lottery", "winner",
)

_rate_lock = Lock()
_rate_by_ip: dict[str, deque] = defaultdict(deque)
_phone_lock = Lock()
_recent_phones: dict[str, float] = {}


def _client_ip() -> str:
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        return forwarded.split(",")[0].strip()[:64]
    return (request.remote_addr or "unknown")[:64]


def _rate_ok(ip: str) -> bool:
    now = time.time()
    with _rate_lock:
        hits = _rate_by_ip[ip]
        while hits and hits[0] < now - 86400:
            hits.popleft()
        if sum(1 for t in hits if t >= now - 3600) >= MAX_PER_HOUR:
            return False
        if len(hits) >= MAX_PER_DAY:
            return False
        hits.append(now)
    return True


def _phone_recently_used(phone: str) -> bool:
    now = time.time()
    with _phone_lock:
        last = _recent_phones.get(phone, 0)
        if now - last < 3600:
            return True
        _recent_phones[phone] = now
        while len(_recent_phones) > 5000:
            _recent_phones.pop(next(iter(_recent_phones)))
    return False


def _normalize_phone(raw: str) -> str:
    digits = re.sub(r"\D", "", raw or "")
    if digits.startswith("507") and len(digits) == 11:
        digits = digits[3:]
    return digits


def _valid_email(addr: str) -> bool:
    if not addr:
        return True
    _, email = parseaddr(addr)
    email = email or addr.strip()
    if not EMAIL_RE.match(email):
        return False
    domain = email.rsplit("@", 1)[-1].lower()
    return domain not in DISPOSABLE_DOMAINS


def _looks_like_spam(text: str) -> bool:
    lower = (text or "").lower()
    if sum(1 for _ in URL_RE.finditer(text or "")) > 2:
        return True
    return any(hint in lower for hint in SPAM_HINTS)


def _issue_form_token() -> str:
    issued_at = int(time.time())
    nonce = secrets.token_urlsafe(16)
    payload = f"{issued_at}:{nonce}"
    sig = hmac.new(SECRET_KEY.encode(), payload.encode(), hashlib.sha256).hexdigest()
    return f"{payload}:{sig}"


def _token_valid(submitted: str) -> tuple[bool, int | None]:
    if not submitted:
        return False, None
    try:
        issued_str, nonce, sig = submitted.rsplit(":", 2)
        payload = f"{issued_str}:{nonce}"
        good_sig = hmac.new(
            SECRET_KEY.encode(), payload.encode(), hashlib.sha256
        ).hexdigest()
        if not hmac.compare_digest(sig, good_sig):
            return False, None
        issued_at = int(issued_str)
    except (ValueError, TypeError):
        return False, None
    if int(time.time()) - issued_at > 7200:
        return False, None
    return True, issued_at


def _verify_recaptcha(token: str, ip: str) -> bool:
    if not RECAPTCHA_SECRET:
        return True
    if not token:
        return False
    try:
        data = urllib.parse.urlencode(
            {"secret": RECAPTCHA_SECRET, "response": token, "remoteip": ip}
        ).encode()
        req = urllib.request.Request(
            "https://www.google.com/recaptcha/api/siteverify", data=data, method="POST"
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            body = json.loads(resp.read().decode())
            if not body.get("success"):
                return False
            score = body.get("score")
            if score is not None and float(score) < RECAPTCHA_MIN_SCORE:
                return False
            return True
    except Exception:
        app.logger.exception("recaptcha error ip=%s", ip)
        return False


def _build_body(data: dict, ip: str) -> str:
    lines = [
        f"Ticket: {data.get('ticket_id', 'N/A')}",
        f"Estado: {data.get('estado_solicitud', 'Nueva solicitud')}",
        f"Nombre: {data.get('nombre_cliente', '')}",
        f"Teléfono: {data.get('telefono', '')}",
        f"Email: {data.get('email') or '(no indicado)'}",
        f"Servicio: {data.get('tipo_servicio', '')}",
        f"Zona: {data.get('zona', '')}",
        f"Dirección: {data.get('direccion') or '(no indicada)'}",
        f"Fecha preferida: {data.get('fecha_preferida') or '(no indicada)'}",
        f"Urgencia: {data.get('urgencia', 'normal')}",
        f"Fuente: {data.get('fuente', 'Landing Web')}",
        f"Fecha solicitud: {data.get('fecha_solicitud', '')}",
        f"Foto adjunta (web): {'Sí' if data.get('tiene_foto') else 'No'}",
        f"IP: {ip}",
        "",
        "Detalle:",
        data.get("descripcion_problema") or "(sin detalle)",
    ]
    return "\n".join(lines)


def _send_smtp(subject: str, body: str) -> None:
    if not SMTP_USER or not SMTP_PASS:
        raise RuntimeError("smtp_not_configured")
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = SMTP_USER
    msg["To"] = DESTINATARIO
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as smtp:
        smtp.starttls()
        smtp.login(SMTP_USER, SMTP_PASS)
        smtp.sendmail(SMTP_USER, [DESTINATARIO], msg.as_string())


def _validate_payload(data: dict, ip: str) -> tuple[str | None, dict | None]:
    token = str(data.get("_form_token", "")).strip()
    ok_token, issued_at = _token_valid(token)
    if not ok_token or issued_at is None:
        return "sesion", None

    if time.time() - issued_at < MIN_FORM_SECONDS:
        return "rapido", None
    if data.get("human_check") != "yes":
        return "humano", None
    if not _verify_recaptcha(str(data.get("g_recaptcha_response", "")).strip(), ip):
        return "recaptcha", None
    if not _rate_ok(ip):
        return "limite", None

    nombre = str(data.get("nombre_cliente", "")).strip()[:120]
    telefono = _normalize_phone(str(data.get("telefono", "")))
    servicio = str(data.get("tipo_servicio", "")).strip().lower()[:40]
    zona = str(data.get("zona", "")).strip()[:80]
    email = str(data.get("email", "")).strip()[:254]
    descripcion = str(data.get("descripcion_problema", "")).strip()[:MAX_DESC_LEN]
    ticket = str(data.get("ticket_id", "")).strip()[:32]

    if not nombre or len(nombre) < 2:
        return "datos", None
    if not PHONE_RE.match(telefono):
        return "datos", None
    if servicio not in ALLOWED_SERVICES:
        return "datos", None
    if not zona:
        return "datos", None
    if not _valid_email(email):
        return "datos", None
    if _phone_recently_used(telefono):
        return "limite", None
    if _looks_like_spam(nombre + " " + descripcion):
        return "datos", None

    cleaned = {
        "ticket_id": ticket or f"RC-{secrets.randbelow(9000) + 1000}",
        "nombre_cliente": nombre,
        "telefono": telefono,
        "email": email,
        "tipo_servicio": servicio,
        "tipo_equipo": str(data.get("tipo_equipo", "general"))[:80],
        "zona": zona,
        "direccion": str(data.get("direccion", "")).strip()[:200],
        "descripcion_problema": descripcion,
        "fecha_preferida": str(data.get("fecha_preferida", "")).strip()[:40],
        "estado_solicitud": str(data.get("estado_solicitud", "Nueva solicitud"))[:40],
        "tiene_foto": bool(data.get("tiene_foto")),
        "fuente": str(data.get("fuente", "Landing Web"))[:40],
        "fecha_solicitud": data.get("fecha_solicitud")
        or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "urgencia": "emergencia" if servicio == "emergencia" else "normal",
    }
    return None, cleaned


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"ok": True, "service": "serviciosmultiplesrc-api"})


@app.route("/api/form-token", methods=["GET"])
def form_token():
    return jsonify(
        {
            "token": _issue_form_token(),
            "min_seconds": MIN_FORM_SECONDS,
            "recaptcha_site_key": RECAPTCHA_SITE_KEY,
            "recaptcha_required": bool(RECAPTCHA_SECRET),
            "recaptcha_version": "v3",
        }
    )


@app.route("/api/lead", methods=["POST"])
def lead():
    ip = _client_ip()
    try:
        data = request.get_json(force=True, silent=False) or {}
    except Exception:
        return jsonify({"ok": False, "error": "json"}), 400

    if data.get("website") or data.get("company_url") or data.get("fax_number"):
        return jsonify({"ok": True})

    error, cleaned = _validate_payload(data, ip)
    if error:
        return jsonify({"ok": False, "error": error}), 400 if error != "limite" else 429
    if cleaned is None:
        return jsonify({"ok": True, "ticket_id": data.get("ticket_id", "")})

    subject = (
        f"[RC] {cleaned['tipo_servicio']} — {cleaned['zona']} [{cleaned['ticket_id']}]"
    )
    body = _build_body(cleaned, ip)

    try:
        _send_smtp(subject, body)
        return jsonify({"ok": True, "ticket_id": cleaned["ticket_id"], "via": "smtp"})
    except Exception:
        app.logger.warning("smtp unavailable ip=%s", ip)

    return jsonify(
        {
            "ok": True,
            "ticket_id": cleaned["ticket_id"],
            "via": "client",
            "client_delivery": True,
        }
    )
