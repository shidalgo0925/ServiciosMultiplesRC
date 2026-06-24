# Servicios Múltiples RC — Sitio web comercial

Landing multi-página para **plomería, destapes y mantenimiento** en Panamá.

**Producción:** https://serviciosmultiplesrc.site

## Estructura

```
ServiciosMultiplesRC/
├── index.html              # Inicio
├── servicios.html          # Catálogo de servicios
├── servicios/*.html        # 10 landings SEO
├── contacto.html           # Formulario + datos de contacto
├── css/main.css
├── js/config.js            # Teléfono, WhatsApp, correo, analytics
├── js/form.js              # Envío de leads + reCAPTCHA v3
├── api/app.py              # Flask — /api/lead, /api/form-token
├── nginx-serviciosmultiplesrc.conf
├── serviciosmultiplesrc-api.service
└── scripts/generate_pages.py   # Fuente de verdad del HTML
```

## Configuración del sitio

Editar `js/config.js` (o regenerar desde `scripts/generate_pages.py`):

| Campo | Descripción |
|-------|-------------|
| `phone` / `phoneDisplay` | Teléfono público |
| `whatsappNumber` | Número sin `+` (ej. `50762236710`) |
| `email` | Correo del cliente |
| `siteUrl` | URL canónica (`https://serviciosmultiplesrc.site`) |
| `ga4MeasurementId` | Google Analytics 4 (opcional) |
| `recaptchaSiteKey` | Clave pública reCAPTCHA v3 (opcional) |
| `en1WebhookUrl` | Webhook EN1 / Odoo (futuro) |

## Vista local

```bash
./serve.sh
# http://127.0.0.1:8790
```

Sin la API Flask, los formularios pueden usar **FormSubmit** como respaldo.

## Regenerar páginas

Tras cambiar contenido en `scripts/generate_pages.py`:

```bash
python3 scripts/generate_pages.py
git add -A && git commit -m "Regenerar páginas"
```

---

## Despliegue en servidor (OCI / Ubuntu)

### 1. Clonar el repositorio

```bash
cd /home/ubuntu
git clone git@github.com:shidalgo0925/ServiciosMultiplesRC.git
cd ServiciosMultiplesRC
python3 scripts/generate_pages.py
```

### 2. API de leads (Flask + Gunicorn)

```bash
cd api
pip install --user -r requirements.txt
cp smtp.env.example smtp.env
nano smtp.env   # credenciales SMTP y reCAPTCHA
```

Variables en `api/smtp.env`:

| Variable | Descripción |
|----------|-------------|
| `SMTP_HOST` | Servidor SMTP |
| `SMTP_PORT` | Puerto (587 TLS) |
| `SMTP_USER` / `SMTP_PASS` | Credenciales |
| `DESTINATARIO` | Correo que recibe los leads |
| `RECAPTCHA_SITE_KEY` | Clave pública reCAPTCHA v3 |
| `RECAPTCHA_SECRET_KEY` | Clave secreta reCAPTCHA v3 |
| `RECAPTCHA_MIN_SCORE` | Umbral mínimo (ej. `0.4`) |

Registrar el dominio en [Google reCAPTCHA Admin](https://www.google.com/recaptcha/admin) y copiar la site key a `js/config.js` → `recaptchaSiteKey`.

Servicio systemd:

```bash
sudo cp serviciosmultiplesrc-api.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now serviciosmultiplesrc-api
sudo systemctl status serviciosmultiplesrc-api
```

La API escucha en `127.0.0.1:5002`.

### 3. Nginx

```bash
sudo cp nginx-serviciosmultiplesrc.conf /etc/nginx/sites-available/serviciosmultiplesrc
sudo ln -sf /etc/nginx/sites-available/serviciosmultiplesrc /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

El archivo incluye:
- Sitio estático desde `/home/ubuntu/ServiciosMultiplesRC`
- Proxy `/api/` → `127.0.0.1:5002`
- Redirect `www` → apex

### 4. SSL (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d serviciosmultiplesrc.site -d www.serviciosmultiplesrc.site
```

En **Cloudflare**: modo SSL **Completo (estricto)** con certificado de origen válido.

### 5. DNS (Cloudflare)

| Tipo | Nombre | Valor |
|------|--------|-------|
| A | `serviciosmultiplesrc.site` | IP del servidor |
| CNAME | `www` | `serviciosmultiplesrc.site` |

Proxy de Cloudflare: **activado**.

### 6. Actualizar producción

```bash
cd /home/ubuntu/ServiciosMultiplesRC
git pull
python3 scripts/generate_pages.py
sudo systemctl restart serviciosmultiplesrc-api   # solo si cambió api/
sudo nginx -t && sudo systemctl reload nginx      # solo si cambió nginx-serviciosmultiplesrc.conf
```

---

## SEO

- Títulos y meta description por página con keywords + Panamá
- JSON-LD: `Plumber`, `Service`, `FAQPage`, `BreadcrumbList`
- `sitemap.xml` y `robots.txt` generados automáticamente
- `productos.html` y `gracias.html` con `noindex`

**Post-despliegue:** registrar el sitio en [Google Search Console](https://search.google.com/search-console) y enviar `https://serviciosmultiplesrc.site/sitemap.xml`.

## CI

GitHub Actions (`.github/workflows/ci.yml`) valida en cada push/PR:
- Regeneración de páginas sin errores
- Sintaxis de `api/app.py`
- Import del app Flask

## Integración EN1 (futuro)

Los formularios envían JSON con: nombre, teléfono, correo, servicio, zona, descripción, estado `Nueva solicitud`, ticket `RC-XXXX`. Configurar `en1WebhookUrl` en `config.js` cuando la API intermedia esté lista.

## Seguridad

- **Nunca** commitear `api/smtp.env` (está en `.gitignore`)
- Rotar claves SMTP/reCAPTCHA si se exponen
- Mantener el servidor y dependencias actualizados
