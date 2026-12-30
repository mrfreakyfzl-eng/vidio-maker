#!/usr/bin/env python3
"""Writes scenes/<id>/index.html for "Pindah KPR, Pasti Tenang Sampai Lunas" (media/rig/clay.js).
Cue times are scene seconds, taken from the measured voice lines."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = {'b1': 7, 'b2': 13, 'b3': 16, 'b4': 14, 'b5': 14, 'b6': 16, 'b7': 10}
WIPE = {'b1': (None, 'left'), 'b2': ('left', None), 'b3': (None, 'up'), 'b4': ('up', 'iris'),
        'b5': ('iris', 'left'), 'b6': ('left', 'iris'), 'b7': ('iris', None)}

HEAD = r"""<!doctype html>
<html lang="id"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="gsap.min.js"></script><script src="studio.js"></script><script src="media/rig/clay.js"></script>
<style>
@font-face{font-family:Poppins;font-weight:500;src:url(media/fonts/Poppins-Medium.ttf)}
@font-face{font-family:Poppins;font-weight:600;src:url(media/fonts/Poppins-SemiBold.ttf)}
@font-face{font-family:Poppins;font-weight:700;src:url(media/fonts/Poppins-Bold.ttf)}
@font-face{font-family:Poppins;font-weight:800 900;src:url(media/fonts/Poppins-ExtraBold.ttf)}
@font-face{font-family:Lora;font-style:italic;font-weight:400 700;src:url(media/fonts/Lora-Italic.ttf)}
@font-face{font-family:Mono;font-weight:700;src:url(media/fonts/SpaceMono-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#fff}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Poppins,sans-serif;color:#10292A}
.handle{position:absolute;left:64px;top:150px;display:flex;align-items:center;gap:12px;background:#fff;border-radius:40px;padding:8px 24px 8px 10px;font-weight:700;font-size:26px;color:#0B7F7A;box-shadow:0 8px 22px rgba(11,79,76,.12)}
.num{position:absolute;right:64px;top:162px;font-family:Mono;font-size:28px;color:#7C9090}
.num b,.kick b{color:#F7A81B}
.kick{position:absolute;left:64px;right:64px;text-align:center;font-family:Mono;font-size:30px;color:#7C9090;letter-spacing:1px}
.ttl{position:absolute;left:64px;right:64px;text-align:center;font-weight:800;font-size:72px;line-height:1.12;letter-spacing:-2px;color:#10292A}
.ttl .w{display:inline-block}
.ttl .em{font-family:Lora;font-style:italic;font-weight:700;letter-spacing:0;background:linear-gradient(180deg,#FFCF5A,#F7A81B 55%,#D98A0B);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 4px}
.ttl .red{font-family:Lora;font-style:italic;font-weight:700;letter-spacing:0;color:#D2554A;padding:0 4px}
.ttl .big{font-size:1.4em;background:linear-gradient(180deg,#FFCF5A,#F7A81B 55%,#D98A0B);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:2px #fff}
.bigt{position:absolute;left:40px;right:40px;text-align:center;font-weight:800;line-height:1.02;letter-spacing:-2px;transform-origin:50% 40%}
.bigt .gt{background:linear-gradient(100deg,#E8960A 0%,#F7A81B 36%,#FFD25E 46%,#FFE7A0 50%,#FFD25E 54%,#F7A81B 64%,#D98A0B 100%);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:3px #fff;filter:drop-shadow(0 5px 0 #B8730A) drop-shadow(0 12px 14px rgba(140,90,10,.3))}
.sub{position:absolute;left:80px;right:80px;text-align:center;font-weight:600;font-size:36px;line-height:1.3;color:#0B7F7A}
.sub.note{font-size:30px;color:#D2554A;font-weight:700}
.lbl{position:absolute;font-weight:700;font-size:34px;white-space:nowrap;transform:translate(-50%,-50%)}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920"></div>
<script>
window.__timelines = window.__timelines || {};
const S = STUDIO, root = S.root, seg = S.seg, mix = CL.mix, el = CL.el, g = CL.g, tf = CL.tf, C = CL.C, pop = CL.pop, idle = CL.idle;
const P = CL.page(root, { num: '__NUM__', dur: __DUR__, in: __IN__, out: __OUT__, seed: __SEED__ });
const O = P.obj;
function show(e, p) { e.setAttribute('opacity', p > 0 ? Math.min(1, p * 1.5) : 0); }
function label(html, cls) { const d = document.createElement('div'); d.className = 'lbl ' + (cls || ''); d.innerHTML = html; P.txt.appendChild(d);
  return { el: d, set(p, x, y) { d.style.opacity = Math.min(1, p * 1.5); d.style.left = x + 'px'; d.style.top = y + 'px'; d.style.transform = `translate(-50%,-50%) scale(${0.6 + 0.4 * p})`; } }; }
"""

TAIL = """
window.__timelines["main"] = S.play(t => { P.tick(t); render(t); }, { loop: false });
</script></body></html>
"""

B = {}

B['b1'] = r"""
// HOOK 0-7: desk calendar flipping, instalment rolls 3,0 -> 3,4 jt (red), red arrow shoots up, coin stack wobbles
const arrow = CL.arrowUp(O, O, 1.5);
const cal = CL.calendar(O, O, 420, 440, '25');
const stk = CL.stack(O, O, 7, 70);
const sheets = [0, 1, 2, 3, 4, 5, 6].map(() => CL.sheet(O, O));
const tag = g(O); CL.box(tag, O, 360, 110, 55, 'white', 'grey');
const amt = el('text', { y: 20, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 56, fill: C.ink }, tag);
const qb = CL.qbubble(O, O, 1);
const kick = CL.kicker(P, 'pernah ngalamin?');
const T = CL.title(P, 'Cicilan KPR<br><r>naik lagi?</r> 😟');
function render(t) {
  kick.set(t, 0.1); T.set(t, 0.2, 6.4);
  const sh = (t > 0.3 && t < 0.6) ? Math.sin(t * 120) * 4 : 0;
  const i0 = idle(t, 0, 8);
  const cp = pop(t, 0, 0.6);
  tf(cal.g, 520 + sh, 1060 + i0.y + (1 - cp) * 300, i0.r, Math.max(0.01, cp));
  const fi = Math.floor((t - 0.2) / 0.2);
  const f = ((t - 0.2) % 0.2) / 0.2;
  cal.flip(t > 0.2 && t < 1.8 ? f : 0, String(17 + Math.max(0, fi)));
  cal.n.textContent = String(Math.min(25, 18 + Math.max(0, fi)));
  sheets.forEach((s2, i) => { const u = t - 0.25 - i * 0.2; if (u < 0 || u > 1.6) { show(s2, 0); return; } show(s2, 1 - u / 1.6);
    tf(s2, 520 + (i % 2 ? 1 : -1) * (60 + u * (260 + i * 30)), 900 - u * 380 + u * u * 160, (i % 2 ? 1 : -1) * u * 200, 0.9); });
  const ap = seg(t, 1.0, 0.5, 'back.out(1.6)');
  tf(arrow, 700 + sh, mix(1250, 900, ap) + Math.sin(t * 3) * 6, 8, 1); show(arrow, ap);
  const steps = Math.round(4 * seg(t, 0.4, 1.3, 'power1.inOut'));
  amt.textContent = `Rp3,${steps} jt`; amt.setAttribute('fill', steps > 0 ? C.red : C.ink);
  const tp = pop(t, 0.3); tf(tag, 520 + sh, 760 + Math.sin(t * 2.4) * 6, -3, Math.max(0.01, tp)); show(tag, tp);
  const wob = seg(t, 2.8, 0.3) * (1 - seg(t, 5.6, 0.5));
  tf(stk.g, 850, 1430 + idle(t, 1, 6).y, 0, 0.9); stk.set({ t, wob: wob * 2 });
  const qp = pop(t, 3.0); tf(qb, 900, 1110 + Math.sin(t * 3) * 10, 0, Math.max(0.01, qp)); show(qb, qp);
}
"""

B['b2'] = r"""
// MASALAH 0-13: chart card; teal straight line becomes a moving red wave; labels; cicilan naik arrow; coins drop and wobble; cream card "Biaya di awal"
const card = g(O); CL.box(card, O, 900, 500, 44, 'white', 'grey'); card.setAttribute('filter', O.url('sh'));
for (let k = 0; k < 4; k++) el('path', { d: `M -400,${-150 + k * 100} H 400`, stroke: '#E6F0EE', 'stroke-width': 4 }, card);
const flat = el('path', { d: '', stroke: C.teal, 'stroke-width': 16, fill: 'none', 'stroke-linecap': 'round' }, card);
const wave = el('path', { d: '', stroke: C.red, 'stroke-width': 16, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, card);
const up = CL.arrowUp(O, O, 0.55);
const stk = CL.stack(O, O, 8, 58);
const fallers = [0, 1, 2, 3, 4].map(() => CL.coin(O, O, 34));
const bc = g(O); CL.box(bc, O, 420, 120, 34, 'cream', 'grey');
el('text', { y: 18, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 44, fill: C.ink }, bc).textContent = 'Biaya di awal 💸';
const qs = [0, 1].map(() => CL.qbubble(O, O, 0.7));
const lf = label('<span style="font-family:Lora;font-style:italic;color:#0B7F7A">Fixed rate</span>');
const lv = label('<span style="font-family:Lora;font-style:italic;color:#D2554A">Floating</span>');
const ln = label('<span style="color:#D2554A">cicilan naik</span>');
const kick = CL.kicker(P, 'yang sering terjadi');
const T = CL.title(P, '<e>Fixed rate</e> di awal,<br>lalu <r>floating</r>');
const X0 = -380, XM = -40, X1 = 380;
function render(t) {
  kick.set(t, 0.1); T.set(t, 0.2);
  const i0 = idle(t, 0, 7);
  const cy = 960 + i0.y;
  tf(card, 540, cy, i0.r * 0.4, pop(t, 0, 0.5));
  const d1 = seg(t, 0.4, 0.8, 'power2.inOut'), d2 = seg(t, 1.2, 0.8, 'power2.inOut');
  flat.setAttribute('d', `M ${X0},60 H ${mix(X0, XM, d1)}`);
  const amp = 50 + 60 * seg(t, 5.1, 1.5);
  let w = `M ${XM},60`;
  const xe = mix(XM, X1, d2);
  for (let x = XM; x <= xe; x += 8) w += ` L ${x},${60 - Math.sin((x - XM) / 46 - t * 4) * amp * Math.min(1, (x - XM) / 60) - (x - XM) * 0.25 * seg(t, 5.1, 1.5)}`;
  wave.setAttribute('d', d2 > 0 ? w : '');
  lf.set(seg(t, 1.0, 0.4, 'back.out(2)'), 540 + (X0 + XM) / 2, cy - 150);
  lv.set(seg(t, 1.8, 0.4, 'back.out(2)'), 540 + (XM + X1) / 2 + 20, cy - 150);
  const upp = pop(t, 5.3); tf(up, 900, cy - 30 + Math.sin(t * 4) * 8, 10, 1); show(up, upp);
  ln.set(seg(t, 5.6, 0.4, 'back.out(2)'), 860, cy + 210);
  // biaya di awal: coins drop one by one, then wobble
  const gone = Math.floor(5 * seg(t, 9.0, 1.2, 'none'));
  const sp2 = pop(t, 1.5, 0.6);
  tf(stk.g, 840, 1440 + idle(t, 1, 5).y, 0, Math.max(0.01, sp2)); stk.set({ t, n: 8 - gone, wob: 0.6 + seg(t, 9.0, 0.3) });
  fallers.forEach((f, i) => { const u = t - 9.0 - i * 0.24; show(f, u > 0 && u < 1.2 ? 1 : 0); tf(f, 840 + (i % 2 ? 1 : -1) * u * 140, 1440 - (7 - i) * 17 + u * u * 700, u * 300, 1); });
  const bp = pop(t, 9.1); tf(bc, 330, 1330 + Math.sin(t * 2.6) * 6, -2, Math.max(0.01, bp)); show(bc, bp);
  qs.forEach((q, i) => { const p = pop(t, 10.2 + i * 0.3); tf(q, [180, 620][i], [1230, 1250][i] + Math.sin(t * 3 + i) * 10, 0, Math.max(0.01, p)); show(q, p); });
}
"""

B['b3'] = r"""
// KEUNGGULAN 1 0-16: the red wave springs straight into a glowing teal line to a house; padlock drops and clicks; month boxes fill with equal coins
const glowL = el('path', { d: '', stroke: '#7EE0D6', 'stroke-width': 46, fill: 'none', 'stroke-linecap': 'round', opacity: 0.35, filter: O.url('blur') }, O);
const line = el('path', { d: '', stroke: C.red, 'stroke-width': 18, fill: 'none', 'stroke-linecap': 'round' }, O);
const hs = CL.house(O, O, 0.95);
const lock = CL.padlock(O, O, 1.1);
const mo = CL.months(O, O, 4, 3, 150, 22, 46);
const sp = CL.sparkles(O, 7);
const kick = CL.kicker(P, 'keunggulan 1');
const T = CL.title(P, 'Harga & margin<br><e>disepakati di awal</e>');
const BG = CL.big(P, 'ANGSURAN PASTI<br>HINGGA LUNAS ✨', { size: 104, top: 300 });
const S1 = CL.sub(P, 'Akad murabahah: harga &amp; margin disepakati di awal', 540);
const L7 = 7.6;
function render(t) {
  kick.set(t, 0.1); T.set(t, 0.6, L7 - 0.3); BG.set(t, L7); S1.set(t, L7 + 0.5);
  // spring: amplitude from the wave down to straight, with a small overshoot
  const u = Math.max(0, t - 0.3);
  const amp = 110 * Math.exp(-u * 3.2) * Math.cos(u * 9);
  const col = seg(t, 0.4, 0.8);
  const y0 = 960, xs = 160, xe = mix(500, 780, seg(t, 1.2, 1.2, 'power2.inOut'));
  let d = `M ${xs},${y0}`;
  for (let x = xs; x <= xe; x += 8) d += ` L ${x},${y0 - Math.sin((x - xs) / 46 - t * 4) * amp * Math.min(1, (x - xs) / 60)}`;
  line.setAttribute('d', d); glowL.setAttribute('d', d);
  line.setAttribute('stroke', col > 0.5 ? C.teal : C.red); glowL.setAttribute('opacity', 0.4 * col);
  const hp = pop(t, 1.6, 0.6); tf(hs.g, 880, 1010 + idle(t, 0, 6).y, 0, Math.max(0.01, hp)); show(hs.g, hp);
  hs.win.setAttribute('fill', t > 2 ? '#FFD86B' : '#FFE7A6');
  // padlock drops onto the line at L7 + 0.3, clicks, bounces
  const lp = seg(t, L7 + 0.2, 0.45, 'bounce.out');
  tf(lock.g, 470, mix(560, 880, lp) + idle(t, 2, 4).y * (lp >= 1 ? 1 : 0), 0, 1); show(lock.g, seg(t, L7, 0.2));
  lock.set(seg(t, L7 + 0.55, 0.2, 'back.out(3)'));
  // months fill one by one, all the same coin
  const mp = pop(t, L7 + 1.2, 0.6); tf(mo.g, 540, 1240 + idle(t, 1, 5).y, 0, Math.max(0.01, mp) * 0.92); show(mo.g, mp);
  const fill = mo.cells.map((c, i) => pop(t, L7 + 1.8 + i * 0.22, 0.35));
  mo.set(fill, fill);
  sp.set(t, 540, 1000, 460, 300, seg(t, L7 + 0.6, 0.4) * (0.6 + 0.4 * Math.sin(t * 2)));
}
"""

B['b4'] = r"""
// KEUNGGULAN 2 0-14: big coin stack shakes, bursts into 24 coins that arc into 12 month boxes (2 each); "lebih ringan di awal"
const stk = CL.stack(O, O, 12, 74);
const mo = CL.months(O, O, 3, 4, 124, 18, 38);
const flying = []; for (let i = 0; i < 24; i++) flying.push(CL.coin(O, O, 30));
const ind = g(O); CL.box(ind, O, 520, 110, 55, 'white', 'grey'); const ar = CL.arrowDown(ind, O, 0.5); tf(ar, -200, 0);
el('text', { x: 30, y: 16, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 40, fill: '#1E8C4E' }, ind).textContent = 'lebih ringan di awal';
const sp = CL.sparkles(O, 6);
const kick = CL.kicker(P, 'keunggulan 2');
const T = CL.title(P, 'Satu lagi<br><e>kabar baiknya…</e>');
const BG = CL.big(P, 'BIAYA DI AWAL<br>BISA DIANGSUR ✨', { size: 96, top: 300 });
const S1 = CL.sub(P, 'sepanjang tenor pembiayaan', 520);
const BURST = 2.6, MY = 1060; let MX = 720;
function render(t) {
  kick.set(t, 0.1); T.set(t, 0.3, 2.1); BG.set(t, 2.3); S1.set(t, 3.4);
  const shake = seg(t, 0.4, 0.3) * (1 - seg(t, BURST - 0.1, 0.1));
  const left = 12 - Math.floor(12 * seg(t, BURST, 1.6, 'none'));
  tf(stk.g, 250 + Math.sin(t * 60) * 5 * shake, 1420 + idle(t, 0, 6).y, 0, 0.9); stk.set({ t, n: left, wob: shake * 0.5 });
  MX = mix(720, 540, seg(t, 6.0, 0.8, 'power2.inOut'));
  const mp = pop(t, 0.3, 0.6); tf(mo.g, MX, MY + idle(t, 1, 5).y, 0, Math.max(0.01, mp)); show(mo.g, mp);
  const fill = [], lit = [];
  flying.forEach((c, i) => {
    const cell = mo.cells[i % 12], st = BURST + i * 0.07, u = seg(t, st, 0.75, 'power1.inOut');
    const sx = 250, sy = 1420 - (11 - Math.floor(i / 2)) * 22, ex = MX + cell.x * 1 + (i < 12 ? -16 : 16), ey = MY + cell.y;
    show(c, u > 0 && u < 1 ? 1 : 0);
    tf(c, mix(sx, ex, u), mix(sy, ey, u) - Math.sin(u * Math.PI) * (260 + (i % 5) * 30), u * 360, 1);
    if (u >= 1) { fill[i % 12] = 1; lit[i % 12] = 1; }
  });
  mo.set(fill, lit);
  const ip = pop(t, 8.6); tf(ind, 540, 1500 + Math.sin(t * 2.5) * 6, 0, Math.max(0.01, ip)); show(ind, ip);
  tf(ar, -200, Math.sin(t * 5) * 6);
  sp.set(t, 540, 1150, 420, 300, seg(t, 8.8, 0.5));
}
"""

B['b5'] = r"""
// SYARAT 0-14: clipboard rises, magnifier runs along four rows, each row checks; note PPJB
const cb = CL.clipboard(O, O, 860, 780);
const rows = [['WNI, usia 21–60 tahun', 2.0], ['Karyawan tetap, kerja min. 1 tahun', 4.2], ['Penghasilan tetap, min. setara UMP', 7.8], ['Sertifikat a.n. sendiri / pasangan', 9.9]];
const R = rows.map(([tx, at], i) => { const G = g(cb); tf(G, 0, -200 + i * 140);
  el('rect', { x: -360, y: -52, width: 720, height: 104, rx: 22, fill: '#F2FAF8' }, G);
  const ck = CL.check(G, O, 30); tf(ck.g, -310, 0);
  const tx2 = el('text', { x: -260, y: 13, 'font-family': 'Poppins', 'font-weight': 700, 'font-size': 33, fill: C.ink }, G); tx2.textContent = tx;
  return { G, ck, at }; });
const mag = CL.magnifier(O, O, 0.8);
const cal = CL.calendar(O, O, 150, 160, '1');
const cn = CL.coin(O, O, 44);
const sc = CL.scroll(O, O, 0.8);
const kick = CL.kicker(P, 'cek syaratnya');
const T = CL.title(P, 'Syarat <e>take over</e> ✅');
const N = CL.sub(P, '⚠ Status PPJB belum bisa diproses', 1460, 'note');
function render(t) {
  kick.set(t, 0.1); T.set(t, 0.2);
  const cp = seg(t, 0.2, 0.8, 'back.out(1.3)');
  const i0 = idle(t, 0, 6);
  tf(cb, 540, mix(2300, 1010, cp) + i0.y, i0.r * 0.3, 1);
  let my = -200, mx = -300;
  R.forEach((r, i) => { const p = seg(t, r.at, 0.4, 'back.out(1.6)'); r.G.setAttribute('opacity', p > 0 ? 1 : 0);
    r.G.setAttribute('transform', `translate(${(1 - p) * -40},${-200 + i * 140})`); r.ck.set(seg(t, r.at + 0.35, 0.4));
    if (t >= r.at - 0.2) { my = -200 + i * 140; mx = -300 + 560 * seg(t, r.at, 1.6, 'power1.inOut'); } });
  tf(mag, 900 + Math.sin(t * 3) * 14, 1010 + i0.y + my + 20, -10, 0.75); show(mag, seg(t, 1.6, 0.3));
  tf(cal.g, 150, 560 + idle(t, 1, 8).y, -8, pop(t, 0.6)); show(cal.g, pop(t, 0.6));
  tf(cn, 960, 600 + idle(t, 2, 8).y, 0, pop(t, 0.8)); show(cn, pop(t, 0.8));
  tf(sc, 920, 1470 + idle(t, 1.5, 8).y, -12, pop(t, 1.0)); show(sc, pop(t, 1.0));
  N.set(t, 11.6);
}
"""

B['b6'] = r"""
// DOKUMEN 0-16: four cream cards slide up into a 2x2 grid on each comma, green badges, joint-income note
const spec = [
  ['Data pribadi', 'KTP · KK · NPWP<br>Buku nikah', 2.2, 'id'],
  ['Data penghasilan', 'SK karyawan tetap<br>Slip gaji 3 bulan<br>Rekening koran 3 bulan', 3.2, 'pay'],
  ['Data rumah', 'SHM/SHGB · IMB/PBG<br>PBB', 4.5, 'home'],
  ['Data KPR lama', 'Surat sisa pokok · SP3<br>Perjanjian kredit', 5.5, 'loan']];
const POS = [[300, 780], [780, 780], [300, 1180], [780, 1180]];
const cards = spec.map(([tt, det, at, ic], i) => {
  const G = g(O); CL.box(G, O, 450, 390, 40, 'cream', 'grey'); G.setAttribute('filter', O.url('sh'));
  const I = g(G); tf(I, 0, -100);
  if (ic === 'id') { CL.tray(I, O).setAttribute('transform', 'translate(0,40)'); CL.idcard(I, O, 0.9).setAttribute('transform', 'translate(0,-10) rotate(-6) scale(0.9)'); }
  if (ic === 'pay') { CL.envelope(I, O, 0.8).setAttribute('transform', 'translate(-50,0) scale(0.8)'); CL.idcard(I, O, 0.7).setAttribute('transform', 'translate(50,-20) rotate(8) scale(0.7)'); CL.coin(I, O, 26).setAttribute('transform', 'translate(110,30)'); }
  if (ic === 'home') { CL.house(I, O, 0.42).g.setAttribute('transform', 'translate(-60,60)'); CL.scroll(I, O, 0.5).setAttribute('transform', 'translate(80,10) rotate(-10)'); }
  if (ic === 'loan') { CL.folder(I, O, 'grey', 0.6).setAttribute('transform', 'translate(-90,10) scale(0.6)'); CL.folder(I, O, 'teal', 0.6).setAttribute('transform', 'translate(90,10) scale(0.6)');
    el('path', { d: 'M -30,-6 H 26 M 12,-20 L 30,-6 L 12,8', stroke: C.gold, 'stroke-width': 10, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, I); }
  el('text', { y: 20, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 38, fill: C.ink }, G).textContent = tt;
  det.split('<br>').forEach((l, k) => el('text', { y: 70 + k * 38, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 600, 'font-size': 27, fill: '#4D6767' }, G).textContent = l);
  const ck = CL.check(G, O, 30); tf(ck.g, 180, -150);
  return { G, ck, at, x: POS[i][0], y: POS[i][1] };
});
const nt = g(O); CL.box(nt, O, 820, 150, 40, 'cream', 'grey'); nt.setAttribute('filter', O.url('sh'));
el('text', { y: -10, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 40, fill: C.ink }, nt).textContent = 'Joint income? 👫';
el('text', { y: 42, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 600, 'font-size': 32, fill: '#0B7F7A' }, nt).textContent = 'Data pasangan ikut dilampirkan';
const kick = CL.kicker(P, 'siapkan dokumennya');
const T = CL.title(P, 'Dokumen yang<br><e>disiapkan</e> 📂');
function render(t) {
  kick.set(t, 0.1); T.set(t, 0.3);
  const dim = 0;
  cards.forEach((c, i) => { const p = seg(t, c.at, 0.6, 'back.out(1.5)'); const id = idle(t, i * 0.7, 6);
    tf(c.G, c.x, mix(2200, c.y, p) + id.y, id.r * 0.5, 1); c.G.setAttribute('opacity', (p > 0 ? 1 : 0) * (1 - 0.35 * dim)); c.ck.set(seg(t, c.at + 0.6, 0.4));
    tf(c.ck.g, 180, -150, 0, Math.max(0.01, pop(t, c.at + 0.55, 0.3))); });
  const np = pop(t, 8.5, 0.55); tf(nt, 540, 1470 + Math.sin(t * 2.4) * 6, -1, Math.max(0.01, np)); show(nt, np);
}
"""

B['b7'] = r"""
// CTA 0-10: phone rises with a mini chat, gift shakes + confetti, contact card with WA/IG and a pulsing QR
const ph = CL.phone(O, O, 440, 700);
const b1 = CL.bubble(O, O, 'Kak, mau simulasi\ntake over dong 🙏', 330, true);
const dt = CL.dots(O, O);
const b2 = CL.bubble(O, O, 'Siap, Kak!\nGratis kok 😊', 260, false);
const gf = CL.gift(O, O, 0.9);
const hs = CL.house(O, O, 0.55);
const cf = CL.confetti(O, 60);
const sp = CL.sparkles(O, 6);
const kick = CL.kicker(P, 'yuk mulai');
const T = CL.title(P, 'Konsultasi &amp; simulasi<br><b>GRATIS</b> 🎁', { size: 66 });
const card = document.createElement('div');
card.style.cssText = 'position:absolute;left:70px;right:70px;top:1010px;height:470px;z-index:6;background:#fff;border-radius:44px;box-shadow:0 24px 50px rgba(11,79,76,.18);padding:40px 44px;font-weight:800;color:#10292A';
card.innerHTML = `<div style="display:flex;gap:30px;align-items:center"><div style="flex:1">
<div style="display:flex;align-items:center;gap:16px;font-size:40px"><span style="display:inline-flex;width:62px;height:62px;border-radius:50%;background:#25D366;color:#fff;align-items:center;justify-content:center;font-size:34px">✆</span>WA</div>
<div style="font-size:42px;margin:6px 0 22px;color:#0B7F7A">+62 852-1206-3120</div>
<div style="display:flex;align-items:center;gap:16px;font-size:40px"><span style="display:inline-flex;width:62px;height:62px;border-radius:18px;background:linear-gradient(45deg,#F7A81B,#E1306C,#833AB4);color:#fff;align-items:center;justify-content:center;font-size:30px">◎</span>DM</div>
<div style="font-size:40px;margin-top:6px;color:#0B7F7A">@pulangkerumahid</div></div>
<img id="qr" src="media/qr-wa.png" style="width:270px;height:270px;border-radius:24px;border:8px solid #F7A81B;background:#fff"></div>
<div style="margin-top:26px;font-size:22px;font-weight:600;line-height:1.4;color:#6B7C7A;text-align:center">Cicilan tetap berlaku pada akad murabahah. Persetujuan, batas usia &amp; tenor mengikuti ketentuan bank.</div>`;
P.txt.appendChild(card);
const qr = card.querySelector('#qr');
const bigG = T.el.querySelector('.big');
function render(t) {
  kick.set(t, 0.1); T.set(t, 0.2);
  if (bigG) { bigG.style.backgroundImage = 'linear-gradient(100deg,#E8960A 0%,#F7A81B 36%,#FFD25E 46%,#FFE7A0 50%,#FFD25E 54%,#F7A81B 64%,#D98A0B 100%)'; bigG.style.backgroundSize = '300% 100%'; bigG.style.backgroundPosition = `${mix(130, -30, Math.min(1, ((t % 2) / 2) * 1.6))}% 0`; }
  const pp = seg(t, 0.1, 0.8, 'back.out(1.3)'); const away = seg(t, 5.0, 0.6, 'power2.inOut');
  const i0 = idle(t, 0, 7);
  tf(ph, 540, mix(2300, 1060, pp) + i0.y - away * 120, 0, mix(1, 0.8, away));
  const yb = 1060 + i0.y - away * 120;
  const p1 = pop(t, 0.8, 0.4); tf(b1, 540 + 180, yb - 120, 0, Math.max(0.01, p1)); show(b1, p1 * (1 - away));
  const dp = seg(t, 1.3, 0.2) * (1 - seg(t, 1.9, 0.1)); tf(dt.g, 540 - 110, yb + 10, 0, 1); show(dt.g, dp * (1 - away)); dt.set(t);
  const p2 = pop(t, 2.0, 0.4); tf(b2, 540 - 180, yb + 30, 0, Math.max(0.01, p2)); show(b2, p2 * (1 - away));
  const shake = seg(t, 2.3, 0.2) * (1 - seg(t, 4.2, 0.3));
  const aw = seg(t, 5.0, 0.5); tf(gf.g, 190 - aw * 60, 1430 + idle(t, 1, 6).y - aw * 860, Math.sin(t * 30) * 8 * shake, 1 - aw * 0.45); show(gf.g, pop(t, 0.5));
  tf(gf.lid, 0, -Math.abs(Math.sin(t * 18)) * 14 * shake);
  tf(hs.g, 900 + aw * 40, 1460 + idle(t, 2, 6).y - aw * 840, 0, 1 - aw * 0.45); show(hs.g, pop(t, 0.7));
  cf.set(t, 2.4);
  const cp = seg(t, 5.2, 0.6, 'back.out(1.4)');
  card.style.opacity = Math.min(1, cp * 1.5); card.style.transform = `translateY(${(1 - cp) * 500}px)`;
  qr.style.transform = `scale(${1 + 0.03 * Math.sin(t * 4)})`;
  sp.set(t, 540, 700, 420, 160, seg(t, 2.4, 0.4));
}
"""

SEEDS = {'b1': 3, 'b2': 5, 'b3': 7, 'b4': 9, 'b5': 11, 'b6': 13, 'b7': 15}
for i, (sid, body) in enumerate(B.items()):
    win, wout = WIPE[sid]
    h = (HEAD.replace('__DUR__', str(DUR[sid])).replace('__NUM__', f'0{i + 1}')
         .replace('__IN__', f"'{win}'" if win else 'null').replace('__OUT__', f"'{wout}'" if wout else 'null')
         .replace('__SEED__', str(SEEDS[sid])))
    d = os.path.join(HERE, sid)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(h + body + TAIL)
print('wrote', len(B), 'scenes')
