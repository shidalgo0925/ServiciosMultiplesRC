#!/usr/bin/env python3
"""Genera páginas HTML del sitio Servicios Múltiples RC."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PHONE = "+50762236710"
PHONE_DISPLAY = "6223-6710"
WHATSAPP = "50762236710"
EMAIL = "lisbethc1016@hotmail.com"
SITE_URL = "https://serviciosmultiplesrc.site"
BRAND = "Servicios Múltiples RC"
OG_IMAGE = f"{SITE_URL}/assets/img/gallery/hero-plomeria.jpg"

# Galería — imágenes en assets/img/gallery/ (Wikimedia Commons / Unsplash, licencia libre)
GALLERY_PROJECTS = [
    {"file": "antes-fuga-agua.jpg", "title": "Inspección de fuga", "service": "Reparación de fugas de agua", "location": "Residencial · Panamá", "category": "Antes y después", "category_slug": "antes-despues", "alt": "Detección de filtración en línea de agua", "preview": True},
    {"file": "despues-instalacion-bano.jpg", "title": "Baño reparado", "service": "Reparación de fugas de agua", "location": "Residencial · Panamá", "category": "Antes y después", "category_slug": "antes-despues", "alt": "Baño terminado tras reparación de plomería", "preview": True},
    {"file": "reparacion-fugas-residencial.jpg", "title": "Reparación de tubería", "service": "Reparación de fugas", "location": "Residencial · Ciudad de Panamá", "category": "Reparaciones", "category_slug": "reparaciones", "alt": "Técnico reparando tubería en vivienda", "preview": True},
    {"file": "reparacion-fugas-comercial.jpg", "title": "Corrección de fuga", "service": "Reparación de fugas", "location": "Comercial · Panamá", "category": "Reparaciones", "category_slug": "reparaciones", "alt": "Reparación de fuga en local comercial", "preview": False},
    {"file": "reparacion-lavamanos-comercial.jpg", "title": "Reparación de lavamanos", "service": "Plomería", "location": "Comercial · Panamá", "category": "Reparaciones", "category_slug": "reparaciones", "alt": "Ajuste de llave y conexiones en lavamanos", "preview": False},
    {"file": "reparacion-ducha-residencial.jpg", "title": "Reparación de ducha", "service": "Plomería", "location": "Residencial · Panamá", "category": "Reparaciones", "category_slug": "reparaciones", "alt": "Mantenimiento de regadera y mezcladora", "preview": False},
    {"file": "instalacion-calentador-residencial.jpg", "title": "Instalación de calentador", "service": "Calentadores", "location": "Residencial · Panamá", "category": "Instalaciones", "category_slug": "instalaciones", "alt": "Montaje de calentador de agua eléctrico", "preview": False},
    {"file": "cambio-inodoro-residencial.jpg", "title": "Cambio de inodoro", "service": "Plomería", "location": "Residencial · Panamá", "category": "Instalaciones", "category_slug": "instalaciones", "alt": "Sanitario nuevo en baño residencial", "preview": False},
    {"file": "instalacion-triturador-comercial.jpg", "title": "Instalación de triturador", "service": "Trituradores", "location": "Comercial · Panamá", "category": "Instalaciones", "category_slug": "instalaciones", "alt": "Instalación bajo fregadero en cocina", "preview": False},
    {"file": "destape-fregador-comercial.jpg", "title": "Destape de fregador", "service": "Destapes", "location": "Comercial · Panamá", "category": "Destapes", "category_slug": "destapes", "alt": "Destape de línea en cocina comercial", "preview": False},
    {"file": "destape-drenaje-industrial.jpg", "title": "Destape de drenaje", "service": "Destapes", "location": "Industrial · Panamá", "category": "Destapes", "category_slug": "destapes", "alt": "Limpieza de drenaje en área industrial", "preview": False},
    {"file": "mantenimiento-plomeria-industrial.jpg", "title": "Mantenimiento de plomería", "service": "Mantenimiento general", "location": "Industrial · Panamá", "category": "Mantenimiento", "category_slug": "mantenimiento", "alt": "Revisión de sistema de tuberías industrial", "preview": False},
    {"file": "mantenimiento-preventivo-residencial.jpg", "title": "Mantenimiento preventivo", "service": "Mantenimiento de plomería", "location": "Residencial · Panamá", "category": "Mantenimiento", "category_slug": "mantenimiento", "alt": "Inspección preventiva en hogar", "preview": False},
    {"file": "tuberias-industrial.jpg", "title": "Red de tuberías", "service": "Mantenimiento industrial", "location": "Industrial · Panamá", "category": "Mantenimiento", "category_slug": "mantenimiento", "alt": "Tuberías y accesorios en planta", "preview": False},
    {"file": "proyecto-residencial-plomeria.jpg", "title": "Proyecto residencial", "service": "Plomería integral", "location": "Residencial · Panamá", "category": "Proyectos residenciales", "category_slug": "residencial", "alt": "Trabajo de plomería en vivienda", "preview": False},
    {"file": "proyecto-comercial-plomeria.jpg", "title": "Proyecto comercial", "service": "Plomería comercial", "location": "Comercial · Panamá", "category": "Proyectos comerciales", "category_slug": "comercial", "alt": "Instalación en espacio comercial", "preview": False},
]

GALLERY_SECTION_ORDER = [
    ("antes-despues", "Antes y después"),
    ("reparaciones", "Reparaciones"),
    ("instalaciones", "Instalaciones"),
    ("destapes", "Destapes"),
    ("mantenimiento", "Mantenimiento"),
    ("residencial", "Proyectos residenciales"),
    ("comercial", "Proyectos comerciales"),
]

SERVICE_OPTIONS = [
    ("plomeria", "Plomería"),
    ("destapes", "Destapes"),
    ("calentadores", "Calentadores"),
    ("trituradores", "Trituradores"),
    ("inspecciones", "Inspecciones"),
    ("mantenimiento", "Mantenimiento general"),
    ("reparacion-fugas", "Reparación de fugas"),
    ("instalacion", "Instalación de equipos"),
    ("emergencia", "Emergencia / urgente"),
    ("otro", "Otro servicio"),
]

INDIVIDUAL_SERVICES = [
    {
        "slug": "reparacion-fugas-agua",
        "title": "Reparación de fugas de agua",
        "seo_title": "Reparación de fugas de agua en Panamá | Servicios Múltiples RC",
        "seo_desc": "Reparación profesional de fugas de agua en hogares, comercios e industria. Atención rápida en Panamá.",
        "category": "Plomería",
        "when": "Cuando note humedad en paredes o techos, goteo constante, aumento en la factura de agua o manchas en pisos y cielos.",
        "includes": "Diagnóstico de la fuga, reparación de tuberías o conexiones afectadas, prueba de presión y limpieza del área trabajada.",
        "benefits": ["Atención responsable", "Materiales de calidad", "Servicio residencial y comercial", "Cotización previa"],
        "faqs": [
            ("¿Atienden fugas urgentes?", "Sí. Contáctenos por WhatsApp para coordinar la prioridad del caso."),
            ("¿Debo cerrar el agua?", "Si la fuga es activa, cierre la llave principal y escríbanos con fotos del problema."),
        ],
        "related": ["destape-fregadores", "reparacion-lavamanos", "mantenimiento-plomeria"],
    },
    {
        "slug": "destape-fregadores",
        "title": "Destape de fregadores",
        "seo_title": "Destape de fregadores en Panamá | Servicios Múltiples RC",
        "seo_desc": "Destape de fregadores y drenajes en Panamá. Servicio rápido en residencias, comercios e industria.",
        "category": "Destapes",
        "when": "Cuando el agua no baja, hay mal olor, rebosamiento lento o obstrucción recurrente en cocina.",
        "includes": "Evaluación del punto de obstrucción, destape mecánico o con equipo adecuado y recomendaciones de mantenimiento.",
        "benefits": ["Respuesta ágil", "Técnicos responsables", "Atención residencial y comercial"],
        "faqs": [
            ("¿Qué no debo echar al fregador?", "Evite grasas, aceites y residuos sólidos. Use un colador en el desagüe."),
        ],
        "related": ["destape-drenajes", "reparacion-fugas-agua"],
    },
    {
        "slug": "destape-drenajes",
        "title": "Destape de drenajes",
        "seo_title": "Destape de drenajes en Panamá | Servicios Múltiples RC",
        "seo_desc": "Destape de drenajes de piso, líneas principales y sistemas de desagüe.",
        "category": "Destapes",
        "when": "Agua estancada, retorno de aguas negras o drenajes de piso que no evacúan correctamente.",
        "includes": "Inspección inicial, destape de la línea afectada y verificación del flujo.",
        "benefits": ["Equipo adecuado al tipo de obstrucción", "Servicio en hogar y negocio"],
        "faqs": [],
        "related": ["destape-fregadores", "mantenimiento-plomeria"],
    },
    {
        "slug": "cambio-inodoro",
        "title": "Cambio de inodoro",
        "seo_title": "Cambio de inodoro en Panamá | Servicios Múltiples RC",
        "seo_desc": "Cambio e instalación de inodoros en Panamá. Sellado correcto y prueba de funcionamiento.",
        "category": "Plomería",
        "when": "Fugas en la base, inodoro dañado, remodelación de baño o actualización del sanitario.",
        "includes": "Retiro del equipo anterior (si aplica), instalación, sellado y prueba de descarga.",
        "benefits": ["Instalación limpia", "Materiales de calidad", "Trabajo con garantía"],
        "faqs": [],
        "related": ["reparacion-fugas-agua", "reparacion-lavamanos"],
    },
    {
        "slug": "instalacion-calentador-electrico",
        "title": "Instalación de calentador eléctrico",
        "seo_title": "Instalación de calentadores eléctricos en Panamá | Servicios Múltiples RC",
        "seo_desc": "Instalación de calentadores eléctricos en Panamá para hogar y comercio. Montaje seguro.",
        "category": "Calentadores",
        "when": "Compra de equipo nuevo, reemplazo por daño o ampliación de capacidad de agua caliente.",
        "includes": "Montaje, conexiones, prueba de funcionamiento y recomendaciones de uso.",
        "benefits": ["Instalación responsable", "Revisión de conexiones", "Atención personalizada"],
        "faqs": [],
        "related": ["reparacion-calentador"],
    },
    {
        "slug": "reparacion-calentador",
        "title": "Reparación de calentador",
        "seo_title": "Reparación de calentadores en Panamá | Servicios Múltiples RC",
        "seo_desc": "Reparación y mantenimiento de calentadores eléctricos en Panamá.",
        "category": "Calentadores",
        "when": "El agua no calienta, hay fugas, ruidos anormales o el termostato no responde.",
        "includes": "Inspección, diagnóstico y reparación de componentes según el caso.",
        "benefits": ["Diagnóstico claro antes de intervenir", "Mantenimiento preventivo disponible"],
        "faqs": [],
        "related": ["instalacion-calentador-electrico"],
    },
    {
        "slug": "instalacion-triturador",
        "title": "Instalación de triturador de alimentos",
        "seo_title": "Instalación de trituradores en Panamá | Servicios Múltiples RC",
        "seo_desc": "Instalación de trituradores de alimentos en Panamá. Trabajo bajo fregadero con garantía.",
        "category": "Trituradores",
        "when": "Compra de triturador nuevo o sustitución de unidad dañada en cocina residencial o comercial.",
        "includes": "Instalación bajo fregadero, conexión eléctrica y de desagüe, prueba operativa.",
        "benefits": ["Instalación limpia", "Verificación de desagüe"],
        "faqs": [],
        "related": ["destape-fregadores"],
    },
    {
        "slug": "reparacion-lavamanos",
        "title": "Reparación de lavamanos",
        "seo_title": "Reparación de lavamanos en Panamá | Servicios Múltiples RC",
        "seo_desc": "Reparación de lavamanos en Panamá: fugas, llaves, sifones y desagües.",
        "category": "Plomería",
        "when": "Goteo bajo el lavamanos, llave dañada, desagüe lento o fuga en la conexión.",
        "includes": "Revisión de llave, sifón y conexiones; reparación o cambio de piezas según diagnóstico.",
        "benefits": ["Atención rápida", "Repuestos de calidad"],
        "faqs": [],
        "related": ["reparacion-ducha", "reparacion-fugas-agua"],
    },
    {
        "slug": "reparacion-ducha",
        "title": "Reparación de ducha",
        "seo_title": "Reparación de duchas en Panamá | Servicios Múltiples RC",
        "seo_desc": "Reparación de duchas en Panamá: mezcladoras, fugas, presión y desagües.",
        "category": "Plomería",
        "when": "Fugas en la regadera, baja presión, mezcladora dañada o desagüe obstruido.",
        "includes": "Diagnóstico, reparación de llaves y conexiones, prueba de presión.",
        "benefits": ["Técnicos responsables", "Trabajo ordenado"],
        "faqs": [],
        "related": ["reparacion-lavamanos", "reparacion-fugas-agua"],
    },
    {
        "slug": "mantenimiento-plomeria",
        "title": "Mantenimiento de plomería",
        "seo_title": "Mantenimiento de plomería en Panamá | Servicios Múltiples RC",
        "seo_desc": "Mantenimiento de plomería residencial e industrial en Panamá. Preventivo y correctivo.",
        "category": "Mantenimiento general",
        "when": "Programas periódicos en edificios, comercios o residencias con historial de fallas recurrentes.",
        "includes": "Revisión de puntos críticos, ajustes, reporte de hallazgos y plan de acción.",
        "benefits": ["Prevención de emergencias", "Atención residencial e industrial"],
        "faqs": [],
        "related": ["reparacion-fugas-agua", "destape-drenajes"],
    },
]

SLUG_TITLE = {s["slug"]: s["title"] for s in INDIVIDUAL_SERVICES}

SERVICE_IMAGES = {
    "reparacion-fugas-agua": "reparacion-fugas-residencial.jpg",
    "destape-fregadores": "destape-fregador-comercial.jpg",
    "destape-drenajes": "destape-drenaje-industrial.jpg",
    "cambio-inodoro": "cambio-inodoro-residencial.jpg",
    "instalacion-calentador-electrico": "instalacion-calentador-residencial.jpg",
    "reparacion-calentador": "instalacion-calentador-residencial.jpg",
    "instalacion-triturador": "instalacion-triturador-comercial.jpg",
    "reparacion-lavamanos": "reparacion-lavamanos-comercial.jpg",
    "reparacion-ducha": "reparacion-ducha-residencial.jpg",
    "mantenimiento-plomeria": "mantenimiento-plomeria-industrial.jpg",
}


def gallery_figure(item: dict, base: str = "") -> str:
    return f"""<figure class="gallery-item reveal" data-category="{item['category_slug']}">
          <img src="{base}assets/img/gallery/{item['file']}" alt="{item['alt']}" loading="lazy" width="900" height="600">
          <figcaption>
            <span class="gallery-badge">{item['category']}</span>
            <strong>{item['title']}</strong>
            <span class="gallery-meta">{item['service']} · {item['location']}</span>
          </figcaption>
        </figure>"""


def gallery_preview_html() -> str:
    items = [p for p in GALLERY_PROJECTS if p.get("preview")][:3]
    return "\n".join(gallery_figure(i) for i in items)


def gallery_full_html() -> str:
    blocks = []
    for slug, heading in GALLERY_SECTION_ORDER:
        items = [p for p in GALLERY_PROJECTS if p["category_slug"] == slug]
        if not items:
            continue
        figs = "\n".join(gallery_figure(i) for i in items)
        blocks.append(f"""
      <div class="gallery-section reveal" id="galeria-{slug}">
        <h2 class="gallery-section-title">{heading}</h2>
        <div class="gallery-grid">{figs}
        </div>
      </div>""")
    return "\n".join(blocks)


def service_options_html(selected: str = "") -> str:
    opts = ['<option value="">Seleccione un servicio</option>']
    for val, label in SERVICE_OPTIONS:
        sel = ' selected' if val == selected else ''
        opts.append(f'<option value="{val}"{sel}>{label}</option>')
    return "\n".join(opts)


def json_ld_script(*blocks: dict) -> str:
    nodes = []
    for block in blocks:
        node = dict(block)
        node.pop("@context", None)
        nodes.append(node)
    if len(nodes) == 1:
        payload = blocks[0]
    else:
        payload = {"@context": "https://schema.org", "@graph": nodes}
    return (
        '<script type="application/ld+json">'
        + json.dumps(payload, ensure_ascii=False)
        + "</script>"
    )


def local_business_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Plumber",
        "@id": f"{SITE_URL}/#organization",
        "name": BRAND,
        "url": SITE_URL,
        "logo": f"{SITE_URL}/assets/img/logo-header.png",
        "image": OG_IMAGE,
        "telephone": PHONE,
        "email": EMAIL,
        "priceRange": "$$",
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                "opens": "07:00",
                "closes": "18:00",
            }
        ],
        "address": {
            "@type": "PostalAddress",
            "addressCountry": "PA",
            "addressRegion": "Panamá",
        },
        "areaServed": [
            {"@type": "City", "name": "Ciudad de Panamá"},
            {"@type": "AdministrativeArea", "name": "Panamá Oeste"},
            {"@type": "AdministrativeArea", "name": "San Miguelito"},
        ],
        "sameAs": [f"https://wa.me/{WHATSAPP}"],
    }


def website_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": f"{SITE_URL}/#website",
        "url": SITE_URL,
        "name": BRAND,
        "description": "Plomería, destapes, reparación de fugas y mantenimiento en Panamá.",
        "publisher": {"@id": f"{SITE_URL}/#organization"},
        "inLanguage": "es-PA",
    }


def faq_schema(items: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in items
        ],
    }


def service_schema(s: dict) -> dict:
    page_url = f"{SITE_URL}/servicios/{s['slug']}.html"
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "@id": f"{page_url}#service",
        "name": s["title"],
        "description": s["seo_desc"],
        "serviceType": s["title"],
        "url": page_url,
        "provider": {"@id": f"{SITE_URL}/#organization"},
        "areaServed": {"@type": "Country", "name": "Panamá"},
    }


def breadcrumb_schema(items: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i,
                "name": name,
                "item": url,
            }
            for i, (name, url) in enumerate(items, 1)
        ],
    }


def head(
    title: str,
    desc: str,
    canonical_path: str = "",
    base: str = "",
    robots: str = "",
    json_ld: str = "",
) -> str:
    site = SITE_URL
    canon = f"{site}{canonical_path}" if canonical_path else site + "/"
    prefix = base
    robots_tag = f'  <meta name="robots" content="{robots}">\n' if robots else ""
    return f"""<!DOCTYPE html>
<html lang="es-PA">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="format-detection" content="telephone=yes">
  <title>{title}</title>
  <meta name="description" content="{desc}">
{robots_tag}  <link rel="canonical" href="{canon}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:locale" content="es_PA">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <meta name="theme-color" content="#1a4d8f">
  <link rel="icon" type="image/png" href="{prefix}assets/img/logo-header.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Poppins:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}css/main.css">
{json_ld}</head>"""


def header(base: str = "", active: str = "") -> str:
    def link(path: str, label: str, key: str) -> str:
        cls = ' class="is-active"' if active == key else ''
        return f'<a href="{base}{path}"{cls}>{label}</a>'

    return f"""
  <a class="skip-link" href="#main">Saltar al contenido</a>
  <header class="site-header" role="banner">
    <div class="container header-inner">
      <a class="brand" href="{base}index.html">
        <img class="brand-logo" src="{base}assets/img/logo-header.png" alt="Servicios Múltiples RC" width="52" height="52">
        <span class="brand-text">
          <span class="brand-name">Servicios Múltiples RC</span>
          <span class="brand-tagline">Plomería · Mantenimiento</span>
        </span>
      </a>
      <nav class="nav-desktop" aria-label="Principal">
        {link('index.html', 'Inicio', 'inicio')}
        {link('servicios.html', 'Servicios', 'servicios')}
        {link('productos.html', 'Productos', 'productos')}
        {link('galeria.html', 'Proyectos', 'galeria')}
        {link('nosotros.html', 'Nosotros', 'nosotros')}
        {link('faq.html', 'FAQ', 'faq')}
        {link('contacto.html', 'Contacto', 'contacto')}
      </nav>
      <div class="header-actions">
        <a class="btn btn-outline btn-sm" href="https://wa.me/{WHATSAPP}" data-wa="header" target="_blank" rel="noopener">WhatsApp</a>
        <a class="btn btn-secondary btn-sm" href="{base}contacto.html#cotizar" data-cta="Header Cotizar">Solicitar cotización</a>
        <a class="btn btn-primary btn-sm header-cta-desktop" href="tel:{PHONE}" data-phone-href data-phone>Llamar</a>
      </div>
      <button class="nav-toggle" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="nav-mobile"><span></span><span></span><span></span></button>
    </div>
  </header>
  <div class="nav-overlay" id="nav-overlay" hidden aria-hidden="true"></div>
  <nav class="nav-mobile" id="nav-mobile" aria-label="Menú móvil">
      {link('index.html', 'Inicio', 'inicio')}
      {link('servicios.html', 'Servicios', 'servicios')}
      {link('productos.html', 'Productos', 'productos')}
      {link('galeria.html', 'Proyectos', 'galeria')}
      {link('nosotros.html', 'Nosotros', 'nosotros')}
      {link('faq.html', 'FAQ', 'faq')}
      <a href="{base}contacto.html" {('class="is-active"' if active == 'contacto' else '')}>Contacto</a>
      <a class="btn btn-secondary" href="{base}contacto.html#cotizar">Solicitar cotización</a>
      <a class="btn btn-outline" href="https://wa.me/{WHATSAPP}" data-wa="mobile-nav" target="_blank" rel="noopener">WhatsApp</a>
      <a class="btn btn-primary" href="tel:{PHONE}" data-phone-href data-phone>Llamar {PHONE_DISPLAY}</a>
    </nav>"""


def footer(base: str = "") -> str:
    return f"""
  <footer class="site-footer">
    <div class="container footer-grid">
      <div>
        <img src="{base}assets/img/logo-header.png" alt="" width="48" height="48" class="footer-logo">
        <p><strong>Servicios Múltiples RC</strong><br>Mantenimiento residencial, comercial e industrial en Panamá.</p>
      </div>
      <div>
        <h3>Servicios</h3>
        <a href="{base}servicios.html#plomeria">Plomería</a>
        <a href="{base}servicios.html#destapes">Destapes</a>
        <a href="{base}servicios.html#calentadores">Calentadores</a>
        <a href="{base}servicios.html#mantenimiento">Mantenimiento</a>
      </div>
      <div>
        <h3>Contacto</h3>
        <a href="tel:{PHONE}" data-phone-href>Tel: <span data-phone-display>{PHONE_DISPLAY}</span></a>
        <a href="https://wa.me/{WHATSAPP}" data-wa="footer" target="_blank" rel="noopener">WhatsApp</a>
        <a href="mailto:{EMAIL}" data-email>{EMAIL}</a>
        <p class="footer-hours">Horario: Lun–Sáb 7:00–18:00</p>
      </div>
    </div>
    <div class="container footer-bottom">
      <p>© <span data-year></span> Servicios Múltiples RC. Todos los derechos reservados.</p>
    </div>
  </footer>
  <nav class="mobile-action-bar" aria-label="Acciones rápidas">
    <a class="mobile-action-btn" href="tel:{PHONE}" data-phone-href data-phone>
      <span aria-hidden="true">📞</span> Llamar
    </a>
    <a class="mobile-action-btn mobile-action-btn--wa" href="https://wa.me/{WHATSAPP}" data-wa="mobile-bar" target="_blank" rel="noopener">
      <span aria-hidden="true">💬</span> WhatsApp
    </a>
    <a class="mobile-action-btn mobile-action-btn--primary" href="{base}contacto.html#cotizar">Cotizar</a>
  </nav>
  <a class="wa-float" id="wa-float" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="WhatsApp" data-wa="float">
    <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.435 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>
  </a>
  <script src="{base}js/config.js"></script>
  <script src="{base}js/analytics.js"></script>
  <script src="{base}js/main.js"></script>"""


def form_block(base: str = "", service_default: str = "", compact: bool = False) -> str:
    return f"""
        <form class="rc-lead-form quote-form" id="cotizar" data-fuente="Formulario web" data-thanks="gracias.html" data-base="{base}" novalidate>
          <input type="hidden" name="_form_token" value="">
          <input type="text" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
          <div class="form-grid">
            <label>Nombre<input type="text" name="nombre" required autocomplete="name"></label>
            <label>Teléfono / WhatsApp<input type="tel" name="telefono" required autocomplete="tel" placeholder="6XXX-XXXX"></label>
            <label>Correo<input type="email" name="email" autocomplete="email"></label>
            <label>Tipo de servicio<select name="tipo_servicio" required>{service_options_html(service_default)}</select></label>
            <label>Ubicación / zona<select name="zona" data-zones required><option value="">Seleccione zona</option></select></label>
            <label class="full">Descripción del problema<textarea name="descripcion" rows="4" placeholder="Cuéntenos qué ocurre…"></textarea></label>
            <label class="full">Adjuntar foto (opcional)<input type="file" name="foto" accept="image/*"></label>
          </div>
          <p class="form-note" hidden role="status"></p>
          <p class="form-recaptcha-notice">Protegido por reCAPTCHA. Aplican la <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Política de Privacidad</a> y los <a href="https://policies.google.com/terms" target="_blank" rel="noopener">Términos de Servicio</a> de Google.</p>
          <button type="submit" class="btn btn-secondary" data-label="Enviar solicitud">Enviar solicitud</button>
        </form>"""


def wrap(
    body: str,
    title: str,
    desc: str,
    active: str = "",
    base: str = "",
    canon: str = "",
    extra_scripts: str = "",
    robots: str = "",
    json_ld: str = "",
) -> str:
    return (
        head(title, desc, canon, base, robots, json_ld)
        + "<body>"
        + header(base, active)
        + f'<main id="main">{body}</main>'
        + footer(base)
        + extra_scripts
        + '<script src="' + base + 'js/form.js"></script></body></html>'
    )


def generate_individual_service(s: dict) -> None:
    related_html = ""
    for slug in s.get("related", []):
        title = SLUG_TITLE.get(slug, slug)
        related_html += f'<a class="chip-link" href="{slug}.html">{title}</a>'

    faq_html = ""
    for q, a in s.get("faqs", []):
        faq_html += f'<div class="faq-item"><button type="button" class="faq-question" aria-expanded="false">{q}</button><div class="faq-answer"><p>{a}</p></div></div>'

    benefits = "".join(f"<li>{b}</li>" for b in s.get("benefits", []))

    body = f"""
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumb"><a href="../servicios.html">Servicios</a> · {s['category']}</p>
        <h1>{s['title']}</h1>
        <p class="page-hero-lead">{s['seo_desc']}</p>
        <div class="hero-ctas">
          <a class="btn btn-secondary" href="#cotizar">Solicitar cotización</a>
          <a class="btn btn-outline" href="https://wa.me/{WHATSAPP}?text={s['title']}" data-wa="service" target="_blank" rel="noopener">WhatsApp</a>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="container service-detail-grid">
        <div>
          <div class="service-detail-img reveal" style="background-image:url('../assets/img/gallery/{SERVICE_IMAGES.get(s['slug'], 'reparacion-fugas-residencial.jpg')}')"></div>
          <h2>Descripción</h2>
          <p>En <strong>Servicios Múltiples RC</strong> ofrecemos {s['title'].lower()} con atención responsable para hogares, comercios e industria en Panamá.</p>
          <h2>Cuándo solicitar este servicio</h2>
          <p>{s['when']}</p>
          <h2>Qué incluye</h2>
          <p>{s['includes']}</p>
          <h2>Beneficios</h2>
          <ul class="check-list">{benefits}</ul>
          {('<h2>Preguntas frecuentes</h2><div class="faq-list">' + faq_html + '</div>') if faq_html else ''}
          <h2>Servicios relacionados</h2>
          <div class="chip-row">{related_html}</div>
        </div>
        <aside class="service-aside reveal">
          <h3>Solicite cotización</h3>
          {form_block('../', service_default='plomeria', compact=True)}
        </aside>
      </div>
    </section>"""

    schema_blocks = [
        local_business_schema(),
        service_schema(s),
        breadcrumb_schema(
            [
                ("Inicio", f"{SITE_URL}/"),
                ("Servicios", f"{SITE_URL}/servicios.html"),
                (s["title"], f"{SITE_URL}/servicios/{s['slug']}.html"),
            ]
        ),
    ]
    if s.get("faqs"):
        schema_blocks.append(faq_schema(s["faqs"]))

    html = wrap(
        body,
        s["seo_title"],
        s["seo_desc"],
        active="servicios",
        base="../",
        canon=f"/servicios/{s['slug']}.html",
        json_ld=json_ld_script(*schema_blocks),
    )
    out = ROOT / "servicios" / f"{s['slug']}.html"
    out.write_text(html, encoding="utf-8")


FEATURED = [
    ("Plomería", "Reparación de tuberías, llaves, sanitarios y trabajos generales.", "plomeria", "servicios/reparacion-fugas-agua.html"),
    ("Destapes", "Fregadores, ductos, drenajes de piso y líneas principales.", "destapes", "servicios/destape-fregadores.html"),
    ("Reparación de fugas", "Detección y corrección de fugas en hogar y comercio.", "reparacion-fugas", "servicios/reparacion-fugas-agua.html"),
    ("Instalación de calentadores", "Montaje y conexión de calentadores eléctricos.", "calentadores", "servicios/instalacion-calentador-electrico.html"),
    ("Trituradores de alimentos", "Instalación y reparación bajo fregadero.", "trituradores", "servicios/instalacion-triturador.html"),
    ("Mantenimiento residencial", "Prevención y corrección en viviendas y PH.", "mantenimiento", "servicios/mantenimiento-plomeria.html"),
    ("Mantenimiento industrial", "Soporte técnico para plantas y comercios.", "mantenimiento", "servicios/mantenimiento-plomeria.html"),
    ("Reparaciones generales", "Soluciones integrales de mantenimiento.", "mantenimiento", "servicios.html#mantenimiento"),
]

WHY = [
    "Atención rápida",
    "Servicio residencial y comercial",
    "Técnicos responsables",
    "Materiales de calidad",
    "Trabajos con garantía",
    "Atención personalizada",
]

STEPS = [
    "Usted solicita el servicio.",
    "Revisamos el caso.",
    "Coordinamos visita o cotización.",
    "Realizamos el trabajo.",
    "Entregamos el servicio finalizado.",
]

SERVICE_CATEGORIES = [
    ("plomeria", "Plomería", "Soluciones en tuberías, sanitarios, llaves y líneas de agua.", [
        "Reparación de fugas de agua", "Reparación de tuberías", "Reparación de lavamanos",
        "Reparación de fregadores", "Reparación de duchas", "Reparación de llaves",
        "Reparación de baños", "Reparación de sanitarios", "Reparación de urinales",
        "Cambio de inodoros", "Reparación de líneas de agua caliente", "Trabajos generales de plomería",
    ], "servicios/reparacion-fugas-agua.html"),
    ("destapes", "Destapes", "Destape profesional de desagües y líneas obstruidas.", [
        "Destape de fregadores", "Destape de ductos", "Destape de drenajes de piso",
        "Destape de línea principal", "Destape de sistema de tanque séptico",
        "Destape de línea de aire acondicionado",
    ], "servicios/destape-fregadores.html"),
    ("calentadores", "Calentadores", "Instalación, reparación y mantenimiento.", [
        "Inspección de calentador", "Reparación de calentador",
        "Instalación de calentador eléctrico", "Mantenimiento de calentador",
    ], "servicios/instalacion-calentador-electrico.html"),
    ("trituradores", "Trituradores de alimentos", "Instalación y reparación en cocina.", [
        "Instalación de triturador de alimentos", "Reparación de triturador de alimentos",
        "Reparación de triturador y desagüe",
    ], "servicios/instalacion-triturador.html"),
    ("inspecciones", "Inspecciones", "Diagnóstico antes de intervenir.", [
        "Inspección de filtración", "Inspección de fuga de agua",
        "Inspección residencial", "Inspección comercial",
    ], "servicios/reparacion-fugas-agua.html"),
    ("mantenimiento", "Mantenimiento general", "Mantenimiento preventivo y correctivo.", [
        "Mantenimiento de plomería", "Reparación en general", "Reparación de piso",
        "Reparación de mueble", "Servicio de construcción",
        "Trabajos de mantenimiento residencial", "Trabajos de mantenimiento industrial",
    ], "servicios/mantenimiento-plomeria.html"),
]

PRODUCT_CATS = [
    ("Sanitarios", "Inodoros y piezas para baño."),
    ("Calentadores", "Equipos eléctricos y repuestos."),
    ("Trituradores", "Unidades para cocina."),
    ("Llaves y grifería", "Mezcladoras y accesorios."),
    ("Tuberías y accesorios", "Materiales para instalación."),
    ("Repuestos", "Componentes de reemplazo."),
    ("Materiales de plomería", "Suministros para obra y mantenimiento."),
]

FAQ_ITEMS = [
    ("¿Atienden emergencias?", "Sí. Escríbanos por WhatsApp indicando la urgencia y su ubicación para coordinar atención."),
    ("¿Realizan visitas a domicilio?", "Sí. Atendemos residencias, comercios e industria en el área metropolitana de Panamá."),
    ("¿Trabajan para residencias y empresas?", "Sí. Ofrecemos mantenimiento residencial, comercial e industrial."),
    ("¿Realizan destapes de fregadores y drenajes?", "Sí. Destape de fregadores, drenajes de piso, líneas principales y sistemas de desagüe."),
    ("¿Trabajan con calentadores eléctricos?", "Sí. Instalación, reparación y mantenimiento de calentadores eléctricos."),
    ("¿Pueden cotizar antes de iniciar?", "Sí. Evaluamos el caso y enviamos cotización antes de ejecutar el trabajo."),
    ("¿Aceptan transferencia o Yappy?", "Sí. Coordinamos formas de pago al confirmar la cotización."),
    ("¿Dan garantía por el trabajo?", "Sí. Los trabajos incluyen garantía según el tipo de servicio realizado."),
    ("¿Qué información debo enviar para una cotización?", "Nombre, teléfono, zona, tipo de servicio, descripción del problema y fotos si es posible."),
    ("¿Puedo enviar fotos del problema por WhatsApp?", "Sí. Las fotos ayudan a estimar materiales y tiempo de atención."),
]


def featured_cards() -> str:
    html = ""
    for title, desc, _, link in FEATURED:
        html += f"""
          <article class="service-card reveal">
            <div class="service-card-icon" aria-hidden="true">🔧</div>
            <h3>{title}</h3>
            <p>{desc}</p>
            <a class="btn btn-secondary btn-sm" href="{link}">Solicitar servicio</a>
          </article>"""
    return html


def generate_index() -> None:
    steps = "".join(
        f'<div class="step-card reveal"><span class="step-num">{i}</span><p>{t}</p></div>'
        for i, t in enumerate(STEPS, 1)
    )
    why = "".join(f'<div class="why-card reveal"><h3>{w}</h3></div>' for w in WHY)
    body = f"""
    <section class="hero" id="inicio">
      <div class="hero-bg" style="background-image:linear-gradient(rgba(15,51,102,.72),rgba(26,77,143,.55)),url('assets/img/gallery/hero-plomeria.jpg')"></div>
      <div class="container hero-content">
        <h1>Servicios de plomería y mantenimiento en Panamá</h1>
        <p class="hero-sub">Plomería, destapes, reparación de fugas, calentadores y mantenimiento residencial, comercial e industrial con atención responsable.</p>
        <div class="hero-ctas">
          <a class="btn btn-secondary" href="contacto.html#cotizar">Solicitar cotización</a>
          <a class="btn btn-outline" href="https://wa.me/{WHATSAPP}" data-wa="hero" target="_blank" rel="noopener">Escribir por WhatsApp</a>
          <a class="btn btn-primary" href="servicios.html">Ver servicios</a>
        </div>
      </div>
    </section>
    <section class="section" id="servicios-destacados">
      <div class="container">
        <span class="section-label reveal">Servicios destacados</span>
        <h2 class="section-title reveal">Plomería y mantenimiento integral</h2>
        <div class="cards-grid">{featured_cards()}</div>
      </div>
    </section>
    <section class="section section-alt" id="como-trabajamos">
      <div class="container">
        <span class="section-label reveal">Proceso</span>
        <h2 class="section-title reveal">Cómo trabajamos</h2>
        <div class="steps-row">{steps}</div>
      </div>
    </section>
    <section class="section" id="por-que">
      <div class="container">
        <span class="section-label reveal">Ventajas</span>
        <h2 class="section-title reveal">Por qué elegirnos</h2>
        <div class="why-grid">{why}</div>
      </div>
    </section>
    <section class="section section-alt" id="galeria-preview">
      <div class="container">
        <span class="section-label reveal">Trabajos</span>
        <h2 class="section-title reveal">Galería antes y después</h2>
        <p class="section-subtitle reveal">Trabajos de plomería, destapes e instalaciones en Panamá.</p>
        <div class="gallery-grid reveal">
          {gallery_preview_html()}
        </div>
        <p class="reveal" style="margin-top:1.5rem"><a class="btn btn-outline" href="galeria.html">Ver proyectos</a></p>
      </div>
    </section>
    <section class="section" id="cotizar">
      <div class="container">
        <span class="section-label reveal">Cotización</span>
        <h2 class="section-title reveal">Solicite atención hoy</h2>
        <div class="form-wrapper reveal">
          {form_block()}
        </div>
      </div>
    </section>"""
    html = wrap(
        body,
        f"Plomería y mantenimiento en Panamá | {BRAND}",
        "Plomería, destapes, reparación de fugas, calentadores y mantenimiento residencial e industrial en Panamá. Solicite servicio hoy.",
        active="inicio",
        canon="/",
        json_ld=json_ld_script(local_business_schema(), website_schema()),
    )
    (ROOT / "index.html").write_text(html, encoding="utf-8")


def generate_servicios() -> None:
    cats = ""
    for sid, title, desc, items, link in SERVICE_CATEGORIES:
        lis = "".join(f"<li>{it}</li>" for it in items)
        cats += f"""
        <article class="service-category reveal" id="{sid}">
          <h2>{title}</h2>
          <p>{desc}</p>
          <ul class="service-list">{lis}</ul>
          <a class="btn btn-secondary" href="{link}">Solicitar cotización</a>
        </article>"""
    body = f"""
    <section class="page-hero">
      <div class="container">
        <h1>Servicios de plomería, destapes y mantenimiento en Panamá</h1>
        <p class="page-hero-lead">Categorías generales de servicio para hogar, comercio e industria en Panamá.</p>
      </div>
    </section>
    <section class="section">
      <div class="container">{cats}</div>
    </section>"""
    (ROOT / "servicios.html").write_text(
        wrap(
            body,
            f"Servicios de plomería en Panamá | {BRAND}",
            "Servicios de plomería, destapes, reparación de fugas, calentadores y mantenimiento en Panamá. Residencial, comercial e industrial.",
            "servicios",
            "",
            "/servicios.html",
            json_ld=json_ld_script(
                local_business_schema(),
                breadcrumb_schema(
                    [
                        ("Inicio", f"{SITE_URL}/"),
                        ("Servicios", f"{SITE_URL}/servicios.html"),
                    ]
                ),
            ),
        ),
        encoding="utf-8",
    )


def generate_productos() -> None:
    cards = ""
    for name, desc in PRODUCT_CATS:
        cards += f"""
        <article class="service-card product-card reveal">
          <h3>{name}</h3>
          <p>{desc}</p>
          <p class="price-tag is-quote">Solicitar cotización</p>
          <a class="btn btn-secondary btn-sm" href="contacto.html#cotizar">Solicitar</a>
          <a class="btn btn-outline btn-sm" href="https://wa.me/{WHATSAPP}" data-wa="product" target="_blank" rel="noopener">WhatsApp</a>
        </article>"""
    body = f"""
    <section class="page-hero"><div class="container">
      <h1>Productos y materiales</h1>
      <p class="page-hero-lead">Catálogo preparado para sanitarios, calentadores, repuestos y materiales de plomería.</p>
    </div></section>
    <section class="section"><div class="container cards-grid">{cards}</div></section>"""
    (ROOT / "productos.html").write_text(
        wrap(
            body,
            f"Materiales de plomería en Panamá | {BRAND}",
            "Sanitarios, calentadores, trituradores y materiales de plomería en Panamá. Solicite cotización de instalación.",
            "productos",
            "",
            "/productos.html",
            robots="noindex, follow",
        ),
        encoding="utf-8",
    )


def generate_galeria() -> None:
    body = f"""
    <section class="page-hero"><div class="container">
      <h1>Galería de trabajos de plomería en Panamá</h1>
      <p class="page-hero-lead">Reparaciones, instalaciones, destapes y mantenimiento residencial, comercial e industrial.</p>
    </div></section>
    <section class="section"><div class="container gallery-sections">
      {gallery_full_html()}
      <p class="gallery-credits reveal">Fotografías de referencia (Wikimedia Commons). Reemplazar por fotos reales de Servicios Múltiples RC cuando el cliente las entregue.</p>
    </div></section>"""
    (ROOT / "galeria.html").write_text(
        wrap(
            body,
            f"Galería de trabajos de plomería en Panamá | {BRAND}",
            "Fotos de reparaciones, destapes, instalaciones y mantenimiento de plomería en Panamá.",
            "galeria",
            "",
            "/galeria.html",
        ),
        encoding="utf-8",
    )


def generate_nosotros() -> None:
    body = """
    <section class="page-hero"><div class="container">
      <h1>Nosotros</h1>
      <p class="page-hero-lead">Servicios Múltiples RC es una empresa panameña dedicada al mantenimiento residencial, comercial e industrial.</p>
    </div></section>
    <section class="section"><div class="container about-grid">
      <div class="about-content reveal">
        <p>Atendemos servicios de plomería, destapes, instalación de equipos, reparación de fugas, mantenimiento preventivo y trabajos generales, brindando soluciones responsables y orientadas a la satisfacción del cliente.</p>
      </div>
      <div class="values-grid reveal">
        <div class="value-card"><h3>Misión</h3><p>Ofrecer soluciones técnicas confiables en plomería y mantenimiento con atención responsable.</p></div>
        <div class="value-card"><h3>Visión</h3><p>Ser referencia en servicios de mantenimiento residencial e industrial en Panamá.</p></div>
        <div class="value-card"><h3>Valores</h3><p>Honestidad, puntualidad, calidad y respeto por el cliente y su propiedad.</p></div>
        <div class="value-card"><h3>Compromiso</h3><p>Cotización clara, trabajo ordenado y seguimiento hasta la entrega final.</p></div>
      </div>
    </div></section>"""
    (ROOT / "nosotros.html").write_text(
        wrap(
            body,
            f"Empresa de plomería en Panamá | {BRAND}",
            "Empresa panameña de plomería, destapes y mantenimiento residencial, comercial e industrial.",
            "nosotros",
            "",
            "/nosotros.html",
        ),
        encoding="utf-8",
    )


def generate_faq() -> None:
    items = "".join(
        f'<div class="faq-item"><button type="button" class="faq-question" aria-expanded="false">{q}</button><div class="faq-answer"><p>{a}</p></div></div>'
        for q, a in FAQ_ITEMS
    )
    body = f"""
    <section class="page-hero"><div class="container"><h1>Preguntas frecuentes</h1></div></section>
    <section class="section"><div class="container faq-list reveal">{items}</div></section>"""
    (ROOT / "faq.html").write_text(
        wrap(
            body,
            f"Preguntas frecuentes de plomería | {BRAND}",
            "Respuestas sobre emergencias, destapes, calentadores, visitas, cotizaciones y garantía en Panamá.",
            "faq",
            "",
            "/faq.html",
            json_ld=json_ld_script(local_business_schema(), faq_schema(FAQ_ITEMS)),
        ),
        encoding="utf-8",
    )


def generate_contacto() -> None:
    body = f"""
    <section class="page-hero"><div class="container">
      <h1>Contacto — solicite servicio de plomería</h1>
      <p class="page-hero-lead">Escríbanos, llámenos o envíe su solicitud con fotos del problema.</p>
    </div></section>
    <section class="section" id="cotizar"><div class="container contact-grid">
      <div class="reveal">
        <h2>Datos de contacto</h2>
        <p><strong>Teléfono:</strong> <a href="tel:{PHONE}" data-phone-href><span data-phone-display>{PHONE_DISPLAY}</span></a></p>
        <p><strong>WhatsApp:</strong> <a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">Escribir ahora</a></p>
        <p><strong>Correo:</strong> <a href="mailto:{EMAIL}" data-email>{EMAIL}</a></p>
        <p><strong>Horario:</strong> Lun–Sáb 7:00–18:00</p>
        <p><strong>Zona:</strong> Ciudad de Panamá y área metropolitana</p>
      </div>
      <div class="reveal">
        <h2>Formulario</h2>
        {form_block()}
      </div>
    </div></section>"""
    (ROOT / "contacto.html").write_text(
        wrap(
            body,
            f"Contacto y cotización de plomería en Panamá | {BRAND}",
            "Solicite servicio de plomería, destapes o mantenimiento en Panamá. Teléfono, WhatsApp y formulario con fotos.",
            "contacto",
            "",
            "/contacto.html",
            json_ld=json_ld_script(local_business_schema()),
        ),
        encoding="utf-8",
    )


def generate_gracias() -> None:
    html = head(
        f"Solicitud recibida | {BRAND}",
        "Hemos recibido su solicitud de servicio. Nuestro equipo se comunicará con usted pronto.",
        "/gracias.html",
        robots="noindex, nofollow",
    ) + """
<body>
  <div class="thank-you-page" style="min-height:100vh;display:flex;align-items:center;justify-content:center;padding:2rem;background:var(--bg)">
    <div class="thank-you-card" style="max-width:480px;text-align:center;padding:2.5rem;background:#fff;border:1px solid var(--border);border-radius:var(--radius-lg);box-shadow:var(--shadow-lg)">
      <h1 style="font-family:var(--font-display)">¡Solicitud recibida!</h1>
      <p>Referencia: <strong id="ticket-display">#RC-0000</strong></p>
      <p style="color:var(--text-secondary)">Le contactaremos pronto para coordinar su servicio.</p>
      <a class="btn btn-secondary" id="wa-link" href="#" target="_blank" rel="noopener">Ir a WhatsApp</a>
      <a class="btn btn-outline" href="index.html" style="margin-top:.75rem;display:inline-flex">Volver al inicio</a>
    </div>
  </div>
  <script src="js/config.js"></script>
  <script>
    (function(){
      var p=new URLSearchParams(location.search);
      var id=p.get('id')||sessionStorage.getItem('rc_last_ticket')||'RC-0000';
      document.getElementById('ticket-display').textContent='#'+id;
      var wa=sessionStorage.getItem('rc_wa_url');
      if(wa) document.getElementById('wa-link').href=wa;
    })();
  </script>
</body></html>"""
    (ROOT / "gracias.html").write_text(html, encoding="utf-8")


def generate_sitemap() -> None:
    site = SITE_URL
    lastmod = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    entries = [
        ("/", "1.0", "weekly"),
        ("/servicios.html", "0.9", "weekly"),
        ("/galeria.html", "0.7", "monthly"),
        ("/nosotros.html", "0.6", "monthly"),
        ("/faq.html", "0.7", "monthly"),
        ("/contacto.html", "0.8", "monthly"),
    ]
    for s in INDIVIDUAL_SERVICES:
        entries.append((f"/servicios/{s['slug']}.html", "0.85", "monthly"))
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for path, priority, freq in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{site}{path}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <changefreq>{freq}</changefreq>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    generate_index()
    generate_servicios()
    generate_productos()
    generate_galeria()
    generate_nosotros()
    generate_faq()
    generate_contacto()
    generate_gracias()
    for s in INDIVIDUAL_SERVICES:
        generate_individual_service(s)
    generate_sitemap()
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )
    print("Site generated OK")


if __name__ == "__main__":
    main()
