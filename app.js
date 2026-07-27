(function () {
  // ── 日 / 夜 ─────────────────────────────────
  var root = document.documentElement;
  var themeBtn = document.getElementById('themeBtn');
  var chosen = false;
  try { chosen = !!localStorage.getItem('temple-theme'); } catch (e) {}

  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      root.setAttribute('data-theme', next);
      chosen = true;
      try { localStorage.setItem('temple-theme', next); } catch (e) {}
    });
  }

  var mq = window.matchMedia && window.matchMedia('(prefers-color-scheme: light)');
  if (mq && mq.addEventListener) {
    mq.addEventListener('change', function (e) {
      if (!chosen) root.setAttribute('data-theme', e.matches ? 'light' : 'dark');
    });
  }

  // ── 求籤 ──────────────────────────────────
  var tubeWrap = document.getElementById('tubeWrap');
  var btn = document.getElementById('drawBtn');
  var slip = document.getElementById('slip');
  var last = -1;

  function set(id, value, html) {
    var el = document.getElementById(id);
    if (el) { if (html) { el.innerHTML = value; } else { el.textContent = value; } }
  }

  function draw() {
    var i;
    do { i = Math.floor(Math.random() * FORTUNES.length); }
    while (FORTUNES.length > 1 && i === last);
    last = i;
    var f = FORTUNES[i];

    slip.classList.remove('show');
    btn.disabled = true;
    tubeWrap.classList.remove('drawn');

    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    tubeWrap.classList.add('shaking');
    // the stick rises out of the hole just before the shaking stops
    setTimeout(function () { tubeWrap.classList.add('drawn'); }, reduced ? 0 : 1050);

    setTimeout(function () {
      tubeWrap.classList.remove('shaking');
      set('slipNum', f.num);
      set('slipString', f.text.replace(/·/g, '<b>·</b>'), true);
      var luck = document.getElementById('slipLuck');
      luck.textContent = f.luck;
      luck.dataset.tier = f.tier;
      slip.dataset.tier = f.tier;
      set('slipVerdict', f.verdict, true);
      set('omWish', f.wish);
      set('omWait', f.wait);
      set('omLost', f.lost);
      slip.classList.add('show');
      btn.disabled = false;
      btn.textContent = LABELS.again;
    }, reduced ? 0 : 1500);
  }

  btn.addEventListener('click', draw);

  // ── 五小時倒數 ──────────────────────────
  var censer = document.getElementById('censer');
  function tick() {
    var now = new Date();
    var next = new Date(now);
    next.setHours(Math.ceil((now.getHours() + now.getMinutes() / 60 + 0.0001) / 5) * 5, 0, 0, 0);
    var d = Math.max(0, next - now);
    var pad = function (n) { return String(n).padStart(2, '0'); };
    censer.innerHTML = LABELS.reset + '<strong>' +
      pad(Math.floor(d / 3.6e6)) + ':' +
      pad(Math.floor(d / 6e4) % 60) + ':' +
      pad(Math.floor(d / 1000) % 60) + '</strong>';
  }
  tick();
  setInterval(tick, 1000);

  // ── star count ──────────────────────────────
  var count = document.getElementById('starCount');
  if (count && stwater20/five-hour-temple.indexOf('/') > 0) {
    fetch('https://api.github.com/repos/' + stwater20/five-hour-temple)
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) {
        if (d && typeof d.stargazers_count === 'number') count.textContent = d.stargazers_count;
      })
      .catch(function () {});
  }
})();
