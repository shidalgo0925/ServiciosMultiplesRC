/**
 * Servicios Múltiples RC — navegación, header, FAQ, utilidades
 */
(function () {
  'use strict';

  var cfg = window.RC_CONFIG || {};
  var lastScroll = 0;

  function waLink(message) {
    var num = cfg.whatsappNumber || '50762236710';
    var text = message || 'Hola, me gustaría solicitar información sobre sus servicios.';
    return 'https://wa.me/' + num + '?text=' + encodeURIComponent(text);
  }

  window.RC = window.RC || {};
  window.RC.waLink = waLink;

  function initYear() {
    document.querySelectorAll('[data-year]').forEach(function (el) {
      el.textContent = String(new Date().getFullYear());
    });
  }

  function initHeader() {
    var header = document.querySelector('.site-header');
    if (!header) return;
    window.addEventListener(
      'scroll',
      function () {
        var y = window.scrollY;
        header.classList.toggle('is-scrolled', y > 20);
        if (y > lastScroll && y > 120) header.classList.add('is-hidden');
        else header.classList.remove('is-hidden');
        lastScroll = y;
      },
      { passive: true }
    );
  }

  function initNav() {
    var toggle = document.querySelector('.nav-toggle');
    var nav = document.querySelector('.nav-mobile');
    var overlay = document.getElementById('nav-overlay');
    if (!toggle || !nav) return;

    function setOpen(open) {
      nav.classList.toggle('open', open);
      if (overlay) {
        overlay.classList.toggle('open', open);
        overlay.hidden = !open;
        overlay.setAttribute('aria-hidden', open ? 'false' : 'true');
      }
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
      document.body.classList.toggle('nav-open', open);
    }

    function closeNav() {
      setOpen(false);
    }

    toggle.addEventListener('click', function () {
      setOpen(!nav.classList.contains('open'));
    });

    if (overlay) {
      overlay.addEventListener('click', closeNav);
    }

    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', closeNav);
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeNav();
    });
  }

  function initReveal() {
    var els = document.querySelectorAll('.reveal');
    if (!els.length) return;
    if (!('IntersectionObserver' in window)) {
      els.forEach(function (el) {
        el.classList.add('is-visible');
      });
      return;
    }
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            en.target.classList.add('is-visible');
            io.unobserve(en.target);
          }
        });
      },
      { threshold: 0.1, rootMargin: '0px 0px -40px 0px' }
    );
    els.forEach(function (el) {
      io.observe(el);
    });
  }

  function initPhoneLinks() {
    document.querySelectorAll('[data-phone]').forEach(function (el) {
      el.addEventListener('click', function () {
        if (window.RCAnalytics) window.RCAnalytics.trackCall();
      });
    });
  }

  function initWhatsAppLinks() {
    document.querySelectorAll('[data-wa]').forEach(function (el) {
      el.addEventListener('click', function () {
        if (window.RCAnalytics) window.RCAnalytics.trackWhatsApp(el.getAttribute('data-wa') || 'link');
      });
    });
    var float = document.getElementById('wa-float');
    if (float && !float.getAttribute('href')) {
      float.href = waLink();
    }
  }

  function initZones() {
    document.querySelectorAll('select[data-zones]').forEach(function (select) {
      if (!cfg.zones) return;
      cfg.zones.forEach(function (z) {
        var opt = document.createElement('option');
        opt.value = z;
        opt.textContent = z;
        select.appendChild(opt);
      });
    });
  }

  function initFaq() {
    document.querySelectorAll('.faq-item').forEach(function (item) {
      var btn = item.querySelector('.faq-question');
      if (!btn) return;
      btn.addEventListener('click', function () {
        var open = item.classList.toggle('is-open');
        btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    });
  }

  function initConfigPlaceholders() {
    document.querySelectorAll('[data-phone-display]').forEach(function (el) {
      el.textContent = cfg.phoneDisplay || '';
    });
    document.querySelectorAll('[data-phone-href]').forEach(function (el) {
      el.href = 'tel:' + (cfg.phone || '');
    });
    document.querySelectorAll('[data-email]').forEach(function (el) {
      el.textContent = cfg.email || '';
      if (el.tagName === 'A') el.href = 'mailto:' + (cfg.email || '');
    });
  }

  initYear();
  initHeader();
  initNav();
  initReveal();
  initPhoneLinks();
  initWhatsAppLinks();
  initZones();
  initFaq();
  initConfigPlaceholders();
})();
