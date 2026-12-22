// COVER: big title, five checked tiles, Sari cheering beside the house.
const pill = document.createElement('div');
pill.style.cssText = 'position:absolute;left:60px;top:315px;z-index:21;font-weight:800;font-size:44px;color:#fff;background:#00A39D;padding:10px 30px;border-radius:40px;letter-spacing:.04em;box-shadow:0 10px 24px rgba(11,79,76,.2)';
pill.textContent = 'CHECKLIST KPR SYARIAH';
stage.appendChild(pill);
const big = document.createElement('div');
big.className = 'hl';
big.style.cssText = 'left:56px;right:40px;top:400px;font-size:122px;line-height:.98;letter-spacing:-.02em';
big.innerHTML = '<span class="w g" style="font-size:200px;line-height:.9">5 HAL</span><br>sebelum<br><span class="w tl">take over</span><br>KPR';
stage.appendChild(big);
const sub = TO.chip(stage, 'Cek dulu, biar <b>nggak salah langkah!</b>', 'left:60px;top:1000px;font-size:42px;border-color:#F7A81B;border-width:5px;padding:14px 34px');
const CL = TO.checklist(L, L, 765, 1230, 92, 12);
const H = TO.house(stage, 6);
const CF = TO.confetti(F, 40, 9);
function render(t) {
  base(0);
  SA.set({ t: 1.3, pose: 'both', x: 250, y: 1760, h: 640, talk: true });
  sub.set(9, 0);
  CL.set(9, { checks: [-1, -1, -1, -1, -1], glowAll: 0.5 });
  H.set(780, 1450, 0.85, -4);
  CF.set(0.9);
}
window.__timelines["main"] = S.play(render, { loop: false });
