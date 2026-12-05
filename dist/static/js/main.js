/* Aman Ademi — personal website
   Progressive enhancement only: every page is fully readable without this file. */
(function () {
  'use strict';

  var STORAGE_KEY = 'ademi-lang';
  document.documentElement.classList.add('main-ready');

  /* 1. Mobile navigation toggle */
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.getElementById('site-nav');
  if (toggle && menu) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      menu.classList.toggle('is-open', !open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.classList.contains('is-open')) {
        toggle.setAttribute('aria-expanded', 'false');
        menu.classList.remove('is-open');
        toggle.focus();
      }
    });
  }

  /* 2. Remember the chosen language (used by the root page redirect).
        Storage can be unavailable (private mode, blocked) — the site still works without it. */
  var langLinks = document.querySelectorAll('.lang-switch a[data-lang]');
  Array.prototype.forEach.call(langLinks, function (link) {
    link.addEventListener('click', function () {
      try { localStorage.setItem(STORAGE_KEY, link.getAttribute('data-lang')); } catch (err) { /* ignore */ }
    });
  });
  try { localStorage.setItem(STORAGE_KEY, document.documentElement.lang); } catch (err) { /* ignore */ }

  /* 3. Reveal-on-scroll animation */
  var items = document.querySelectorAll('.reveal');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!('IntersectionObserver' in window) || reduce) {
    Array.prototype.forEach.call(items, function (el) { el.classList.add('is-visible'); });
    return;
  }
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
  Array.prototype.forEach.call(items, function (el) { observer.observe(el); });
})();
