/* Runs before the page renders: marks that JavaScript is available,
   so CSS can enable the mobile menu and reveal animations without hiding content for no-JS visitors.
   Fail-safe: if main.js has not started within 3 s (blocked or failed to load), remove the flag
   so that no content stays hidden. */
document.documentElement.classList.add('js');
setTimeout(function () {
  if (!document.documentElement.classList.contains('main-ready')) {
    document.documentElement.classList.remove('js');
  }
}, 3000);
