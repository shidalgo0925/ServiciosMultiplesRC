/**
 * Servicios Múltiples RC — formularios de cotización / contacto
 */
(function () {
  'use strict';

  var cfg = window.RC_CONFIG || {};
  var formReadyAt = 0;
  var formToken = '';
  var minSeconds = 6;
  var recaptchaSiteKey = '';
  var recaptchaRequired = false;
  var recaptchaReady = false;

  var ERROR_MSG = {
    sesion: 'La sesión expiró. Recarga la página e intenta de nuevo.',
    rapido: 'Espera unos segundos antes de enviar.',
    humano: 'No pudimos verificar el envío. Recarga e intenta de nuevo.',
    recaptcha: 'Verificación de seguridad fallida. Recarga e intenta de nuevo.',
    limite: 'Demasiados intentos. Llámanos al ' + (cfg.phoneDisplay || '') + '.',
    datos: 'Revisa los datos del formulario.',
    correo: 'No pudimos enviar la solicitud. Escríbenos por WhatsApp.',
    json: 'Error de comunicación. Intenta de nuevo.',
  };

  function generateTicketId() {
    return 'RC-' + Math.floor(1000 + Math.random() * 9000);
  }

  function validatePhone(phone) {
    var cleaned = (phone || '').replace(/\D/g, '');
    return /^6\d{7}$/.test(cleaned) || /^5076\d{7}$/.test(cleaned);
  }

  function showError(input, message) {
    if (!input || !input.parentElement) return;
    input.classList.add('is-invalid');
    var existing = input.parentElement.querySelector('.field-error');
    if (existing) existing.remove();
    var err = document.createElement('p');
    err.className = 'field-error';
    err.setAttribute('role', 'alert');
    err.textContent = message;
    input.parentElement.appendChild(err);
  }

  function clearFormErrors(form) {
    form.querySelectorAll('.is-invalid').forEach(function (el) {
      el.classList.remove('is-invalid');
    });
    form.querySelectorAll('.field-error').forEach(function (el) {
      el.remove();
    });
  }

  function validateForm(form) {
    clearFormErrors(form);
    var nombre = form.querySelector('[name="nombre"]');
    var telefono = form.querySelector('[name="telefono"]');
    var email = form.querySelector('[name="email"]');
    var servicio = form.querySelector('[name="tipo_servicio"]');
    var zona = form.querySelector('[name="zona"]');
    var descripcion = form.querySelector('[name="descripcion"]');
    var ok = true;

    if (!nombre || nombre.value.trim().length < 2) {
      showError(nombre, 'Ingresa tu nombre');
      ok = false;
    }
    if (!telefono || !validatePhone(telefono.value)) {
      showError(telefono, 'Ingresa un celular válido de Panamá (6XXX-XXXX)');
      ok = false;
    }
    if (email && email.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) {
      showError(email, 'Correo no válido');
      ok = false;
    }
    if (servicio && !servicio.value) {
      showError(servicio, 'Selecciona un tipo de servicio');
      ok = false;
    }
    if (zona && !zona.value) {
      showError(zona, 'Indica tu zona o ubicación');
      ok = false;
    }
    if (descripcion && descripcion.value.length > 1500) {
      showError(descripcion, 'Descripción demasiado larga');
      ok = false;
    }
    return ok;
  }

  function collectData(form) {
    var fd = new FormData(form);
    return {
      ticket_id: generateTicketId(),
      nombre_cliente: (fd.get('nombre') || '').trim(),
      telefono: (fd.get('telefono') || '').trim(),
      email: (fd.get('email') || '').trim(),
      tipo_servicio: (fd.get('tipo_servicio') || '').trim().toLowerCase(),
      tipo_equipo: (fd.get('tipo_equipo') || 'general').trim(),
      zona: (fd.get('zona') || '').trim(),
      direccion: (fd.get('direccion') || fd.get('ubicacion') || '').trim(),
      descripcion_problema: (fd.get('descripcion') || fd.get('mensaje') || '').trim(),
      fecha_preferida: (fd.get('fecha_preferida') || '').trim(),
      estado_solicitud: 'Nueva solicitud',
      fuente: form.getAttribute('data-fuente') || 'Landing Web',
      fecha_solicitud: new Date().toISOString(),
      urgencia: fd.get('urgencia') === 'emergencia' ? 'emergencia' : 'normal',
      website: (fd.get('website') || '').trim(),
      company_url: (fd.get('company_url') || '').trim(),
      fax_number: (fd.get('fax_number') || '').trim(),
      _form_token: formToken,
      human_check: 'yes',
      g_recaptcha_response: '',
      tiene_foto: !!(form.querySelector('[name="foto"]') && form.querySelector('[name="foto"]').files.length),
    };
  }

  function buildWhatsAppMessage(data) {
    var lines = [
      'Solicitud #' + data.ticket_id,
      '',
      'Servicio: ' + data.tipo_servicio,
      'Zona: ' + data.zona,
      'Nombre: ' + data.nombre_cliente,
      'Tel: ' + data.telefono,
    ];
    if (data.email) lines.push('Email: ' + data.email);
    if (data.direccion) lines.push('Ubicación: ' + data.direccion);
    if (data.descripcion_problema) lines.push('Detalle: ' + data.descripcion_problema);
    if (data.tiene_foto) lines.push('(El cliente adjuntó foto en el formulario web)');
    return encodeURIComponent(lines.join('\n'));
  }

  function sendViaFormSubmit(data) {
    var to = cfg.formSubmitEmail || cfg.adminEmail || 'info@easytech.services';
    var payload = {
      _subject: 'Nueva solicitud RC: ' + data.tipo_servicio + ' [' + data.ticket_id + ']',
      _template: 'table',
      _captcha: 'true',
      ticket: data.ticket_id,
      nombre: data.nombre_cliente,
      telefono: data.telefono,
      email_visitante: data.email || '(no indicado)',
      servicio: data.tipo_servicio,
      zona: data.zona,
      ubicacion: data.direccion || '',
      detalle: data.descripcion_problema || '(sin detalle)',
      estado: data.estado_solicitud,
      fuente: data.fuente,
      fecha: data.fecha_solicitud,
      foto_adjunta: data.tiene_foto ? 'Sí (revisar correo del cliente si aplica)' : 'No',
    };
    return fetch('https://formsubmit.co/ajax/' + encodeURIComponent(to), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(payload),
    }).then(function (res) {
      if (!res.ok) throw Object.assign(new Error('correo'), { code: 'correo' });
      return res.json().catch(function () {
        return { ok: true };
      });
    });
  }

  function loadRecaptcha(siteKey) {
    if (!siteKey || document.getElementById('recaptcha-api')) return;
    recaptchaSiteKey = siteKey;
    var s = document.createElement('script');
    s.id = 'recaptcha-api';
    s.src = 'https://www.google.com/recaptcha/api.js?render=' + encodeURIComponent(siteKey);
    s.async = true;
    s.defer = true;
    s.onload = function () {
      if (window.grecaptcha) {
        window.grecaptcha.ready(function () {
          recaptchaReady = true;
        });
      }
    };
    document.head.appendChild(s);
  }

  function getRecaptchaToken() {
    if (!recaptchaRequired || !recaptchaSiteKey || !window.grecaptcha) {
      return Promise.resolve('');
    }
    return new Promise(function (resolve, reject) {
      window.grecaptcha.ready(function () {
        window.grecaptcha
          .execute(recaptchaSiteKey, { action: 'lead_submit' })
          .then(resolve)
          .catch(reject);
      });
    });
  }

  function submitLead(data) {
    if (data._form_token === 'offline') {
      return sendViaFormSubmit(data).then(function () {
        return { ok: true, ticket_id: data.ticket_id, via: 'formsubmit' };
      });
    }
    var url = cfg.leadApiUrl || '/api/lead';
    return getRecaptchaToken()
      .then(function (token) {
        data.g_recaptcha_response = token;
        return fetch(url, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(data),
        });
      })
      .then(function (res) {
        return res.json().then(function (body) {
          if (!res.ok || !body.ok) {
            var err = new Error(body.error || 'correo');
            err.code = body.error || 'correo';
            throw err;
          }
          if (body.via === 'smtp') return body;
          if (body.client_delivery) {
            return sendViaFormSubmit(data).then(function () {
              return body;
            });
          }
          return body;
        });
      });
  }

  function postToEN1(data) {
    if (!cfg.en1WebhookUrl) return Promise.resolve();
    return fetch(cfg.en1WebhookUrl, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    }).catch(function () {
      return null;
    });
  }

  function initFormSecurity(form) {
    fetch('/api/form-token', { credentials: 'same-origin' })
      .then(function (r) {
        return r.json();
      })
      .then(function (payload) {
        formToken = payload.token || '';
        minSeconds = payload.min_seconds || 6;
        formReadyAt = Date.now();
        recaptchaRequired = !!payload.recaptcha_required;
        if (payload.recaptcha_site_key) {
          loadRecaptcha(payload.recaptcha_site_key);
        }
        var tokenInput = form.querySelector('[name="_form_token"]');
        if (tokenInput) tokenInput.value = formToken;
      })
      .catch(function () {
        formToken = 'offline';
        formReadyAt = Date.now() - (minSeconds + 1) * 1000;
        var tokenInput = form.querySelector('[name="_form_token"]');
        if (tokenInput) tokenInput.value = formToken;
      });
  }

  function bindForm(form) {
    var noteEl = form.querySelector('.form-note');
    var submitBtn = form.querySelector('[type="submit"]');
    var started = false;

    form.querySelectorAll('input, select, textarea').forEach(function (el) {
      el.addEventListener('focus', function () {
        if (!started) {
          started = true;
          if (window.RCAnalytics) window.RCAnalytics.trackFormStart();
        }
      });
    });

    initFormSecurity(form);

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.querySelector('[name="website"]') && form.querySelector('[name="website"]').value) return;
      if (form.querySelector('[name="company_url"]') && form.querySelector('[name="company_url"]').value) return;
      if (!formToken) {
        if (noteEl) {
          noteEl.hidden = false;
          noteEl.textContent = ERROR_MSG.sesion;
          noteEl.classList.add('is-error');
        }
        return;
      }
      if (Date.now() - formReadyAt < minSeconds * 1000) {
        if (noteEl) {
          noteEl.hidden = false;
          noteEl.textContent = ERROR_MSG.rapido;
          noteEl.classList.add('is-error');
        }
        return;
      }
      if (recaptchaRequired && !recaptchaReady) {
        if (noteEl) {
          noteEl.hidden = false;
          noteEl.textContent = 'Preparando verificación de seguridad…';
          noteEl.classList.add('is-error');
        }
        return;
      }
      if (!validateForm(form)) return;

      var data = collectData(form);
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = 'Enviando…';
      }
      if (noteEl) noteEl.hidden = true;

      submitLead(data)
        .then(function () {
          return postToEN1(data);
        })
        .then(function () {
          if (window.RCAnalytics) window.RCAnalytics.trackFormSubmit(data.ticket_id);
          var waUrl = 'https://wa.me/' + cfg.whatsappNumber + '?text=' + buildWhatsAppMessage(data);
          sessionStorage.setItem('rc_last_ticket', data.ticket_id);
          sessionStorage.setItem('rc_wa_url', waUrl);
          var thanks = form.getAttribute('data-thanks') || 'gracias.html';
          var prefix = form.getAttribute('data-base') || '';
          window.location.href = prefix + thanks + '?id=' + encodeURIComponent(data.ticket_id);
        })
        .catch(function (err) {
          if (noteEl) {
            noteEl.hidden = false;
            noteEl.textContent = ERROR_MSG[err.code] || ERROR_MSG.correo;
            noteEl.classList.add('is-error');
          }
          if (submitBtn) {
            submitBtn.disabled = false;
            submitBtn.textContent = submitBtn.getAttribute('data-label') || 'Enviar solicitud';
          }
        });
    });
  }

  document.querySelectorAll('.rc-lead-form').forEach(bindForm);
})();
