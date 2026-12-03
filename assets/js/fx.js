/* Efek interaksi: kursor kustom + efek klik button.
   - Tidak menyembunyikan kursor sistem (menambah penunjuk kustom).
   - Menghormati prefers-reduced-motion & perangkat tanpa hover.
   - Jika JS gagal, situs tetap berfungsi. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var canHover = window.matchMedia && window.matchMedia('(hover: hover)').matches;
  var BUTTONS = 'button, .btn, .filter-btn, .pager-btn, .nav-toggle, .theme-toggle, .btn-outline, [role="button"]';

  /* ---------- Efek klik button ---------- */
  document.addEventListener('click', function (e) {
    if (!e.target || !e.target.closest) return;
    var btn = e.target.closest(BUTTONS);
    if (!btn) return;
    btn.classList.add('is-clicked');
    window.setTimeout(function () { btn.classList.remove('is-clicked'); }, 240);
  }, true);

  /* ---------- Efek kursor kustom ---------- */
  if (reduce || !canHover) return;
  if (!document.body) return;

  var ring = document.createElement('div');
  ring.className = 'cursor-ring';
  ring.setAttribute('aria-hidden', 'true');
  var dot = document.createElement('div');
  dot.className = 'cursor-dot';
  dot.setAttribute('aria-hidden', 'true');
  document.body.appendChild(ring);
  document.body.appendChild(dot);

  var x = 0, y = 0, rx = 0, ry = 0;

  function show() { ring.style.opacity = '1'; dot.style.opacity = '1'; }

  document.addEventListener('mousemove', function (e) {
    x = e.clientX; y = e.clientY; show();
  }, { passive: true });

  document.addEventListener('mousedown', function () {
    ring.classList.add('is-down'); dot.classList.add('is-down');
  }, { passive: true });

  document.addEventListener('mouseup', function () {
    ring.classList.remove('is-down'); dot.classList.remove('is-down');
  }, { passive: true });

  document.addEventListener('mouseleave', function () {
    ring.style.opacity = '0'; dot.style.opacity = '0';
  });

  document.addEventListener('mouseover', function (e) {
    if (!e.target || !e.target.closest) return;
    if (e.target.closest(BUTTONS) || e.target.closest('a')) ring.classList.add('is-active');
  });

  document.addEventListener('mouseout', function (e) {
    if (!e.target || !e.target.closest) return;
    if (e.target.closest(BUTTONS) || e.target.closest('a')) ring.classList.remove('is-active');
  });

  function loop() {
    rx += (x - rx) * 0.18; ry += (y - ry) * 0.18;
    dot.style.left = x + 'px'; dot.style.top = y + 'px';
    ring.style.left = rx + 'px'; ring.style.top = ry + 'px';
    window.requestAnimationFrame(loop);
  }
  window.requestAnimationFrame(loop);
})();
