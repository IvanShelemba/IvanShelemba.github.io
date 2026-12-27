(function () {
  var doc = document, $ = function (s, r) { return [].slice.call((r || doc).querySelectorAll(s)); }, uk = doc.documentElement.lang === 'uk';
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Sections appear softly the first time they are seen.
  var rv = $('.rv');
  if (!('IntersectionObserver' in window)) rv.forEach(function (x) { x.classList.add('in'); });
  else {
    var see = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (!e.isIntersecting) return; see.unobserve(e.target); e.target.classList.add('in'); setTimeout(function () { e.target.classList.add('set'); }, 1400); });
    }, { rootMargin: '0px 0px -8%' });
    rv.forEach(function (x) { see.observe(x); });
  }

  // Copy the address.
  if (navigator.clipboard) $('.copy').forEach(function (b) {
    var s = b.querySelector('span'), was = s.textContent, t; b.hidden = false;
    b.addEventListener('click', function () { navigator.clipboard.writeText(b.dataset.copy).then(function () { s.textContent = b.dataset.done; b.classList.add('done'); clearTimeout(t); t = setTimeout(function () { s.textContent = was; b.classList.remove('done'); }, 2200); }); });
  });

  // Picture viewer. Without the script the link opens the file itself.
  var a = $('a.zoom');
  if (a.length && window.HTMLDialogElement) {
    var d = doc.createElement('dialog'), w = uk ? ['Перегляд картинки', 'Назад', 'Далі', 'Закрити'] : ['Picture viewer', 'Back', 'Next', 'Close'], i = 0;
    d.className = 'zoomed'; d.setAttribute('aria-label', w[0]);
    d.innerHTML = '<img alt="" src="' + a[0].getAttribute('href') + '"><div class="bar"><p aria-live="polite"></p><button class="btn" type="button">' + w[1] + '</button><button class="btn" type="button">' + w[2] + '</button><button class="btn" type="button">' + w[3] + '</button></div>';
    doc.body.appendChild(d); var im = d.querySelector('img'), p = d.querySelector('p'), b = $('button', d);
    var show = function (n) { i = (n + a.length) % a.length; var c = a[i].parentNode.querySelector('figcaption'); im.src = a[i].href; im.alt = a[i].querySelector('img').alt; p.textContent = a[i].dataset.cap || (c ? c.textContent : ''); };
    a.forEach(function (x, n) { x.addEventListener('click', function (e) { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); show(n); d.showModal(); b[2].focus(); }); });
    b[0].onclick = function () { show(i - 1); }; b[1].onclick = function () { show(i + 1); }; b[2].onclick = function () { d.close(); };
    d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
    d.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') show(i + 1); if (e.key === 'ArrowLeft') show(i - 1); });
  }

  // Landscapes: buttons fade between pictures.
  $('[data-tabs]').forEach(function (r) {
    var f = $('figure', r), t = $('.tabs button', r);
    t.forEach(function (x, n) { x.addEventListener('click', function () {
      t.forEach(function (y, m) { y.setAttribute('aria-pressed', m === n); });
      f.forEach(function (y, m) { y.classList.toggle('on', m === n); if (m === n) y.removeAttribute('aria-hidden'); else y.setAttribute('aria-hidden', 'true'); }); }); });
  });

  // Rulers: arrows, faces, keyboard and swipe. The film of the chosen ruler plays while it is on screen.
  var car = doc.querySelector('.car');
  if (car) {
    var list = $('article', car), face = $('.faces button', car), mot = car.querySelector('.mot'), now = 0, still = calm, near = false;
    var play = function () {
      list.forEach(function (x, n) {
        var v = x.querySelector('video');
        if (n !== now || still || !near) { v.pause(); if (n !== now) setTimeout(function () { if (!x.classList.contains('on')) v.classList.remove('play'); }, 600); return; }
        if (!v.src) { v.src = v.dataset.src; v.addEventListener('playing', function () { v.classList.add('play'); }); }
        else v.classList.add('play');
        var q = v.play(); if (q) q.catch(function () {});
      });
    };
    var go = function (n) {
      n = (n + list.length) % list.length; if (n === now) return; var fwd = n > now ? 1 : -1; if (now === 0 && n === list.length - 1) fwd = -1; if (now === list.length - 1 && n === 0) fwd = 1;
      list.forEach(function (x, m) { x.style.setProperty('--dx', (m === n ? fwd : -fwd) * 28 + 'px'); });
      car.offsetWidth; // the new text starts from the side the arrow points to
      list.forEach(function (x, m) { x.classList.toggle('on', m === n); x.inert = m !== n; });
      face.forEach(function (x, m) { x.setAttribute('aria-pressed', m === n); }); now = n; play();
    };
    face.forEach(function (x, n) { x.addEventListener('click', function () { go(n); }); });
    car.querySelector('.prev').onclick = function () { go(now - 1); }; car.querySelector('.next').onclick = function () { go(now + 1); };
    car.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); go(now + (e.key === 'ArrowRight' ? 1 : -1)); if (face.indexOf(doc.activeElement) > -1) face[now].focus(); } });
    var x0 = null, rs = car.querySelector('.rs'); rs.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true }); rs.addEventListener('touchend', function (e) { var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 50) go(now + (dx < 0 ? 1 : -1)); }, { passive: true });
    if (calm) mot.hidden = true; mot.onclick = function () { still = !still; mot.setAttribute('aria-pressed', still); play(); };
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { near = es[0].isIntersecting; play(); }).observe(rs);
  }
})();
