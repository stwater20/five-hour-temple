/* 五小時宮。籤詩全部寫在 HTML 的抽屜裡，這裡只負責動起來。 */
(() => {
'use strict';
const REPO_SLUG = 'stwater20/five-hour-temple';
const HOUR = 3600e3, WINDOW = 5 * HOUR, TEMPLE_LIMIT = 5;
const ZH = document.documentElement.lang !== 'en';
const S = ZH ? {
  ask: '心裡想著你的 prompt，誠心搖一支籤。', draw: '求籤', shaking: '搖籤中……',
  stick: n => `掉出來的是${n}。擲筊問神明，是不是這一支？`, toss: '擲筊', tossing: '筊杯落地……',
  yes: '一平一凸，聖筊。神明說就是這支。',
  tired: '聖筊。神明懶得再跟你耗，就這支了。',
  laugh: '兩面都平，笑筊。神明笑了，沒有回答。再擲一次。',
  no: '兩面都凸，陰筊。不是這支，放回去重搖。', redraw: '重新搖籤',
  limited: t => `<code>You've hit your temple limit · resets ${t}</code>`, upgrade: '/upgrade（免費）',
  upgraded: '升級成功。本宮不收錢，也沒有更高的方案。',
  copied: '已複製', copyFail: '複製失敗', saving: '製圖中……', saveFail: '存圖失敗',
  resetsAt: t => `${t} 重置`, idle: '尚未點香', done: '香燒完了，額度應該回來了。去吧。', doneTitle: '香燒完了',
  led: ['歡迎光臨五小時宮', '本宮不收香油錢', '抽籤前請先 COMMIT', '禁止攜帶 node_modules 入內', '公告：誠心不會增加額度', '供品請用綠色包裝'],
  ledLeft: t => `距離重置 ${t}`, ledDone: '額度已重置，請香客盡速歸位'
} : {
  ask: 'Hold your prompt in mind and shake the tube.', draw: 'Shake', shaking: 'Shaking…',
  stick: n => `${n} fell out. Toss the moon blocks to ask if it is really yours.`, toss: 'Toss the blocks', tossing: 'The blocks are falling…',
  yes: 'One flat, one round: the god says yes. This is yours.',
  tired: 'One flat, one round. The god is tired of you. Take it.',
  laugh: 'Both flat: the god is laughing, which is not an answer. Toss again.',
  no: 'Both round: no. Put it back and shake again.', redraw: 'Shake again',
  limited: t => `<code>You've hit your temple limit · resets ${t}</code>`, upgrade: '/upgrade (free)',
  upgraded: 'Upgraded. The temple takes no money and has no higher plan.',
  copied: 'Copied', copyFail: 'Copy failed', saving: 'Drawing…', saveFail: 'Could not save',
  resetsAt: t => `Resets at ${t}`, idle: 'Not lit', done: 'The stick has burned out. Your allowance should be back. Go.', doneTitle: 'Burned out',
  led: ['WELCOME TO THE FIVE-HOUR TEMPLE', 'NO OFFERINGS ACCEPTED', 'COMMIT BEFORE YOU SHAKE', 'NO node_modules BEYOND THIS POINT', 'NOTICE: SINCERITY DOES NOT RAISE QUOTAS'],
  ledLeft: t => `NEXT RESET ${t}`, ledDone: 'QUOTA RESET. PILGRIMS, RETURN TO YOUR DESKS'
};

const $ = id => document.getElementById(id);
const store = {
  get(k, d) { try { const v = JSON.parse(localStorage.getItem(k)); return v ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
  del(k) { try { localStorage.removeItem(k); } catch {} }
};
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const wait = ms => new Promise(r => setTimeout(r, calm.matches ? Math.min(ms, 250) : ms));
const clockTime = t => new Date(t).toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' }).replace(' ', '').toLowerCase();
const hms = ms => {
  const s = Math.max(0, Math.ceil(ms / 1000)), p = n => String(n).padStart(2, '0');
  return `${Math.floor(s / 3600)}:${p(Math.floor(s / 60) % 60)}:${p(s % 60)}`;
};
const drawers = [...document.querySelectorAll('.drawer')];
const byN = n => drawers.find(d => d.dataset.n === String(n));

/* ── 日夜 ── */
$('themeBtn').addEventListener('click', () => {
  const root = document.documentElement, t = root.dataset.theme === 'dark' ? 'light' : 'dark';
  root.dataset.theme = t;
  try { localStorage.setItem('temple-theme', t); } catch {}
});

fetch(`https://api.github.com/repos/${REPO_SLUG}`)
  .then(r => r.ok ? r.json() : null)
  .then(d => { if (d) $('starCount').textContent = d.stargazers_count; })
  .catch(() => {});
if (!$('scene')) return; // 說明頁只需要日夜切換和星星數

/* ── 籤紙 ── */
const box = $('slipBox');
let openN = 0;
function openSlip(n) {
  const d = byN(n);
  if (!d) return;
  openN = n;
  $('slipHere').replaceChildren(d.querySelector('.slip').cloneNode(true));
  if (!box.open) box.showModal();
  box.scrollTop = 0;
}
box.addEventListener('click', e => { if (e.target === box) box.close(); });
box.addEventListener('close', () => {
  if (/^#q\d+$/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search);
});
$('closeBtn').addEventListener('click', () => box.close());

let seen = new Set(store.get('temple-seen', []));
function paintSeen() {
  drawers.forEach(d => d.classList.toggle('seen', seen.has(+d.dataset.n)));
  $('got').textContent = seen.size;
}
drawers.forEach(d => d.querySelector('summary').addEventListener('click', e => { e.preventDefault(); openSlip(+d.dataset.n); }));
function fromHash() {
  const m = location.hash.match(/^#q(\d+)$/);
  if (m) openSlip(+m[1]);
}
addEventListener('hashchange', fromHash);

/* ── 求籤、擲筊 ── */
const scene = $('scene'), say = $('say'), btn = $('drawBtn');
const blocks = scene.querySelectorAll('.blk');
let phase = 'idle', pick = 0, last = 0, misses = 0;
function show(text, label, isHTML) {
  if (isHTML) say.innerHTML = text; else say.textContent = text;
  if (label) btn.textContent = label;
}
function templeWindow() {
  const w = store.get('temple-window', null);
  return w && Date.now() < w.start + WINDOW ? w : { start: Date.now(), count: 0 };
}
async function shake() {
  const w = templeWindow();
  if (w.count >= TEMPLE_LIMIT) {
    phase = 'limited';
    show(S.limited(clockTime(w.start + WINDOW)), S.upgrade, true);
    return;
  }
  btn.disabled = true;
  scene.classList.remove('picked');
  scene.classList.add('shaking'); scene.parentNode.classList.add('praying');
  show(S.shaking);
  await wait(1500);
  do pick = 1 + Math.floor(Math.random() * drawers.length); while (pick === last);
  last = pick;
  scene.classList.remove('shaking'); scene.parentNode.classList.remove('praying');
  scene.classList.add('picked');
  await wait(450);
  phase = 'toss';
  show(S.stick(byN(pick).querySelector('.num').textContent), S.toss);
  btn.disabled = false;
}
async function toss() {
  btn.disabled = true;
  show(S.tossing);
  let a = Math.random() < .5, b = Math.random() < .5;
  const tired = misses >= 3 && a === b;
  if (tired) b = !a;
  scene.classList.add('tossing');
  await wait(430);
  blocks[0].classList.toggle('up', a);
  blocks[1].classList.toggle('up', b);
  await wait(620);
  scene.classList.remove('tossing');
  if (a !== b) {
    misses = 0;
    show(tired ? S.tired : S.yes);
    const w = templeWindow();
    w.count++;
    store.set('temple-window', w);
    seen.add(pick);
    store.set('temple-seen', [...seen]);
    paintSeen();
    await wait(1100);
    phase = 'idle';
    scene.classList.remove('picked');
    show(S.ask, S.draw);
    btn.disabled = false;
    if (pick === 24) dispatchEvent(new Event('temple:blessing'));
    openSlip(pick);
    return;
  }
  misses++;
  if (a) show(S.laugh, S.toss);
  else { phase = 'idle'; scene.classList.remove('picked'); show(S.no, S.redraw); }
  btn.disabled = false;
}
btn.addEventListener('click', () => {
  if (phase === 'toss') return toss();
  if (phase === 'limited') {
    store.del('temple-window');
    phase = 'idle';
    return show(S.upgraded, S.draw);
  }
  shake();
});
$('againBtn').addEventListener('click', () => {
  box.close();
  $('altar').scrollIntoView();
  if (phase === 'idle' && !btn.disabled) shake();
});

/* ── 複製連結、存圖 ── */
function flash(el, text) {
  el.dataset.label ??= el.textContent;
  el.textContent = text;
  clearTimeout(el._t);
  el._t = setTimeout(() => { el.textContent = el.dataset.label; }, 1800);
}
$('linkBtn').addEventListener('click', async e => {
  const el = e.currentTarget;
  try {
    const page = byN(openN).dataset.page;
    await navigator.clipboard.writeText(new URL(page || `#q${openN}`, location.origin + location.pathname).href); flash(el, S.copied); }
  catch { flash(el, S.copyFail); }
});

function wrapText(c, text, max) {
  const words = text.match(/[\u2E80-\u9FFF\uFF00-\uFFEF]|[^\s\u2E80-\u9FFF\uFF00-\uFFEF]+\s*|\s+/g) || [];
  const lines = [''];
  for (const w of words) {
    if (c.measureText(lines.at(-1) + w.trimEnd()).width > max && lines.at(-1)) lines.push(w);
    else lines[lines.length - 1] += w;
  }
  return lines;
}
async function slipImage(n) {
  const el = byN(n).querySelector('.slip'), q = s => el.querySelector(s).textContent;
  const poem = [...el.querySelectorAll('.poem span')].map(s => s.textContent);
  const cells = [...el.querySelectorAll('dl div')].map(d => [d.children[0].textContent, d.children[1].textContent]);
  const kai = ZH ? '"LXGW WenKai TC","Kaiti TC",serif' : '"Noto Serif TC",Georgia,serif', mono = '"IBM Plex Mono",Menlo,monospace';
  await Promise.all([document.fonts.load(`700 60px ${kai}`, el.textContent), document.fonts.load(`400 40px ${kai}`, el.textContent), document.fonts.load(`500 30px ${mono}`, q('.msg'))]);
  const W = 1080, H = 1440, cv = Object.assign(document.createElement('canvas'), { width: W, height: H }), c = cv.getContext('2d');
  c.fillStyle = '#F7CCC8'; c.fillRect(0, 0, W, H);
  c.strokeStyle = c.fillStyle = '#8A1420'; c.lineWidth = 6;
  c.strokeRect(54, 54, W - 108, 1250);
  c.lineWidth = 2; c.strokeRect(38, 38, W - 76, 1282); c.lineWidth = 6;
  c.save(); c.translate(80, 76); c.scale(2.9, 2.9); c.lineWidth = 2.4; c.lineCap = c.lineJoin = 'round'; c.stroke(new Path2D(el.querySelector('.ico path').getAttribute('d'))); c.restore();
  const rule = y => { c.beginPath(); c.moveTo(54, y); c.lineTo(W - 54, y); c.stroke(); };
  c.textBaseline = 'middle';
  c.font = `400 40px ${kai}`; c.fillText(q('header span'), 246, 112);
  c.font = `700 64px ${kai}`; c.fillText(q('.num'), 246, 180);
  c.textAlign = 'right'; c.font = `700 ${ZH ? 124 : 40}px ${kai}`; c.fillText(q('header strong'), W - 96, 146);
  rule(236);
  c.textAlign = 'center';
  if (ZH) {
    c.font = `700 74px ${kai}`;
    poem.forEach((line, i) => {
      const x = W - 54 - (W - 108) / 4 * (i + .5), parts = line.match(/[A-Za-z]+|\S/g);
      const units = parts.reduce((a, p) => a + (p.length > 1 ? 2 : 1), 0), step = 90;
      let y = 565 - units * step / 2;
      for (const p of parts) {
        const u = p.length > 1 ? 2 : 1;
        if (u === 2) { c.save(); c.translate(x, y + step); c.rotate(Math.PI / 2); c.font = `700 54px ${kai}`; c.fillText(p, 5, 0); c.restore(); }
        else c.fillText(p, x, y + step / 2);
        y += u * step;
      }
    });
  } else {
    c.font = `700 50px ${kai}`;
    let size = 50;
    while (Math.max(...poem.map(l => c.measureText(l).width)) > W - 180) c.font = `700 ${--size}px ${kai}`;
    poem.forEach((l, i) => c.fillText(l, W / 2, 565 + (i - 1.5) * 118));
  }
  rule(894);
  c.font = `500 34px ${mono}`;
  const msg = wrapText(c, q('.msg'), W - 220);
  msg.forEach((l, i) => c.fillText(l.trim(), W / 2, 990 + (i - (msg.length - 1) / 2) * 50));
  rule(1086);
  cells.forEach(([k, v], i) => {
    const cw = (W - 108) / 3, x = 54 + cw * (i + .5);
    if (i) { c.beginPath(); c.moveTo(54 + cw * i, 1086); c.lineTo(54 + cw * i, 1304); c.stroke(); }
    c.font = `700 38px ${kai}`; c.fillText(k, x, 1130);
    c.font = `400 36px ${kai}`;
    const ls = wrapText(c, v, cw - 36);
    ls.forEach((l, j) => c.fillText(l.trim(), x, 1222 + (j - (ls.length - 1) / 2) * 44));
  });
  c.font = `400 34px ${mono}`; c.fillText('five-hour-temple.sectools.tw', W / 2, 1374);
  return new Promise((ok, no) => cv.toBlob(b => b ? ok(b) : no(new Error('toBlob')), 'image/png'));
}
$('saveBtn').addEventListener('click', async e => {
  const el = e.currentTarget, n = openN;
  flash(el, S.saving);
  try {
    const file = new File([await slipImage(n)], `five-hour-temple-${n}.png`, { type: 'image/png' });
    if (matchMedia('(pointer: coarse)').matches && navigator.canShare?.({ files: [file] })) {
      await navigator.share({ files: [file] }).catch(err => { if (err.name !== 'AbortError') throw err; });
    } else {
      const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(file), download: file.name });
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 5000);
    }
    clearTimeout(el._t);
    el.textContent = el.dataset.label;
  } catch { flash(el, S.saveFail); }
});

/* ── 籤詩櫃搜尋：先找字面，找不到再當成貼進來的整段訊息比對關鍵字 ── */
const norm = s => s.toLowerCase().replace(/[’‘]/g, "'").replace(/\s+/g, ' ').trim();
$('find').addEventListener('input', e => {
  const v = norm(e.target.value);
  let hits = drawers;
  if (v) {
    hits = drawers.filter(d => norm(d.querySelector('.slip').textContent).includes(v));
    if (!hits.length) {
      const score = d => Math.max(0, ...d.dataset.k.split('|').filter(k => k && v.includes(k)).map(k => k.length));
      const best = Math.max(...drawers.map(score));
      hits = best ? drawers.filter(d => score(d) === best) : [];
    }
  }
  drawers.forEach(d => { d.hidden = !hits.includes(d); });
  $('drawers').hidden = !hits.length;
  $('none').hidden = !!hits.length;
});
$('find').addEventListener('keydown', e => {
  const vis = drawers.filter(d => !d.hidden);
  if (e.key === 'Enter' && e.target.value.trim() && vis.length === 1) openSlip(+vis[0].dataset.n);
});

/* ── 香 ── */
const title = document.title, burner = $('burner');
let incense = store.get('temple-incense', null);
function light(end, total) {
  incense = { end, total };
  store.set('temple-incense', incense);
  tick();
}
function tick() {
  const left = incense ? incense.end - Date.now() : 0, on = left > 0;
  const f = on ? Math.min(1, left / incense.total) : incense ? 0 : 1, top = 30 + 150 * (1 - f);
  burner.classList.toggle('lit', on);
  $('joss').setAttribute('y', top);
  $('joss').setAttribute('height', 150 * f);
  $('ember').setAttribute('cy', top);
  burner.querySelector('.smoke').setAttribute('transform', `translate(0 ${top - 8})`);
  $('clock').textContent = hms(left);
  $('clockNote').textContent = on ? S.resetsAt(clockTime(incense.end)) : incense ? S.done : S.idle;
  $('snuffBtn').hidden = !incense;
  document.title = on ? `${hms(left)} · ${title}` : incense ? `${S.doneTitle} · ${title}` : title;
}
$('lightBtn').addEventListener('click', () => light(Date.now() + WINDOW, WINDOW));
$('resetForm').addEventListener('submit', e => {
  e.preventDefault();
  const [h, m] = $('resetAt').value.split(':').map(Number), t = new Date();
  t.setHours(h, m, 0, 0);
  if (t <= Date.now()) t.setDate(t.getDate() + 1);
  light(+t, Math.max(WINDOW, t - Date.now()));
});
$('snuffBtn').addEventListener('click', () => { incense = null; store.del('temple-incense'); tick(); });
setInterval(tick, 1000);

/* ── LED 跑馬燈：把字縮成 22 點高再一顆一顆畫燈 ── */
const led = $('led'), cv = led.querySelector('canvas'), ctx = cv.getContext('2d');
const ROWS = 22, COLORS = ['#FF4A2E', '#FFB21E', '#48E07B'];
const msgs = drawers.filter(d => d.dataset.k).map(d => d.querySelector('.msg').textContent);
let strip, dot, pos = 0, lap = 0, visible = true, paused = false, prev = 0;
function ledText() {
  const out = [], n = S.led.length;
  if (incense) {
    const left = incense.end - Date.now();
    out.push([left > 0 ? S.ledLeft(hms(left)) : S.ledDone, 2]);
  }
  for (let i = 0; i < 3; i++) {
    out.push([S.led[(lap * 3 + i) % n], 1]);
    out.push([msgs[(lap * 7 + i * 5) % msgs.length], 0]);
  }
  lap++;
  return out;
}
function buildStrip() {
  const items = ledText(), t = document.createElement('canvas'), c = t.getContext('2d', { willReadFrequently: true });
  const font = '500 19px "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif', gap = 26;
  c.font = font;
  const ws = items.map(([s]) => Math.ceil(c.measureText(s).width) + gap);
  t.width = ws.reduce((a, b) => a + b, 0); t.height = ROWS;
  c.font = font; c.textBaseline = 'middle'; c.fillStyle = '#fff';
  let x = 0;
  const edges = items.map(([s, k], i) => { c.fillText(s, x, ROWS / 2 + 1); x += ws[i]; return [x, k]; });
  const px = c.getImageData(0, 0, t.width, ROWS).data;
  strip = Object.assign(document.createElement('canvas'), { width: Math.ceil(t.width * dot), height: cv.height });
  const g = strip.getContext('2d'), r = dot * .43;
  let e = 0;
  for (let i = 0; i < t.width; i++) {
    if (i >= edges[e][0]) e++;
    g.fillStyle = COLORS[edges[e][1]];
    g.beginPath();
    for (let j = 0; j < ROWS; j++) if (px[(j * t.width + i) * 4 + 3] > 105) {
      const X = (i + .5) * dot, Y = (j + .5) * dot;
      g.moveTo(X + r, Y); g.arc(X, Y, r, 0, 7);
    }
    g.fill();
  }
}
function paintLed() {
  ctx.clearRect(0, 0, cv.width, cv.height);
  ctx.drawImage(strip, Math.round((calm.matches ? 4 : cv.width / dot - pos) * dot), 0);
}
function sizeLed() {
  const r = cv.getBoundingClientRect(), k = Math.min(devicePixelRatio || 1, 2);
  if (!r.width) return;
  cv.width = Math.round(r.width * k); cv.height = Math.round(r.height * k);
  dot = cv.height / ROWS;
  buildStrip(); paintLed();
}
function run(now) {
  requestAnimationFrame(run);
  if (!strip || paused || !visible || calm.matches || now - prev < 26) return;
  prev = now;
  if (++pos > (strip.width + cv.width) / dot) { pos = 0; buildStrip(); }
  paintLed();
}
led.addEventListener('click', () => { paused = !paused; led.setAttribute('aria-pressed', paused); });
new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(led);
let lastW = 0;
new ResizeObserver(() => { const w = led.clientWidth; if (w !== lastW) { if (!lastW) pos = Math.round(w / 52 * 22 * .8); lastW = w; sizeLed(); } }).observe(led);

/* ── 開門 ── */
paintSeen(); tick(); fromHash();
requestAnimationFrame(run);
})();
