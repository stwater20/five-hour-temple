/* 廟外的天空、街景與燈籠陣。純裝飾：拿掉這支檔案，網站照常運作。 */
(() => {
'use strict';
const hero = document.getElementById('altar'), sky = document.getElementById('sky'), lan = document.getElementById('lanterns');
if (!hero || !sky.getContext) return;
const g = sky.getContext('2d'), l = lan.getContext('2d');
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const TAU = Math.PI * 2;
let W, H, K, night, lights = [], embers = [], sparks = [], visible = true, prev = 0, mx = 0;
const rng = s => () => (s = (s * 16807) % 2147483647) / 2147483647;

function sprite(color, text) {
  const c = document.createElement('canvas'), S = 300;
  c.width = S; c.height = S * 1.35;
  const x = c.getContext('2d'), cx = S / 2, cy = 150, rx = 96, ry = 82;
  const [hi, mid, lo] = color ? ['#FFF0B0', '#F5B52E', '#B06A0C'] : ['#FFB28A', '#E2382A', '#8A120C'];
  x.strokeStyle = '#3A1A0A'; x.lineWidth = 4;
  x.beginPath(); x.moveTo(cx, 0); x.lineTo(cx, 66); x.stroke();
  const f = x.createRadialGradient(cx - (night ? 0 : 26), cy - (night ? -8 : 26), 6, cx, cy, rx * 1.05);
  f.addColorStop(0, night ? hi : mid); f.addColorStop(night ? .5 : .55, mid); f.addColorStop(1, lo);
  x.fillStyle = f; x.beginPath(); x.ellipse(cx, cy, rx, ry, 0, 0, TAU); x.fill();
  x.lineWidth = 2; x.strokeStyle = 'rgba(70,8,4,.34)';
  for (const k of [.2, .46, .7, .88]) { x.beginPath(); x.ellipse(cx, cy, rx * k, ry, 0, 0, TAU); x.stroke(); }
  x.fillStyle = '#E9B437'; x.fillRect(cx - 42, 62, 84, 14); x.fillRect(cx - 42, 224, 84, 14);
  x.fillStyle = '#7A4E0A'; x.fillRect(cx - 42, 73, 84, 3); x.fillRect(cx - 42, 235, 84, 3);
  x.strokeStyle = color ? '#C4261D' : '#E9B437'; x.lineWidth = 3;
  for (let i = -5; i <= 5; i++) { x.beginPath(); x.moveTo(cx + i * 5, 238); x.lineTo(cx + i * 6, 312 - Math.abs(i) * 5); x.stroke(); }
  x.font = '900 62px "Noto Serif TC","Songti TC",serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.fillStyle = color ? '#8A1420' : '#FFE9A8';
  if (text.length === 1) { x.font = x.font.replace('62', '96'); x.fillText(text, cx, cy + 3); }
  else { x.fillText(text[0], cx, cy - 32); x.fillText(text[1], cx, cy + 36); }
  return c;
}
let sprites, glow;
function makeSprites() {
  sprites = [sprite(0, '額度'), sprite(1, '平安'), sprite(0, '重置'), sprite(1, '宮'), sprite(0, '乖乖'), sprite(1, '不擋')];
  glow = document.createElement('canvas'); glow.width = glow.height = 128;
  const x = glow.getContext('2d'), r = x.createRadialGradient(64, 64, 4, 64, 64, 64);
  r.addColorStop(0, 'rgba(255,140,60,.55)'); r.addColorStop(.4, 'rgba(255,90,40,.18)'); r.addColorStop(1, 'rgba(255,80,30,0)');
  x.fillStyle = r; x.fillRect(0, 0, 128, 128);
}

function cloud(x, y, s, col, line) {
  g.save(); g.translate(x, y); g.scale(s, s);
  g.fillStyle = col; g.strokeStyle = line; g.lineWidth = 2.4; g.lineCap = 'round';
  g.beginPath();
  g.moveTo(-120, 0); g.bezierCurveTo(-120, -26, -84, -30, -76, -14); g.bezierCurveTo(-78, -56, -20, -62, -14, -26);
  g.bezierCurveTo(-4, -74, 62, -64, 52, -18); g.bezierCurveTo(70, -42, 112, -26, 100, 0); g.closePath(); g.fill(); g.stroke();
  for (const [a, b, r] of [[-46, -26, 15], [22, -34, 19], [80, -12, 11], [-98, -8, 9]]) {
    g.beginPath();
    for (let t = 0; t <= 9; t += .3) { const q = r * (1 - t / 11); g.lineTo(a + Math.cos(t + 2.6) * q, b + Math.sin(t + 2.6) * q); }
    g.stroke();
  }
  for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(-150 + i * 34, 8 + i * 8); g.lineTo(120 - i * 26, 8 + i * 8); g.stroke(); }
  g.restore();
}

function street(base, scale, seed, body, win, edge) {
  const r = rng(seed);
  let x = -20;
  while (x < W + 20) {
    const w = (46 + r() * 54) * scale, h = (90 + r() * 190) * scale, y = base - h;
    g.fillStyle = body; g.fillRect(x, y, w + 1, h + 40);
    // 頂樓加蓋、水塔、天線
    if (r() < .55) { g.fillRect(x + w * .1, y - 16 * scale, w * .5, 17 * scale); g.fillStyle = edge; g.fillRect(x + w * .06, y - 18 * scale, w * .58, 3 * scale); g.fillStyle = body; }
    if (r() < .6) { const t = x + w * .76; g.fillStyle = edge; g.fillRect(t - 7 * scale, y - 25 * scale, 14 * scale, 16 * scale); g.beginPath(); g.ellipse(t, y - 25 * scale, 7 * scale, 4 * scale, 0, 0, TAU); g.fill(); g.fillRect(t - 6 * scale, y - 9 * scale, 2, 9 * scale); g.fillRect(t + 4 * scale, y - 9 * scale, 2, 9 * scale); }
    if (r() < .4) { g.strokeStyle = edge; g.lineWidth = 1.4; g.beginPath(); const a = x + w * .3; g.moveTo(a, y - 14 * scale); g.lineTo(a, y - 52 * scale); for (const k of [30, 38, 46]) { g.moveTo(a - 9 * scale, y - k * scale); g.lineTo(a + 9 * scale, y - k * scale); } g.stroke(); }
    const cw = 13 * scale, ch = 15 * scale;
    for (let yy = y + 10 * scale; yy < base; yy += ch * 1.75) for (let xx = x + 6 * scale; xx < x + w - cw; xx += cw * 1.45) {
      const on = r(); g.fillStyle = win[on < .32 ? 0 : on < .4 ? 1 : 2]; g.fillRect(xx, yy, cw, ch);
      g.fillStyle = body; g.fillRect(xx + cw / 2 - .7, yy, 1.4, ch); if (on > .75) g.fillRect(xx, yy + ch * .55, cw, 1.4);
    }
    x += w + (r() < .2 ? 8 : 0);
  }
}

function paintSky() {
  night = document.documentElement.dataset.theme === 'dark';
  const base = H * .8, u = Math.max(.7, Math.min(1.25, W / 1300)), s = g.createLinearGradient(0, 0, 0, base);
  g.setTransform(K, 0, 0, K, 0, 0);
  (night ? [[0, '#04101A'], [.42, '#0B2B3A'], [.74, '#3A2B45'], [1, '#A2452F']] : [[0, '#4FA9A6'], [.45, '#A5D5C6'], [.8, '#F6D7B4'], [1, '#F2AE8E']]).forEach(([a, c]) => s.addColorStop(a, c));
  g.fillStyle = s; g.fillRect(0, 0, W, H);
  if (night) {
    const r = rng(77);
    for (let i = 0; i < W / 9; i++) { g.fillStyle = `rgba(255,240,215,${.2 + r() * .6})`; const q = .5 + r() * 1.1; g.beginPath(); g.arc(r() * W, r() * base * .6, q, 0, TAU); g.fill(); }
    const m = [W * .945, H * .31, 40 * u], h = g.createRadialGradient(m[0], m[1], m[2] * .8, m[0], m[1], m[2] * 4);
    h.addColorStop(0, 'rgba(255,226,170,.35)'); h.addColorStop(1, 'rgba(255,226,170,0)'); g.fillStyle = h; g.fillRect(0, 0, W, base);
    g.fillStyle = '#FFE9BE'; g.beginPath(); g.arc(...m, 0, TAU); g.fill();
  } else { g.fillStyle = '#F2543D'; g.beginPath(); g.arc(W * .945, H * .31, 44 * u, 0, TAU); g.fill(); }
  const c = night ? ['#173D4A', '#4D7F88'] : ['#F4FAF4', '#2F8C86'];
  cloud(W * .08, H * .34, .95 * u, ...c); cloud(W * .93, H * .42, .8 * u, ...c); cloud(W * .3, H * .13, .55 * u, ...c); cloud(W * .69, H * .1, .62 * u, ...c);
  street(base + 20, 1.15 * u, 4242, night ? '#132834' : '#A9BDB0', night ? ['#C98A3E', '#4E7F86', '#0D1D27'] : ['#DCE9E0', '#8FA79B', '#8FA79B'], night ? '#0C1C26' : '#879E92');
  street(base + 60, .95 * u, 991, night ? '#0B1A22' : '#7F978B', night ? ['#FFC05C', '#76B9B4', '#07121A'] : ['#C7DACF', '#647D71', '#647D71'], night ? '#060F15' : '#61796D');
  const f = g.createLinearGradient(0, base + 30, 0, H);
  f.addColorStop(0, night ? '#2A0F0C' : '#8A3B28'); f.addColorStop(1, night ? '#4A1D16' : '#A64A33');
  g.fillStyle = f; g.fillRect(0, base + 60, W, H);
  g.strokeStyle = night ? 'rgba(0,0,0,.4)' : 'rgba(80,20,10,.32)'; g.lineWidth = 1.5; g.beginPath();
  for (let i = -30; i <= 30; i++) { g.moveTo(W / 2 + i * 34, base + 60); g.lineTo(W / 2 + i * 120, H); }
  for (let y = base + 60, d = 9; y < H; y += d, d *= 1.32) { g.moveTo(0, y); g.lineTo(W, y); }
  g.stroke();
  makeSprites();
}

function hang() {
  lights = [];
  const small = W < 640, roof = hero.querySelector('.roof').getBoundingClientRect(), top = roof.top - hero.getBoundingClientRect().top;
  const cx = W / 2, spread = Math.min(roof.width, W) * .5;
  const ropes = small ? [[.1, -.1, .3], [.45, -.1, .72]] : [[.02, -.16, .16], [.12, -.02, .42], [.3, .2, .68], [.5, .44, .96]];
  hero._ropes = [];
  for (const side of [-1, 1]) ropes.forEach(([from, endY, sag], j) => {
    const A = [cx + side * spread * (.12 + from * .3), top + roof.height * (small ? .06 : .1)];
    const B = [cx + side * (W / 2 + 50), endY * H * .42 - 20];
    const C = [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2 + sag * H * .1];
    const at = t => [0, 1].map(i => (1 - t) ** 2 * A[i] + 2 * t * (1 - t) * C[i] + t * t * B[i]);
    hero._ropes.push([A, C, B]);
    const n = small ? 5 : 8;
    for (let i = 1; i <= n; i++) {
      const t = (i / (n + .2)) ** .82, [x, y] = at(t);
      lights.push({ x, y, s: (small ? 13 : 17) + (small ? 34 : 62) * t ** 1.9, p: j * 2 + i * .7 + side, k: (i + j * 2 + (side > 0 ? 3 : 0)) % sprites.length });
    }
  });
  lights.sort((a, b) => a.s - b.s);
}

function frame(t) {
  l.setTransform(K, 0, 0, K, 0, 0); l.clearRect(0, 0, W, H);
  l.strokeStyle = night ? '#1C0D08' : '#4A2A1C'; l.lineWidth = 1.6; l.beginPath();
  for (const [A, C, B] of hero._ropes) { l.moveTo(...A); l.quadraticCurveTo(...C, ...B); }
  l.stroke();
  for (const o of lights) {
    const a = Math.sin(t * .0011 + o.p) * .09, w = o.s, h = w * 1.35, dx = mx * w * .12;
    if (night) { const q = w * (3.4 + Math.sin(t * .002 + o.p * 3) * .15); l.globalCompositeOperation = 'lighter'; l.drawImage(glow, o.x + dx - q / 2, o.y + h * .4 - q / 2, q, q); l.globalCompositeOperation = 'source-over'; }
    l.save(); l.translate(o.x + dx, o.y); l.rotate(a); l.drawImage(sprites[o.k], -w / 2, 0, w, h); l.restore();
  }
  if (night) {
    if (embers.length < W / 28) embers.push({ x: Math.random() * W, y: H * .95, v: .25 + Math.random() * .6, r: .8 + Math.random() * 1.6, p: Math.random() * 9 });
    for (const m of embers) { m.y -= m.v * 1.6; m.x += Math.sin(t * .001 + m.p) * .4; l.fillStyle = `rgba(255,${150 + m.p * 8 | 0},70,${Math.max(0, m.y / H) * .8})`; l.beginPath(); l.arc(m.x, m.y, m.r, 0, TAU); l.fill(); }
    embers = embers.filter(m => m.y > H * .12);
  }
  for (const s of sparks) { s.x += s.vx; s.y += s.vy; s.vy += .05; s.vx *= .985; s.a -= .013; l.fillStyle = s.c; l.globalAlpha = Math.max(0, s.a); l.beginPath(); l.arc(s.x, s.y, 2.4, 0, TAU); l.fill(); }
  l.globalAlpha = 1; sparks = sparks.filter(s => s.a > 0);
}
function boom(x, y) {
  const c = ['#FFD35A', '#FF6B4A', '#7FE0C8', '#FF9DB4'][Math.random() * 4 | 0];
  for (let i = 0; i < 46; i++) { const a = i / 46 * TAU, v = 2.4 + Math.random() * 1.8; sparks.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, a: 1, c }); }
}
addEventListener('temple:blessing', () => { if (!calm.matches) for (let i = 0; i < 6; i++) setTimeout(() => boom(W * (.15 + Math.random() * .7), H * (.12 + Math.random() * .3)), i * 260); });

function size() {
  const w = hero.clientWidth, h = hero.clientHeight;
  if (!w || (w === W && Math.abs(h - H) < 2)) return;
  W = w; H = h; K = Math.min(devicePixelRatio || 1, 2);
  for (const c of [sky, lan]) { c.width = W * K; c.height = H * K; }
  redraw();
}
function redraw() { paintSky(); hang(); frame(performance.now()); }
function loop(t) {
  requestAnimationFrame(loop);
  if (!visible || calm.matches || t - prev < 32) return;
  prev = t; frame(t);
}
new ResizeObserver(size).observe(hero);
new MutationObserver(redraw).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(hero);
hero.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') mx = e.clientX / W - .5; });
size();
document.fonts.load('900 62px "Noto Serif TC"', '額度平安重置宮乖不擋').then(redraw, () => {});
requestAnimationFrame(loop);
})();
