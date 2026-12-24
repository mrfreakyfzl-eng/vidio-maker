#!/usr/bin/env python3
"""Writes scenes/<id>/index.html for "Testimoni Take Over" in the flat style of Jalan Pulang (media/rig/jp.js).
usage: python3 scenes/genflat.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = {'i1': 7, 'i2': 8, 'i3': 9, 'i4': 7, 'o1': 9, 'o2': 6, 'o3': 7}

HEAD = r"""<!doctype html>
<html lang="id"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="gsap.min.js"></script><script src="studio.js"></script><script src="media/rig/jp.js"></script>
<style>
@font-face{font-family:Poppins;font-weight:700;src:url(media/fonts/Poppins-Bold.ttf)}
@font-face{font-family:Poppins;font-weight:800 900;src:url(media/fonts/Poppins-ExtraBold.ttf)}
@font-face{font-family:Poppins;font-weight:800 900;font-style:italic;src:url(media/fonts/Poppins-ExtraBoldItalic.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#FFF4E0}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Poppins,sans-serif}
.hl{position:absolute;left:64px;right:64px;top:300px;z-index:20;text-align:center;font-weight:800;font-size:70px;line-height:1.14;color:#fff;
 text-shadow:4px 0 #0B4F4C,-4px 0 #0B4F4C,0 4px #0B4F4C,0 -4px #0B4F4C,3px 3px #0B4F4C,-3px 3px #0B4F4C,3px -3px #0B4F4C,-3px -3px #0B4F4C,0 10px 22px rgba(0,0,0,.28)}
.hl .w{display:inline-block}
.hl .g{color:#F7A81B}
.handle{position:absolute;right:36px;top:64px;z-index:30;font-weight:700;font-size:28px;color:#fff;background:rgba(11,79,76,.45);padding:6px 18px;border-radius:30px;letter-spacing:.02em}
.chip{position:absolute;z-index:22;font-weight:800;font-size:38px;color:#0B4F4C;background:#FFF4E0;border:6px solid #F7A81B;border-radius:44px;padding:8px 30px;white-space:nowrap;transform-origin:50% 50%}
.foot{position:absolute;left:90px;right:90px;z-index:20;text-align:center;font-weight:700;font-size:26px;line-height:1.35;color:#0B4F4C}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920"></div>
<script>
window.__timelines = window.__timelines || {};
const S = STUDIO, root = S.root, seg = S.seg, mix = S.mix, C = JP.C, el = JP.el, gg = JP.g, tf = JP.tf;
const PINK = '#F4A9B8', PINKD = '#E07E95';
// headline with gold *words*; English terms in italic
function H(text, tIn, tOut, style) {
  const h = JP.headline(root, '', text, style);
  h.el.querySelectorAll('.w').forEach(w => { if (/^(fixed|rate|floating|Floating)[.,!?:]*$/.test(w.textContent)) w.style.fontStyle = 'italic'; });
  return { el: h.el, set: t => h.set(t, tIn, tOut) };
}
function chip(html, x, y, style) { const d = document.createElement('div'); d.className = 'chip'; d.innerHTML = html; if (style) d.style.cssText = style; root.appendChild(d);
  return { el: d, set(p, o) { o = o || {}; d.style.opacity = Math.min(1, p * 1.6); d.style.left = (o.x == null ? x : o.x) + 'px'; d.style.top = (o.y == null ? y : o.y) + 'px';
    d.style.transform = `translate(-50%,-50%) scale(${0.5 + 0.5 * p}) rotate(${o.r || 0}deg)`; } }; }
function pop(t, t0, d) { return seg(t, t0, d || 0.45, 'back.out(2.2)'); }
function show(e, p) { e.setAttribute('opacity', p > 0 ? Math.min(1, p * 1.5) : 0); }
// soft cream background with floating dots
function cream(P, top, bot) {
  const id = 'cr' + Math.round(Math.random() * 1e6);
  el('defs', {}, P, `<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${top || '#FFF4E0'}"/><stop offset="1" stop-color="${bot || '#F6E2BE'}"/></linearGradient>`);
  el('rect', { x: -200, y: -200, width: 1480, height: 2320, fill: `url(#${id})` }, P);
  const dots = []; for (let i = 0; i < 14; i++) dots.push(el('circle', { r: 8 + (i * 7) % 22, fill: i % 2 ? '#BFE6E1' : '#FFE1A3', opacity: 0.55 }, P));
  return { set(t) { dots.forEach((d, i) => { d.setAttribute('cx', (i * 211 + Math.sin(t * 0.7 + i) * 30) % 1080); d.setAttribute('cy', ((i * 397) % 1920 - t * (14 + i % 5 * 6) + 3840) % 1920); }); } };
}
// living room: wall, window, picture, plant, floor, rug, optional sofa
function room(P, o) {
  o = o || {}; const G = gg(P);
  el('rect', { x: -100, y: -100, width: 1280, height: 1520, fill: o.wall || '#F7E8CF' }, G);
  el('rect', { x: -100, y: 1240, width: 1280, height: 40, fill: '#E9D3AE' }, G);
  const win = gg(G); tf(win, 760, 760);
  el('rect', { x: -190, y: -230, width: 380, height: 440, rx: 24, fill: o.sky || '#BFE6F2', stroke: '#fff', 'stroke-width': 18 }, win);
  el('circle', { cx: 70, cy: -110, r: 50, fill: o.sun || '#FFF1B8' }, win);
  el('path', { d: 'M 0,-230 V 210 M -190,-10 H 190', stroke: '#fff', 'stroke-width': 14 }, win);
  el('rect', { x: -250, y: -270, width: 80, height: 520, rx: 20, fill: C.teal }, win); el('rect', { x: 170, y: -270, width: 80, height: 520, rx: 20, fill: C.teal }, win);
  const pic = gg(G); tf(pic, 250, 620);
  el('rect', { x: -120, y: -95, width: 240, height: 190, rx: 14, fill: '#FFF4E0', stroke: C.gold, 'stroke-width': 12 }, pic);
  el('path', { d: 'M -60,40 V -5 L 0,-50 L 60,-5 V 40 Z', fill: C.teal }, pic);
  el('rect', { x: -100, y: 1280, width: 1280, height: 800, fill: o.floor || '#D8B68B' }, G);
  for (let k = 0; k < 6; k++) el('path', { d: `M -100,${1340 + k * 110} H 1180`, stroke: '#C9A57A', 'stroke-width': 5 }, G);
  el('ellipse', { cx: 540, cy: 1560, rx: 470, ry: 95, fill: '#8FD3CC' }, G);
  const pl = gg(G); tf(pl, 110, 1290);
  for (const [a, c] of [[-30, C.leafD], [0, C.leaf], [30, '#6BBF62'], [-12, C.leaf], [14, C.leafD]]) el('ellipse', { cx: 0, cy: -150, rx: 34, ry: 110, fill: c, transform: `rotate(${a},0,-40)` }, pl);
  el('path', { d: 'M -70,-60 H 70 L 52,40 H -52 Z', fill: C.gold }, pl);
  if (o.sofa) {
    const so = gg(G); tf(so, 540, 1300);
    el('rect', { x: -360, y: -330, width: 720, height: 220, rx: 60, fill: '#16827C' }, so);
    el('rect', { x: -380, y: -170, width: 760, height: 150, rx: 40, fill: C.teal }, so);
    el('rect', { x: -420, y: -230, width: 100, height: 230, rx: 40, fill: '#0E7C76' }, so); el('rect', { x: 320, y: -230, width: 100, height: 230, rx: 40, fill: '#0E7C76' }, so);
  }
  return G;
}
// envelope: set(x, y, s, r, op, fill 0..1 = how many bills show)
function env(P, o) {
  o = o || {}; const w = o.w || 320, h = o.h || 210, col = o.col || C.teal, colD = o.colD || C.tealD;
  const G = gg(P), B = gg(G);
  el('ellipse', { cx: 0, cy: h / 2 + 18, rx: w * 0.46, ry: 16, fill: '#000', opacity: 0.12 }, B);
  el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: 18, fill: colD }, B);
  const money = gg(B);
  for (let k = 0; k < 3; k++) { const b = gg(money); tf(b, -w * 0.05 + k * 16 - 16, -h / 2 - 10 - k * 8, -6 + k * 6);
    el('rect', { x: -w * 0.33, y: -h * 0.32, width: w * 0.66, height: h * 0.64, rx: 10, fill: k === 1 ? '#9BD08C' : PINK, stroke: k === 1 ? '#6FB063' : PINKD, 'stroke-width': 5 }, b);
    el('circle', { r: h * 0.12, fill: 'none', stroke: k === 1 ? '#6FB063' : PINKD, 'stroke-width': 5 }, b); }
  el('path', { d: `M ${-w / 2},${-h / 2 + 18} L 0,${h * 0.1} L ${w / 2},${-h / 2 + 18} V ${h / 2 - 18} Q ${w / 2},${h / 2} ${w / 2 - 18},${h / 2} H ${-w / 2 + 18} Q ${-w / 2},${h / 2} ${-w / 2},${h / 2 - 18} Z`, fill: col }, B);
  el('path', { d: `M ${-w / 2 + 6},${h / 2 - 8} L ${-w * 0.1},${h * 0.02} M ${w / 2 - 6},${h / 2 - 8} L ${w * 0.1},${h * 0.02}`, stroke: '#fff', 'stroke-width': 5, opacity: 0.35 }, B);
  const seal = gg(B); tf(seal, 0, h * 0.1);
  el('circle', { r: h * 0.17, fill: C.gold, stroke: C.goldD, 'stroke-width': 5 }, seal);
  el('path', { d: `M ${-h * 0.08},${h * 0.06} V 0 L 0,${-h * 0.08} L ${h * 0.08},0 V ${h * 0.06} Z`, fill: '#fff' }, seal);
  let lock = null;
  if (o.lock) { lock = gg(B); el('path', { d: 'M -26,-10 v -22 a 26 26 0 0 1 52 0 v 22', stroke: '#C9D3D4', 'stroke-width': 12, fill: 'none' }, lock);
    el('rect', { x: -40, y: -12, width: 80, height: 64, rx: 14, fill: C.gold, stroke: C.goldD, 'stroke-width': 4 }, lock); el('circle', { cx: 0, cy: 16, r: 8, fill: C.goldD }, lock); }
  if (o.label) { const L = gg(B); tf(L, 0, h / 2 + 52);
    const tw = o.label.length * (o.ls || 21) + 50;
    el('rect', { x: -tw / 2, y: -30, width: tw, height: 60, rx: 30, fill: '#fff', stroke: col === '#FFF1DA' || o.cream ? C.gold : col, 'stroke-width': 5 }, L);
    el('text', { y: 13, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': o.lsz || 34, fill: C.tealDD }, L).textContent = o.label; }
  return { g: G, B, money, lock, set(x, y, s, r, op, fill, lk) {
    tf(G, x, y, r || 0, s == null ? 1 : s); G.setAttribute('opacity', op == null ? 1 : op);
    money.setAttribute('transform', `translate(0,${(1 - (fill == null ? 1 : fill)) * h * 0.75})`);
    if (lock) { const l = lk == null ? 1 : lk; tf(lock, 0, h * 0.06 - (1 - l) * 200, 0, 0.6 + 0.4 * l); lock.setAttribute('opacity', l > 0 ? 1 : 0); }
  } };
}
function bill(P) { const b = gg(P); el('rect', { x: -70, y: -40, width: 140, height: 80, rx: 10, fill: PINK, stroke: PINKD, 'stroke-width': 5 }, b); el('circle', { r: 18, fill: 'none', stroke: PINKD, 'stroke-width': 5 }, b); return b; }
function coin(P, r) { const c = gg(P); r = r || 40; el('circle', { cy: 6, r, fill: C.goldD }, c); el('circle', { r, fill: C.gold }, c); el('circle', { r: r * 0.7, fill: 'none', stroke: '#FFE08A', 'stroke-width': 5 }, c);
  el('path', { d: `M ${-r * 0.3},${r * 0.25} V 0 L 0,${-r * 0.3} L ${r * 0.3},0 V ${r * 0.25} Z`, fill: '#FFF4E0' }, c); return c; }
function qmark(P, size, col) { const t = el('text', { 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': size || 90, fill: col || C.gold, stroke: C.tealDD, 'stroke-width': 6, 'paint-order': 'stroke' }, P); t.textContent = '?'; return t; }
function sparkle(P, n, col) { const ps = []; for (let i = 0; i < n; i++) ps.push(el('path', { d: 'M 0,-22 L 6,-6 L 22,0 L 6,6 L 0,22 L -6,6 L -22,0 L -6,-6 Z', fill: col || '#FFE08A' }, P));
  return { set(t, cx, cy, rad, op) { ps.forEach((p, i) => { const a = i / n * 6.283 + t * 0.4, k = 0.6 + 0.4 * Math.sin(t * 4 + i * 2);
    tf(p, cx + Math.cos(a) * rad * (0.8 + 0.2 * Math.sin(i)), cy + Math.sin(a) * rad * 0.8, t * 40, k); p.setAttribute('opacity', (op == null ? 1 : op) * k); }); } }; }
function confetti(P, n) { const cols = [C.gold, C.teal, '#F28AA0', '#8FD3CC', '#FFE08A'], ps = [];
  for (let i = 0; i < n; i++) ps.push({ e: el('rect', { x: -9, y: -5, width: 18, height: 10, rx: 3, fill: cols[i % 5] }, P), x: (i * 137) % 1080, v: 380 + (i * 53) % 300, ph: i, d: (i * 0.071) % 0.8 });
  return { set(t, t0) { ps.forEach(q => { const u = t - t0 - q.d; if (u < 0) { q.e.setAttribute('opacity', 0); return; } q.e.setAttribute('opacity', 1);
    tf(q.e, q.x + Math.sin(u * 3 + q.ph) * 40, 200 + u * q.v, u * 220 + q.ph * 30, 1, Math.cos(u * 7 + q.ph)); }); } }; }
function seatAll(car, who) { return who.map(([k, x, ex, s]) => car.seat(k, x, ex, s)); }
function crew(car, ppl, t, o) { o = o || {}; ppl.forEach((p, i) => { const kid = p.sp.kid; const y = kid ? -40 - (p.seatLift || 0) : -64; const f = (o.each && o.each(p, i)) || {};
  p.set(Object.assign({ x: p.seatX, y: y + Math.sin(t * 7 + i) * 1.5, s: p.seatS, blink: JP.blink(t, i + 1), mouth: 0.05, happy: 1, armL: [4, 6], armR: [4, 6] }, f)); }); }
function family(car) { return seatAll(car, [['suami', 78, null, .38], ['sari', 8, null, .38], ['alya', -146, null, .38]]); }
function italicSign(s) { s.querySelectorAll('text').forEach(t => t.setAttribute('font-style', 'italic')); }
function gaugeInset(P) { const I = gg(P); el('circle', { r: 150, fill: '#16827C', stroke: '#fff', 'stroke-width': 10 }, I); const G = JP.gauge(I, 112); return { I, G }; }
JP.handle(root);
"""

TAIL = """
window.__timelines["main"] = S.play(render, { loop: false });
</script></body></html>
"""

B = {}
B['i1'] = r"""
// HOOK: pindah KPR ke syariah, worth it? car on the road, PINDAH JALUR sign, family looking
const V = JP.svgLayer(root, 1);
const W = JP.world(V, { horizon: 1000, road: 1390, sunX: 820, sunY: 470 });
const car = JP.car(W.carL); const ppl = family(car);
const sg = JP.sign(W.props, { text: 'PINDAH\nJALUR', w: 470, h: 230, size: 62, arrow: true, post: 250 });
const qs = [0, 1].map(i => qmark(V, 110 - i * 20));
const ch = chip('KPR <span style="color:#00A39D">syariah</span>?', 540, 660);
const h = H('Pindah KPR ke *syariah*… worth it nggak, sih?', 0.2);
function render(t) {
  const dist = t * 470;
  W.update({ dist, t, sky: ['#93D6F2', '#FFE6AE'] });
  car.set({ x: 430, y: 1460, s: 1.2, wheel: dist * 0.9, bob: Math.sin(t * 12) * 2, t, blink: JP.blink(t, 2), signal: t > 2.2 && t < 5 ? t : 0 });
  crew(car, ppl, t, { each: (p) => ({ look: 0.6, brow: 0.3 * seg(t, 2, 0.5), mouth: p.kind === 'suami' ? JP.talk(t, t > 0.3 && t < 3) * 0.6 : 0.05 }) });
  tf(sg, 1300 + 3.0 * 470 - dist, 1390, 0, 1);
  qs.forEach((m, i) => { const p = pop(t, 1.2 + i * 0.3); show(m, p); m.setAttribute('x', [330, 560][i]); m.setAttribute('y', [1080, 1030][i] + Math.sin(t * 3 + i) * 12); });
  ch.set(seg(t, 0.8, 0.5, 'back.out(2)'));
  h.set(t);
}
"""

B['i2'] = r"""
// Cicilan ikut naik saat suku bunga naik; was-was tiap awal bulan
const V = JP.svgLayer(root, 1);
const bg = cream(V, '#FFF4E0', '#F3DDB8');
const G = gaugeInset(V);
const tab = env(V, { label: 'Tabungan', col: '#FFF1DA', colD: '#EAD7B5', cream: true, w: 320, h: 210 });
const cic = env(V, { label: 'Cicilan Rumah', w: 320, h: 210 });
const coins = [1.0, 1.5, 2.0, 2.5, 3.0].map(() => coin(V, 34));
const sari = JP.person(V, 'sari');
const qs = [0, 1].map(i => qmark(V, 80 - i * 14));
const h = H('Cicilan ikut naik saat *suku bunga naik.*', 0.2, 4.2);
const h2 = H('Tiap awal bulan, rasanya *was-was.*', 4.4);
function render(t) {
  bg.set(t);
  const up = seg(t, 0.6, 3.0, 'power1.inOut');
  G.G.set({ v: 0.3 + 0.55 * up, wob: Math.sin(t * 11) * 3 * up });
  tf(G.I, 540, 880, 0, 1.2 * pop(t, 0, 0.5));
  tab.set(250, 1230, mix(1, 0.7, up), Math.sin(t * 2) * 2, 1, 1 - up, 0);
  cic.set(830, 1230, mix(1, 1.25, up), Math.sin(t * 2 + 1) * 2, 1, 0.5 + 0.5 * up);
  coins.forEach((c, i) => { const u = seg(t, [1.0, 1.5, 2.0, 2.5, 3.0][i], 0.55, 'power1.inOut'); show(c, u > 0 && u < 1 ? 1 : 0);
    tf(c, mix(250, 830, u), mix(1140, 1110, u) - Math.sin(u * Math.PI) * 240, u * 360, 1); });
  const sp = seg(t, 4.2, 0.6, 'back.out(1.5)');
  sari.set({ x: 540, y: 1700 + (1 - sp) * 600, s: 1.1, blink: JP.blink(t, 2), happy: -0.7, mouth: 0.05, brow: 0.7, tilt: -8 + Math.sin(t * 1.6) * 4, armL: [20, 120], armR: [60, 150] });
  qs.forEach((m, i) => { const p = pop(t, 4.8 + i * 0.3); show(m, p); m.setAttribute('x', [400, 690][i]); m.setAttribute('y', 1080 + Math.sin(t * 3 + i) * 12); });
  h.set(t); h2.set(t);
}
"""

B['i3'] = r"""
// Take over ke KPR syariah: cicilan tetap sampai lunas, tenor bisa diatur ulang (gauge locks)
const V = JP.svgLayer(root, 1);
const W = JP.world(V, { horizon: 1000, road: 1390, sunX: 820, sunY: 470 });
const rays = JP.rays(V, 820, 470, 8, '#FFF6D0');
const car = JP.car(W.carL); const ppl = family(car);
const sg = JP.sign(W.props, { text: 'JALUR\nCICILAN TETAP', w: 520, h: 210, size: 52, post: 270 });
const ins = gaugeInset(V);
const ch = chip('Tenor bisa <span style="color:#00A39D">diatur ulang</span>', 540, 1150);
const h = H('Take over ke syariah: cicilan *tetap sampai lunas.*', 0.2);
const L = 3.4;
function render(t) {
  const dist = t * 440;
  W.update({ dist, t, sky: ['#8FD6F2', '#FFE9B8'] });
  rays.setAttribute('transform', `translate(820,470) rotate(${Math.sin(t * 0.8) * 6})`);
  car.set({ x: 480, y: 1460, s: 1.2, wheel: dist * 0.9, bob: Math.sin(t * 12) * 2, t, blink: JP.blink(t, 2) });
  crew(car, ppl, t, { each: (p) => p.kind === 'alya' ? { mouth: JP.talk(t, t > L) * 0.7, tilt: Math.sin(t * 3) * 6 } : { mouth: t > L ? 0.3 : 0.05 } });
  tf(sg, 1500 + 1.6 * 440 - dist, 1390, 0, 1);
  const ip = pop(t, 2.2); tf(ins.I, 230, 760, 0, Math.max(0.01, ip)); show(ins.I, ip);
  const lk = seg(t, L, 0.45, 'back.out(2)');
  ins.G.set({ v: lk > 0 ? 0.25 : 0.5 + 0.25 * Math.sin(t * 4), lock: lk, spark: seg(t, L + 0.2, 0.6) });
  ch.set(seg(t, 6.0, 0.5, 'back.out(2)'));
  h.set(t);
}
"""

B['i4'] = r"""
// Berikut testimoni nasabah kami: a teal IG frame with a play button grows until it fills the screen
const V = JP.svgLayer(root, 1);
const bg = cream(V, '#DFF4F1', '#FFF4E0');
const fam = ['suami', 'sari'].map(k => JP.person(V, k));
const fr = gg(V);
el('rect', { x: -260, y: -440, width: 520, height: 880, rx: 40, fill: C.teal, stroke: C.gold, 'stroke-width': 12 }, fr);
el('rect', { x: -230, y: -380, width: 460, height: 760, rx: 26, fill: '#BFE6E1' }, fr);
const play = gg(fr); el('circle', { r: 90, fill: '#fff' }, play); el('path', { d: 'M -30,-46 L 52,0 L -30,46 Z', fill: C.teal }, play);
const qt = gg(fr); tf(qt, 0, -250); el('text', { 'text-anchor': 'middle', y: 50, 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 160, fill: C.gold }, qt).textContent = '“';
const wipe = el('rect', { x: 0, y: 0, width: 1080, height: 1920, fill: C.teal, opacity: 0 }, V);
const ch = chip('TESTIMONI NASABAH', 540, 640, 'background:#00A39D;color:#fff;border-color:#F7A81B');
const h = H('Cerita nyata dari *nasabah kami.*', 0.2, 5.6);
function render(t) {
  bg.set(t);
  const fp = pop(t, 0.5, 0.6);
  const grow = seg(t, 5.6, 1.2, 'power2.in');
  tf(fr, 540, mix(1150, 960, grow), Math.sin(t * 1.5) * 1.5 * (1 - grow), Math.max(0.01, fp * mix(0.85, 2.6, grow)));
  tf(play, 0, 60, 0, 1 + 0.08 * Math.sin(t * 5));
  fam.forEach((p, i) => { const pp = seg(t, 1.2 + i * 0.3, 0.6, 'back.out(1.5)');
    p.set({ x: [170, 910][i], y: 1700 + (1 - pp) * 500, s: 0.8, blink: JP.blink(t, i), happy: 1, mouth: Math.sin(t * 4 + i) > 0.5 ? 0.35 : 0.05, armR: i === 0 ? [140 + 20 * Math.sin(t * 6), 40] : [10, 10], armL: i === 1 ? [140 + 20 * Math.sin(t * 6), 40] : [10, 10] }); });
  ch.set(seg(t, 1.0, 0.5, 'back.out(2)') * (1 - grow));
  wipe.setAttribute('opacity', seg(t, 6.3, 0.6));
  h.set(t);
}
"""

B['o1'] = r"""
// Recap: angsuran flat sampai lunas, tenor lebih singkat, hati lebih tenang; sekarang giliran kamu
const V = JP.svgLayer(root, 1);
el('defs', {}, V, '<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ED9F0"/><stop offset="1" stop-color="#FFEBC2"/></linearGradient>');
el('rect', { x: -100, y: -100, width: 1280, height: 2200, fill: 'url(#sk)' }, V);
const home = JP.house(V, { roof: C.teal, wall: '#FFF1DA' }); tf(home.root, 540, 1500, 0, 0.9);
el('rect', { x: -100, y: 1500, width: 1280, height: 600, fill: C.grass }, V);
const fam = ['suami', 'sari', 'alya'].map(k => JP.person(V, k));
const items = ['✓ Angsuran <span style="color:#00A39D"><i>flat</i> sampai lunas</span>', '✓ Tenor lebih <span style="color:#00A39D">singkat</span>', '✓ Hati lebih <span style="color:#00A39D">tenang</span>'];
const chs = items.map((tx, i) => chip(tx, 540, 640 + i * 110));
const cf = confetti(V, 50);
const h = H('Sekarang, *giliran kamu.*', 6.4);
function render(t) {
  home.open(seg(t, 0.5, 0.8)); home.glow.setAttribute('opacity', 0.4 + 0.1 * Math.sin(t * 5));
  fam.forEach((p, i) => p.set({ x: 360 + i * 180, y: 1700, s: i === 2 ? 0.75 : 0.8, blink: JP.blink(t, i), happy: 1, mouth: Math.sin(t * 4 + i) > 0.3 ? 0.4 : 0.1,
    hop: Math.max(0, Math.sin(t * 6 + i * 1.5)) * 18 * seg(t, 5.5, 0.4), armR: [30 + 110 * seg(t, 5.5, 0.4), 30], armL: [30 + 110 * seg(t, 5.5, 0.4), 30] }));
  chs.forEach((c, i) => c.set(seg(t, [0.4, 2.3, 4.0][i], 0.5, 'back.out(2)') * (1 - seg(t, 6.0, 0.3)), { r: Math.sin(t * 2 + i) * 1.2 }));
  cf.set(t, 5.6);
  h.set(t);
}
"""

B['o2'] = r"""
// Yuk, pindah ke KPR syariah bareng kami: the car turns at the PINDAH KE SYARIAH sign
const V = JP.svgLayer(root, 1);
const W = JP.world(V, { horizon: 1000, road: 1390, sunX: 820, sunY: 470 });
const rays = JP.rays(V, 820, 470, 8, '#FFF6D0');
const car = JP.car(W.carL); const ppl = family(car);
const sg = JP.sign(W.props, { text: 'PINDAH KE\nSYARIAH', w: 520, h: 230, size: 60, arrow: true, post: 260, fill: C.gold, stroke: '#fff', color: C.tealDD });
const h = H('Yuk, *pindah ke syariah!*', 0.2);
function render(t) {
  const dist = t * 470;
  W.update({ dist, t, sky: ['#93D6F2', '#FFE6AE'] });
  rays.setAttribute('transform', `translate(820,470) rotate(${t * 5})`);
  car.set({ x: 460, y: 1460, s: 1.2, wheel: dist * 0.9, bob: Math.sin(t * 12) * 2, t, blink: JP.blink(t, 2), signal: t });
  crew(car, ppl, t, { each: (p, i) => ({ mouth: 0.35, hop: Math.abs(Math.sin(t * 8 + i)) * 6 }) });
  tf(sg, 1300 + 1.4 * 470 - dist, 1390, 0, 1);
  h.set(t);
}
"""

B['o3'] = r"""
// END CARD: Konsultasi & simulasi GRATIS, WA ribbon, DM, QR, disclaimer
const V = JP.svgLayer(root, 1);
el('rect', { x: 0, y: 0, width: 1080, height: 1920, fill: '#FFFDF7' }, V);
el('rect', { x: 0, y: 0, width: 1080, height: 16, fill: C.teal }, V); el('rect', { x: 0, y: 16, width: 1080, height: 8, fill: C.gold }, V);
const icon = gg(V);
el('circle', { r: 110, fill: '#E6F6F4' }, icon);
el('path', { d: 'M -64,10 L 0,-54 L 64,10 V 64 H -64 Z', fill: C.teal, stroke: C.gold, 'stroke-width': 10, 'stroke-linejoin': 'round' }, icon);
el('rect', { x: -16, y: 14, width: 32, height: 34, fill: '#FFF4E0' }, icon);
const hm = gg(V); const hs = JP.house(hm, { roof: C.teal, wall: '#FFF1DA' }); tf(hm, 540, 1910, 0, 0.5);
const card = document.createElement('div'); card.style.cssText = 'position:absolute;inset:0;z-index:22';
card.innerHTML = `
<div id="t1" style="position:absolute;top:500px;left:0;right:0;text-align:center;font-weight:800;font-size:46px;color:#0B4F4C">Konsultasi &amp; Simulasi</div>
<div id="t2" style="position:absolute;top:570px;left:0;right:0;text-align:center;font-weight:800;font-size:120px;line-height:1.05;color:#F7A81B">GRATIS</div>
<div id="t3" style="position:absolute;top:760px;left:90px;right:90px;height:110px;border-radius:56px;background:#00A39D;box-shadow:0 10px 0 #0B6E6A;color:#fff;font-weight:800;font-size:54px;display:flex;align-items:center;justify-content:center;gap:18px"><span style="display:inline-flex;width:66px;height:66px;border-radius:50%;background:#25D366;align-items:center;justify-content:center;font-size:40px">✆</span>WA: +62 852-1206-3120</div>
<div id="t4" style="position:absolute;top:950px;left:90px;width:470px;font-weight:800;font-size:50px;line-height:1.2;color:#0B4F4C">DM<br><span style="color:#00A39D">@pulangkerumahid</span><div style="font-size:30px;font-weight:700;color:#6B7C7A;margin-top:18px">Scan QR untuk chat langsung →</div></div>
<img id="qr" src="media/qr-wa.png" style="position:absolute;top:930px;left:640px;width:350px;height:350px;border-radius:24px;border:10px solid #F7A81B;background:#fff">
<div id="t5" style="position:absolute;top:1340px;left:110px;right:110px;text-align:center;font-weight:700;font-size:24px;line-height:1.45;color:#6B7C7A">Hasil simulasi bersifat estimasi. Cicilan tetap berlaku pada akad murabahah. Persetujuan, batas usia &amp; tenor mengikuti ketentuan bank.</div>`;
root.appendChild(card);
const ids = ['t1', 't2', 't3', 't4', 'qr', 't5'].map(i => card.querySelector('#' + i));
const sp = sparkle(V, 6);
function render(t) {
  tf(icon, 540, 380 + Math.sin(t * 2) * 6, 0, pop(t, 0, 0.5));
  ids.forEach((e, i) => { const p = pop(t, 0.15 + i * 0.12, 0.45); e.style.opacity = Math.min(1, p * 1.5); e.style.transform = `translateY(${(1 - p) * 40}px) scale(${0.9 + 0.1 * p})`; });
  ids[2].style.transform += ` scale(${1 + 0.03 * Math.sin(t * 5)})`;
  hs.glow.setAttribute('opacity', 0.4 + 0.15 * Math.sin(t * 4));
  sp.set(t, 540, 640, 330, seg(t, 0.6, 0.4));
}
"""
DEF = {}
for sid, body in B.items():
    for k, v in DEF.get(sid, {}).items():
        body = body.replace(f'__{k}__', str(v))
    d = os.path.join(HERE, sid)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(HEAD.replace('__DUR__', str(DUR[sid])) + body + TAIL)
print('wrote', len(B), 'scenes')
