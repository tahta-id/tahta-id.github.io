/* Efek interaksi: efek klik button.
   - Kursor kustom dihapus agar tampilan lebih tenang dan tidak mengganggu.
   - Menghormati prefers-reduced-motion.
   - Jika JS gagal, situs tetap berfungsi. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var BUTTONS = 'button, .btn, .filter-btn, .pager-btn, .nav-toggle, .theme-toggle, .btn-outline, [role="button"]';

  if (reduce) return;

  document.addEventListener('click', function (e) {
    if (!e.target || !e.target.closest) return;
    var btn = e.target.closest(BUTTONS);
    if (!btn) return;
    btn.classList.add('is-clicked');
    window.setTimeout(function () { btn.classList.remove('is-clicked'); }, 240);
  }, true);
})();
