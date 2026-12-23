#!/usr/bin/env python3
"""Writes scenes/<id>/index.html for "Tanggal Gajian" from the bodies below.
usage: python3 scenes/gen.py [timing.json]   (timing.json: {"4B": {"A":2.0,...}, ...} optional cue times)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CUE = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}

DUR = {'s01': 3, 's02': 4, 's03': 7, 's04': 8, 's05': 6, 's06': 6, 's07': 4, 's08': 4, 's09': 8,
       's10': 7, 's11': 5, 's12': 12, 's13': 6, 's14': 10, 's15': 3, 's16': 7, 's17': 5}

HEAD = r"""<!doctype html>
<html lang="id"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="gsap.min.js"></script><script src="studio.js"></script><script src="media/rig/tg.js"></script>
<style>
@font-face{font-family:P;font-weight:400;src:url(media/fonts/Poppins-Regular.ttf)}
@font-face{font-family:P;font-weight:600;src:url(media/fonts/Poppins-SemiBold.ttf)}
@font-face{font-family:P;font-weight:700;src:url(media/fonts/Poppins-Bold.ttf)}
@font-face{font-family:P;font-weight:700;font-style:italic;src:url(media/fonts/Poppins-BoldItalic.ttf)}
@font-face{font-family:P;font-weight:800;src:url(media/fonts/Poppins-ExtraBold.ttf)}
@font-face{font-family:P;font-weight:800;font-style:italic;src:url(media/fonts/Poppins-ExtraBoldItalic.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#FBFAF6}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:P,sans-serif;color:#0B5F5B}
#root>*{position:absolute}
.light{inset:0;background:radial-gradient(700px 600px at 100% 0,#D7F2EE 0,transparent 70%),radial-gradient(700px 600px at 0 100%,#FFF0CF 0,transparent 70%),#FDFCF8}
.backdrop{inset:-80px;background-size:cover;background-position:center;filter:blur(38px) brightness(1.06) saturate(1.1);opacity:.95}
.tint{inset:0}
.shot{overflow:hidden}
.shot img{position:absolute;left:0;top:0;transform-origin:0 0}
.shot.card{box-shadow:0 40px 80px -30px rgba(11,79,76,.55),0 0 0 6px rgba(255,255,255,.85)}
.main{left:64px;right:64px;text-align:center;font-weight:800;line-height:1.08;letter-spacing:-.01em;z-index:40;transform-origin:50% 50%}
.main .l{position:absolute;left:0;right:0;top:0}
.main .back{position:relative;color:#0B4F4C;-webkit-text-stroke:14px #0B4F4C;paint-order:stroke fill;filter:drop-shadow(0 12px 18px rgba(0,0,0,.28))}
.main .back .emo{-webkit-text-stroke:0}
.main .fill{background:linear-gradient(180deg,#FFE48F 0%,#FFD66B 35%,#F7A81B 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 10px rgba(255,200,80,.6)) drop-shadow(0 0 26px rgba(247,168,27,.45))}
.main .sweep{background:linear-gradient(105deg,transparent 0%,transparent 42%,rgba(255,255,255,.98) 50%,transparent 58%,transparent 100%);background-size:300% 100%;
  -webkit-background-clip:text;background-clip:text;color:transparent}
.main.k-teal .fill{background:linear-gradient(180deg,#7FF0E8 0%,#00C2B8 100%);-webkit-background-clip:text;background-clip:text;filter:drop-shadow(0 0 10px rgba(0,194,184,.6)) drop-shadow(0 0 24px rgba(0,194,184,.4))}
.main.k-warm .fill{filter:drop-shadow(0 0 16px rgba(255,210,110,.85)) drop-shadow(0 0 40px rgba(247,168,27,.6))}
.main i{font-style:italic}
.note{left:64px;right:64px;text-align:center;font-weight:400;font-size:30px;color:#5E6A6C;z-index:40}
.chip{left:0;top:0;z-index:45;font-weight:700;font-size:40px;color:#0B5F5B;background:#fff;border:5px solid #00A39D;border-radius:60px;padding:8px 28px;white-space:nowrap;
  box-shadow:0 14px 26px -10px rgba(11,79,76,.45)}
.chip.gold{border-color:#F7A81B;background:#FFF8E6}
.chip.big{font-size:52px;padding:10px 34px}
.chip.lit{background:linear-gradient(180deg,#FFE48F,#F7A81B);border-color:#fff;color:#0B4F4C;box-shadow:0 0 30px rgba(247,168,27,.8),0 14px 26px -10px rgba(11,79,76,.5)}
.pill{left:50%;transform:translateX(-50%);top:236px;z-index:40;font-weight:700;font-size:36px;color:#fff;background:#00A39D;border-radius:60px;padding:10px 32px;white-space:nowrap;box-shadow:0 12px 24px -10px rgba(0,163,157,.6)}
.spark{z-index:35;pointer-events:none}
.conf{left:0;top:0;height:22px;z-index:38;border-radius:3px}
.dip{inset:0;background:#FFFDF7;z-index:90;pointer-events:none}
.glow{border-radius:50%;pointer-events:none;z-index:30}
svg.full{left:0;top:0;width:1080px;height:1920px;overflow:visible;z-index:20}
.lab{left:0;right:0;text-align:center;font-weight:700;font-size:38px;color:#0B5F5B;z-index:30}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920"></div>
<script>
window.__timelines = window.__timelines || {};
const S = STUDIO, seg = S.seg, el = TG.el, clamp = TG.clamp;
const BAND = {x: 40, y: 440, w: 1000, h: 1080, r: 48};
function svgFull() { const d = document.createElement('div'); d.innerHTML = '<svg class="full" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg>'; const v = d.firstChild; S.root.appendChild(v); return v; }
"""
TAIL = """
window.__timelines["main"] = S.play(render, { loop: false });
</script></body></html>
"""

def cue(sid, k, d):
    return CUE.get(sid, {}).get(k, d)

B = {}

# 1A: hand + phone, payment notification, push-in
B['s01'] = """
const sh = TG.shot('media/shots/1A.jpg', 1532, 2048, {x:0, y:0, w:1080, h:1920});
const sp = TG.sparkles(8, {x:100, y:320, w:880, h:1000}, 1);
const ring = el('div', 'glow'); Object.assign(ring.style, {width:'420px', height:'420px', background:'radial-gradient(circle,rgba(120,230,150,.55),transparent 65%)'});
const ph = sh.layer('media/cut/1A.png');
const toast = el('div', ''); toast.innerHTML = '<b style="display:inline-grid;place-items:center;width:58px;height:58px;border-radius:50%;background:#22B45A;color:#fff;font-size:34px;margin-right:16px">✓</b>Gaji masuk';
Object.assign(toast.style, {left: '50%', top: '1210px', fontWeight: 700, fontSize: '44px', color: '#0B4F4C', background: 'rgba(255,255,255,.96)', padding: '16px 34px 16px 18px', borderRadius: '60px', boxShadow: '0 20px 40px -14px rgba(11,79,76,.5)', zIndex: 36, display: 'flex', alignItems: 'center', whiteSpace: 'nowrap'});
const m = TG.main('Gaji masuk… <span class="emo">😅</span><br>langsung dibagi-bagi', {top: 214, size: 80});
const dip = TG.dip({noIn: true});
function render(t) {
  sh.view(0.5, 0.45, 1 + 0.14 * seg(t, 0, 3, 'sine.inOut'));
  const [x, y] = sh.at(0.5, 0.47);
  const k = seg(t, 0.9, 0.3);
  ring.style.transform = `translate(${x - 210}px,${y - 210}px) scale(${0.6 + 0.6 * k})`; ring.style.opacity = k * (1 - 0.5 * seg(t, 1.4, 1.2));
  ph.set({s: 1 + 0.02 * Math.sin(t * 5) * seg(t, 0.9, 0.3), dy: -6 * Math.sin(t * 2.2), oy: 0.5});
  const k2 = seg(t, 0.95, 0.45, 'back.out(2.4)');
  toast.style.opacity = clamp((t - 0.95) / 0.12, 0, 1); toast.style.transform = `translateX(-50%) translateY(${60 * (1 - k2)}px) scale(${0.6 + 0.4 * k2})`;
  sp.set(t); m.set(t, 1.0); dip.set(t);
}
"""

# 1B: man on the sofa, relieved; zoom out from close-up to medium
B['s02'] = """
const sh = TG.shot('media/plate/1B.jpg', 1530, 2048, {x:0, y:0, w:1080, h:1920});
const man = sh.layer('media/cut/1B.png');
const sp = TG.sparkles(7, {x: 120, y: 300, w: 840, h: 900}, 21);
const coins = [0, 1, 2, 3, 4].map(() => { const c = el('div', ''); Object.assign(c.style, {width: '54px', height: '54px', borderRadius: '50%', zIndex: 26,
  background: 'radial-gradient(circle at 35% 30%,#FFF0A8,#F7A81B 60%,#D48A00)', boxShadow: '0 0 16px rgba(255,200,80,.8)'}); return c; });
const dip = TG.dip();
function render(t) {
  const p = seg(t, 0.1, 2.6, 'power2.inOut');
  sh.view(0.5, 0.36 + 0.1 * p, 1.75 - 0.75 * p);
  const hop = Math.abs(Math.sin(t * 3.4));
  man.set({dy: -14 * hop, r: 1.6 * Math.sin(t * 3.4), s: 1 + 0.012 * hop, ox: 0.45, oy: 0.98});
  const [x0, y0] = sh.at(0.68, 0.42);
  coins.forEach((c, i) => { const u = ((t - 0.4 - i * 0.35) % 1.6) / 1.6; const on = t > 0.4 + i * 0.35;
    c.style.opacity = on ? (1 - u) : 0; c.style.transform = `translate(${x0 - 27 + (i - 2) * 50 + 30 * Math.sin(u * 6 + i)}px,${y0 - 27 - 420 * u}px) rotateY(${u * 720}deg)`; });
  sp.set(t, seg(t, 0.5, 0.6)); dip.set(t);
}
"""

# 2A: top-down desk, envelopes labelled one by one
B['s03'] = """
TG.backdrop('media/shots/2A.jpg');
const sh = TG.shot('media/shots/2A.jpg', 3072, 1022, BAND, {card: true});
const E = [[0.179, 'Belanja', __A__], [0.723, 'Sekolah Anak', __B__], [0.884, 'Tabungan', __C__], [0.436, 'Cicilan Rumah', __D__]];
const chips = E.map((e, i) => TG.chip(e[1], i === 3 ? 'gold big' : ''));
const pill = el('div', 'pill', null, 'Tanggal 25: bagi-bagi amplop');
const bills = E.map(() => { const b = el('div', ''); Object.assign(b.style, {width: '150px', height: '76px', borderRadius: '10px', zIndex: 27,
  background: 'linear-gradient(135deg,#F7B7C2,#E98BA0)', border: '4px solid #FBE3E8', boxShadow: '0 10px 18px -6px rgba(120,40,60,.45)'}); return b; });
const dip = TG.dip();
function render(t) {
  const cx = 0.179 + (0.723 - 0.179) * seg(t, __A__ + 0.75, 0.6, 'power2.inOut') + (0.884 - 0.723) * seg(t, __C__ - 0.45, 0.5, 'power2.inOut')
           + (0.436 - 0.884) * seg(t, __D__ - 0.7, 0.8, 'power2.inOut');
  sh.view(cx, 0.55, 1.0 + 0.04 * Math.sin(t * 0.6));
  E.forEach((e, i) => { const [x, y] = sh.at(e[0], 0.17); chips[i].set(t, e[2], x, y); if (x < 120 || x > 960) chips[i].c.style.opacity = 0;
    const [ex, ey] = sh.at(e[0], 0.5), u = clamp((t - e[2] + 0.1) / 0.7, 0, 1);
    bills[i].style.opacity = u > 0 && u < 1 ? 1 : 0;
    bills[i].style.transform = `translate(${ex - 75 + 160 * (1 - u)}px,${ey - 38 - 520 * (1 - u) * (1 - u)}px) rotate(${-40 * (1 - u)}deg) scale(${1 - 0.4 * u})`; });
  pill.style.opacity = clamp((t - 0.2) / 0.3, 0, 1);
  dip.set(t);
}
"""

# 2B: the big tosca envelope, golden question mark pulsing
B['s04'] = """
TG.backdrop('media/shots/2B.jpg');
const sh = TG.shot('media/plate/2B.jpg', 3072, 1014, BAND, {card: true});
const env = sh.layer('media/cut/2B.png');
const g = el('div', 'glow'); Object.assign(g.style, {width:'360px', height:'360px', background:'radial-gradient(circle,rgba(255,214,107,.75),transparent 62%)'});
const m = TG.main('Amplop paling besar:<br>cicilan rumah <span class="emo">🏠</span>', {top: 206, size: 82});
const dip = TG.dip();
function render(t) {
  sh.view(0.5, 0.5, 1 + 0.25 * seg(t, 0, 8, 'sine.inOut'));
  const [x, y] = sh.at(0.498, 0.22);
  const pu = 0.5 + 0.5 * Math.sin(t * 5);
  env.set({s: 1 + 0.035 * Math.sin(t * 3), dy: -8 * Math.abs(Math.sin(t * 1.5)), r: 1.2 * Math.sin(t * 1.5), ox: 0.5, oy: 0.95});
  g.style.transform = `translate(${x - 180}px,${y - 180}px) scale(${0.8 + 0.35 * pu})`; g.style.opacity = 0.45 + 0.5 * pu;
  m.set(t, 2.0); dip.set(t);
}
"""

# 3A: fixed rate (straight tosca line) turns into floating (moving gold wave)
B['s05'] = """
el('div', 'light');
const sv = svgFull();
sv.innerHTML = '<path id="fx" d="M90 690 L540 690" stroke="#00A39D" stroke-width="16" stroke-linecap="round" fill="none"/>'
 + '<path id="fl" stroke="#F7A81B" stroke-width="16" stroke-linecap="round" fill="none" filter="drop-shadow(0 0 10px rgba(247,168,27,.6))"/>'
 + '<circle id="dot" r="16" fill="#F7A81B"/>';
const fx = sv.querySelector('#fx'), fl = sv.querySelector('#fl'), dot = sv.querySelector('#dot');
const env = TG.shot('media/shots/2B.jpg', 3072, 1014, {x: 150, y: 900, w: 780, h: 600, r: 44}, {card: true});
const a = TG.main('fixed rate', {top: 520, size: 76, kind: 'teal', italic: true, left: 96});
const b = TG.main('floating', {top: 470, size: 76, kind: 'gold', italic: true, left: 600});
const dip = TG.dip();
function wave(ph, k, amp) {
  let d = 'M540 690';
  for (let x = 540; x <= 1000 * k + 540 * (1 - k); x += 8) d += ` L${x} ${690 - amp * Math.sin((x - 540) / 46 + ph) * Math.min(1, (x - 540) / 60)}`;
  return d;
}
function render(t) {
  const L = 450, p1 = seg(t, 0.1, 0.9, 'power2.inOut');
  fx.setAttribute('stroke-dasharray', `${L * p1} ${L}`);
  const p2 = seg(t, 1.6, 1.0, 'power2.inOut');
  fl.setAttribute('d', wave(t * 3, Math.max(0.001, p2), 70));
  fl.style.opacity = p2 > 0 ? 1 : 0;
  const ex = 540 + 460 * p2;
  dot.setAttribute('cx', p2 > 0 ? ex : 90 + L * p1); dot.setAttribute('cy', p2 > 0 ? 690 - 70 * Math.sin((ex - 540) / 46 + t * 3) * Math.min(1, (ex - 540) / 60) : 690);
  const pan = 30 - 60 * seg(t, 0, 6, 'sine.inOut');
  sv.style.transform = `translateX(${pan}px)`;
  env.view(0.5, 0.64, 1.25);
  env.fr.style.transform = `translateX(${pan * 0.5}px) rotate(${2.2 * Math.sin(t * 6) * seg(t, 2.2, 0.5)}deg) translateY(${-10 * Math.abs(Math.sin(t * 3)) * seg(t, 2.2, 0.5)}px)`;
  a.set(t, 0.9); b.set(t, 2.2); dip.set(t);
}
"""

# 3B: coins fly from the savings envelope to the instalment envelope; cooler colour
B['s06'] = """
TG.backdrop('media/shots/3B.jpg');
const sh = TG.shot('media/plate/3B.jpg', 3072, 1044, BAND, {card: true});
const small = sh.layer('media/cut/3Bs.png'), big = sh.layer('media/cut/3Bb.png');
const cool = el('div', ''); Object.assign(cool.style, {left: BAND.x + 'px', top: BAND.y + 'px', width: BAND.w + 'px', height: BAND.h + 'px', borderRadius: '48px', background: '#5D86B8', mixBlendMode: 'multiply', zIndex: 25});
const coins = [0, 1, 2, 3].map(() => { const c = el('div', ''); Object.assign(c.style, {width: '70px', height: '70px', borderRadius: '50%', zIndex: 26,
  background: 'radial-gradient(circle at 35% 30%,#FFF0A8,#F7A81B 60%,#D48A00)', boxShadow: '0 0 18px rgba(255,200,80,.8)'}); return c; });
const m = TG.main('<i>Floating</i> = cicilan<br>bisa berubah', {top: 206, size: 84});
const dip = TG.dip();
function render(t) {
  sh.view(0.32 + 0.3 * seg(t, 0.2, 5.4, 'sine.inOut'), 0.55, 1.08);
  cool.style.opacity = 0.22 * seg(t, 0.5, 3);
  const dfl = seg(t, 0.9, 3.5, 'power1.inOut');
  small.set({s: 1 - 0.22 * dfl + 0.02 * Math.sin(t * 9) * (1 - dfl), ox: 0.27, oy: 0.95});
  big.set({s: 1 + 0.08 * dfl + 0.02 * Math.sin(t * 4), ox: 0.65, oy: 0.95});
  const [x0, y0] = sh.at(0.275, 0.62), [x1, y1] = sh.at(0.6, 0.38);
  coins.forEach((c, i) => {
    const u = ((t - 0.8 - i * 0.45) % 1.8) / 1.0;
    const on = t > 0.8 + i * 0.45 && u <= 1;
    const x = x0 + (x1 - x0) * u, y = y0 + (y1 - y0) * u - 260 * Math.sin(Math.PI * u);
    c.style.opacity = on ? 1 : 0; c.style.transform = `translate(${x - 35}px,${y - 35}px) scale(${1 - 0.3 * u}) rotateY(${u * 540}deg)`;
  });
  m.set(t, 2.0); dip.set(t);
}
"""

# 3C: woman in hijab, a bit worried
B['s07'] = """
TG.backdrop('media/shots/3C.jpg');
const sh = TG.shot('media/plate/3C.jpg', 1562, 992, BAND, {card: true});
const wo = sh.layer('media/cut/3C.png');
const qs = [0, 1, 2].map(() => { const q = el('div', '', null, '?'); Object.assign(q.style, {fontWeight: 800, fontSize: '90px', color: '#FFD66B', zIndex: 30,
  WebkitTextStroke: '6px #0B4F4C', paintOrder: 'stroke fill', left: 0, top: 0}); return q; });
const dip = TG.dip();
function render(t) {
  sh.view(0.3, 0.42, 1 + 0.12 * seg(t, 0, 4, 'sine.inOut'));
  wo.set({r: 1.6 * Math.sin(t * 1.7), dy: -4 * Math.sin(t * 3.4), ox: 0.25, oy: 1.0});
  const [hx, hy] = sh.at(0.42, 0.12);
  qs.forEach((q, i) => { const u = ((t - i * 0.9) % 2.4) / 2.4; const on = t > i * 0.9;
    q.style.opacity = on ? Math.sin(Math.PI * u) : 0; q.style.transform = `translate(${hx + i * 70 + 20 * Math.sin(u * 5)}px,${hy - 220 * u}px) rotate(${(i - 1) * 14}deg) scale(${0.6 + 0.5 * u})`; });
  dip.set(t);
}
"""

# 3D: little house at golden hour, the warmest glow
B['s08'] = """
TG.backdrop('media/shots/3D.jpg');
const sh = TG.shot('media/shots/3D.jpg', 1498, 992, BAND, {card: true});
const warm = el('div', ''); Object.assign(warm.style, {left: BAND.x + 'px', top: BAND.y + 'px', width: BAND.w + 'px', height: BAND.h + 'px', borderRadius: '48px',
  background: 'radial-gradient(600px 500px at 50% 60%,rgba(255,200,90,.55),transparent 70%)', mixBlendMode: 'screen', zIndex: 25});
const sp = TG.sparkles(6, {x: 120, y: 520, w: 840, h: 700}, 5);
const rays = el('div', ''); Object.assign(rays.style, {left: '-420px', top: '120px', width: '1300px', height: '1300px', borderRadius: '50%', zIndex: 26, mixBlendMode: 'screen',
  background: 'repeating-conic-gradient(from 0deg,rgba(255,220,140,.32) 0deg 7deg,transparent 7deg 20deg)', WebkitMaskImage: 'radial-gradient(circle,#000 10%,transparent 62%)'});
const birds = [0, 1, 2].map(() => { const b = el('div', ''); b.innerHTML = '<svg width="60" height="30" viewBox="0 0 60 30"><path d="M2 18 Q16 2 30 16 Q44 2 58 18" stroke="#5B3A2A" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'; Object.assign(b.style, {left: 0, top: 0, zIndex: 27}); return b; });
const m = TG.main('Rumah itu tempat pulang,<br>bukan sumber cemas <span class="emo">🤍</span>', {top: 214, size: 70, kind: 'warm'});
const dip = TG.dip();
function render(t) {
  sh.view(0.55, 0.52, 1 + 0.12 * seg(t, 0, 4, 'sine.inOut'));
  warm.style.opacity = 0.3 + 0.7 * seg(t, 0.2, 2.5);
  rays.style.transform = `rotate(${t * 6}deg)`; rays.style.opacity = 0.6 + 0.4 * seg(t, 0.2, 2);
  birds.forEach((b, i) => { const u = t / 4; b.style.transform = `translate(${120 + 700 * u + i * 70}px,${600 - 120 * u + 30 * i + 10 * Math.sin(t * 6 + i)}px) scaleY(${0.6 + 0.4 * Math.abs(Math.sin(t * 9 + i))}) scale(${0.7 - 0.12 * i})`; });
  sp.set(t, seg(t, 0.6, 1)); m.set(t, 0.9); dip.set(t);
}
"""

# 4A: wave turns straight, the golden padlock locks the envelope
B['s09'] = """
el('div', 'light');
const before = TG.shot('media/shots/2B.jpg', 3072, 1014, {x: 90, y: 720, w: 900, h: 760, r: 44}, {card: true});
const after = TG.shot('media/shots/4A.jpg', 1520, 1044, {x: 90, y: 720, w: 900, h: 760, r: 44}, {card: true});
const sv = svgFull();
sv.innerHTML = '<path id="ln" stroke-width="16" stroke-linecap="round" fill="none"/><line id="x" x1="560" y1="535" x2="560" y2="535" stroke="#E0533D" stroke-width="10" stroke-linecap="round"/>';
const ln = sv.querySelector('#ln'), xs = sv.querySelector('#x');
const fl = TG.main('floating', {top: 470, size: 70, kind: 'gold', italic: true});
const m = TG.main('Cicilan tetap<br>sampai lunas <span class="emo">🔒</span>', {top: 206, size: 88});
const sp = TG.sparkles(9, {x: 90, y: 700, w: 900, h: 800}, 7);
const burst = el('div', 'glow'); Object.assign(burst.style, {width: '200px', height: '200px', border: '14px solid #FFD66B', boxShadow: '0 0 40px rgba(255,214,107,.9)', zIndex: 32});
const dip = TG.dip();
const LOCK = __L__;
function render(t) {
  const flat = seg(t, 1.9, 0.9, 'power2.inOut');
  let d = '';
  for (let x = 110; x <= 970; x += 8) d += (d ? ' L' : 'M') + `${x} ${660 - (1 - flat) * 55 * Math.sin((x - 110) / 50 + t * 3)}`;
  ln.setAttribute('d', d);
  ln.setAttribute('stroke', flat > 0.5 ? '#00A39D' : '#F7A81B');
  ln.style.opacity = 1 - seg(t, LOCK + 0.6, 0.4);
  const st = seg(t, 1.5, 0.4);
  xs.setAttribute('x1', 360); xs.setAttribute('x2', 360 + 360 * st); xs.style.opacity = st > 0 ? 1 - seg(t, 2.3, 0.3) : 0;
  fl.set(t, 0.3); fl.hide(t, 2.2);
  before.view(0.5, 0.62, 1.3 + 0.05 * t);
  const k = seg(t, LOCK, 0.45, 'back.out(2.4)');
  after.view(0.5, 0.55, 1.05);
  after.fr.style.opacity = clamp((t - LOCK) / 0.2, 0, 1);
  after.fr.style.transform = `scale(${0.9 + 0.1 * k})`;
  sp.set(t, seg(t, LOCK, 0.5));
  const bu = clamp((t - LOCK - 0.05) / 0.7, 0, 1), [bx, by] = after.at(0.5, 0.66);
  burst.style.opacity = bu > 0 && bu < 1 ? 1 - bu : 0; burst.style.transform = `translate(${bx - 100}px,${by - 100}px) scale(${0.3 + 3.2 * bu})`;
  if (t > LOCK + 0.5) after.fr.style.transform = `translateY(${-6 * Math.sin((t - LOCK) * 3)}px)`;
  m.set(t, LOCK + 0.1, 2, 1.4); dip.set(t);
}
"""

# 4B: three icons, the formula appears part by part
B['s10'] = """
el('div', 'light');
const IC = [['media/shots/ic1.jpg', 'Sisa pokok'], ['media/shots/ic2.jpg', 'Margin'], ['media/shots/ic3.jpg', 'Sisa tenor']];
const T = [__A__, __B__, __C__];
const icons = IC.map((c, i) => { const im = el('img', ''); im.src = c[0]; Object.assign(im.style, {width: '300px', left: 60 + i * 330 + 'px', top: '300px', mixBlendMode: 'multiply'});
  const l = el('div', 'lab', null, c[1]); Object.assign(l.style, {left: 60 + i * 330 + 'px', right: 'auto', width: '300px', top: '700px'}); return [im, l]; });
const f1 = TG.main('(Sisa pokok', {top: 840, size: 88}), f2 = TG.main('+ margin)', {top: 960, size: 88}), f3 = TG.main('÷ sisa tenor', {top: 1080, size: 88});
const dip = TG.dip();
function render(t) {
  icons.forEach(([im, l], i) => {
    const p = seg(t, 0.2 + i * 0.4, 0.5, 'back.out(2)');
    const hit = Math.max(0, 1 - Math.abs(t - T[i] - 0.15) / 0.35);
    im.style.opacity = clamp((t - 0.2 - i * 0.4) / 0.15, 0, 1);
    im.style.transform = `translateY(${120 * (1 - p) - 12 * Math.sin(t * 2.2 + i * 1.3)}px) rotate(${3 * Math.sin(t * 1.6 + i)}deg) scale(${1 + 0.12 * hit})`;
    l.style.opacity = im.style.opacity;
    l.style.color = t > T[i] ? '#E08A00' : '#0B5F5B';
  });
  f1.set(t, T[0]); f2.set(t, T[1]); f3.set(t, T[2]); dip.set(t);
}
"""

# 4C: "Hasil Simulasi" card, number blurred, slow rotation + push-in
B['s11'] = """
el('div', 'light');
const h = el('div', 'pill', null, 'HASIL SIMULASI'); h.style.top = '520px';
const im = el('img', ''); im.src = 'media/shots/4C.jpg'; Object.assign(im.style, {width: '980px', left: '50px', top: '660px', mixBlendMode: 'multiply', transformOrigin: '50% 50%'});
const sv = svgFull();
sv.innerHTML = '<path id="ln" d="M150 1170 L930 1170" stroke="#00A39D" stroke-width="12" stroke-linecap="round" fill="none"/>';
const ln = sv.querySelector('#ln');
const n = TG.note('Ilustrasi sederhana. Hasil simulasi bersifat estimasi.', 1290);
const sp = TG.sparkles(5, {x: 700, y: 600, w: 320, h: 300}, 11);
const shim = el('div', ''); Object.assign(shim.style, {left: '50px', top: '660px', width: '980px', height: '430px', zIndex: 22, mixBlendMode: 'screen', pointerEvents: 'none',
  background: 'linear-gradient(105deg,transparent 40%,rgba(255,255,255,.85) 50%,transparent 60%)', backgroundSize: '300% 100%', WebkitMaskImage: 'url(media/shots/4C.jpg)'});
const dip = TG.dip();
function render(t) {
  const p = seg(t, 0, 5, 'sine.inOut');
  im.style.transform = `rotate(${-7 + 5 * p}deg) scale(${0.9 + 0.1 * p}) translateY(${-10 * Math.sin(t * 2)}px)`;
  shim.style.transform = im.style.transform; shim.style.backgroundPosition = `${150 - 200 * ((t * 0.55) % 1)}% 0`;
  ln.setAttribute('stroke-dasharray', `${780 * seg(t, 0.4, 1.2, 'power2.inOut')} 800`);
  h.style.opacity = clamp(t / 0.3, 0, 1);
  n.set(t, 0.8); sp.set(t); dip.set(t);
}
"""

# 5A: the winding path, dots light up one by one
B['s12'] = """
TG.backdrop('media/shots/5A.jpg');
const sh = TG.shot('media/plate/5A.jpg', 3072, 918, BAND, {card: true});
const cp = sh.layer('media/cut/5A.png');
const D = [[0.295, 0.74, 'Konsultasi gratis'], [0.446, 0.64, 'Kirim 6 info'], [0.493, 0.34, 'Lengkapi data'], [0.627, 0.27, 'Analisis bank'], [0.742, 0.53, 'Akad']];
const T = [__A__, __B__, __C__, __D__, __E__];
const rings = D.map(() => { const g = el('div', 'glow'); Object.assign(g.style, {width: '230px', height: '150px', background: 'radial-gradient(ellipse,rgba(0,220,205,.85),rgba(0,194,184,.35) 45%,transparent 70%)', mixBlendMode: 'screen'}); return g; });
const chips = D.map((d) => TG.chip(d[2], 'big'));
const pill = el('div', 'pill', null, 'Jalur take over');
const dip = TG.dip();
function render(t) {
  let cx = 0.2;
  T.forEach((ti, i) => { const prev = i ? D[i - 1][0] : 0.2; cx += (D[i][0] - prev) * seg(t, ti - 0.55, 0.6, 'power2.inOut'); });
  cx += (0.8 - D[4][0]) * seg(t, T[4] + 0.9, 1.2, 'power2.inOut');
  sh.view(cx, 0.5, 1.0);
  cp.set({dy: -9 * Math.abs(Math.sin(t * 5.5)), r: 1.2 * Math.sin(t * 5.5), ox: 0.17, oy: 0.8});
  D.forEach((d, i) => {
    const [x, y] = sh.at(d[0], d[1]);
    const on = t >= T[i], k = seg(t, T[i], 0.4, 'back.out(2)');
    rings[i].style.opacity = on ? 0.9 * k : 0; rings[i].style.transform = `translate(${x - 115}px,${y - 75}px) scale(${0.6 + 0.4 * k})`;
    chips[i].set(t, T[i] - 0.05, x, y - 140, on);
    if (x < 150 || x > 930) chips[i].c.style.opacity = 0;
  });
  pill.style.opacity = clamp((t - 0.2) / 0.3, 0, 1);
  dip.set(t);
}
"""

# 5B: the couple arrives at the house, golden confetti
B['s13'] = """
TG.backdrop('media/shots/5B.jpg');
const sh = TG.shot('media/plate/5B.jpg', 3072, 1116, BAND, {card: true});
const cp = sh.layer('media/cut/5B.png');
const cf = TG.confetti(46, 4);
const m = TG.main('Mulai cicilan<br>tetap <span class="emo">✅</span>', {top: 206, size: 88});
const dip = TG.dip();
function render(t) {
  sh.view(0.3 + 0.12 * seg(t, 0, 6, 'sine.inOut'), 0.45, 1.0 + 0.08 * seg(t, 0, 6, 'sine.inOut'));
  cp.set({dy: -20 * Math.abs(Math.sin(t * 3.6)) * (0.5 + 0.5 * seg(t, 1.8, 0.5)), r: 1.2 * Math.sin(t * 3.6), ox: 0.3, oy: 1.0});
  cf.set(t, 0.2); m.set(t, 2.0); dip.set(t);
}
"""

# 6A+6B: avatar frames (a man, a woman in hijab, an older man) + one empty golden frame
B['s14'] = """
el('div', 'light');
const pill = el('div', 'pill', null, 'Cerita nasabah'); pill.style.top = '300px';
const A = [['media/shots/av1.jpg', 300, 760], ['media/shots/av2.jpg', 780, 760], ['media/shots/av3.jpg', 300, 1250], ['media/shots/av4.jpg', 780, 1250]];
const grid = el('div', ''); Object.assign(grid.style, {inset: 0, transformOrigin: '540px 1000px'});
const av = A.map((a, i) => { const im = el('img', '', grid); im.src = a[0]; Object.assign(im.style, {position: 'absolute', width: '430px', left: a[1] - 215 + 'px', top: a[2] - 220 + 'px', mixBlendMode: 'multiply'}); return im; });
const tag = el('div', 'lab', grid, 'Pak F.'); Object.assign(tag.style, {position: 'absolute', left: '150px', right: 'auto', width: '300px', top: '1000px'});
const g = el('div', 'glow', grid); Object.assign(g.style, {position: 'absolute', width: '520px', height: '520px', left: '520px', top: '990px', background: 'radial-gradient(circle,rgba(255,214,107,.6),transparent 65%)'});
const dip = TG.dip();
function render(t) {
  grid.style.transform = `translateX(${20 - 40 * seg(t, 0, 10, 'sine.inOut')}px) scale(${1 + 0.04 * seg(t, 0, 10, 'sine.inOut')})`;
  av.forEach((im, i) => { const p = seg(t, 0.3 + i * 0.55, 0.55, 'back.out(1.8)'); im.style.opacity = clamp((t - 0.3 - i * 0.55) / 0.15, 0, 1); im.style.transform = `translateY(${140 * (1 - p) - 10 * Math.sin(t * 2 + i * 1.4)}px) rotate(${2 * Math.sin(t * 1.5 + i)}deg)`; });
  tag.style.opacity = clamp((t - 1.0) / 0.3, 0, 1);
  const pu = 0.5 + 0.5 * Math.sin(t * 3);
  g.style.opacity = t > 2.0 ? 0.5 + 0.5 * pu : 0; g.style.transform = `scale(${0.85 + 0.2 * pu})`;
  pill.style.opacity = clamp((t - 0.1) / 0.3, 0, 1);
  dip.set(t);
}
"""

# 6C: the empty golden frame, "Selanjutnya kamu?"
B['s15'] = """
el('div', 'light');
const g = el('div', 'glow'); Object.assign(g.style, {width: '1000px', height: '1000px', left: '40px', top: '470px', background: 'radial-gradient(circle,rgba(255,214,107,.7),transparent 62%)'});
const im = el('img', ''); im.src = 'media/shots/ring.jpg'; Object.assign(im.style, {width: '1040px', left: '20px', top: '560px', mixBlendMode: 'multiply', transformOrigin: '50% 52%'});
const m = TG.main('Selanjutnya<br>kamu?', {top: 860, size: 96});
const sp = TG.sparkles(8, {x: 100, y: 500, w: 880, h: 900}, 13);
const dip = TG.dip();
function render(t) {
  const pu = 0.5 + 0.5 * Math.sin(t * 4);
  im.style.transform = `scale(${1 + 0.06 * seg(t, 0, 3, 'sine.inOut')})`;
  g.style.opacity = 0.5 + 0.5 * pu; g.style.transform = `scale(${0.9 + 0.15 * pu})`;
  m.set(t, 0.5);
  if (t > 0.9) m.w.style.transform = `scale(${1 + 0.03 * Math.sin((t - 0.9) * 5)})`;
  m.w.querySelector('.fill').style.filter = `drop-shadow(0 0 ${10 + 14 * pu}px rgba(255,200,80,.8)) drop-shadow(0 0 ${26 + 20 * pu}px rgba(247,168,27,.5))`;
  sp.set(t); dip.set(t);
}
"""

# 7A: couple on the porch at dusk, dolly-in
B['s16'] = """
const sh = TG.shot('media/plate/7A.jpg', 1530, 2048, {x:0, y:0, w:1080, h:1920});
const cp = sh.layer('media/cut/7A.png');
const sp = TG.sparkles(5, {x: 600, y: 200, w: 420, h: 500}, 17);
const steam = [[0.26, 0.315], [0.6, 0.4]].flatMap((c) => [0, 1, 2].map((i) => { const w = el('div', ''); Object.assign(w.style, {width: '46px', height: '110px', borderRadius: '50%', zIndex: 30,
  background: 'radial-gradient(ellipse,rgba(255,255,255,.75),transparent 70%)', filter: 'blur(6px)'}); return {w, c, i}; }));
const dip = TG.dip();
function render(t) {
  sh.view(0.5, 0.42, 1 + 0.1 * seg(t, 0, 7, 'sine.inOut'));
  cp.set({r: 0.7 * Math.sin(t * 1.3), dy: -5 * Math.sin(t * 2.2), s: 1 + 0.006 * Math.sin(t * 2.2), ox: 0.5, oy: 0.74});
  steam.forEach(({w, c, i}) => { const [x, y] = sh.at(c[0], c[1]); const u = ((t + i * 0.7) % 2.1) / 2.1;
    w.style.opacity = 0.8 * Math.sin(Math.PI * u); w.style.transform = `translate(${x - 23 + 18 * Math.sin(u * 7 + i)}px,${y - 110 - 170 * u}px) scale(${0.6 + 0.8 * u})`; });
  sp.set(t, 0.7); dip.set(t);
}
"""

# 7B: end card
B['s17'] = """
const sh = TG.shot('media/shots/7B.jpg', 1530, 2048, {x:0, y:0, w:1080, h:1920});
const rays = el('div', ''); Object.assign(rays.style, {left: '420px', top: '-640px', width: '1300px', height: '1300px', borderRadius: '50%', zIndex: 5, mixBlendMode: 'screen',
  background: 'repeating-conic-gradient(from 0deg,rgba(255,236,170,.4) 0deg 6deg,transparent 6deg 18deg)', WebkitMaskImage: 'radial-gradient(circle,#000 8%,transparent 60%)'});
const brand = el('div', ''); brand.innerHTML = '<svg width="62" height="56" viewBox="0 0 34 30"><path d="M2 14 17 2l15 12z" fill="#00A39D"/><rect x="7" y="13" width="20" height="15" rx="2" fill="#F7A81B"/><rect x="14" y="18" width="6" height="10" fill="#0B4F4C"/></svg><span>Pulang ke Rumah</span>';
Object.assign(brand.style, {left: 0, right: 0, top: '206px', display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '18px', fontWeight: 800, fontSize: '46px', color: '#0B4F4C', zIndex: 40});
const m = TG.main('Simulasi<br>GRATIS', {top: 310, size: 96});
const rib = el('div', ''); rib.innerHTML = '<svg width="70" height="70" viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.7 14.9L2 22l5.2-1.3A10 10 0 1 0 12 2z" fill="#25C36A"/><path d="M8.6 7.4c.3-.6.6-.6.9-.6h.7c.2 0 .5 0 .7.6l.9 2.1c.1.3 0 .5-.1.7l-.6.7c-.2.2-.2.4 0 .7.6 1 1.6 2 2.7 2.6.3.2.5.1.7-.1l.7-.9c.2-.2.4-.3.7-.2l2.1 1c.3.1.4.3.4.5 0 .6-.3 1.7-1.6 2.1-1.2.4-3.4-.2-5.6-2.3-2.1-2-3-4-2.9-5.2.1-.7.5-1.3.7-1.7z" fill="#fff"/></svg><span>WA: +62 852-1206-3120</span>';
Object.assign(rib.style, {left: '50px', right: '50px', top: '580px', height: '132px', borderRadius: '66px', background: 'linear-gradient(180deg,#0BB3AC,#00857F)', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '18px',
  fontWeight: 800, fontSize: '58px', color: '#fff', textShadow: '0 0 14px rgba(255,214,107,.55)', boxShadow: '0 22px 40px -16px rgba(0,100,95,.7)', zIndex: 40});
const dm = el('div', '', null, 'DM<br>@pulangkerumahid');
Object.assign(dm.style, {left: '64px', top: '830px', width: '560px', fontWeight: 700, fontSize: '52px', lineHeight: 1.15, color: '#00857F', zIndex: 40});
const scan = el('div', '', null, 'Scan QR untuk<br>chat langsung →');
Object.assign(scan.style, {left: '64px', top: '1000px', width: '560px', fontWeight: 600, fontSize: '34px', lineHeight: 1.3, color: '#0B5F5B', zIndex: 40});
const qr = el('div', ''); qr.innerHTML = '<img src="media/qr-wa.png" style="width:100%;display:block">';
Object.assign(qr.style, {left: '666px', top: '800px', width: '350px', padding: '18px', background: '#fff', borderRadius: '30px', boxShadow: '0 20px 40px -16px rgba(11,79,76,.5)', zIndex: 40});
const fine = TG.note('Hasil simulasi bersifat estimasi. Cicilan tetap berlaku pada akad murabahah. Persetujuan, batas usia &amp; tenor mengikuti ketentuan bank.', 1210);
fine.n.style.fontSize = '28px'; fine.n.style.color = '#3F5557';
const dip = TG.dip({noOut: true});
function render(t) {
  sh.view(0.5, 0.5, 1.0 + 0.04 * seg(t, 0, 5));
  rays.style.transform = `rotate(${t * 8}deg)`;
  brand.style.opacity = clamp((t - 0.1) / 0.3, 0, 1);
  m.set(t, 0.3, 4, 1.1);
  [rib, dm, scan, qr].forEach((e, i) => { const p = seg(t, 0.7 + i * 0.2, 0.45, 'back.out(1.8)'); e.style.opacity = clamp((t - 0.7 - i * 0.2) / 0.15, 0, 1); e.style.transform = `translateY(${50 * (1 - p)}px)`; });
  fine.set(t, 1.6); dip.set(t);
}
"""

DEF = {'s03': {'A': 0.8, 'B': 1.85, 'C': 3.0, 'D': 4.6}, 's09': {'L': 4.1}, 's10': {'A': 1.7, 'B': 3.35, 'C': 5.4},
       's12': {'A': 3.35, 'B': 4.45, 'C': 6.3, 'D': 7.2, 'E': 8.8}}

for sid, body in B.items():
    for k, v in DEF.get(sid, {}).items():
        body = body.replace(f'__{k}__', str(round(cue(sid, k, v), 2)))
    d = os.path.join(HERE, sid)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(HEAD.replace('__DUR__', str(DUR[sid])) + body + TAIL)
print('wrote', len(B), 'scenes')
