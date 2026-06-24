# Servicios Múltiples RC — Sitio web comercial

Landing multi-página para **plomería, destapes y mantenimiento** en Panamá.

## Estructura

```
ServiciosMultiplesRC/
├── index.html          # Inicio (hero, servicios, proceso, galería, cotización)
├── servicios.html      # 6 categorías de servicio
├── servicios/*.html    # 10 páginas SEO individuales
├── productos.html
├── galeria.html
├── nosotros.html
├── faq.html
├── contacto.html
├── gracias.html
├── css/main.css
├── js/config.js        # Teléfono, WhatsApp, correo, EN1 webhook
├── js/form.js
├── api/app.py          # Flask — /api/lead, /api/form-token
└── scripts/generate_pages.py
```

## Configuración antes de producción

Editar `js/config.js`:

| Campo | Descripción |
|-------|-------------|
| `phone` / `phoneDisplay` | Teléfono del cliente |
| `whatsappNumber` | Número sin `+` (ej. `5076XXXXXXX`) |
| `email` | Correo público |
| `ga4MeasurementId` | Google Analytics 4 |
| `en1WebhookUrl` | Webhook EN1 (cuando esté listo) |

## Vista local

```bash
./serve.sh
# http://127.0.0.1:8790
```

Sin API Flask, los formularios usan **FormSubmit** como respaldo (`info@easytech.services` por defecto).

## API (producción)

```bash
cd api && pip install -r requirements.txt
# Variables en api/smtp.env (ver smtp.env.example)
gunicorn -b 127.0.0.1:5002 app:app
```

Nginx: servir estáticos + `location /api/` → puerto 5002.

## Regenerar páginas

Tras cambiar contenido en `scripts/generate_pages.py`:

```bash
python3 scripts/generate_pages.py
```

## Contenido

- **No** incluye servicios de prueba ni nombres de apartamento/PH.
- Productos muestran **Solicitar cotización** (sin precios falsos).
- Galería con placeholders listos para fotos reales del cliente.

## SEO

Títulos y meta description por página. `sitemap.xml` y `robots.txt` incluidos.

## Integración EN1 (futuro)

Los formularios envían JSON con: nombre, teléfono, correo, servicio, zona, descripción, estado `Nueva solicitud`, ticket `RC-XXXX`. Configurar `en1WebhookUrl` en `config.js`.
