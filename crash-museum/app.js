(() => {
'use strict';
const $ = i => document.getElementById(i), root = document.currentScript.dataset.root;
const ZH = document.documentElement.lang !== 'en', T = (z, e) => ZH ? z : e;
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} } };
let log = store.get('museum-log', []), since = store.get('museum-since', 0) || Date.now();
store.set('museum-since', since);
const two = n => String(n).padStart(2, '0'), esc = s => s.replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`);

/* ── 工作列 ── */
function tick() {
  const s = Math.max(0, Math.floor((Date.now() - since) / 1000)), d = Math.floor(s / 86400);
  $('uptime').textContent = (d ? d + T(' 天 ', 'd ') : '') + [s / 3600 % 24, s / 60 % 60, s % 60].map(v => two(Math.floor(v))).join(':');
  $('count').textContent = log.length;
}
setInterval(tick, 1000); tick();
const menu = $('menu'), start = $('start');
const toggle = v => { menu.hidden = !v; start.setAttribute('aria-expanded', v); };
start.addEventListener('click', () => toggle(menu.hidden));
document.addEventListener('click', e => { if (!menu.hidden && !start.contains(e.target) && (!menu.contains(e.target) || e.target.closest('a'))) toggle(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !menu.hidden) { toggle(false); start.focus(); } });

/* ── 當機 ── 每個效果回傳清理函式；設定 own 表示自己決定何時結束 */
const crash = $('crash'), fx = $('fx');
const win = (title, text, btn = 'OK', cls = '') => `<div class="win ${cls}"><b>${title}</b><div><i>×</i><span>${text}</span></div><p><button type="button">${btn}</button></p></div>`;
const type = (el, lines, ms, end) => { let i = 0; const t = setInterval(() => { if (i >= lines.length) { clearInterval(t); if (end) end(); return; } el.append(lines[i++] + '\n'); el.scrollTop = 1e6; }, calm ? 1 : ms); return () => clearInterval(t); };
const FX = {
  moth(c) {
    crash.classList.add('clear');
    const svg = document.querySelector('[data-fx=moth] svg g').cloneNode(true); svg.setAttribute('transform', 'translate(60 40)');
    fx.innerHTML = `<svg class="moth" viewBox="0 0 120 90"></svg><div class="note">Relay #70 Panel F: (moth) in relay.\n${T('抓到牠才能繼續參觀。', 'Catch it to continue your visit.')}</div>`;
    const m = fx.firstChild; m.append(svg); let x = innerWidth / 2, y = innerHeight / 2, a = 0, t = 0, id;
    const step = () => { t++; if (!calm) { a += Math.sin(t / 17) * .12 + (Math.random() - .5) * .5; x += Math.cos(a) * 4; y += Math.sin(a) * 4; if (x < 90 || x > innerWidth - 90) a = Math.PI - a; if (y < 90 || y > innerHeight - 130) a = -a; x = Math.min(innerWidth - 90, Math.max(90, x)); y = Math.min(innerHeight - 130, Math.max(90, y)); } m.style.transform = `translate(${x}px,${y}px) rotate(${a + Math.PI / 2}rad)`; id = requestAnimationFrame(step); };
    step(); c.own = true; m.style.cursor = 'pointer'; m.addEventListener('pointerdown', c.done); return () => cancelAnimationFrame(id);
  },
  fire() {
    fx.className = 'fx-fire pad'; const f = '<svg viewBox="-34 -92 68 92" preserveAspectRatio="none"><path fill="#F2541B" d="M0 0c-24 0-32-22-22-40 4 8 8 8 10 4-4-18 6-32 14-40 0 14 22 26 22 50C24-8 14 0 0 0z"/><path fill="#FFC43A" d="M0 0c-14 0-18-12-12-24 6 6 8-2 8-14 10 8 16 16 16 26C12-4 8 0 0 0z"/></svg>';
    fx.innerHTML = `<div class="flames">${f.repeat(9)}</div><div></div>`;
    return type(fx.lastChild, ['lp0: using parport0 (polling).', 'lp0: printer status 0x7f', ...Array(22).fill('lp0 on fire')], 170);
  },
  lcd(c) { fx.className = 'fx-lcd mid'; fx.innerHTML = '<div>PC LOAD LETTER</div>'; let n = 0; c.own = true; c.hit = () => { if (++n > 3) return c.done(); fx.firstChild.textContent = n < 3 ? 'PC LOAD LETTER' : T('改用 A4', 'READY'); }; },
  bios(c) {
    fx.className = 'pad'; fx.textContent = 'Award Modular BIOS\n\nMain Processor : 486DX2-66\nMemory Testing : 8192K OK\n\nKeyboard error or no keyboard present\n\nPress F1 to continue, DEL to enter SETUP\n\n';
    const b = document.createElement('div'); b.className = 'dosb'; b.innerHTML = '<button type="button">F1</button>'; fx.append(b); c.own = true; b.firstChild.onclick = c.done;
    c.hit = e => { if (e.type !== 'keydown') return; if (e.key === 'F1') { e.preventDefault(); c.done(); } else b.before('Keyboard error or no keyboard present\n'); };
  },
  dos(c) {
    fx.className = 'pad'; fx.style.color = '#C8C8C8'; const ask = () => b.before('\nNot ready reading drive A\nAbort, Retry, Fail?');
    const b = document.createElement('div'); b.className = 'dosb'; b.innerHTML = '<button type="button">Abort</button><button type="button">Retry</button><button type="button">Fail</button>';
    fx.append('A:\\>museum.exe\n', b); ask(); c.own = true;
    const go = k => { b.before(k + '\n'); if (k === 'r') ask(); else if (k === 'a') c.done(); else { b.before('Fail on INT 24\n'); setTimeout(c.done, 700); } fx.scrollTop = 1e6; };
    b.addEventListener('click', e => { if (e.target.tagName === 'BUTTON') go(e.target.textContent[0].toLowerCase()); });
    c.hit = e => { if (e.type === 'keydown' && /^[arf]$/i.test(e.key)) go(e.key.toLowerCase()); };
  },
  mac() { fx.className = 'mid'; const s = document.querySelector('[data-fx=mac] svg').cloneNode(true); s.setAttribute('viewBox', '118 38 124 112'); s.style.cssText = 'width:min(60vw,50vh);height:auto'; fx.append(s); },
  guru() { fx.innerHTML = '<div class="box">Software Failure.    Press left mouse button to continue.\nGuru Meditation #00000004.0000AAC0</div>'; fx.className = 'fx-guru'; },
  bsod() { fx.className = 'fx-bsod mid'; fx.innerHTML = '<div class="in"><h4><span>Windows</span></h4>A fatal exception 0E has occurred at 0028:C0011E36 in VXD VMM(01) + 00010E36. The current application will be terminated.\n\n*  Press any key to terminate the current application.\n*  Press CTRL+ALT+DEL again to restart your computer. You will\n   lose any unsaved information in all applications.\n\n<h4>Press any key to continue _</h4></div>'; },
  trail() {
    crash.classList.add('clear'); let n = 0, last = 0, t = 0, id;
    const add = (x, y) => { fx.insertAdjacentHTML('beforeend', win('Program', 'This program has performed an illegal operation and will be shut down.', 'Close')); const w = fx.lastChild; w.style.left = x - 40 + 'px'; w.style.top = y - 16 + 'px'; if (++n > 70) fx.firstChild.remove(); };
    const mv = e => { if (e.timeStamp - last > 22) { last = e.timeStamp; add(e.clientX, e.clientY); } }; fx.addEventListener('pointermove', mv);
    if (calm) add(60, 60); else id = setInterval(() => { add(50 + t * (innerWidth - 380) / 26, 50 + Math.abs(Math.sin(t / 4.2)) * (innerHeight - 330)); if (++t > 26) clearInterval(id); }, 32);
    return () => { clearInterval(id); fx.removeEventListener('pointermove', mv); };
  },
  loop() {
    let t, p = 0, n = 0; const show = () => { fx.className = 'fx-loop mid'; fx.innerHTML = `<div class="in" style="text-align:left"><div class="face">:(</div>\n${T('您的裝置發生問題，因此必須重新啟動。', 'Your device ran into a problem and needs to restart.')}\n\n<span></span>\n\n<small>What failed: csagent.sys</small></div>`; };
    const run = () => { if (p === 0) show(); p += 20; fx.querySelector('span').textContent = T(`${p}% 完成`, `${p}% complete`); if (p >= 100) { p = 0; if (++n === 3) { fx.querySelector('span').textContent = T('同樣的事還會再發生。請等工程師走到您的電腦前。', 'This will keep happening. Please wait for an engineer to walk to your machine.'); return; } t = setTimeout(() => { fx.className = 'fx-loop off'; fx.textContent = ''; t = setTimeout(run, 500); }, 350); } else t = setTimeout(run, 230); };
    run(); return () => clearTimeout(t);
  },
  dump() { fx.className = 'pad'; fx.style.cssText = 'font-family:var(--mono);font-size:.95rem;color:#B9C4BB'; const h = () => Array.from({ length: innerWidth < 600 ? 8 : 16 }, () => two(Math.floor(Math.random() * 256).toString(16))).join(' '); let a = 0x7ffd3c10; return type(fx, ['$ ./visitor --touch exhibit', ...Array.from({ length: Math.floor(innerHeight / 24) - 7 }, () => (a += 16).toString(16) + '  ' + h()), '', 'Segmentation fault (core dumped)', '$ _'], 38); },
  npe() { fx.className = 'pad'; fx.style.cssText = 'font-family:var(--mono);font-size:1rem;color:#FF9A8A'; const m = ['museum.Visitor.touch(Visitor.java:1965)', 'museum.Hand.reach(Hand.java:12)', 'museum.Hand.ignoreSign(Hand.java:404)', 'museum.Curator.sigh(Curator.java:88)', 'museum.Floor.creak(Floor.java:3)']; return type(fx, ['Exception in thread "main" java.lang.NullPointerException:', '  Cannot invoke "Visitor.getManners()" because "manners" is null', ...Array.from({ length: Math.min(24, Math.floor(innerHeight / 30)) }, (_, i) => '\tat ' + m[i % 5]), '\t... 1000000000 more'], 60); },
  rtl() { crash.classList.add('clear'); fx.innerHTML = '<div class="note">Parse error: syntax error, unexpected T_PAAMAYIM_NEKUDOTAYIM in museum.php on line 13</div>'; document.documentElement.classList.add('fx-rtl'); return () => document.documentElement.classList.remove('fx-rtl'); },
  split() { fx.className = 'fx-split mid'; fx.innerHTML = 'fatal: refusing to merge\nunrelated histories<div class="half">origin/main\n\n* 9f2c1e0 Initial commit</div><div class="half">main\n\n* 41b7d3a Initial commit</div>'; },
  pad() { crash.classList.add('clear'); fx.innerHTML = "<div class=\"note\">npm ERR! 404 'left-pad' is not in the npm registry.\n" + T('左邊的留白已被作者撤回。', 'The author has withdrawn all padding on the left.') + '</div>'; document.documentElement.classList.add('fx-pad'); return () => document.documentElement.classList.remove('fx-pad'); },
  nf() { fx.className = 'fx-nf'; fx.innerHTML = '<h4>404 Not Found</h4><hr>' + T('您摸到的展品不存在。', 'The exhibit you touched does not exist.'); },
  tea() { fx.className = 'fx-tea mid'; fx.innerHTML = `<div class="liq"></div><div class="in" style="color:#fff;mix-blend-mode:difference">418 I'm a teapot<small>short and stout</small></div>`; },
  slash(c) {
    crash.classList.add('clear'); fx.innerHTML = `<div class="win wmid"><b>${T('修改會員姓名', 'Edit your name')}</b><div><input readonly aria-label="${T('姓名', 'Name')}" value="許功蓋"></div><p><button type="button">${T('儲存', 'Save')}</button></p></div>`;
    let n = 0; const i = fx.querySelector('input'), b = fx.querySelector('button'); c.own = true;
    b.onclick = () => { if (++n > 5) return c.done(); i.value = [...'許功蓋'].map(k => k + '\\'.repeat(2 ** (n - 1))).join(''); if (n === 5) b.textContent = T('放棄，改姓陳', 'Give up and change name'); };
  },
  tang() { fx.className = 'fx-tang'; fx.textContent = '烫'.repeat(900); },
  some(c) { fx.className = 'fx-some mid'; const s = t => { fx.innerHTML = `<div class="in"><h4>Something happened</h4>${t}\n<button type="button">Close</button></div>`; fx.querySelector('button').onclick = go; }; let n = 0; const go = () => n++ ? c.done() : s('Something happened again'); c.own = true; s('Something happened'); },
  ok(c) { crash.classList.add('clear'); const m = ['The operation completed successfully.', 'Error: no error.', 'Failed to fail.']; let n = 0; c.own = true; const s = () => { fx.innerHTML = win('Error', m[n], 'OK', 'wmid'); fx.querySelector('button').onclick = () => ++n < 3 ? s() : c.done(); }; s(); },
  fake(c) { crash.classList.add('clear'); fx.innerHTML = win('Error', 'Task failed successfully.', 'OK', 'xp wmid') + `<div class="note">${T('這個視窗是館方仿製的。', 'This window is a reproduction made by the museum.')}</div>`; c.own = true; fx.querySelector('button').onclick = c.done; },
};
let ctx = null;
function touch(b) {
  if (ctx) return;
  const c = ctx = { done() { if (ctx === c) finish(); } };
  fx.className = ''; fx.style.cssText = ''; fx.textContent = ''; crash.className = ''; $('slip').hidden = true;
  crash.showModal(); c.at = performance.now(); c.b = b; c.clean = FX[b.dataset.fx](c); $('leave').focus({ preventScroll: true });
}
const hit = e => { if (!ctx || e.target.closest?.('#leave') || performance.now() - ctx.at < 450) return; if (ctx.hit) ctx.hit(e); else if (!ctx.own) ctx.done(); };
crash.addEventListener('click', hit);
crash.addEventListener('keydown', e => { if (e.key === 'Escape' || e.key === 'Tab' || (e.key === 'Enter' || e.key === ' ') && e.target.closest('button')) return; hit(e); });
$('leave').addEventListener('click', () => ctx && ctx.done());
crash.addEventListener('close', () => { if (!crash.open) finish(); });
function finish() {
  const c = ctx; if (!c) return; ctx = null; if (crash.open) crash.close(); if (c.clean) c.clean(); fx.textContent = '';
  const d = c.b.dataset; log.push({ s: d.slug, n: +d.n, t: Date.now() }); log = log.slice(-200); since = Date.now();
  store.set('museum-log', log); store.set('museum-since', since); tick(); report();
  const s = $('slip'); s.innerHTML = `<b>${T('事故單第', 'Incident no.')} ${String(log.length).padStart(3, '0')}${T(' 號', '')}</b>${T(`您觸摸了「${esc(d.name)}」，本館當機。連續運作時間歸零。`, `You touched “${esc(d.name)}” and the museum crashed. Uptime reset to zero.`)}`;
  s.hidden = false; clearTimeout(touch.t); touch.t = setTimeout(() => { s.hidden = true; }, 6000); c.b.focus({ preventScroll: true });
}
document.querySelectorAll('.touch').forEach(b => b.addEventListener('click', () => touch(b)));

/* ── 事故報告書 ── */
const names = {}; document.querySelectorAll('.touch').forEach(b => { names[b.dataset.slug] = b.dataset.name; });
const when = t => { const d = new Date(t); return `${d.getMonth() + 1}/${d.getDate()} ${two(d.getHours())}:${two(d.getMinutes())}`; };
function report() {
  if (!$('log')) return;
  $('log').innerHTML = log.map((v, i) => `<tr><td>${String(i + 1).padStart(3, '0')}</td><td>${esc(names[v.s] || v.s)}</td><td>${when(v.t)}</td></tr>`).slice(-12).join('');
  $('none').hidden = log.length > 0; $('save').disabled = $('clear').disabled = !log.length;
}
report();
if (!$('hero')) return;
$('rand').addEventListener('click', () => { const b = [...document.querySelectorAll('.touch')]; touch(b[Math.floor(Math.random() * b.length)]); });
$('clear').addEventListener('click', () => { log = []; store.set('museum-log', log); report(); tick(); $('report').focus({ preventScroll: true }); });
$('save').addEventListener('click', async () => {
  const f = s => `${s} "Noto Sans TC",sans-serif`, h = '"Chiron Sung HK","Songti TC",serif', rows = log.slice(-8), W = 1080, H = 1350, k = document.createElement('canvas'), g = k.getContext('2d'); k.width = W; k.height = H;
  await document.fonts.ready;
  g.fillStyle = '#008080'; g.fillRect(0, 0, W, H); g.fillStyle = '#fff'; g.fillRect(60, 60, W - 120, H - 120); g.strokeStyle = '#1B1E23'; g.lineWidth = 3; g.strokeRect(82, 82, W - 164, H - 164);
  g.fillStyle = '#1B1E23'; g.textAlign = 'center'; g.font = `700 36px ${h}`; g.fillText(T('國立當機博物館', 'National Museum of Crashes'), W / 2, 160); g.font = `900 ${ZH ? 76 : 72}px ${h}`; g.fillText(T('毀損事故報告書', 'Incident report'), W / 2, 256);
  g.font = f('500 34px'); g.fillText(T(`本人於參觀期間造成當機 ${log.length} 次，內容如下：`, `During my visit I crashed the museum ${log.length} time${log.length > 1 ? 's' : ''}:`), W / 2, 330);
  g.textAlign = 'left'; rows.forEach((v, i) => { const y = 380 + i * 80; g.strokeRect(130, y, W - 260, 80); g.font = '600 28px "IBM Plex Mono",monospace'; g.fillText(String(log.length - rows.length + i + 1).padStart(3, '0'), 154, y + 50); g.font = f('700 31px'); let s = names[v.s] || v.s; while (g.measureText(s).width > W - 400) s = s.slice(0, -2); if (s !== (names[v.s] || v.s)) s += '…'; g.fillText(s, 246, y + 51); });
  g.font = f('500 28px'); g.fillText(T('處分：請勿再摸。', 'Penalty: please stop touching things.'), 130, 1110); g.fillStyle = '#4d545b'; g.fillText('five-hour-temple.sectools.tw/crash-museum', 130, 1200);
  g.save(); g.translate(850, 1130); g.rotate(-.2); g.strokeStyle = g.fillStyle = '#C8201C'; g.lineWidth = 8; g.strokeRect(-125, -58, 250, 116); g.textAlign = 'center'; g.font = `900 ${ZH ? 68 : 54}px ${h}`; g.fillText(T('當  機', 'CRASHED'), 0, ZH ? 24 : 18); g.restore();
  const blob = await new Promise(r => k.toBlob(r, 'image/png')), file = new File([blob], 'crash-museum-report.png', { type: 'image/png' });
  if (matchMedia('(pointer:coarse)').matches && navigator.canShare?.({ files: [file] })) { try { await navigator.share({ files: [file] }); return; } catch (e) { if (e.name === 'AbortError') return; } }
  const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(file), download: file.name }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
});

/* ── 拖曳建築：畫面不重繪，所以留下殘影 ── */
const hero = $('hero'), cv = $('desk'), g = cv.getContext('2d'), img = new Image(); let W, H, S, pos, bw, bh, stampCv, raf, drag;
const stamp = (x, y) => { pos = [x, y]; g.drawImage(stampCv, x, y, bw, bh); };
function prep() {
  const q = Math.min(devicePixelRatio || 1, 2); W = hero.clientWidth; H = hero.clientHeight; cv.width = W * q; cv.height = H * q; g.setTransform(q, 0, 0, q, 0, 0);
  bw = W < 760 ? Math.min(W * 1.04, 560) : Math.min(W * .62, (H - 60) * 1.5, 900); bh = bw * 590 / 900;
  stampCv = document.createElement('canvas'); stampCv.width = bw * q; stampCv.height = bh * q; const c = stampCv.getContext('2d'); c.scale(bw * q / 900, bw * q / 900); c.drawImage(img, 0, 0, 900, 590);
  c.fillStyle = '#4A4637'; c.textAlign = 'center'; c.font = `900 ${ZH ? 38 : 25}px "Chiron Sung HK","Songti TC",serif`; if (ZH) c.letterSpacing = '8px'; c.fillText(T('國立當機博物館', 'NATIONAL MUSEUM OF CRASHES'), 450 + (ZH ? 4 : 0), ZH ? 281 : 276);
}
function open() {
  cancelAnimationFrame(raf); prep(); const small = W < 760, ex = small ? (W - bw) / 2 : Math.min(W - bw - 24, W / 2 + 620 - bw), ey = H - bh - (small ? 44 : 26);
  const at = t => [ex + (1 - t) * (small ? 0 : W * .5) * (1 - t * .3) , ey - Math.sin((1 - t) * Math.PI * .5) * H * (small ? .1 : .62) * (1 - t * .25)];
  const N = small ? 9 : 26; let i = 0; const t0 = performance.now(), step = () => { const to = calm ? N : Math.min(N, Math.ceil((performance.now() - t0) / 900 * N)); while (i <= to) stamp(...at(i++ / N)); if (i <= N) raf = requestAnimationFrame(step); }; step();
}
hero.addEventListener('pointerdown', e => { if (e.pointerType === 'touch' || e.target.closest('a,button') || !pos) return; cancelAnimationFrame(raf); if (e.clientX - pos[0] < 0 || e.clientX - pos[0] > bw) return; const y = e.clientY - hero.getBoundingClientRect().top; drag = [e.clientX - pos[0], y - pos[1]]; hero.setPointerCapture(e.pointerId); hero.classList.add('drag'); });
hero.addEventListener('pointermove', e => { if (!drag) return; const r = hero.getBoundingClientRect(), x = e.clientX - drag[0], y = e.clientY - r.top - drag[1], n = Math.max(1, Math.ceil(Math.hypot(x - pos[0], y - pos[1]) / 14)), [a, b] = pos; for (let i = 1; i <= n; i++) stamp(a + (x - a) * i / n, b + (y - b) * i / n); });
for (const k of ['pointerup', 'pointercancel']) hero.addEventListener(k, () => { drag = null; hero.classList.remove('drag'); });
img.onload = () => document.fonts.load('900 38px "Chiron Sung HK"', '國立當機博物館').then(open, open); img.src = root + 'museum.svg';
let rw = innerWidth; addEventListener('resize', () => { if (Math.abs(innerWidth - rw) > 4) { rw = innerWidth; if (stampCv) open(); } });
})();
