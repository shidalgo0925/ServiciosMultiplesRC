/**
 * Servicios Múltiples RC — configuración del sitio
 * Actualizar teléfono, WhatsApp y correo antes de producción.
 */
window.RC_CONFIG = {
  phone: '+50762236710',
  phoneDisplay: '6223-6710',
  whatsappNumber: '50762236710',
  email: 'lisbethc1016@hotmail.com',
  adminEmail: 'lisbethc1016@hotmail.com',
  formSubmitEmail: 'lisbethc1016@hotmail.com',
  leadApiUrl: '/api/lead',
  siteUrl: 'https://serviciosmultiplesrc.site',
  businessName: 'Servicios Múltiples RC',
  businessLegalName: 'Servicios Múltiples RC',

  /** POST lead a EN1 — vacío hasta integración */
  en1WebhookUrl: '',

  ga4MeasurementId: '',
  metaPixelId: '',
  recaptchaSiteKey: '',

  openingHours: 'Lun–Sáb 7:00–18:00',
  serviceArea: 'Ciudad de Panamá y área metropolitana',

  zones: [
    'Ciudad de Panamá',
    'San Miguelito',
    'Arraiján',
    'La Chorrera',
    'Panamá Oeste',
    'Pacora',
    'Tocumen',
    'Colón',
    'Otra zona',
  ],

  /** Estados EN1 (referencia para integración futura) */
  leadStatuses: [
    'Nueva solicitud',
    'Contactado',
    'Visita programada',
    'Cotizado',
    'Aprobado',
    'En proceso',
    'Finalizado',
    'Cancelado',
  ],
};
