/**
 * Servicios Múltiples RC — analytics (GA4 + dataLayer)
 */
(function () {
  'use strict';

  var cfg = window.RC_CONFIG || {};

  window.dataLayer = window.dataLayer || [];

  function push(event, params) {
    var payload = Object.assign({ event: event }, params || {});
    window.dataLayer.push(payload);
    if (typeof window.gtag === 'function') {
      window.gtag('event', event, params || {});
    }
  }

  function initGA4() {
    if (!cfg.ga4MeasurementId) return;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(cfg.ga4MeasurementId);
    document.head.appendChild(s);
    window.gtag = window.gtag || function () {
      window.dataLayer.push(arguments);
    };
    window.gtag('js', new Date());
    window.gtag('config', cfg.ga4MeasurementId);
    push('page_view', { page_title: document.title });
  }

  window.RCAnalytics = {
    push: push,
    trackCTA: function (label) {
      push('click_cta', { cta_label: label });
    },
    trackWhatsApp: function (source) {
      push('click_whatsapp', { source: source || 'unknown' });
    },
    trackCall: function () {
      push('click_call', {});
    },
    trackFormStart: function () {
      push('form_start', {});
    },
    trackFormSubmit: function (ticketId) {
      push('form_submit', { ticket_id: ticketId });
    },
  };

  initGA4();
})();
