/* Root page: send the visitor to the language they chose before,
   or to the closest match of their browser language. Without JS the language list is shown. */
(function () {
  var supported = ['kk', 'ru', 'en'];
  var lang = null;
  try { lang = localStorage.getItem('ademi-lang'); } catch (err) { /* storage blocked */ }
  if (supported.indexOf(lang) === -1) {
    var prefs = navigator.languages || [navigator.language || ''];
    lang = 'kk';
    for (var i = 0; i < prefs.length; i++) {
      var code = String(prefs[i]).slice(0, 2).toLowerCase();
      if (supported.indexOf(code) !== -1) { lang = code; break; }
    }
  }
  window.location.replace(lang + '/index.html');
})();
