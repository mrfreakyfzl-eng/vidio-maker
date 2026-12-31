#!/usr/bin/env python3
"""Writes scenes/<id>/index.html for "Rumahnya Sama, Cicilannya Beda" in the flat style (media/rig/jp.js).
Cue times are scene seconds; each scene's voice starts at 0.15 s (word times from the recordings)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = {'s1': 7.15, 's2': 13.3, 's3': 5.65, 's4': 10.95, 's5': 7.3, 's6': 8.85, 's7': 9.5}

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
.hl{position:absolute;left:64px;right:64px;top:250px;z-index:20;text-align:center;font-weight:800;font-size:72px;line-height:1.14;color:#fff;
 text-shadow:4px 0 #0B4F4C,-4px 0 #0B4F4C,0 4px #0B4F4C,0 -4px #0B4F4C,3px 3px #0B4F4C,-3px 3px #0B4F4C,3px -3px #0B4F4C,-3px -3px #0B4F4C,0 10px 22px rgba(0,0,0,.28)}
.hl .w{display:inline-block}
.hl .g{color:#F7A81B}
.handle{position:absolute;right:36px;top:150px;z-index:30;font-weight:700;font-size:28px;color:#fff;background:rgba(11,79,76,.45);padding:6px 18px;border-radius:30px;letter-spacing:.02em}
.chip{position:absolute;z-index:22;font-weight:800;font-size:46px;color:#0B4F4C;background:#FFF8EA;border:6px solid #00A39D;border-radius:44px;padding:8px 30px;white-space:nowrap;transform-origin:50% 50%;box-shadow:0 10px 24px rgba(11,79,76,.18)}
.foot{position:absolute;left:90px;right:90px;z-index:20;text-align:center;font-weight:700;font-size:24px;line-height:1.35;color:#0B4F4C}
.shine{text-shadow:none;background:linear-gradient(100deg,#E8960A 0%,#F7A81B 36%,#FFD25E 46%,#FFE7A0 50%,#FFD25E 54%,#F7A81B 64%,#D98A0B 100%);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:3px #fff;filter:drop-shadow(0 4px 0 #0B4F4C) drop-shadow(0 10px 14px rgba(0,0,0,.25))}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920"></div>
<script>
window.__timelines = window.__timelines || {};
const S = STUDIO, root = S.root, seg = S.seg, mix = S.mix, C = JP.C, el = JP.el, gg = JP.g, tf = JP.tf;
const TEAL = '#00A39D', TEALD = '#0B7F7A', GOLD = '#F7A81B', CREAM = '#FFF8EA', RED = '#D2554A', INK = '#0B4F4C';
function H(text, tIn, tOut, style) { const h = JP.headline(root, '', text, style); return { el: h.el, set: t => h.set(t, tIn, tOut) }; }
function chip(html, x, y, style) { const d = document.createElement('div'); d.className = 'chip'; d.innerHTML = html; if (style) d.style.cssText += style; root.appendChild(d);
  return { el: d, set(p, o) { o = o || {}; d.style.opacity = Math.min(1, p * 1.6); d.style.left = (o.x == null ? x : o.x) + 'px'; d.style.top = (o.y == null ? y : o.y) + 'px';
    d.style.transform = `translate(-50%,-50%) scale(${0.5 + 0.5 * p}) rotate(${o.r || 0}deg)`; } }; }
function pop(t, t0, d) { return seg(t, t0, d || 0.45, 'back.out(2.2)'); }
function show(e, p) { e.setAttribute('opacity', p > 0 ? Math.min(1, p * 1.5) : 0); }
function shineAt(e, t) { e.style.backgroundPosition = `${mix(130, -30, Math.min(1, ((t % 2) / 2) * 1.6))}% 0`; }
// ---------------------------------------------------------------- the people (same look in every scene)
function nisa(P) { const p = JP.person(P, 'x', { hijab: TEAL, top: '#FBFAF6', bottom: '#E9D6B4', shoes: '#7A5A43', skin: '#F1C6A0', skinD: '#DDA982', blouse: true }); return p; }
function adi(P) {
  const p = JP.person(P, 'x', { hair: '#2B2420', top: '#7A4A2A', batik: true, bottom: '#33343D', shoes: '#3A2A20', skin: '#D9A47E', skinD: '#C28B66' });
  for (const sx of [-1, 1]) el('path', { d: `M ${sx * 74},-6 Q ${sx * 80},-40 ${sx * 62},-58 Q ${sx * 70},-30 ${sx * 66},-4 Z`, fill: '#B9B3AC' }, p.head);
  el('path', { d: 'M -24,26 Q -12,19 0,24 Q 12,19 24,26', stroke: '#3A302B', 'stroke-width': 6, fill: 'none', 'stroke-linecap': 'round' }, p.head);
  return p;
}
function budi(P) {
  const p = JP.person(P, 'x', { hair: '#1F1A18', glasses: true, top: TEAL, tee: true, bottom: '#E5D1AD', shoes: '#5A4030', skin: '#E0AE88', skinD: '#C9946E' });
  const body = p.root.firstChild;
  el('path', { d: 'M -34,-328 L 0,-292 L 34,-328 L 20,-338 L 0,-312 L -20,-338 Z', fill: TEALD }, body);
  el('path', { d: 'M 0,-296 L 0,-250', stroke: TEALD, 'stroke-width': 5 }, body);
  for (const a of p.arms) el('rect', { x: -16, y: -6, width: 32, height: 46, rx: 14, fill: TEAL }, a.sh);
  return p;
}
// a person standing (or talking) with idle life; o: {talk, happy, brow, armL, armR, nod, tilt, look, flip, lean, hop}
function live(p, t, x, y, s, seed, o) {
  o = o || {};
  p.set(Object.assign({ x, y: y + Math.sin(t * 2.2 + seed) * 2, s, blink: JP.blink(t, seed), mouth: o.talk ? JP.talk(t + seed, true) : 0.04,
    happy: 1, nod: Math.sin(t * 1.7 + seed) * 2 + (o.talk ? Math.sin(t * 5.1) * 2 : 0), tilt: Math.sin(t * 1.1 + seed) * 2,
    armL: [10 + Math.sin(t * 1.3 + seed) * 3, 10], armR: [10 + Math.sin(t * 1.5 + seed) * 3, 10] }, o));
}
// ---------------------------------------------------------------- the housing complex at golden hour
function sky(P) {
  const id = 'sk' + Math.round(Math.random() * 1e6);
  el('defs', {}, P, `<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ADCD5"/><stop offset=".45" stop-color="#FFE6B0"/><stop offset="1" stop-color="#FFF3D6"/></linearGradient>
    <radialGradient id="${id}s" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF6C8" stop-opacity=".95"/><stop offset=".35" stop-color="#FFE08A" stop-opacity=".5"/><stop offset="1" stop-color="#FFE08A" stop-opacity="0"/></radialGradient>`);
  el('rect', { x: -1400, y: -600, width: 4000, height: 2200, fill: `url(#${id})` }, P);
  el('circle', { cx: 1000, cy: 300, r: 420, fill: `url(#${id}s)` }, P);
  el('circle', { cx: 1000, cy: 300, r: 70, fill: '#FFF4CF' }, P);
}
function fence(P, x0, x1, y) {
  const G = gg(P);
  for (const yy of [-36, -80]) el('rect', { x: x0, y: y + yy, width: x1 - x0, height: 12, rx: 6, fill: '#fff' }, G);
  for (let x = x0; x <= x1; x += 44) { el('path', { d: `M ${x - 11},${y} V ${y - 98} L ${x},${y - 112} L ${x + 11},${y - 98} V ${y} Z`, fill: '#fff' }, G); el('path', { d: `M ${x + 5},${y} V ${y - 98}`, stroke: '#000', 'stroke-opacity': 0.06, 'stroke-width': 6 }, G); }
  return G;
}
function shrub(P, x, y, k) { const G = gg(P); tf(G, x, y, 0, k || 1);
  for (const [a, b, r, c] of [[-40, -10, 44, C.leafD], [0, -30, 56, C.leaf], [44, -8, 42, C.leafD], [18, -48, 34, '#6BBF62']]) el('circle', { cx: a, cy: b, r, fill: c }, G);
  for (const [a, b, c] of [[-30, -40, GOLD], [30, -56, '#fff'], [-6, -66, '#F28AA0']]) el('circle', { cx: a, cy: b, r: 7, fill: c }, G); return G; }
// world: wide neighbourhood; houses of Pak Adi (left) and Pak Budi (right). Ground line y = 1240.
function komplek(P, o) {
  o = o || {}; const W = gg(P);
  for (const [x, y, k, c] of [[-520, 1100, .38, '#F2DDBE'], [-260, 1080, .3, '#F7E6CC'], [1340, 1100, .38, '#F2DDBE'], [1600, 1080, .3, '#F7E6CC'], [540, 1060, .26, '#F7E6CC']]) {
    const h = JP.house(W, { wall: c, roof: '#7CC5BE' }); tf(h.root, x, y, 0, k); h.root.setAttribute('opacity', 0.85); }
  JP.tree(W, -120, 1180, 1.1); JP.tree(W, 1200, 1180, 1.15); JP.tree(W, 540, 1120, .7);
  el('rect', { x: -1400, y: 1180, width: 4000, height: 140, fill: '#A9D27E' }, W);
  const houses = [];
  for (const hx of [270, 810]) { const h = JP.house(W, {}); tf(h.root, hx, 1240, 0, 0.66); houses.push(h);
    el('rect', { x: hx - 190, y: 1240, width: 380, height: 22, rx: 6, fill: '#EFE2C8' }, W); }
  el('rect', { x: -1400, y: 1262, width: 4000, height: 70, fill: '#93C66A' }, W);
  for (const [x, k] of [[60, .8], [170, .7], [380, .75], [650, .8], [930, .7], [1030, .8]]) shrub(W, x, 1300, k);
  fence(W, -600, 230, 1330); fence(W, 330, 750, 1330); fence(W, 850, 1700, 1330);
  el('rect', { x: -1400, y: 1330, width: 4000, height: 24, fill: '#F4EDE0' }, W);
  const id = 'rd' + Math.round(Math.random() * 1e6);
  el('defs', {}, W, `<pattern id="${id}" width="120" height="60" patternUnits="userSpaceOnUse"><rect width="120" height="60" fill="#E7DCC5"/><rect x="4" y="4" width="112" height="24" rx="6" fill="#EFE5D1"/><rect x="-56" y="34" width="112" height="24" rx="6" fill="#EFE5D1"/><rect x="64" y="34" width="112" height="24" rx="6" fill="#EFE5D1"/></pattern>`);
  el('rect', { x: -1400, y: 1354, width: 4000, height: 900, fill: `url(#${id})` }, W);
  return { W, houses };
}
// camera on a world group: look at (x, y) with zoom s
function cam(W, x, y, s, r) { W.setAttribute('transform', `translate(540,960) rotate(${r || 0}) scale(${s}) translate(${-x},${-y})`); }
// floating dust
function dust(P, n) { const ds = []; for (let i = 0; i < n; i++) ds.push(el('circle', { r: 3 + (i * 7) % 6, fill: '#FFF3C4', opacity: 0.6 }, P));
  return { set(t) { ds.forEach((d, i) => { d.setAttribute('cx', (i * 211 + Math.sin(t * 0.6 + i) * 40 + 2000) % 1080); d.setAttribute('cy', ((i * 397) % 1500 + 200 - t * (10 + i % 5 * 4) + 3000) % 1500 + 150); d.setAttribute('opacity', 0.35 + 0.35 * Math.sin(t * 2 + i)); }); } }; }
// soft floating "hologram" card
function holo(P, w, h) { const G = gg(P);
  el('rect', { x: -w / 2 + 8, y: -h / 2 + 16, width: w, height: h, rx: 36, fill: INK, opacity: 0.16 }, G);
  el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: 36, fill: '#fff', opacity: 0.92, stroke: '#8FE0D8', 'stroke-width': 6 }, G);
  el('path', { d: `M ${-w / 2 + 40},${-h / 2 + 12} H ${w / 2 - 40}`, stroke: '#fff', 'stroke-width': 6, 'stroke-linecap': 'round' }, G);
  return G; }
function coin(P, r) { const c = gg(P); r = r || 40; el('circle', { cy: 6, r, fill: C.goldD }, c); el('circle', { r, fill: GOLD }, c); el('circle', { r: r * 0.7, fill: 'none', stroke: '#FFE08A', 'stroke-width': 5 }, c);
  el('path', { d: `M ${-r * 0.3},${r * 0.25} V 0 L 0,${-r * 0.3} L ${r * 0.3},0 V ${r * 0.25} Z`, fill: '#FFF4E0' }, c); return c; }
function cash(P, col, colD) { const b = gg(P); el('rect', { x: -80, y: -44, width: 160, height: 88, rx: 12, fill: col, stroke: colD, 'stroke-width': 5 }, b); el('circle', { r: 22, fill: 'none', stroke: colD, 'stroke-width': 5 }, b); return b; }
function sparkle(P, n, col) { const ps = []; for (let i = 0; i < n; i++) ps.push(el('path', { d: 'M 0,-22 L 6,-6 L 22,0 L 6,6 L 0,22 L -6,6 L -22,0 L -6,-6 Z', fill: col || '#FFE08A' }, P));
  return { set(t, cx, cy, rad, op) { ps.forEach((p, i) => { const a = i / n * 6.283 + t * 0.4, k = 0.6 + 0.4 * Math.sin(t * 4 + i * 2);
    tf(p, cx + Math.cos(a) * rad * (0.8 + 0.2 * Math.sin(i)), cy + Math.sin(a) * rad * 0.8, t * 40, k); p.setAttribute('opacity', (op == null ? 1 : op) * k); }); } }; }
function confetti(P, n) { const cols = [GOLD, TEAL, '#8FD3CC', '#FFE08A', '#fff'], ps = [];
  for (let i = 0; i < n; i++) ps.push({ e: el('rect', { x: -9, y: -5, width: 18, height: 10, rx: 3, fill: cols[i % 5] }, P), x: (i * 137) % 1080, v: 330 + (i * 53) % 260, ph: i, d: (i * 0.071) % 0.8 });
  return { set(t, t0) { ps.forEach(q => { const u = t - t0 - q.d; if (u < 0) { q.e.setAttribute('opacity', 0); return; } q.e.setAttribute('opacity', 1);
    tf(q.e, q.x + Math.sin(u * 3 + q.ph) * 40, 120 + u * q.v, u * 220 + q.ph * 30, 1, Math.cos(u * 7 + q.ph)); }); } }; }
function tick(P, r) { const G = gg(P); el('circle', { r, fill: '#2FB566', stroke: '#fff', 'stroke-width': 4 }, G);
  const m = el('path', { d: `M ${-r * .42},0 L ${-r * .1},${r * .32} L ${r * .45},${-r * .32}`, stroke: '#fff', 'stroke-width': r * .22, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-dasharray': r * 2 }, G);
  return { g: G, set(p) { m.setAttribute('stroke-dashoffset', r * 2 * (1 - p)); } }; }
function priceTag(P) { const G = gg(P);
  el('path', { d: 'M -120,-70 H 120 Q 150,-70 150,-40 V 30 Q 150,60 120,60 H 22 L 0,92 L -22,60 H -120 Q -150,60 -150,30 V -40 Q -150,-70 -120,-70 Z', fill: CREAM, stroke: TEAL, 'stroke-width': 7 }, G);
  el('path', { d: 'M -104,30 V -6 L -66,-40 L -28,-6 V 30 Z', fill: TEAL }, G); el('rect', { x: -76, y: 4, width: 20, height: 26, fill: '#fff' }, G);
  el('text', { x: 50, y: 24, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 76, fill: GOLD, stroke: '#B86F05', 'stroke-width': 2 }, G).textContent = 'Rp';
  return G; }
// scene transitions drawn on top: 'whip' (motion streaks), 'wipe' (curved teal sweep), 'iris' (teal circle), 'fade' (cream)
function trans(P) {
  const G = gg(P); const wipe = el('path', { fill: '#BFE8E3' }, G), wipe2 = el('path', { fill: TEAL, opacity: .9 }, G), fadeR = el('rect', { x: 0, y: 0, width: 1080, height: 1920, fill: '#FFF3D6', opacity: 0 }, G);
  const streaks = []; for (let i = 0; i < 14; i++) streaks.push(el('rect', { x: 0, y: 120 + i * 130, width: 0, height: 26 + (i % 3) * 14, rx: 14, fill: '#fff', opacity: 0 }, G));
  const leftOf = (X) => `M -400,-100 L ${X},-100 Q ${X + 260},960 ${X},2020 L -400,2020 Z`, rightOf = (X) => `M ${X},-100 Q ${X + 260},960 ${X},2020 L 1600,2020 L 1600,-100 Z`;
  const iris = (r) => `M 540,960 m ${-r},0 a ${r},${r} 0 1,0 ${2 * r},0 a ${r},${r} 0 1,0 ${-2 * r},0`;
  return { set(t, D, inn, out) {
    let w = '', w2 = '', f = 0, st = 0;
    const pi = 1 - seg(t, 0, 0.4, 'power2.inOut'), po = seg(t, D - 0.4, 0.4, 'power2.inOut');
    const one = (k, p, entering) => {
      if (!p) return;
      if (k === 'fade') f = Math.max(f, p);
      if (k === 'whip') st = Math.max(st, p);
      if (k === 'wipe') { if (entering) { const X = mix(1500, -500, p); w = rightOf(X); w2 = rightOf(X + 110); } else { const X = mix(-500, 1500, p); w = leftOf(X); w2 = leftOf(X - 110); } }
      if (k === 'iris') { w = iris(1200 * p); w2 = iris(1080 * p); }
    };
    if (inn) one(inn, pi, true); if (out) one(out, po, false);
    wipe.setAttribute('d', w); wipe2.setAttribute('d', w2); fadeR.setAttribute('opacity', f);
    streaks.forEach((s, i) => { const len = 300 + (i * 97) % 500; s.setAttribute('opacity', st * 0.7); s.setAttribute('width', len * st); s.setAttribute('x', (i * 173) % 1080 - len * st / 2); });
  } };
}
JP.handle(root);
"""

TAIL = """
window.__timelines["main"] = S.play(t => { render(t); TR.set(t, D, IN, OUT); }, { loop: false });
</script></body></html>
"""

B = {}

B['s1'] = r"""
// HOOK: wide shot of two identical houses, push in to Nisa; matching price tags; a teal question mark between
const V = JP.svgLayer(root, 1); sky(V);
const K = komplek(V); const N = nisa(K.W);
const tags = [priceTag(K.W), priceTag(K.W)];
const q = el('text', { 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 220, fill: TEAL, stroke: '#fff', 'stroke-width': 10, 'paint-order': 'stroke' }, K.W); q.textContent = '?';
const sp = sparkle(K.W, 6);
const D2 = dust(V, 12);
const h = H('Rumahnya sama, *cicilannya beda?*', 1.4, null);
function render(t) {
  const push = seg(t, 0, 7.0, 'power1.inOut'), wh = seg(t, D - 0.35, 0.35, 'power2.in');
  cam(K.W, 540 + wh * -420, mix(1050, 1250, push), mix(0.95, 1.32, push));
  const pL = seg(t, 1.35, 0.5, 'power2.out') * (1 - seg(t, 2.75, 0.3)), pR = seg(t, 2.85, 0.5, 'power2.out') * (1 - seg(t, 4.2, 0.4));
  const tiltQ = seg(t, 5.7, 0.4);
  live(N, t, 540, 1560, 0.95, 1, { talk: t > 0.15 && t < 6.9, armR: [10 + 95 * pL, 0], armL: [10 + 95 * pR, 0], look: -pL + pR, tilt: tiltQ * 10 + Math.sin(t) * 2, brow: 0.4 * tiltQ, happy: 1 });
  tags.forEach((g, i) => { const p = pop(t, [1.45, 2.9][i], 0.5) * (1 - seg(t, 4.9, 0.4)); tf(g, [270, 810][i], 820 + Math.sin(t * 2 + i) * 10, 0, Math.max(0.01, p * 0.9)); show(g, p); });
  sp.set(t, 540, 820, 380, seg(t, 1.5, 0.3) * (1 - seg(t, 3.8, 0.5)));
  const qp = pop(t, 5.85, 0.5); tf(q, 540, 1010 + Math.sin(t * 3) * 10, Math.sin(t * 2) * 6, Math.max(0.01, qp)); show(q, qp);
  D2.set(t); h.set(t);
}
"""

B['s2'] = r"""
// PAK ADI: instalment rises. Adi on his terrace with a bill and coffee; a floating card shows 2,5 jt -> 3,4 jt
const V = JP.svgLayer(root, 1); sky(V);
const K = komplek(V); const A = adi(K.W);
const tbl = gg(K.W); el('rect', { x: -60, y: -110, width: 120, height: 14, rx: 7, fill: '#A86F48' }, tbl); el('rect', { x: -8, y: -100, width: 16, height: 100, fill: '#8B5A3C' }, tbl);
const cup = gg(K.W); el('rect', { x: -22, y: -40, width: 44, height: 40, rx: 8, fill: '#fff' }, cup); el('path', { d: 'M 22,-30 q 18,0 18,12 q 0,12 -18,12', stroke: '#fff', 'stroke-width': 7, fill: 'none' }, cup);
const steam = [0, 1, 2].map(i => el('path', { d: 'M 0,0 q -10,-20 0,-40 q 10,-20 0,-40', stroke: '#fff', 'stroke-width': 5, fill: 'none', opacity: .7 }, cup));
const paper = gg(K.W); el('rect', { x: -40, y: -54, width: 80, height: 108, rx: 8, fill: '#FFFDF6', stroke: '#E3D6BC', 'stroke-width': 4 }, paper);
for (let i = 0; i < 4; i++) el('rect', { x: -26, y: -34 + i * 20, width: 52 - (i % 2) * 14, height: 8, rx: 4, fill: i === 3 ? RED : '#C9D3D4' }, paper);
const cloud = gg(K.W); for (const [a, b, r] of [[-40, 0, 40], [0, -20, 52], [44, 0, 38], [0, 14, 40]]) el('circle', { cx: a, cy: b, r, fill: '#B9C2C6', opacity: .9 }, cloud);
// floating card (screen space)
const UI = JP.svgLayer(root, 3);
const card = holo(UI, 470, 560); const cg = gg(card);
for (let k = 0; k < 4; k++) el('path', { d: `M -190,${-40 + k * 60} H 190`, stroke: '#E6F0EE', 'stroke-width': 4 }, cg);
const line = el('path', { d: '', stroke: TEAL, 'stroke-width': 12, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, cg);
const amt = el('text', { y: -150, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 84, fill: TEAL }, cg);
const arr = gg(card); el('path', { d: 'M -26,90 V -10 H -60 L 0,-90 L 60,-10 H 26 V 90 Z', fill: RED, stroke: '#fff', 'stroke-width': 6, 'stroke-linejoin': 'round' }, arr);
// headline with a drawn arrow (no arrow glyph in the font)
const hl = document.createElement('div'); hl.className = 'hl'; hl.style.top = '250px';
hl.innerHTML = '<span class="w" id="a1">Rp2,5 jt</span> <span class="w" id="ar"><svg width="90" height="60" viewBox="0 0 90 60" style="vertical-align:middle"><path d="M 6,30 H 66 M 50,10 L 74,30 L 50,50" stroke="#0B4F4C" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M 6,30 H 66 M 50,10 L 74,30 L 50,50" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span> <span class="w" id="a2" style="color:#FF8A7E">Rp3,4 jt</span>';
root.appendChild(hl); const hw = [...hl.querySelectorAll('.w')];
const D2 = dust(V, 10);
const CUE = 6.85;   // "naik jadi tiga koma empat juta"
function render(t) {
  const z = seg(t, CUE, 1.2, 'power2.inOut');
  const sh = (t > CUE + 0.3 && t < CUE + 0.6) ? Math.sin(t * 110) * 6 : 0;
  cam(K.W, 300 + sh, mix(1290, 1300, z), mix(1.75, 2.1, z));
  const worry = seg(t, CUE - 0.4, 0.5), wide = seg(t, CUE + 0.4, 0.3) * (1 - seg(t, CUE + 1.6, 0.5)), sigh = seg(t, 11.4, 0.6);
  const rub = seg(t, 9.6, 0.4) * (1 - seg(t, 11.0, 0.4));
  live(A, t, 220, 1520, 0.62, 2, { talk: t > 0.15 && t < 13.1, happy: 1 - 1.7 * worry, brow: worry * 0.8 + wide * 0.6, mouth: wide > 0.3 ? 0.5 : undefined,
    armR: [mix(40, 150, rub), mix(60, 70, rub)], armL: [mix(25, 5, sigh), mix(40, 5, sigh)], nod: sigh * 10, tilt: sigh * -6 + Math.sin(t) * 2 });
  if (wide <= 0.3) A.set; // keep talk mouth
  tf(tbl, 90, 1520); tf(cup, 110 - 22, 1410 - 6 * seg(t, CUE - 1, 0.3) + 6 * seg(t, CUE - 0.4, 0.3));
  steam.forEach((s, i) => { const u = ((t * 0.6 + i / 3) % 1); tf(s, -8 + i * 8, -44 - u * 30); s.setAttribute('opacity', 0.6 * Math.sin(u * Math.PI)); });
  tf(paper, 238, 1440 + Math.sin(t * 2) * 3, -12 + seg(t, 0.3, 0.5) * 10, 0.62 * pop(t, 0.2));
  const cp = pop(t, 9.5, 0.6); tf(cloud, 220, 1170 + Math.sin(t * 1.5) * 8, 0, Math.max(0.01, cp * 0.75)); show(cloud, cp * 0.95);
  // card
  const kp = pop(t, 1.6, 0.6); tf(card, 790 + sh, 980 + Math.sin(t * 2) * 10, 0, Math.max(0.01, kp)); show(card, kp);
  const roll = seg(t, CUE + 0.4, 1.4, 'power1.inOut'), v = 2.5 + 0.9 * roll;
  amt.textContent = 'Rp' + v.toFixed(1).replace('.', ',') + ' jt'; amt.setAttribute('fill', roll > 0.05 ? RED : TEAL);
  const vib = roll >= 1 ? Math.sin(t * 50) * 3 : 0; amt.setAttribute('transform', `translate(${vib},0)`);
  const wav = seg(t, CUE, 1.2), draw = seg(t, 2.0, 1.0);
  let d = 'M -190,140'; for (let x = -190; x <= -190 + 380 * draw; x += 8) { const k = Math.max(0, (x + 60) / 250) * wav; d += ` L ${x},${140 - k * (90 + Math.sin(x / 26 - t * 4) * 40) }`; }
  line.setAttribute('d', d); line.setAttribute('stroke', wav > 0.3 ? RED : TEAL);
  const ap = seg(t, CUE, 0.45, 'back.out(1.6)'); tf(arr, 170, mix(240, 20, ap), 8, 0.7); show(arr, ap);
  // headline: words in, the red one shakes
  hw.forEach((w, i) => { const p = seg(t, [1.9, CUE + 0.2, CUE + 1.0][i], 0.35, 'back.out(1.8)'); w.style.opacity = Math.min(1, p * 1.4); w.style.transform = `translateY(${(1 - p) * 20}px) translateX(${i === 2 && t > CUE + 1.4 ? Math.sin(t * 40) * 3 : 0}px)`; });
  D2.set(t);
}
"""

B['s3'] = r"""
// NISA explains riba: medium close-up on the left, illustration on the right
const V = JP.svgLayer(root, 1); sky(V);
const K = komplek(V); const N = nisa(K.W);
const UI = JP.svgLayer(root, 3);
const card = holo(UI, 480, 600);
const stack = gg(card); for (let k = 0; k < 3; k++) { const b = cash(stack, '#9BE0D8', TEALD); tf(b, 0, -k * 22); }
const extra = gg(card); for (let k = 0; k < 2; k++) { const b = cash(extra, '#F3B4AC', RED); tf(b, 0, -k * 22); }
const eq = el('text', { 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 110, fill: INK }, card); eq.textContent = '=';
const lid = gg(card); el('rect', { x: -150, y: -50, width: 300, height: 100, rx: 50, fill: '#fff', stroke: GOLD, 'stroke-width': 7 }, lid);
const word = el('text', { y: 22, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 62, fill: INK }, lid); word.textContent = 'riba';
const cover = el('rect', { x: -150, y: -50, width: 300, height: 100, rx: 50, fill: TEAL }, lid);
const ul = el('rect', { x: -90, y: 34, width: 0, height: 10, rx: 5, fill: GOLD }, lid);
const hl = H('Pinjaman + tambahan = *riba*', 0.5, null);
const D2 = dust(V, 10);
function render(t) {
  cam(K.W, mix(555, 575, t / D), 1270, 2.0);
  const riba = 5.05;
  live(N, t, 470, 1540, 0.62, 3, { talk: t > 0.15 && t < 5.4, armR: [10 + 60 * seg(t, 0.5, 0.5), 20 + 50 * seg(t, 0.5, 0.5)], nod: seg(t, riba, 0.2) * 10 * (1 - seg(t, riba + 0.3, 0.3)) + Math.sin(t * 2) * 2 });
  const kp = pop(t, 0.3, 0.5); tf(card, 780, 1000 + Math.sin(t * 2) * 8, 0, Math.max(0.01, kp)); show(card, kp);
  const go = seg(t, 0.5, 1.0, 'power2.inOut'), back = seg(t, 1.7, 0.9, 'power2.inOut');
  const sx = mix(-110, 110, go) - mix(0, 220, back) * (go >= 1 ? 1 : 0), sy = -150 - Math.sin(go * Math.PI) * 60 * (1 - back) - Math.sin(back * Math.PI) * 60;
  tf(stack, sx, sy);
  const stick = seg(t, 2.4, 0.5, 'elastic.out(1, 0.5)'); tf(extra, sx + 0 * stick, sy - 66 - (1 - stick) * 120, 0, 1); show(extra, seg(t, 2.2, 0.2));
  tf(eq, 0, 80); show(eq, seg(t, 3.0, 0.3));
  const lp = pop(t, 3.4, 0.4); tf(lid, 0, 200, 0, Math.max(0.01, lp)); show(lid, lp);
  cover.setAttribute('transform', `translate(0,${-120 * seg(t, riba - 0.2, 0.4, 'power2.in')})`); cover.setAttribute('opacity', 1 - seg(t, riba, 0.3));
  ul.setAttribute('width', 180 * seg(t, riba + 0.1, 0.4));
  D2.set(t); hl.set(t);
}
"""

B['s4'] = r"""
// PAK BUDI: akad jual beli. Budi with a scroll; bank hand buys a mini house, hands it over with a locked gold price; scales + glowing book
const V = JP.svgLayer(root, 1); sky(V);
const K = komplek(V); const Bd = budi(K.W);
const scroll = gg(K.W);
const paperS = el('rect', { x: -12, y: -40, width: 24, height: 80, fill: '#FFF8EA', stroke: '#E8D6B0', 'stroke-width': 3 }, scroll);
for (const y of [-44, 44]) el('rect', { x: -20, y: y - 6, width: 40, height: 12, rx: 6, fill: '#C9925A' }, scroll);
const rib = el('rect', { x: -14, y: -6, width: 28, height: 12, fill: GOLD }, scroll);
const glowS = el('circle', { r: 70, fill: '#FFE08A', opacity: 0 }, scroll);
const UI = JP.svgLayer(root, 3);
const card = holo(UI, 500, 640);
const hand = gg(card); el('path', { d: 'M -150,40 Q -150,-10 -100,-10 H 30 Q 60,-10 60,20 Q 60,40 30,40 H -20 L 40,40 Q 70,40 70,60 Q 70,80 40,80 H -120 Q -150,80 -150,40 Z', fill: '#E9B48C', stroke: '#C98E66', 'stroke-width': 4 }, hand);
el('rect', { x: -220, y: -14, width: 80, height: 100, rx: 18, fill: TEALD }, hand);
const mh = gg(card); el('path', { d: 'M -60,0 L 0,-52 L 60,0 V 56 H -60 Z', fill: CREAM, stroke: TEAL, 'stroke-width': 6 }, mh); el('path', { d: 'M -74,4 L 0,-62 L 74,4', stroke: TEAL, 'stroke-width': 16, fill: 'none', 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, mh); el('rect', { x: 10, y: 16, width: 26, height: 40, fill: GOLD }, mh);
const tag = gg(card); el('rect', { x: -80, y: -30, width: 160, height: 60, rx: 30, fill: GOLD, stroke: '#fff', 'stroke-width': 5 }, tag);
el('text', { x: 14, y: 14, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 38, fill: '#fff' }, tag).textContent = 'Rp';
const lock = gg(tag); const shk = el('path', { d: 'M -14,-4 v -14 a 14 14 0 0 1 28 0 v 14', stroke: '#C9D3D4', 'stroke-width': 8, fill: 'none' }, lock); el('rect', { x: -22, y: -6, width: 44, height: 36, rx: 9, fill: '#FFCF5A', stroke: '#B86F05', 'stroke-width': 3 }, lock); tf(lock, -56, 0);
const scales = gg(card); el('rect', { x: -6, y: -90, width: 12, height: 130, fill: GOLD }, scales); el('rect', { x: -60, y: 36, width: 120, height: 16, rx: 8, fill: GOLD }, scales);
const beam = gg(scales); tf(beam, 0, -84); el('rect', { x: -110, y: -6, width: 220, height: 12, rx: 6, fill: GOLD }, beam);
for (const sx of [-1, 1]) { el('path', { d: `M ${sx * 100},0 L ${sx * 100 - 34},60 M ${sx * 100},0 L ${sx * 100 + 34},60`, stroke: '#D9A23A', 'stroke-width': 4 }, beam); el('path', { d: `M ${sx * 100 - 46},60 Q ${sx * 100},96 ${sx * 100 + 46},60 Z`, fill: '#FFCF5A' }, beam); }
const book = gg(card); el('circle', { r: 120, fill: '#FFF1B8', opacity: .6 }, book);
el('path', { d: 'M 0,-50 Q -60,-70 -120,-50 V 50 Q -60,30 0,50 Z', fill: '#fff', stroke: TEAL, 'stroke-width': 6 }, book); el('path', { d: 'M 0,-50 Q 60,-70 120,-50 V 50 Q 60,30 0,50 Z', fill: '#fff', stroke: TEAL, 'stroke-width': 6 }, book);
for (let k = 0; k < 4; k++) for (const sx of [-1, 1]) el('path', { d: `M ${sx * 20},${-28 + k * 20} Q ${sx * 60},${-36 + k * 20} ${sx * 100},${-28 + k * 20}`, stroke: '#CFE6E3', 'stroke-width': 6, fill: 'none' }, book);
const sp = sparkle(UI, 6);
const h1 = H('Akad jual beli *(murabahah)*', 1.1, 7.5);
const h2 = document.createElement('div'); h2.className = 'hl'; h2.innerHTML = '<span class="shine" style="font-size:84px">QS. Al-Baqarah: 275</span>'; root.appendChild(h2); const h2s = h2.querySelector('.shine');
const D2 = dust(V, 10);
function render(t) {
  const z = seg(t, 0, D, 'none'), end = seg(t, D - 0.6, 0.6, 'power2.in');
  cam(K.W, mix(860, 840, z) + end * 100, mix(1270, 1250, z) - end * 90, mix(1.85, 1.95, z) + end * 0.9);
  const open = seg(t, 6.3, 0.6, 'power2.out');
  live(Bd, t, 960, 1540, 0.62, 4, { talk: t > 0.15 && t < 10.4, armL: [30 + 40 * open, 60 - 20 * open], nod: Math.sin(t * 1.8) * 3 + seg(t, 7.7, 0.2) * 6 * (1 - seg(t, 8.0, 0.3)) });
  tf(scroll, 928 - 10 * open, 1400, 90 * (1 - open), 1);
  paperS.setAttribute('height', 80 + 100 * open); paperS.setAttribute('y', -40); rib.setAttribute('opacity', 1 - open);
  glowS.setAttribute('opacity', 0.45 * open * (0.7 + 0.3 * Math.sin(t * 4)));
  const kp = pop(t, 1.9, 0.6); tf(card, 300, 1010 + Math.sin(t * 2) * 8, 0, Math.max(0.01, kp)); show(card, kp);
  // bank hand brings the house (2.55), hands it over (3.9..), price tag locks (6.3..7.2)
  const hp = seg(t, 2.4, 0.7, 'power2.out'), give = seg(t, 4.0, 0.9, 'power2.inOut'), book2 = seg(t, 7.6, 0.6);
  tf(hand, mix(-320, -40, hp) - give * 60, 150, 0, 1); show(hand, hp * (1 - give));
  tf(mh, mix(-260, 20, hp) + give * 120, mix(80, 80, hp) - give * 120, 0, 1 + 0.15 * give); show(mh, seg(t, 2.4, 0.3) * (1 - book2));
  const tp = pop(t, 5.4, 0.5); tf(tag, 140, -40); show(tag, tp * (1 - book2));
  const lk = seg(t, 6.9, 0.25, 'back.out(3)'); shk.setAttribute('transform', `translate(0,${-12 * (1 - lk)})`);
  tf(scales, -120, -60 + Math.sin(t * 1.5) * 4, 0, Math.max(0.01, pop(t, 7.7, 0.5))); show(scales, book2); tf(beam, 0, -84, Math.sin(t * 2.2) * 2);
  tf(book, 90, 170, 0, Math.max(0.01, pop(t, 7.9, 0.5))); show(book, book2);
  sp.set(t, 300, 1000, 230, seg(t, 6.9, 0.3) * (1 - seg(t, 7.6, 0.3)) + 0.6 * book2);
  h1.set(t);
  const q = pop(t, 7.85, 0.5); h2.style.opacity = Math.min(1, q * 1.5); h2.style.transform = `scale(${0.7 + 0.3 * q})`; shineAt(h2s, t);
  D2.set(t);
}
"""

B['s5'] = r"""
// PAK BUDI at the dining table: same number every month, steady line to LUNAS
const V = JP.svgLayer(root, 1);
const G = gg(V);
el('rect', { x: 0, y: 0, width: 1080, height: 1920, fill: '#F7E8CF' }, G);
const win = gg(G); tf(win, 790, 760); win.setAttribute('opacity', 0);
el('rect', { x: -180, y: -220, width: 360, height: 420, rx: 24, fill: '#FFE2A8', stroke: '#fff', 'stroke-width': 18 }, win);
el('circle', { cx: 60, cy: -90, r: 60, fill: '#FFF4CF' }, win); el('path', { d: 'M 0,-220 V 200 M -180,-10 H 180', stroke: '#fff', 'stroke-width': 14 }, win);
el('rect', { x: -240, y: -260, width: 76, height: 500, rx: 20, fill: TEAL }, win); el('rect', { x: 164, y: -260, width: 76, height: 500, rx: 20, fill: TEAL }, win);
const pic = gg(G); tf(pic, 230, 620); el('rect', { x: -110, y: -90, width: 220, height: 180, rx: 14, fill: CREAM, stroke: GOLD, 'stroke-width': 12 }, pic); el('path', { d: 'M -56,40 V -4 L 0,-48 L 56,-4 V 40 Z', fill: TEAL }, pic);
const Bd = budi(V);
const table = gg(V); el('rect', { x: -40, y: 1330, width: 1160, height: 34, rx: 10, fill: '#A86F48' }, table); el('rect', { x: -40, y: 1364, width: 1160, height: 600, fill: '#8B5A3C' }, table);
for (let k = 0; k < 4; k++) el('path', { d: `M -40,${1420 + k * 90} H 1120`, stroke: '#7A4E33', 'stroke-width': 6 }, table);
const bookG = gg(V); const bL = el('path', { d: 'M 0,0 L -150,-14 L -150,70 L 0,84 Z', fill: '#fff', stroke: TEALD, 'stroke-width': 5 }, bookG); const bR = el('path', { d: 'M 0,0 L 150,-14 L 150,70 L 0,84 Z', fill: '#fff', stroke: TEALD, 'stroke-width': 5 }, bookG);
const cover = el('path', { d: 'M 0,0 L 150,-14 L 150,70 L 0,84 Z', fill: TEAL }, bookG);
for (let k = 0; k < 3; k++) el('path', { d: `M -130,${10 + k * 20} L -20,${18 + k * 20}`, stroke: '#CFE6E3', 'stroke-width': 6 }, bookG);
const cup = gg(V); el('rect', { x: -32, y: -60, width: 64, height: 60, rx: 12, fill: '#fff' }, cup); el('path', { d: 'M 32,-46 q 24,0 24,16 q 0,16 -24,16', stroke: '#fff', 'stroke-width': 9, fill: 'none' }, cup); el('ellipse', { cx: 0, cy: -58, rx: 28, ry: 6, fill: '#C98A4B' }, cup);
const steam = [0, 1].map(() => el('path', { d: 'M 0,0 q -12,-24 0,-48 q 12,-24 0,-48', stroke: '#fff', 'stroke-width': 6, fill: 'none' }, cup));
// desk calendar: 12 months, same number, ticks one by one
const cal = gg(V); el('rect', { x: -230, y: -190, width: 460, height: 380, rx: 30, fill: '#fff', stroke: TEAL, 'stroke-width': 8 }, cal); el('rect', { x: -230, y: -190, width: 460, height: 66, rx: 30, fill: TEAL }, cal);
const ticks = [];
for (let i = 0; i < 12; i++) { const c = gg(cal); tf(c, -165 + (i % 4) * 110, -80 + Math.floor(i / 4) * 92);
  el('rect', { x: -48, y: -38, width: 96, height: 76, rx: 14, fill: '#EEF7F5' }, c);
  el('text', { y: 4, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 26, fill: INK }, c).textContent = '3 jt';
  const tk = tick(c, 15); tf(tk.g, 30, -26); ticks.push(tk); }
// steady line to the LUNAS flag (screen space)
const UI = JP.svgLayer(root, 3);
const card = holo(UI, 900, 250); const gl = el('path', { d: '', stroke: '#7EE0D6', 'stroke-width': 26, fill: 'none', 'stroke-linecap': 'round', opacity: .45 }, card); const ln = el('path', { d: '', stroke: TEAL, 'stroke-width': 12, fill: 'none', 'stroke-linecap': 'round' }, card);
const fl = gg(card); el('rect', { x: -4, y: -90, width: 8, height: 100, fill: INK }, fl); el('path', { d: 'M 4,-90 H 130 L 110,-62 L 130,-34 H 4 Z', fill: GOLD }, fl);
el('text', { x: 62, y: -50, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 28, fill: '#fff' }, fl).textContent = 'LUNAS';
const hs = gg(card); el('path', { d: 'M -30,10 V -14 L 0,-40 L 30,-14 V 10 Z', fill: TEAL }, hs);
const hl = document.createElement('div'); hl.className = 'hl'; hl.style.top = '250px'; hl.innerHTML = '<span class="shine" style="font-size:96px">Rp3 jt</span><br><span>tetap sampai lunas</span>'; root.appendChild(hl); const hls = hl.querySelector('.shine');
const sp = sparkle(UI, 5);
function render(t) {
  const close = seg(t, 5.9, 0.5);
  live(Bd, t, 300, 1590, 1.25, 5, { talk: t > 0.15 && t < 7.1, armL: [30, 80], armR: [30 + 10 * close, 80], happy: 1 });
  tf(bookG, 330, 1300, 0, 1.1); cover.setAttribute('transform', `scale(${mix(1, -1, close)},1)`); show(cover, close > 0.5 ? 1 : 0);
  tf(cup, 560, 1330); steam.forEach((s, i) => { const u = (t * 0.5 + i / 2) % 1; tf(s, -8 + i * 16, -66 - u * 30); s.setAttribute('opacity', 0.6 * Math.sin(u * Math.PI)); });
  tf(cal, 780, 1120 + Math.sin(t * 2) * 6, -2, Math.max(0.01, pop(t, 0.2, 0.5) * 0.82));
  ticks.forEach((k, i) => { const p = seg(t, 0.6 + i * 0.32, 0.25); k.set(p); tf(k.g, 30, -26, 0, Math.max(0.01, pop(t, 0.55 + i * 0.32, 0.25))); });
  const kp = pop(t, 0.4, 0.5); tf(card, 540, 680 + Math.sin(t * 2) * 6, 0, Math.max(0.01, kp)); show(card, kp);
  const dr = seg(t, 0.6, 1.6, 'power1.inOut'); const xe = -380 + 720 * dr; ln.setAttribute('d', `M -380,40 H ${xe}`); gl.setAttribute('d', `M -380,40 H ${xe}`);
  tf(hs, -380, 34); const fp = pop(t, 2.15, 0.5); tf(fl, 360, 48, 0, Math.max(0.01, fp)); show(fl, fp);
  sp.set(t, 900, 640, 120, fp);
  const q = pop(t, 0.75, 0.5); hl.style.opacity = Math.min(1, q * 1.5); hl.style.transform = `scale(${0.8 + 0.2 * q})`; shineAt(hls, t);
}
"""

B['s6'] = r"""
// NISA: social side. Walks toward camera; heart box takes coins, golden light spreads to the neighbours; three checks
const V = JP.svgLayer(root, 1); sky(V);
const K = komplek(V);
const boxG = gg(K.W); el('rect', { x: -120, y: -150, width: 240, height: 180, rx: 26, fill: '#DFF7F4', opacity: .75, stroke: '#fff', 'stroke-width': 8 }, boxG);
el('path', { d: 'M 0,-30 C -70,-90 -110,-20 0,20 C 110,-20 70,-90 0,-30 Z', fill: GOLD, stroke: '#fff', 'stroke-width': 5 }, boxG); el('rect', { x: -50, y: -162, width: 100, height: 16, rx: 8, fill: TEALD }, boxG);
const coins = [0, 1, 2, 3, 4, 5].map(() => coin(K.W, 22));
const ring = [0, 1, 2].map(() => el('circle', { r: 10, fill: 'none', stroke: '#FFE08A', 'stroke-width': 18 }, K.W));
const N = nisa(K.W);
const sp = sparkle(K.W, 7);
const items = [['Sesuai syariat', 0.55], ['Adil', 6.85], ['Tenang', 8.15]].map(([txt, at], i) => ({ c: chip(txt + ' <span style="color:#2FB566">✓</span>', 540, 470 + i * 96), at }));
const D2 = dust(V, 12);
function render(t) {
  cam(K.W, 540, mix(1150, 1210, seg(t, 0, D, 'none')), mix(1.15, 1.05, seg(t, 0, D, 'none')));
  const walkP = seg(t, 0, 2.6, 'power1.out'), stepping = t < 2.6;
  const wk = stepping ? JP.walk(t, 0.8) : { legL: 0, legR: 0, bob: 0, armL: [10, 10], armR: [10, 10] };
  const chest = seg(t, 7.55, 0.3) * (1 - seg(t, 8.5, 0.3));
  live(N, t, 540, mix(1420, 1600, walkP), mix(0.62, 0.92, walkP), 6, Object.assign({ talk: t > 0.15 && t < 8.6 }, stepping ? { legL: wk.legL, legR: wk.legR, bob: wk.bob, armL: wk.armL, armR: wk.armR } : { armR: [mix(10, 150, chest), mix(10, 150, chest)] }));
  const bp = pop(t, 1.3, 0.5); tf(boxG, 860, 1150 + Math.sin(t * 2) * 6, 0, Math.max(0.01, bp)); show(boxG, bp);
  coins.forEach((c, i) => { const u = seg(t, 1.8 + i * 0.4, 0.8, 'power1.in'); show(c, u > 0 && u < 1 ? 1 : 0); tf(c, mix(620 + i * 60, 860, u), mix(900, 1020, u) - Math.sin(u * Math.PI) * 90, u * 200, 1); });
  ring.forEach((r, i) => { const u = seg(t, 5.2 + i * 0.35, 1.8, 'power1.out'); r.setAttribute('cx', 860); r.setAttribute('cy', 1060); r.setAttribute('r', 20 + u * 900); r.setAttribute('opacity', u > 0 ? 0.6 * (1 - u) : 0); });
  sp.set(t, 860, 1050, 200, seg(t, 5.2, 0.4));
  items.forEach(({ c, at }) => c.set(pop(t, at, 0.45)));
  D2.set(t);
}
"""

B['s7'] = r"""
// CLOSE: Adi leans over the fence, Budi thumbs up, Nisa with a phone; GRATIS, WA and IG
const V = JP.svgLayer(root, 1); sky(V);
const K = komplek(V); const A = adi(K.W), Bd = budi(K.W), N = nisa(K.W);
const thumb = gg(K.W); el('rect', { x: -12, y: -40, width: 24, height: 44, rx: 12, fill: '#E0AE88' }, thumb); el('rect', { x: -24, y: 0, width: 48, height: 44, rx: 14, fill: '#E0AE88' }, thumb);
const ph = gg(K.W); el('rect', { x: -40, y: -70, width: 80, height: 140, rx: 14, fill: '#1F3B3B' }, ph); el('rect', { x: -32, y: -60, width: 64, height: 120, rx: 9, fill: '#DFF7F4' }, ph);
const bub = el('path', { d: 'M -22,-26 H 22 Q 30,-26 30,-18 V 2 Q 30,10 22,10 H -4 L -16,22 V 10 H -22 Q -30,10 -30,2 V -18 Q -30,-26 -22,-26 Z', fill: TEAL }, ph);
const cf = confetti(V, 60);
const hl = document.createElement('div'); hl.className = 'hl'; hl.innerHTML = 'Konsultasi &amp; simulasi<br><span class="shine" style="font-size:118px">GRATIS</span>'; root.appendChild(hl); const hls = hl.querySelector('.shine');
const card = document.createElement('div');
card.style.cssText = 'position:absolute;left:90px;right:90px;top:575px;z-index:21;background:#fff;border-radius:40px;box-shadow:0 20px 40px rgba(11,79,76,.2);padding:26px 34px;font-weight:800;color:#0B4F4C;text-align:center';
card.innerHTML = '<div style="font-size:44px">WA <span style="color:#00A39D">+62 852-1206-3120</span></div><div style="font-size:44px;margin-top:6px">DM <span style="color:#00A39D">@pulangkerumahid</span></div>';
root.appendChild(card);
const foot = document.createElement('div'); foot.className = 'foot'; foot.style.top = '1760px'; foot.textContent = 'Ilustrasi. Cicilan tetap berlaku pada akad murabahah. Persetujuan mengikuti ketentuan bank.'; root.appendChild(foot);
const D2 = dust(V, 10);
const NS = 2.98;   // Nisa starts
function render(t) {
  const push = seg(t, NS, 4, 'power2.inOut');
  cam(K.W, 540, mix(1180, 1210, push), mix(1.15, 1.28, push));
  const lean = seg(t, 0.2, 0.5) * (1 - seg(t, 3.5, 0.6) * 0.4);
  live(A, t, 330, 1440, 0.78, 7, { talk: t > 0.15 && t < 2.8, lean: 8 * lean, armR: [60 * lean, 40], armL: [120 * lean, 30], brow: 0.6 * seg(t, 0.2, 0.3) * (1 - seg(t, 1.0, 0.4)), hop: Math.abs(Math.sin(t * 8)) * 8 * lean * (t < 2.8 ? 1 : 0) });
  const th = seg(t, 0.8, 0.4); live(Bd, t, 760, 1440, 0.78, 8, { armL: [mix(10, 130, th), mix(10, 70, th)] });
  tf(thumb, 760 - 0.78 * 58 - 70 * th, 1440 - 0.78 * 380 - 40 * th, 0, 0.78); show(thumb, th);
  const ring = Math.sin(t * 6) * 0.04;
  live(N, t, 545, 1560, 0.9, 9, { talk: t > NS && t < 9.0, armR: [40, 90], tilt: Math.sin(t * 1.4) * 3 });
  tf(ph, 545 + 0.9 * 50, 1560 - 0.9 * 230, -8, 0.9); tf(bub, 0, 0, 0, 1 + 0.08 * Math.sin(t * 6));
  cf.set(t, 5.95);
  const q = pop(t, NS + 0.2, 0.5); hl.style.opacity = Math.min(1, q * 1.5); hl.style.transform = `scale(${0.8 + 0.2 * q})`; shineAt(hls, t);
  const cp = seg(t, 6.85, 0.5, 'back.out(1.6)'); card.style.opacity = Math.min(1, cp * 1.5); card.style.transform = `translateY(${(1 - cp) * 60}px) scale(${0.9 + 0.1 * cp})`;
  foot.style.opacity = seg(t, 6.9, 0.5);
  D2.set(t);
}
"""

WIPE = {'s1': (None, 'whip'), 's2': ('whip', 'fade'), 's3': ('fade', 'wipe'), 's4': ('wipe', None), 's5': (None, 'fade'), 's6': ('fade', 'iris'), 's7': ('iris', None)}
for sid, body in B.items():
    win, wout = WIPE[sid]
    h = HEAD.replace('__DUR__', str(DUR[sid]))
    pre = f"const D = {DUR[sid]}, IN = {repr(win) if win else 'null'}, OUT = {repr(wout) if wout else 'null'};\nconst TR = trans(JP.svgLayer(root, 40));\n"
    d = os.path.join(HERE, sid)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(h + pre + body + TAIL)
print('wrote', len(B), 'scenes')
