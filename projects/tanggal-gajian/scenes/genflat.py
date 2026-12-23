#!/usr/bin/env python3
"""Writes scenes/<id>/index.html for "Tanggal Gajian" in the flat style of Jalan Pulang (media/rig/jp.js).
usage: python3 scenes/genflat.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = {'s01': 3, 's02': 4, 's03': 7, 's04': 8, 's05': 6, 's06': 6, 's07': 4, 's08': 4, 's09': 8,
       's10': 7, 's11': 5, 's12': 12, 's13': 6, 's14': 10, 's15': 3, 's16': 7, 's17': 5}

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

B['s01'] = r"""
// HOOK: tanggal 25, gaji masuk: hand + phone, green check, toast, coins burst
const V = JP.svgLayer(root, 1);
const bg = cream(V, '#DFF4F1', '#BFE6E1');
const cal = gg(V); tf(cal, 230, 760);
el('rect', { x: -110, y: -110, width: 220, height: 220, rx: 26, fill: '#fff', stroke: C.teal, 'stroke-width': 10 }, cal);
el('rect', { x: -110, y: -110, width: 220, height: 64, rx: 26, fill: C.teal }, cal);
el('text', { y: 70, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 110, fill: C.tealDD }, cal).textContent = '25';
const P = gg(V);
el('ellipse', { cx: -150, cy: 180, rx: 120, ry: 180, fill: C.skin }, P);
el('rect', { x: -175, y: -330, width: 350, height: 660, rx: 54, fill: '#21302F' }, P);
el('rect', { x: -152, y: -300, width: 304, height: 600, rx: 36, fill: '#E6F7EF' }, P);
el('rect', { x: -40, y: -290, width: 80, height: 16, rx: 8, fill: '#21302F' }, P);
const ck = gg(P); tf(ck, 0, -60);
el('circle', { r: 100, fill: '#2FB566' }, ck);
const ckp = el('path', { d: 'M -45,0 L -12,34 L 50,-34', stroke: '#fff', 'stroke-width': 24, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-dasharray': 160 }, ck);
const toast = gg(P);
el('rect', { x: -140, y: -42, width: 280, height: 84, rx: 42, fill: '#fff', stroke: '#2FB566', 'stroke-width': 5 }, toast);
el('circle', { cx: -96, r: 22, fill: '#2FB566' }, toast);
el('text', { x: 20, y: 13, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 36, fill: C.tealDD }, toast).textContent = 'Gaji masuk';
el('ellipse', { cx: 175, cy: 60, rx: 60, ry: 110, fill: C.skin }, P);
el('ellipse', { cx: 140, cy: -60, rx: 44, ry: 70, fill: C.skinD }, P);
const coins = [0, 1, 2, 3, 4, 5].map(() => coin(V, 38));
const sp = sparkle(V, 6);
const h = H('Tanggal 25, *gaji masuk!*', 0.2, null, 'top:420px');
function render(t) {
  bg.set(t);
  const pin = seg(t, 0, 0.6, 'back.out(1.6)');
  tf(P, 600, 1150 + (1 - pin) * 500 + Math.sin(t * 2.4) * 8, -6 + Math.sin(t * 1.8) * 2, 1.05);
  tf(cal, 230, 760 + Math.sin(t * 2) * 10, -8, pop(t, 0.15));
  const cp = pop(t, 0.6); tf(ck, 0, -60, 0, Math.max(0.01, cp)); ckp.setAttribute('stroke-dashoffset', 160 * (1 - seg(t, 0.8, 0.35)));
  const tp = pop(t, 1.0); tf(toast, 0, 160 - (1 - tp) * 60, 0, Math.max(0.01, tp)); show(toast, tp);
  coins.forEach((c, i) => { const u = t - 1.1 - i * 0.07; const a = -2.4 + i * 0.32;
    if (u < 0) { show(c, 0); return; } show(c, 1); tf(c, 600 + Math.cos(a) * u * 520, 980 + Math.sin(a) * u * 520 + u * u * 300, u * 300, 1); });
  sp.set(t, 600, 1050, 330, seg(t, 1.0, 0.4));
  h.set(t);
}
"""

B['s02'] = r"""
// ...lima menit kemudian, langsung habis dibagi: dad on the sofa, bills fly out of the phone
const V = JP.svgLayer(root, 1);
room(V, { sofa: true });
const dad = JP.person(V, 'suami');
const ph = gg(V);
el('rect', { x: -110, y: -200, width: 220, height: 400, rx: 34, fill: '#21302F' }, ph);
const scr = el('rect', { x: -94, y: -180, width: 188, height: 360, rx: 24, fill: '#E6F7EF' }, ph);
const big = el('text', { y: 20, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 54, fill: '#2FB566' }, ph); big.textContent = '✓';
const bills = [0, 1, 2, 3, 4, 5, 6, 7].map(() => bill(V));
const h = H('Lima menit kemudian… *langsung habis dibagi.*', 0.2);
function render(t) {
  const out = seg(t, 1.0, 0.6);
  const sad = seg(t, 1.5, 0.4);
  dad.set({ x: 380, y: 1640, s: 2.0, blink: JP.blink(t, 1), happy: 1 - 1.6 * sad, mouth: sad > 0.5 ? 0.45 : 0.3 * (1 - sad), brow: sad,
    armL: [mix(150, 10, out), mix(40, 10, out)], armR: [mix(150, 20, out), mix(40, 20, out)], hop: (1 - out) * Math.abs(Math.sin(t * 7)) * 22, tilt: sad * 8 + Math.sin(t * 2) * 2 });
  tf(ph, 820, 960 + Math.sin(t * 2.2) * 10, 8, 1.1);
  scr.setAttribute('fill', sad > 0.5 ? '#F3E3E0' : '#E6F7EF');
  big.textContent = sad > 0.5 ? '😅' : '✓';
  const dirs = [[-1, -1], [1, -1], [-1, 1], [1, 1], [0, -1], [-1, 0], [1, 0], [0, 1]];
  bills.forEach((b, i) => { const u = seg(t, 1.0 + i * 0.12, 0.9, 'power2.out'); const [dx, dy] = dirs[i];
    show(b, u > 0 && u < 1 ? 1 : 0); tf(b, 800 + dx * u * 700, 1000 + dy * u * 900, u * 400 * (dx || 1), 0.7 + 0.3 * u); });
  h.set(t);
}
"""

B['s03'] = r"""
// Ada amplop belanja, sekolah anak, tabungan, cicilan rumah: envelopes pop onto the table, bills fly in
const V = JP.svgLayer(root, 1);
const bg = cream(V);
el('rect', { x: 20, y: 780, width: 1040, height: 900, rx: 40, fill: '#C98F5E' }, V);
el('rect', { x: 20, y: 780, width: 1040, height: 40, rx: 20, fill: '#DDA673' }, V);
for (let k = 0; k < 5; k++) el('path', { d: `M 60,${880 + k * 160} H 1020`, stroke: '#B97E4F', 'stroke-width': 6 }, V);
const spec = [['Belanja', 290, 1010, '#FFF1DA', '#EAD7B5', __A__], ['Sekolah Anak', 790, 1010, '#FFF1DA', '#EAD7B5', __B__], ['Tabungan', 290, 1380, '#FFF1DA', '#EAD7B5', __C__], ['Cicilan Rumah', 790, 1380, C.teal, C.tealD, __D__]];
const E = spec.map(([lb, x, y, c, cd]) => env(V, { label: lb, col: c, colD: cd, cream: c !== C.teal, w: 360, h: 230 }));
const bills = spec.map(() => [0, 1, 2].map(() => bill(V)));
const wal = gg(V); el('rect', { x: -120, y: -70, width: 240, height: 140, rx: 26, fill: '#7A4E33' }, wal); el('rect', { x: 40, y: -30, width: 90, height: 60, rx: 18, fill: '#5E3A25' }, wal); el('circle', { cx: 84, r: 12, fill: C.gold }, wal);
const ch = chip('Tanggal 25: <span style="color:#00A39D">bagi-bagi amplop</span>', 540, 640);
const h = H('Ada amplop *belanja*, *sekolah*, *tabungan*…', 0.2);
function render(t) {
  bg.set(t);
  tf(wal, 540, 720 + Math.sin(t * 3) * 6, Math.sin(t * 2) * 3, pop(t, 0.1));
  spec.forEach(([lb, x, y, c, cd, at], i) => {
    const p = pop(t, at, 0.5);
    const big = i === 3 ? 1.12 : 1;
    E[i].set(x, y + Math.sin(t * 2 + i) * 4, Math.max(0.01, p) * big, Math.sin(t * 1.5 + i) * 1.5, p > 0 ? 1 : 0, seg(t, at + 0.2, 0.6));
    bills[i].forEach((b, k) => { const u = seg(t, at + k * 0.12, 0.5, 'power2.in'); show(b, u > 0 && u < 1 ? 1 : 0);
      tf(b, mix(540, x, u), mix(720, y - 60, u) - Math.sin(u * Math.PI) * 160, mix(-20, 10, u) + k * 8, 0.8 - 0.3 * u); });
  });
  ch.set(seg(t, 5.6, 0.5, 'back.out(2)'));
  h.set(t);
}
"""

B['s04'] = r"""
// ...dan satu amplop paling besar: cicilan rumah. Isinya kadang nggak bisa ditebak.
const V = JP.svgLayer(root, 1);
const bg = cream(V);
el('rect', { x: 20, y: 780, width: 1040, height: 900, rx: 40, fill: '#C98F5E' }, V);
el('rect', { x: 20, y: 780, width: 1040, height: 40, rx: 20, fill: '#DDA673' }, V);
const small = [['Belanja', 200, 1550], ['Sekolah Anak', 540, 1600], ['Tabungan', 880, 1550]].map(([lb, x, y]) => [env(V, { label: lb, col: '#FFF1DA', colD: '#EAD7B5', cream: true, w: 260, h: 170, lsz: 28, ls: 17 }), x, y + 120]);
const glow = el('circle', { cx: 540, cy: 1080, r: 360, fill: '#FFE08A', opacity: 0 }, V);
const E = env(V, { label: 'Cicilan Rumah', w: 440, h: 290, lsz: 40, ls: 25 });
const qs = [0, 1, 2].map(i => qmark(V, 110 - i * 15));
const ins = gaugeInset(V);
const h = H('Amplop paling besar: *cicilan rumah.*', 0.2, 3.4);
const h2 = H('Isinya kadang *nggak bisa ditebak.*', 3.6);
function render(t) {
  bg.set(t);
  const g = seg(t, 0.3, 1.0, 'back.out(1.4)');
  small.forEach(([e, x, y], i) => e.set(x, y + Math.sin(t * 2 + i) * 4, 1, 0, 1, 0.8));
  glow.setAttribute('opacity', 0.35 * g * (0.8 + 0.2 * Math.sin(t * 3)));
  const q = seg(t, 3.6, 0.5);
  const wob = q * Math.sin(t * 9) * 4;
  E.set(540, mix(1300, 1080, g) + Math.sin(t * 2.4) * 8, mix(0.7, 1.45, g), wob, 1, q > 0 ? 0.55 + 0.45 * Math.sin(t * 5) : 1);
  qs.forEach((m, i) => { const p = pop(t, 3.7 + i * 0.25); show(m, p); m.setAttribute('x', [330, 760, 560][i]); m.setAttribute('y', [820, 800, 700][i] + Math.sin(t * 3 + i) * 14); });
  const ip = pop(t, 4.4); tf(ins.I, 880, 680, 0, Math.max(0.01, ip * 0.75)); show(ins.I, ip);
  ins.G.set({ v: 0.5 + 0.3 * Math.sin(t * 3.1) });
  h.set(t); h2.set(t);
}
"""

B['s05'] = r"""
// Banyak KPR fixed rate di awal, lalu berganti floating: the road is flat, then turns wavy
const V = JP.svgLayer(root, 1);
const W = JP.world(V, { horizon: 1000, road: 1390, sunX: 820, sunY: 470 });
const car = JP.car(W.carL); const ppl = family(car);
const s1 = JP.sign(W.props, { text: 'fixed rate', w: 460, h: 170, size: 64, post: 260 }); italicSign(s1);
const s2 = JP.sign(W.props, { text: 'floating', w: 420, h: 170, size: 64, post: 260, fill: C.gold, stroke: '#fff', color: C.tealDD }); italicSign(s2);
const ins = gaugeInset(V);
const h = H('*fixed rate* di awal, lalu jadi *floating.*', 0.2);
function render(t) {
  const dist = t * 460;
  const wav = seg(t, 2.6, 1.0);
  const slope = wav * 7 * Math.sin((t - 2.6) * 3.2);
  W.update({ dist, t, slope, px: 540, sky: ['#93D6F2', '#FFE6AE'] });
  car.set({ x: 480, y: 1460, s: 1.2, wheel: dist * 0.9, bob: Math.sin(t * 12) * 2 + wav * Math.sin(t * 9) * 6, pitch: slope * 0.6, t, blink: JP.blink(t, 2) });
  crew(car, ppl, t, { each: (p, i) => ({ happy: 1 - wav * 1.2, brow: wav * 0.6, tilt: wav * Math.sin(t * 6 + i) * 6 }) });
  tf(s1, 900 + 0.9 * 460 - dist + 500, 1390, 0, 1);
  tf(s2, 900 + 2.3 * 460 - dist + 500, 1390, 0, 1);
  const ip = pop(t, 3.0); tf(ins.I, 220, 800, 0, Math.max(0.01, ip)); show(ins.I, ip);
  ins.G.set({ v: 0.35 + wav * (0.25 + 0.2 * Math.sin(t * 4)) });
  h.set(t);
}
"""

B['s06'] = r"""
// Saat floating naik, cicilan ikut naik; yang dikorbankan: tabungan
const V = JP.svgLayer(root, 1);
const bg = cream(V, '#FFF4E0', '#F3DDB8');
const G = gaugeInset(V);
const tab = env(V, { label: 'Tabungan', col: '#FFF1DA', colD: '#EAD7B5', cream: true, w: 320, h: 210 });
const cic = env(V, { label: 'Cicilan Rumah', w: 320, h: 210 });
const coins = [0.85, 1.3, 1.75, 2.2, 2.65].map(() => coin(V, 34));
const arrow = el('path', { d: 'M 0,40 V -40 M -30,-12 L 0,-44 L 30,-12', stroke: '#EF6A1E', 'stroke-width': 16, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, V);
const h = H('Saat *floating* naik, cicilan *ikut naik.*', 0.2, 2.8);
const h2 = H('Yang dikorbankan… *tabungan.*', 3.0);
function render(t) {
  bg.set(t);
  const up = seg(t, 0.6, 2.2, 'power1.inOut');
  G.G.set({ v: 0.3 + 0.55 * up, wob: Math.sin(t * 11) * 3 * up });
  tf(G.I, 540, 900, 0, 1.25 * pop(t, 0, 0.5));
  tab.set(270, 1290, mix(1, 0.7, up), Math.sin(t * 2) * 2, 1, 1 - up, 0);
  cic.set(810, 1290, mix(1, 1.3, up), Math.sin(t * 2 + 1) * 2, 1, 0.5 + 0.5 * up);
  coins.forEach((c, i) => { const u = seg(t, [0.85, 1.3, 1.75, 2.2, 2.65][i], 0.55, 'power1.inOut'); show(c, u > 0 && u < 1 ? 1 : 0);
    tf(c, mix(270, 810, u), mix(1200, 1170, u) - Math.sin(u * Math.PI) * 260, u * 360, 1); });
  tf(arrow, 810, 1000 - ((t * 120) % 60), 0, 1); show(arrow, up > 0 && up < 1 ? 1 : 0);
  h.set(t); h2.set(t);
}
"""

B['s07'] = r"""
// Padahal, rumah itu tempat pulang: Sari worried in the living room, question marks floating
const V = JP.svgLayer(root, 1);
room(V, { sky: '#C9D7E6', sun: '#E8EEF5', wall: '#EFE2CC' });
const sari = JP.person(V, 'sari');
const qs = [0, 1, 2].map(i => qmark(V, 90 - i * 14, '#FFE08A'));
const tint = el('rect', { x: 0, y: 0, width: 1080, height: 1920, fill: '#4A5C7A', opacity: 0.12 }, V);
const h = H('Padahal, rumah itu *tempat pulang.*', 0.9);
function render(t) {
  sari.set({ x: 540, y: 1700, s: 2.1, blink: JP.blink(t, 2), happy: -0.7, mouth: 0.05, brow: 0.7, tilt: -8 + Math.sin(t * 1.6) * 4, look: -0.3,
    armL: [20, 120], armR: [60 + Math.sin(t * 2) * 6, 150], lean: Math.sin(t * 1.2) * 2 });
  qs.forEach((m, i) => { const p = pop(t, 0.2 + i * 0.3); show(m, p); m.setAttribute('x', [380, 700, 560][i] + Math.sin(t * 2 + i) * 10); m.setAttribute('y', [760, 740, 640][i] - ((t * 30) % 40)); });
  tint.setAttribute('opacity', 0.12 * (1 - seg(t, 2.6, 1.2)));
  h.set(t);
}
"""

B['s08'] = r"""
// Bukan sumber cemas: golden-hour house, the family walks home, door opens, lamp glows
const V = JP.svgLayer(root, 1);
el('defs', {}, V, '<linearGradient id="gh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD9A0"/><stop offset=".7" stop-color="#FFEFD0"/></linearGradient>');
el('rect', { x: -100, y: -100, width: 1280, height: 2200, fill: 'url(#gh)' }, V);
const sun = gg(V); el('circle', { r: 170, fill: '#FFF3C4', opacity: 0.5 }, sun); el('circle', { r: 95, fill: '#FFF7DA' }, sun); tf(sun, 820, 700);
const rays = JP.rays(V, 820, 700, 9, '#FFF6D0');
JP.tree(V, 120, 1430, 1.1);
const home = JP.house(V, { roof: C.teal, wall: '#FFF1DA' }); tf(home.root, 620, 1430, 0, 0.95);
el('rect', { x: -100, y: 1430, width: 1280, height: 600, fill: C.grass }, V);
el('path', { d: 'M 700,1430 L 560,1920 H 900 L 800,1430 Z', fill: '#E9D7B5' }, V);
const fam = ['suami', 'sari', 'alya'].map(k => JP.person(V, k));
const h = H('Bukan sumber *cemas* di awal bulan.', 0.2);
function render(t) {
  rays.setAttribute('transform', `translate(820,700) rotate(${t * 6})`);
  const op = seg(t, 1.6, 0.8); home.open(op);
  home.glow.setAttribute('opacity', 0.25 + 0.25 * op + 0.08 * Math.sin(t * 5));
  fam.forEach((p, i) => { const w = JP.walk(t + i * 0.2); const x = mix(-120 - i * 190, 560 - i * 190, seg(t, 0, 3.2, 'power1.out'));
    p.set(Object.assign({ x, y: 1700 + (i === 2 ? 20 : 0), s: 1.0, blink: JP.blink(t, i), happy: 1, mouth: 0.25 }, w)); });
  h.set(t);
}
"""

B['s09'] = r"""
// Murabahah: harga & margin disepakati di awal; cicilan tetap sampai lunas (gauge locks at __L__)
const V = JP.svgLayer(root, 1);
const W = JP.world(V, { horizon: 1000, road: 1390, sunX: 820, sunY: 470 });
const rays = JP.rays(V, 820, 470, 8, '#FFF6D0');
const car = JP.car(W.carL); const ppl = family(car);
const sg = JP.sign(W.props, { text: 'JALUR\nCICILAN TETAP', w: 520, h: 210, size: 52, post: 270 });
const ins = gaugeInset(V);
const doc = gg(V);
el('rect', { x: -150, y: -110, width: 300, height: 220, rx: 22, fill: '#fff', stroke: C.teal, 'stroke-width': 8 }, doc);
el('text', { y: -40, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 34, fill: C.tealDD }, doc).textContent = 'Akad';
el('text', { y: 4, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 30, fill: C.goldD }, doc).textContent = 'murabahah';
for (let k = 0; k < 2; k++) el('rect', { x: -100, y: 30 + k * 30, width: 200, height: 12, rx: 6, fill: '#D7E6E4' }, doc);
const stamp = el('text', { x: 70, y: 80, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 34, fill: '#2FB566', transform: 'rotate(-14,70,80)' }, doc); stamp.textContent = '✓ SEPAKAT';
const h = H('Harga & margin *disepakati di awal.*', 0.2, 4.0);
const h2 = H('Cicilan *tetap sampai lunas.*', __L__ + 0.1);
function render(t) {
  const dist = t * 440;
  W.update({ dist, t, sky: ['#8FD6F2', '#FFE9B8'] });
  rays.setAttribute('transform', `translate(820,470) rotate(${Math.sin(t * 0.8) * 6})`);
  car.set({ x: 480, y: 1460, s: 1.2, wheel: dist * 0.9, bob: Math.sin(t * 12) * 2, t, blink: JP.blink(t, 2) });
  crew(car, ppl, t, { each: (p) => p.kind === 'alya' ? { mouth: JP.talk(t, t > __L__) * 0.7, tilt: Math.sin(t * 3) * 6 } : {} });
  tf(sg, 1500 + 2.4 * 440 - dist, 1390, 0, 1);
  const dp = pop(t, 0.6); tf(doc, 300, 800 + Math.sin(t * 2) * 8, -4, Math.max(0.01, dp * (1 - seg(t, 3.8, 0.3)))); show(doc, dp * (1 - seg(t, 3.8, 0.3)));
  show(stamp, seg(t, 2.2, 0.2));
  const ip = pop(t, 3.6); tf(ins.I, 540, 820, 0, Math.max(0.01, ip * 1.25)); show(ins.I, ip);
  const lk = seg(t, __L__, 0.45, 'back.out(2)');
  ins.G.set({ v: lk > 0 ? 0.25 : 0.5 + 0.25 * Math.sin(t * 4), lock: lk, spark: seg(t, __L__ + 0.2, 0.6) });
  h.set(t); h2.set(t);
}
"""

B['s10'] = r"""
// Cara hitungnya sederhana: (sisa pokok + margin) / sisa tenor, written in a notebook
const V = JP.svgLayer(root, 1);
const bg = cream(V, '#F4E7D0', '#E9D5B2');
const nb = gg(V); tf(nb, 540, 1130);
el('rect', { x: -400, y: -470, width: 800, height: 940, rx: 30, fill: C.teal }, nb);
el('rect', { x: -370, y: -440, width: 740, height: 880, rx: 20, fill: '#FFFDF6' }, nb);
for (let k = 0; k < 9; k++) el('circle', { cx: -320 + k * 80, cy: -470, r: 14, fill: '#fff', stroke: C.tealD, 'stroke-width': 6 }, nb);
for (let k = 0; k < 8; k++) el('path', { d: `M -330,${-300 + k * 100} H 330`, stroke: '#DCEBE8', 'stroke-width': 4 }, nb);
const rows = [['Sisa pokok', '', __A__, 'home'], ['Margin', '+', __B__, 'pct'], ['Sisa tenor', '÷', __C__, 'cal']].map(([lb, op, at, ic], i) => {
  const R = gg(nb); tf(R, 0, -250 + i * 170);
  const I = gg(R); tf(I, -240, 0);
  el('circle', { r: 56, fill: ic === 'pct' ? C.gold : C.teal }, I);
  if (ic === 'home') el('path', { d: 'M -26,18 V -6 L 0,-28 L 26,-6 V 18 Z', fill: '#fff' }, I);
  if (ic === 'pct') el('text', { y: 18, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 56, fill: '#fff' }, I).textContent = '%';
  if (ic === 'cal') { el('rect', { x: -28, y: -24, width: 56, height: 50, rx: 8, fill: '#fff' }, I); el('rect', { x: -28, y: -24, width: 56, height: 14, rx: 6, fill: C.gold }, I); }
  const tx = el('text', { x: -150, y: 18, 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 56, fill: C.tealDD }, R); tx.textContent = (op ? op + ' ' : '') + lb;
  return { R, at };
});
const line = el('path', { d: 'M -300,270 H 300', stroke: C.gold, 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-dasharray': 600 }, nb);
const res = el('text', { x: 0, y: 370, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 58, fill: C.goldD }, nb); res.textContent = '= cicilan tetap';
const pen = gg(V); el('rect', { x: -14, y: -170, width: 28, height: 170, rx: 8, fill: C.gold }, pen); el('path', { d: 'M -14,0 L 0,34 L 14,0 Z', fill: '#F3D2A0' }, pen); el('rect', { x: -14, y: -170, width: 28, height: 34, rx: 8, fill: '#F28AA0' }, pen);
const h = H('Cara hitungnya *sederhana.*', 0.2);
function render(t) {
  bg.set(t);
  tf(nb, 540, 1130 + (1 - pop(t, 0, 0.5)) * 900, Math.sin(t * 1.4) * 0.8, 1);
  let px = 800, py = 900;
  rows.forEach((r, i) => { const p = pop(t, r.at, 0.4); r.R.setAttribute('opacity', p > 0 ? 1 : 0); r.R.setAttribute('transform', `translate(${(1 - p) * -60},${-250 + i * 170})`); if (t > r.at - 0.3) { px = 600 + Math.sin(t * 14) * 50; py = 880 + i * 170 + 1130 - 1130; } });
  const lp = seg(t, 6.0, 0.5); line.setAttribute('stroke-dashoffset', 600 * (1 - lp));
  const rp = pop(t, 6.3); res.setAttribute('opacity', rp > 0 ? 1 : 0);
  tf(pen, px + 80, py + Math.sin(t * 18) * 6 + 50, 20, 1);
  h.set(t);
}
"""

B['s11'] = r"""
// Hasilnya, gambaran cicilan barumu: result card with the number blurred, padlock, sparkles
const V = JP.svgLayer(root, 1);
const bg = cream(V, '#DFF4F1', '#FFF4E0');
el('defs', {}, V, '<filter id="bl" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="16"/></filter>');
const card = gg(V);
el('rect', { x: -400, y: -300, width: 800, height: 600, rx: 40, fill: '#fff', stroke: C.gold, 'stroke-width': 10 }, card);
el('rect', { x: -400, y: -300, width: 800, height: 120, rx: 40, fill: C.teal }, card);
el('rect', { x: -400, y: -220, width: 800, height: 40, fill: C.teal }, card);
el('text', { y: -222, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 50, fill: '#fff', 'letter-spacing': 3 }, card).textContent = 'HASIL SIMULASI';
el('text', { x: -330, y: -80, 'font-family': 'Poppins', 'font-weight': 700, 'font-size': 40, fill: C.tealD }, card).textContent = 'Cicilan baru / bulan';
el('rect', { x: -330, y: -30, width: 480, height: 110, rx: 24, fill: '#7FC7BF', filter: 'url(#bl)' }, card);
el('rect', { x: -330, y: 130, width: 560, height: 22, rx: 11, fill: '#E3EEEC' }, card); el('rect', { x: -330, y: 180, width: 420, height: 22, rx: 11, fill: '#E3EEEC' }, card);
const lk = gg(card); tf(lk, 270, 20);
el('path', { d: 'M -36,-10 v -30 a 36 36 0 0 1 72 0 v 30', stroke: '#C9D3D4', 'stroke-width': 16, fill: 'none' }, lk);
el('rect', { x: -56, y: -14, width: 112, height: 92, rx: 20, fill: C.gold, stroke: C.goldD, 'stroke-width': 5 }, lk);
const sp = sparkle(V, 7);
const h = H('Gambaran *cicilan barumu.*', 0.2);
const ft = document.createElement('div'); ft.className = 'foot'; ft.style.top = '1470px'; ft.textContent = 'Ilustrasi sederhana. Hasil simulasi bersifat estimasi.'; root.appendChild(ft);
function render(t) {
  bg.set(t);
  const f = seg(t, 0.2, 0.7, 'back.out(1.5)');
  card.setAttribute('transform', `translate(540,1100) rotate(${(1 - f) * -12 + Math.sin(t * 1.8) * 1.2}) scale(${0.3 + 0.7 * f},${Math.max(0.01, f)})`);
  tf(lk, 270, 20 + Math.sin(t * 3) * 6, Math.sin(t * 2) * 6, pop(t, 0.8));
  sp.set(t, 540, 1100, 470, seg(t, 0.6, 0.5));
  ft.style.opacity = seg(t, 1.2, 0.5);
  h.set(t);
}
"""

B['s12'] = r"""
// Jalurnya jelas: the car passes five signs, one per step, as the voice names them
const V = JP.svgLayer(root, 1);
const W = JP.world(V, { horizon: 1000, road: 1390, sunX: 820, sunY: 470 });
const car = JP.car(W.carL); const ppl = family(car);
const SP = 520;
const steps = [['Konsultasi\ngratis', __A__], ['Kirim\n6 info', __B__], ['Lengkapi\ndata', __C__], ['Analisis\nbank', __D__], ['AKAD', __E__]];
const signs = steps.map(([tx, at], i) => ({ s: JP.sign(W.props, { text: tx, w: 400, h: 200, size: 50, post: 250, fill: i === 4 ? C.gold : C.teal, stroke: i === 4 ? '#fff' : C.gold, color: i === 4 ? C.tealDD : '#fff' }), at }));
const nums = steps.map((s, i) => chip(String(i + 1), 0, 0, 'font-size:44px;padding:4px 22px;border-color:#00A39D'));
const ch = chip('Jalur <span style="color:#00A39D">take over</span>', 540, 640);
const h = H('Kalau mau pindah, *jalurnya jelas.*', 0.2);
function render(t) {
  const dist = t * SP;
  W.update({ dist, t, sky: ['#93D6F2', '#FFE6AE'] });
  car.set({ x: 330, y: 1460, s: 1.1, wheel: dist * 0.9, bob: Math.sin(t * 12) * 2, t, blink: JP.blink(t, 2), signal: t > 0.4 && t < 1.6 ? t : 0 });
  crew(car, ppl, t, { each: (p) => p.kind === 'alya' ? { tilt: Math.sin(t * 3) * 6, mouth: JP.talk(t, true) * 0.4 } : { look: 0.5 } });
  signs.forEach((g, i) => { const x = 760 + (g.at - t) * SP; tf(g.s, x, 1390, 0, 1);
    const p = seg(t, g.at, 0.4, 'back.out(2)'); nums[i].set(p > 0 && x > -200 && x < 1280 ? p : 0, { x, y: 1390 - 250 - 200 - 60 }); });
  ch.set(seg(t, 1.2, 0.5, 'back.out(2)'));
  h.set(t);
}
"""

B['s13'] = r"""
// KPR lama dilunasi, mulai cicilan baru yang tetap: old envelope stamped LUNAS, car arrives home, confetti
const V = JP.svgLayer(root, 1);
const W = JP.world(V, { horizon: 1000, road: 1390, sunX: 820, sunY: 470 });
const home = JP.house(W.props, { roof: C.teal, wall: '#FFF1DA' });
const car = JP.car(W.carL); const ppl = family(car);
const old = env(V, { label: 'KPR lama', col: '#C9CFCF', colD: '#AEB6B6', cream: true, w: 300, h: 200 });
const st = gg(V); el('rect', { x: -150, y: -50, width: 300, height: 100, rx: 18, fill: 'none', stroke: '#2FB566', 'stroke-width': 10 }, st);
el('text', { y: 22, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 62, fill: '#2FB566', 'letter-spacing': 4 }, st).textContent = 'LUNAS';
const ins = gaugeInset(V);
const cf = confetti(V, 60);
const h = H('Mulai cicilan baru yang *tetap.*', 1.8);
function render(t) {
  const arrive = seg(t, 0, 2.4, 'power2.out');
  const dist = arrive * 900;
  W.update({ dist, t, sky: ['#93D6F2', '#FFE6AE'] });
  tf(home.root, 1650 - dist, 1390, 0, 0.75);
  home.open(seg(t, 2.6, 0.6)); home.glow.setAttribute('opacity', 0.4 + 0.1 * Math.sin(t * 5));
  car.set({ x: 420, y: 1460, s: 1.1, wheel: dist * 0.9, bob: (1 - arrive) * Math.sin(t * 12) * 2, t, blink: JP.blink(t, 2) });
  const cheer = seg(t, 2.0, 0.3);
  crew(car, ppl, t, { each: (p, i) => ({ mouth: cheer * 0.45, hop: cheer * Math.abs(Math.sin(t * 8 + i)) * 10, armR: [10 + cheer * 140, 30] }) });
  const op = pop(t, 0.2) * (1 - seg(t, 1.6, 0.3));
  old.set(540, 820, Math.max(0.01, op), -4, op, 0.3);
  const sp = seg(t, 0.7, 0.25, 'back.out(3)'); tf(st, 560, 820, -12, Math.max(0.01, mix(2, 1, sp))); show(st, sp * (1 - seg(t, 1.6, 0.3)));
  const ip = pop(t, 2.0); tf(ins.I, 860, 800, 0, Math.max(0.01, ip * 0.9)); show(ins.I, ip);
  ins.G.set({ v: 0.25, lock: 1 });
  cf.set(t, 2.0);
  h.set(t);
}
"""

B['s14'] = r"""
// Beberapa keluarga sudah kembali ke jalur syariah; amplop mereka lebih tenang (narrated, no photos)
const V = JP.svgLayer(root, 1);
el('defs', {}, V, '<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ED9F0"/><stop offset="1" stop-color="#FFEBC2"/></linearGradient>');
el('rect', { x: -100, y: -100, width: 1280, height: 2200, fill: 'url(#sk)' }, V);
el('path', { d: 'M -100,1150 Q 270,1040 540,1120 T 1180,1100 V 1400 H -100 Z', fill: '#9FD3B0' }, V);
const spots = [[200, '#C8664B', ['kakek', 'nenek']], [540, C.teal, ['suami', 'sari', 'alya']], [880, '#E0A33A', ['bimaAdult', 'alyaTeen']]];
const H3 = spots.map(([x, roof]) => { const hs = JP.house(V, { roof, wall: '#FFF1DA' }); tf(hs.root, x, 1330, 0, 0.42); return hs; });
el('rect', { x: -100, y: 1330, width: 1280, height: 700, fill: C.grass }, V);
const fams = spots.map(([x, r, who]) => who.map(k => JP.person(V, k)));
const envs = spots.map(() => env(V, { w: 180, h: 120, lock: true }));
const hearts = spots.map(() => { const p = el('path', { d: 'M 0,18 C -40,-10 -26,-40 0,-24 C 26,-40 40,-10 0,18 Z', fill: '#F28AA0', stroke: '#fff', 'stroke-width': 5 }, V); return p; });
const sp = sparkle(V, 8);
const ch = chip('Cerita nasabah', 540, 640, 'border-color:#00A39D');
const h = H('Keluarga yang sudah *pindah jalur.*', 0.3, 5.0);
const h2 = H('Amplop mereka kini *lebih tenang.*', 5.2);
function render(t) {
  spots.forEach(([x, r, who], i) => {
    const p = pop(t, 0.4 + i * 0.55);
    fams[i].forEach((pp, k) => { const off = (k - (who.length - 1) / 2) * 100; const kid = pp.sp.kid;
      pp.set({ x: x + off, y: 1560 + (1 - p) * 500, s: 0.55, blink: JP.blink(t, i * 3 + k), happy: 1, mouth: Math.sin(t * 4 + k + i) > 0.5 ? 0.35 : 0.05,
        hop: Math.max(0, Math.sin(t * 5 + i * 2 + k)) * 8, armR: [20 + 30 * Math.max(0, Math.sin(t * 3 + i)), 40], tilt: Math.sin(t * 2 + k) * 4 }); });
    const hp = pop(t, 1.0 + i * 0.55); tf(hearts[i], x, 980 - ((t * 20 + i * 10) % 30), 0, Math.max(0.01, hp * (1 - seg(t, 5.0, 0.3)))); show(hearts[i], hp * (1 - seg(t, 5.0, 0.3)));
    const ep = pop(t, 5.3 + i * 0.3); envs[i].set(x, 1000 + Math.sin(t * 2.5 + i) * 10, Math.max(0.01, ep), Math.sin(t * 2 + i) * 3, ep > 0 ? 1 : 0, 0.6, seg(t, 5.6 + i * 0.3, 0.4, 'back.out(2)'));
  });
  sp.set(t, 540, 1000, 420, seg(t, 6.0, 0.6));
  ch.set(seg(t, 0.2, 0.5, 'back.out(2)') * (1 - seg(t, 9.4, 0.4)));
  h.set(t); h2.set(t);
}
"""

B['s15'] = r"""
// Selanjutnya... mungkin kamu: an empty house outline with a pulsing gold question mark
const V = JP.svgLayer(root, 1);
const bg = cream(V, '#FFF4E0', '#FFE6B8');
const glow = el('circle', { cx: 540, cy: 1120, r: 380, fill: '#FFE08A', opacity: 0.4 }, V);
const ho = gg(V); tf(ho, 540, 1300);
el('path', { d: 'M -300,0 V -300 L 0,-520 L 300,-300 V 0 Z', fill: '#FFFDF6', stroke: C.gold, 'stroke-width': 14, 'stroke-dasharray': '34 22', 'stroke-linejoin': 'round' }, ho);
const q = qmark(ho, 300); q.setAttribute('y', -110);
const sp = sparkle(V, 6);
const h = H('Selanjutnya… *kamu?*', 0.3, null, 'top:420px;font-size:96px');
function render(t) {
  bg.set(t);
  const p = pop(t, 0.1, 0.6);
  tf(ho, 540, 1300, 0, Math.max(0.01, p));
  q.setAttribute('transform', `scale(${1 + 0.08 * Math.sin(t * 6)})`);
  glow.setAttribute('r', 360 + 30 * Math.sin(t * 4));
  sp.set(t, 540, 1080, 400, p);
  h.set(t);
}
"""

B['s16'] = r"""
// Mau tahu angka cicilanmu? Kirim 6 info, kami hitungkan gratis: couple on the porch, chat bubble
const V = JP.svgLayer(root, 1);
el('defs', {}, V, '<linearGradient id="ev" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7B98A"/><stop offset=".7" stop-color="#FFE3BA"/></linearGradient>');
el('rect', { x: -100, y: -100, width: 1280, height: 2200, fill: 'url(#ev)' }, V);
const home = JP.house(V, { roof: C.teal, wall: '#FFF1DA' }); tf(home.root, 540, 1500, 0, 1.25);
el('rect', { x: -100, y: 1500, width: 1280, height: 600, fill: '#C9A57A' }, V);
const tbl = gg(V); tf(tbl, 760, 1560); el('rect', { x: -110, y: -16, width: 220, height: 24, rx: 10, fill: '#8A5A3B' }, tbl); el('rect', { x: -10, y: 0, width: 20, height: 120, fill: '#8A5A3B' }, tbl);
const ev = env(V, { w: 150, h: 100, lock: true });
const cups = [0, 1].map(i => { const c = gg(V); el('rect', { x: -22, y: -40, width: 44, height: 40, rx: 8, fill: '#fff' }, c); return c; });
const steam = [0, 1, 2, 3].map(() => el('path', { d: 'M 0,0 q 10,-20 0,-40 q -10,-20 0,-40', stroke: '#fff', 'stroke-width': 6, fill: 'none', 'stroke-linecap': 'round' }, V));
const dad = JP.person(V, 'suami'), sari = JP.person(V, 'sari');
const bub = gg(V);
el('rect', { x: -230, y: -120, width: 460, height: 240, rx: 40, fill: '#fff', stroke: '#25D366', 'stroke-width': 8 }, bub);
el('path', { d: 'M -140,118 L -170,180 L -80,118 Z', fill: '#fff', stroke: '#25D366', 'stroke-width': 8, 'stroke-linejoin': 'round' }, bub);
el('rect', { x: -140, y: 100, width: 80, height: 30, fill: '#fff' }, bub);
el('text', { y: -30, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 46, fill: C.tealDD }, bub).textContent = 'Kirim 6 info';
const cks = [0, 1, 2, 3, 4, 5].map(i => el('circle', { cx: -150 + i * 60, cy: 50, r: 22, fill: '#25D366' }, bub));
const h = H('Mau tahu angka *cicilanmu?*', 0.3, 3.45);
const h2 = H('Kirim 6 info, kami hitungkan *gratis.*', 3.9);
function render(t) {
  home.glow.setAttribute('opacity', 0.4 + 0.1 * Math.sin(t * 4));
  dad.set({ x: 290, y: 1720, s: 1.25, blink: JP.blink(t, 1), happy: 1, mouth: Math.sin(t * 3) > 0.6 ? 0.3 : 0.05, armR: [60, 110], tilt: Math.sin(t * 1.5) * 3 });
  sari.set({ x: 500, y: 1720, s: 1.25, blink: JP.blink(t, 2), happy: 1, mouth: 0.05, armL: [60, 110], tilt: -4 + Math.sin(t * 1.7) * 3 });
  tf(cups[0], 372, 1300, 0, 1.2); tf(cups[1], 440, 1300, 0, 1.2);
  steam.forEach((s, i) => { const ph = (t * 0.6 + i / 4) % 1; tf(s, (i % 2 ? 440 : 372) + Math.sin(t * 2 + i) * 6, 1250 - ph * 60, 0, 0.6); s.setAttribute('opacity', 0.7 * Math.sin(ph * Math.PI)); });
  ev.set(760, 1500 + Math.sin(t * 2) * 3, 1, -4, 1, 0.6, 1);
  const bp = pop(t, 3.9); tf(bub, 760, 860 + Math.sin(t * 2) * 8, 0, Math.max(0.01, bp)); show(bub, bp);
  cks.forEach((c, i) => show(c, seg(t, 4.3 + i * 0.2, 0.2)));
  h.set(t); h2.set(t);
}
"""

B['s17'] = r"""
// END CARD: Simulasi GRATIS, WA ribbon, DM, QR, disclaimer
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
<div id="t1" style="position:absolute;top:500px;left:0;right:0;text-align:center;font-weight:800;font-size:46px;color:#0B4F4C">Pulang ke Rumah</div>
<div id="t2" style="position:absolute;top:580px;left:0;right:0;text-align:center;font-weight:800;font-size:110px;line-height:1.05;color:#0B4F4C">Simulasi<br><span style="color:#F7A81B">GRATIS</span></div>
<div id="t3" style="position:absolute;top:850px;left:90px;right:90px;height:110px;border-radius:56px;background:#00A39D;box-shadow:0 10px 0 #0B6E6A;color:#fff;font-weight:800;font-size:54px;display:flex;align-items:center;justify-content:center;gap:18px"><span style="display:inline-flex;width:66px;height:66px;border-radius:50%;background:#25D366;align-items:center;justify-content:center;font-size:40px">✆</span>WA: +62 852-1206-3120</div>
<div id="t4" style="position:absolute;top:1030px;left:90px;width:470px;font-weight:800;font-size:50px;line-height:1.2;color:#0B4F4C">DM<br><span style="color:#00A39D">@pulangkerumahid</span><div style="font-size:30px;font-weight:700;color:#6B7C7A;margin-top:18px">Scan QR untuk chat langsung →</div></div>
<img id="qr" src="media/qr-wa.png" style="position:absolute;top:1010px;left:640px;width:350px;height:350px;border-radius:24px;border:10px solid #F7A81B;background:#fff">
<div id="t5" style="position:absolute;top:1420px;left:110px;right:110px;text-align:center;font-weight:700;font-size:24px;line-height:1.45;color:#6B7C7A">Hasil simulasi bersifat estimasi. Cicilan tetap berlaku pada akad murabahah. Persetujuan, batas usia &amp; tenor mengikuti ketentuan bank.</div>`;
root.appendChild(card);
const ids = ['t1', 't2', 't3', 't4', 'qr', 't5'].map(i => card.querySelector('#' + i));
const sp = sparkle(V, 6);
function render(t) {
  tf(icon, 540, 380 + Math.sin(t * 2) * 6, 0, pop(t, 0, 0.5));
  ids.forEach((e, i) => { const p = pop(t, 0.15 + i * 0.12, 0.45); e.style.opacity = Math.min(1, p * 1.5); e.style.transform = `translateY(${(1 - p) * 40}px) scale(${0.9 + 0.1 * p})`; });
  const pulse = 1 + 0.03 * Math.sin(t * 5); ids[2].style.transform += ` scale(${pulse})`;
  hs.glow.setAttribute('opacity', 0.4 + 0.15 * Math.sin(t * 4));
  sp.set(t, 540, 690, 330, seg(t, 0.6, 0.4));
}
"""

DEF = {'s03': {'A': 0.8, 'B': 1.85, 'C': 3.0, 'D': 4.6}, 's09': {'L': 4.1}, 's10': {'A': 1.7, 'B': 3.35, 'C': 5.4},
       's12': {'A': 3.35, 'B': 4.45, 'C': 6.3, 'D': 7.2, 'E': 8.8}}

for sid, body in B.items():
    for k, v in DEF.get(sid, {}).items():
        body = body.replace(f'__{k}__', str(v))
    d = os.path.join(HERE, sid)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(HEAD.replace('__DUR__', str(DUR[sid])) + body + TAIL)
print('wrote', len(B), 'scenes')
