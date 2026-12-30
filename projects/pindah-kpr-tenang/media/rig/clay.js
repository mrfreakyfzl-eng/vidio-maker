// clay.js: "Pindah KPR" rig. Soft 2.5D clay objects drawn as SVG (rounded shapes, soft gradients,
// a thin white highlight along the top edge, a soft shadow under), plus the page system
// (background, fixed handle, kicker, title, big shining text, wipes). Needs studio.js.
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const C = { teal: '#00A39D', tealD: '#0B7F7A', tealL: '#BFE8E3', gold: '#F7A81B', goldL: '#FFCF5A', ink: '#10292A', red: '#D2554A', cream: '#FFF8EA', green: '#2FB566' };
  let uid = 0;
  const nid = p => p + (++uid);
  function el(tag, a, parent, html) { const e = document.createElementNS(NS, tag); for (const k in a || {}) e.setAttribute(k, a[k]); if (html) e.innerHTML = html; if (parent) parent.appendChild(e); return e; }
  const g = (p, a) => el('g', a, p);
  const tf = (e, x, y, r, s, sy) => e.setAttribute('transform', `translate(${x || 0},${y || 0}) rotate(${r || 0}) scale(${s == null ? 1 : s},${sy == null ? (s == null ? 1 : s) : sy})`);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const seg = (t, a, d, e) => STUDIO.seg(t, a, d, e);
  const mix = (a, b, p) => a + (b - a) * p;

  // ---------------------------------------------------------------- svg layer with shared gradients
  function layer(root, z, parent) {
    const s = el('svg', { width: 1080, height: 1920, viewBox: '0 0 1080 1920' });
    s.style.cssText = `position:absolute;left:0;top:0;z-index:${z || 0};overflow:visible`;
    (parent || root).appendChild(s);
    const d = el('defs', {}, s); s.u = {};
    const lin = (k, stops, x2, y2) => { const id = s.u[k] = nid(k); const lg = el('linearGradient', { id, x1: 0, y1: 0, x2: x2 == null ? 0 : x2, y2: y2 == null ? 1 : y2 }, d);
      stops.forEach(([o, c, op]) => el('stop', { offset: o, 'stop-color': c, 'stop-opacity': op == null ? 1 : op }, lg)); };
    const rad = (k, stops) => { const id = s.u[k] = nid(k); const lg = el('radialGradient', { id, cx: 0.5, cy: 0.5, r: 0.5 }, d);
      stops.forEach(([o, c, op]) => el('stop', { offset: o, 'stop-color': c, 'stop-opacity': op == null ? 1 : op }, lg)); };
    lin('gold', [[0, '#FFE49A'], [0.45, '#F9B52E'], [1, '#D98A0B']]);
    lin('goldSide', [[0, '#D08A10'], [1, '#A86A05']]);
    lin('teal', [[0, '#4FD3C9'], [0.5, '#00A39D'], [1, '#0B7F7A']]);
    lin('tealSide', [[0, '#0B7F7A'], [1, '#08605C']]);
    lin('cream', [[0, '#FFFFFF'], [1, '#F6E8CC']]);
    lin('white', [[0, '#FFFFFF'], [1, '#EEF6F4']]);
    lin('grey', [[0, '#E9EEEE'], [1, '#B8C4C4']]);
    lin('red', [[0, '#F08C80'], [0.5, '#D2554A'], [1, '#A9382F']]);
    lin('green', [[0, '#7BE3A3'], [1, '#22A05A']]);
    lin('paper', [[0, '#FFFFFF'], [1, '#F2F5F4']]);
    lin('skyline', [[0, '#00A39D'], [1, '#4FD3C9']], 1, 0);
    rad('glow', [[0, '#FFF6C8', 0.95], [0.5, '#FFE08A', 0.35], [1, '#FFE08A', 0]]);
    rad('glowT', [[0, '#CFFAF5', 0.9], [0.55, '#7EE0D6', 0.3], [1, '#7EE0D6', 0]]);
    rad('shadow', [[0, '#0B4F4C', 0.3], [1, '#0B4F4C', 0]]);
    const f = el('filter', { id: (s.u.sh = nid('sh')), x: '-40%', y: '-40%', width: '180%', height: '190%' }, d);
    el('feDropShadow', { dx: 0, dy: 18, stdDeviation: 16, 'flood-color': '#0B4F4C', 'flood-opacity': 0.18 }, f);
    const f2 = el('filter', { id: (s.u.blur = nid('bl')), x: '-50%', y: '-50%', width: '200%', height: '200%' }, d);
    el('feGaussianBlur', { stdDeviation: 14 }, f2);
    s.url = k => `url(#${s.u[k]})`;
    return s;
  }
  // soft contact shadow under an object
  const shadow = (p, s, w, y) => el('ellipse', { cx: 0, cy: y || 0, rx: w, ry: w * 0.16, fill: s.url('shadow') }, p);
  // clay rounded box: face gradient + darker side below + thin white top highlight
  function box(p, s, w, h, r, face, side, o) {
    o = o || {}; const G = g(p);
    if (side) el('rect', { x: -w / 2, y: -h / 2 + 12, width: w, height: h, rx: r, fill: s.url(side) }, G);
    el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: r, fill: o.fill || s.url(face) }, G);
    el('path', { d: `M ${-w / 2 + r},${-h / 2 + 5} H ${w / 2 - r}`, stroke: '#fff', 'stroke-width': 5, 'stroke-linecap': 'round', opacity: o.hi == null ? 0.75 : o.hi }, G);
    return G;
  }
  // flat-facing coin
  function coin(p, s, r) {
    const G = g(p); r = r || 40;
    el('circle', { cy: r * 0.16, r, fill: s.url('goldSide') }, G);
    el('circle', { r, fill: s.url('gold') }, G);
    el('circle', { r: r * 0.72, fill: 'none', stroke: '#FFE9A8', 'stroke-width': r * 0.1 }, G);
    el('path', { d: `M ${-r * 0.32},${r * 0.26} V ${-r * 0.02} L 0,${-r * 0.34} L ${r * 0.32},${-r * 0.02} V ${r * 0.26} Z`, fill: '#FFF4D6' }, G);
    el('path', { d: `M ${-r * 0.55},${-r * 0.55} A ${r * 0.8} ${r * 0.8} 0 0 1 ${r * 0.3},${-r * 0.78}`, stroke: '#fff', 'stroke-width': r * 0.09, fill: 'none', 'stroke-linecap': 'round', opacity: 0.8 }, G);
    return G;
  }
  // a coin seen from the side for stacks
  function disc(p, s, r) {
    const G = g(p); r = r || 60;
    el('rect', { x: -r, y: -r * 0.12, width: r * 2, height: r * 0.34, rx: r * 0.17, fill: s.url('goldSide') }, G);
    el('ellipse', { rx: r, ry: r * 0.36, fill: s.url('gold') }, G);
    el('ellipse', { rx: r * 0.7, ry: r * 0.24, fill: 'none', stroke: '#FFE9A8', 'stroke-width': 4 }, G);
    return G;
  }
  function stack(p, s, n, r) {
    const G = g(p); shadow(G, s, r * 1.3, 18); const ds = [];
    for (let i = 0; i < n; i++) { const d = disc(G, s, r); tf(d, 0, -i * r * 0.3); ds.push(d); }
    return { g: G, ds, set(o) { o = o || {}; ds.forEach((d, i) => { const dx = (o.wob || 0) * Math.sin(i * 0.9 + (o.t || 0) * 9) * (i / n) * 14;
      const show = o.n == null ? 1 : (i < o.n ? 1 : 0); d.setAttribute('opacity', show); tf(d, dx, -i * r * 0.3 - (o.drop && o.drop[i] ? o.drop[i] : 0)); }); } };
  }
  // desk calendar with a big number and a flippable top page
  function calendar(p, s, w, h, num) {
    const G = g(p); shadow(G, s, w * 0.55, h / 2 + 20);
    box(G, s, w, h, 36, 'cream', 'grey');
    const band = el('rect', { x: -w / 2, y: -h / 2, width: w, height: h * 0.26, rx: 36, fill: s.url('teal') }, G);
    el('rect', { x: -w / 2, y: -h / 2 + h * 0.13, width: w, height: h * 0.13, fill: s.url('teal') }, G);
    for (let k = 0; k < 4; k++) { const x = -w * 0.33 + k * w * 0.22; el('rect', { x: x - 10, y: -h / 2 - 34, width: 20, height: 60, rx: 10, fill: '#C9D3D4', stroke: '#9AA7A8', 'stroke-width': 3 }, G); }
    const n = el('text', { y: h * 0.2, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': h * 0.42, fill: C.ink, 'letter-spacing': -4 }, G); n.textContent = num || '25';
    const page = g(G);
    el('rect', { x: -w / 2 + 14, y: -h / 2 + h * 0.26, width: w - 28, height: h * 0.7, rx: 20, fill: '#FFFDF6', stroke: '#EADDC4', 'stroke-width': 3 }, page);
    const pn = el('text', { y: h * 0.2, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': h * 0.42, fill: '#9AA7A8', 'letter-spacing': -4 }, page);
    G.setAttribute('filter', s.url('sh'));
    return { g: G, n, page, pn, flip(f, txt) { page.setAttribute('opacity', f > 0 && f < 1 ? 1 : 0); pn.textContent = txt || '';
      page.setAttribute('transform', `translate(0,${-h / 2 + h * 0.26}) scale(1,${Math.cos(f * Math.PI / 2 + 0.0001)}) rotate(${-f * 8}) translate(0,${h / 2 - h * 0.26})`); } };
  }
  function sheet(p, s) { const G = g(p); el('rect', { x: -60, y: -70, width: 120, height: 140, rx: 14, fill: '#FFFDF6', stroke: '#EADDC4', 'stroke-width': 3 }, G);
    for (let k = 0; k < 3; k++) el('rect', { x: -38, y: -36 + k * 26, width: 76 - k * 14, height: 9, rx: 4.5, fill: '#DCE7E5' }, G); return G; }
  function arrowUp(p, s, k) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    const d = 'M -46,120 V -40 H -96 L 0,-150 L 96,-40 H 46 V 120 Z';
    el('path', { d, fill: '#A9382F', transform: 'translate(10,14)' }, sc);
    el('path', { d, fill: s.url('red'), stroke: '#fff', 'stroke-width': 5, 'stroke-linejoin': 'round', 'stroke-opacity': 0.6 }, sc);
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function arrowDown(p, s, k, col) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    el('path', { d: 'M -30,-80 V 20 H -64 L 0,96 L 64,20 H 30 V -80 Z', fill: s.url(col || 'green'), stroke: '#fff', 'stroke-width': 4, 'stroke-opacity': 0.6, 'stroke-linejoin': 'round' }, sc);
    return G;
  }
  function house(p, s, k) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    shadow(sc, s, 150, 8);
    box(sc, s, 230, 170, 22, 'cream', 'grey').setAttribute('transform', 'translate(0,-85)');
    el('path', { d: 'M -150,-150 L 0,-262 L 150,-150 Q 160,-138 146,-132 H -146 Q -160,-138 -150,-150 Z', fill: s.url('teal') }, sc);
    el('path', { d: 'M -120,-160 L 0,-246 L 60,-202', stroke: '#fff', 'stroke-width': 5, fill: 'none', opacity: 0.6, 'stroke-linecap': 'round' }, sc);
    el('rect', { x: 20, y: -110, width: 60, height: 110, rx: 14, fill: s.url('gold') }, sc);
    const win = el('rect', { x: -84, y: -120, width: 70, height: 60, rx: 12, fill: '#FFE7A6', stroke: '#fff', 'stroke-width': 5 }, sc);
    G.setAttribute('filter', s.url('sh'));
    return { g: G, win };
  }
  function padlock(p, s, k) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    const sh = el('path', { d: 'M -46,0 V -56 A 46 46 0 0 1 46,-56 V 0', fill: 'none', stroke: s.url('grey'), 'stroke-width': 22, 'stroke-linecap': 'round' }, sc);
    box(sc, s, 150, 120, 28, 'gold', 'goldSide').setAttribute('transform', 'translate(0,52)');
    el('circle', { cx: 0, cy: 46, r: 14, fill: '#9C6608' }, sc); el('rect', { x: -6, y: 50, width: 12, height: 30, rx: 6, fill: '#9C6608' }, sc);
    G.setAttribute('filter', s.url('sh'));
    return { g: G, set(c) { sh.setAttribute('transform', `translate(0,${-30 * (1 - c)})`); } };
  }
  // white card with month boxes: set(fill[i] 0..1, lit[i] 0..1)
  function months(p, s, cols, rows, bw, gap, coinR) {
    const W = cols * bw + (cols + 1) * gap, H = rows * bw + (rows + 1) * gap + 70;
    const G = g(p); shadow(G, s, W * 0.5, H / 2 + 24);
    box(G, s, W, H, 32, 'white', 'grey');
    el('rect', { x: -W / 2, y: -H / 2, width: W, height: 62, rx: 32, fill: s.url('teal') }, G); el('rect', { x: -W / 2, y: -H / 2 + 30, width: W, height: 32, fill: s.url('teal') }, G);
    const cells = [];
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const x = -W / 2 + gap + c * (bw + gap) + bw / 2, y = -H / 2 + 70 + gap + r * (bw + gap) + bw / 2;
      const cg = g(G); tf(cg, x, y);
      const bg = el('rect', { x: -bw / 2, y: -bw / 2, width: bw, height: bw, rx: 16, fill: '#EEF5F4', stroke: '#D5E5E2', 'stroke-width': 3 }, cg);
      const cn = coin(cg, s, coinR || bw * 0.3);
      cells.push({ x, y, bg, cn });
    }
    G.setAttribute('filter', s.url('sh'));
    return { g: G, cells, W, H, set(fill, lit) { cells.forEach((c, i) => { const f = fill ? fill[i] || 0 : 0; c.cn.setAttribute('opacity', f > 0 ? 1 : 0); tf(c.cn, 0, 0, 0, Math.max(0.01, f));
      const l = lit ? lit[i] || 0 : 0; c.bg.setAttribute('fill', l > 0.5 ? '#CFF1EC' : '#EEF5F4'); c.bg.setAttribute('stroke', l > 0.5 ? C.teal : '#D5E5E2'); }); } };
  }
  function clipboard(p, s, w, h) {
    const G = g(p); shadow(G, s, w * 0.5, h / 2 + 24);
    box(G, s, w, h, 40, 'teal', 'tealSide');
    el('rect', { x: -w / 2 + 34, y: -h / 2 + 60, width: w - 68, height: h - 94, rx: 22, fill: s.url('paper') }, G);
    box(G, s, 240, 70, 24, 'gold', 'goldSide').setAttribute('transform', `translate(0,${-h / 2 + 18})`);
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function magnifier(p, s, k) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    el('rect', { x: 46, y: 40, width: 34, height: 120, rx: 17, fill: s.url('goldSide'), transform: 'rotate(-40,63,100)' }, sc);
    el('circle', { r: 74, fill: '#DFF6F3', opacity: 0.55 }, sc);
    el('circle', { r: 74, fill: 'none', stroke: s.url('gold'), 'stroke-width': 18 }, sc);
    el('path', { d: 'M -40,-30 A 50 50 0 0 1 -6,-54', stroke: '#fff', 'stroke-width': 9, fill: 'none', 'stroke-linecap': 'round' }, sc);
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function scroll(p, s, k) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    box(sc, s, 200, 64, 32, 'cream', 'grey');
    el('ellipse', { cx: -100, cy: 0, rx: 16, ry: 32, fill: '#EADDC4' }, sc); el('ellipse', { cx: 100, cy: 0, rx: 16, ry: 32, fill: '#F6ECD8' }, sc);
    el('rect', { x: -14, y: -34, width: 28, height: 68, fill: s.url('gold') }, sc);
    el('path', { d: 'M -14,30 L -24,70 L -4,58 L 6,72 L 14,30 Z', fill: s.url('gold') }, sc);
    el('circle', { cx: 0, cy: 0, r: 22, fill: s.url('gold'), stroke: '#fff', 'stroke-width': 4 }, sc);
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function idcard(p, s, k) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    box(sc, s, 170, 110, 16, 'white', 'grey');
    el('rect', { x: -85, y: -55, width: 170, height: 28, rx: 14, fill: s.url('teal') }, sc);
    el('circle', { cx: -44, cy: 12, r: 22, fill: '#BFE8E3' }, sc);
    for (let k2 = 0; k2 < 3; k2++) el('rect', { x: -10, y: -4 + k2 * 18, width: 76 - k2 * 16, height: 9, rx: 4.5, fill: '#D5E2E0' }, sc);
    return G;
  }
  function envelope(p, s, k) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    box(sc, s, 160, 104, 16, 'cream', 'grey');
    el('path', { d: 'M -80,-44 L 0,10 L 80,-44', stroke: '#E2CFA8', 'stroke-width': 6, fill: 'none', 'stroke-linejoin': 'round' }, sc);
    el('circle', { cx: 0, cy: 10, r: 16, fill: s.url('gold') }, sc);
    return G;
  }
  function folder(p, s, col, k) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    el('path', { d: 'M -90,-60 H -30 L -14,-44 H 90 V 64 H -90 Z', fill: col === 'teal' ? '#0B7F7A' : '#9AA7A8' }, sc);
    box(sc, s, 180, 110, 16, col === 'teal' ? 'teal' : 'grey', null).setAttribute('transform', 'translate(0,12)');
    return G;
  }
  function tray(p, s) { const G = g(p); box(G, s, 220, 40, 20, 'teal', 'tealSide'); return G; }
  function check(p, s, r) {
    const G = g(p); r = r || 30;
    el('circle', { r, fill: s.url('green'), stroke: '#fff', 'stroke-width': 5 }, G);
    const m = el('path', { d: `M ${-r * 0.42},0 L ${-r * 0.1},${r * 0.32} L ${r * 0.45},${-r * 0.32}`, stroke: '#fff', 'stroke-width': r * 0.22, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-dasharray': r * 2, 'stroke-dashoffset': 0 }, G);
    return { g: G, set(p2) { m.setAttribute('stroke-dashoffset', r * 2 * (1 - p2)); } };
  }
  function gift(p, s, k) {
    const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    shadow(sc, s, 110, 80);
    box(sc, s, 190, 150, 26, 'gold', 'goldSide').setAttribute('transform', 'translate(0,6)');
    const lid = g(sc); box(lid, s, 216, 52, 20, 'gold', 'goldSide').setAttribute('transform', 'translate(0,-82)');
    el('rect', { x: -18, y: -68, width: 36, height: 150, fill: s.url('teal') }, sc);
    el('rect', { x: -18, y: -106, width: 36, height: 50, fill: s.url('teal') }, lid);
    el('path', { d: 'M 0,-108 C -60,-170 -100,-110 -10,-104 Z M 0,-108 C 60,-170 100,-110 10,-104 Z', fill: s.url('teal'), stroke: '#fff', 'stroke-width': 3, 'stroke-opacity': 0.5 }, lid);
    G.setAttribute('filter', s.url('sh'));
    return { g: G, lid };
  }
  function phone(p, s, w, h) {
    const G = g(p); shadow(G, s, w * 0.5, h / 2 + 28);
    el('rect', { x: -w / 2, y: -h / 2 + 12, width: w, height: h, rx: 60, fill: '#0E2A2A' }, G);
    el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: 60, fill: '#1D3C3C' }, G);
    el('rect', { x: -w / 2 + 18, y: -h / 2 + 18, width: w - 36, height: h - 36, rx: 44, fill: '#F1FAF8' }, G);
    el('rect', { x: -w / 2 + 18, y: -h / 2 + 18, width: w - 36, height: 96, rx: 44, fill: s.url('teal') }, G);
    el('rect', { x: -w / 2 + 18, y: -h / 2 + 70, width: w - 36, height: 44, fill: s.url('teal') }, G);
    el('rect', { x: -50, y: -h / 2 + 28, width: 100, height: 22, rx: 11, fill: '#1D3C3C' }, G);
    el('circle', { cx: -w / 2 + 70, cy: -h / 2 + 82, r: 22, fill: '#fff' }, G);
    el('path', { d: `M ${-w / 2 + 58},${-h / 2 + 88} V ${-h / 2 + 80} L ${-w / 2 + 70},${-h / 2 + 70} L ${-w / 2 + 82},${-h / 2 + 80} V ${-h / 2 + 88} Z`, fill: C.teal }, G);
    el('text', { x: -w / 2 + 104, y: -h / 2 + 92, 'font-family': 'Poppins', 'font-weight': 700, 'font-size': 26, fill: '#fff' }, G).textContent = 'Pulang ke Rumah';
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function bubble(p, s, text, w, right) {
    const G = g(p); const lines = text.split('\n'); const h = 30 + lines.length * 40;
    el('rect', { x: right ? -w : 0, y: -h / 2, width: w, height: h, rx: 26, fill: right ? '#D6F5DE' : '#FFFFFF', stroke: right ? '#9ADBB0' : '#DDE7E5', 'stroke-width': 3 }, G);
    lines.forEach((ln, i) => el('text', { x: right ? -w + 22 : 22, y: -h / 2 + 46 + i * 40, 'font-family': 'Poppins', 'font-weight': 600, 'font-size': 27, fill: C.ink }, G).textContent = ln);
    return G;
  }
  function dots(p, s) { const G = g(p); box(G, s, 130, 62, 31, 'white', null); const ds = [0, 1, 2].map(i => el('circle', { cx: -34 + i * 34, cy: 0, r: 9, fill: C.teal }, G));
    return { g: G, set(t) { ds.forEach((d, i) => d.setAttribute('cy', -6 * Math.max(0, Math.sin(t * 8 - i * 0.8)))); } }; }
  function sparkles(p, n, col) { const ps = []; for (let i = 0; i < n; i++) ps.push(el('path', { d: 'M 0,-24 L 6,-6 L 24,0 L 6,6 L 0,24 L -6,6 L -24,0 L -6,-6 Z', fill: col || '#FFD45A' }, p));
    return { set(t, cx, cy, rx, ry, op) { ps.forEach((q, i) => { const a = i / n * 6.283 + t * 0.5, k = 0.5 + 0.5 * Math.sin(t * 4 + i * 2.1);
      tf(q, cx + Math.cos(a) * rx, cy + Math.sin(a) * (ry || rx), t * 40, 0.4 + 0.7 * k); q.setAttribute('opacity', (op == null ? 1 : op) * k); }); } }; }
  function confetti(p, n) { const cols = [C.gold, C.teal, '#F28AA0', '#8FD3CC', '#FFD45A'], ps = [];
    for (let i = 0; i < n; i++) ps.push({ e: el('rect', { x: -9, y: -5, width: 18, height: 10, rx: 3, fill: cols[i % 5] }, p), x: (i * 137) % 1080, v: 420 + (i * 53) % 300, ph: i, d: (i * 0.067) % 0.7 });
    return { set(t, t0) { ps.forEach(q => { const u = t - t0 - q.d; if (u < 0 || u > 3.4) { q.e.setAttribute('opacity', 0); return; } q.e.setAttribute('opacity', 1);
      tf(q.e, q.x + Math.sin(u * 3 + q.ph) * 40, 120 + u * q.v, u * 220 + q.ph * 30, 1, Math.cos(u * 7 + q.ph)); }); } }; }
  function qbubble(p, s, k) { const G = g(p); const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    el('circle', { r: 46, fill: s.url('white'), stroke: '#DDE7E5', 'stroke-width': 3 }, sc); el('path', { d: 'M -14,38 L -30,62 L 4,44 Z', fill: '#fff' }, sc);
    el('text', { y: 22, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 62, fill: C.red }, sc).textContent = '?';
    return G; }

  // ---------------------------------------------------------------- page system
  function page(root, o) {
    // background: white to soft teal, warm glow top right, drifting dots
    const bg = layer(root, 0);
    const id = nid('bgg');
    el('defs', {}, bg, `<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DCF1EE"/></linearGradient>
      <radialGradient id="${id}r" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="rgb(247,190,70)" stop-opacity="0.16"/><stop offset="1" stop-color="rgb(247,190,70)" stop-opacity="0"/></radialGradient>`);
    el('rect', { x: -100, y: -100, width: 1280, height: 2120, fill: `url(#${id})` }, bg);
    el('circle', { cx: 960, cy: 160, r: 620, fill: `url(#${id}r)` }, bg);
    const R = STUDIO.rng(o.seed || 7), pts = [];
    for (let i = 0; i < 13; i++) pts.push({ e: el('circle', { r: 6 + R() * 12, fill: i % 2 ? '#00A39D' : '#F7A81B', opacity: 0.15 + R() * 0.15 }, bg), x: R() * 1080, y: R() * 1920, v: 10 + R() * 22, ph: R() * 6 });
    // stage: objects (Ken Burns), text layer
    const stage = document.createElement('div'); stage.style.cssText = 'position:absolute;inset:0;z-index:2;transform-origin:50% 55%'; root.appendChild(stage);
    const obj = layer(root, 1, stage);
    const txt = document.createElement('div'); txt.style.cssText = 'position:absolute;inset:0;z-index:5'; root.appendChild(txt);
    // fixed: handle top left, scene number top right
    const fx = document.createElement('div'); fx.style.cssText = 'position:absolute;inset:0;z-index:30;pointer-events:none';
    fx.innerHTML = `<div class="handle"><svg width="34" height="34" viewBox="-20 -20 40 40"><circle r="19" fill="#00A39D"/><path d="M -10,8 V -2 L 0,-11 L 10,-2 V 8 Z" fill="#fff"/></svg>@pulangkerumahid</div><div class="num"><b>//</b> ${o.num}</div>`;
    root.appendChild(fx);
    // wipe overlay
    const wp = layer(root, 40);
    const wpath = el('path', { d: '', fill: '#BFE8E3' }, wp);
    const wpath2 = el('path', { d: '', fill: '#DCF5F1', opacity: 0.9 }, wp);
    const P = { bg, obj, stage, txt, dur: o.dur };
    P.tick = function (t) {
      pts.forEach(q => { q.e.setAttribute('cx', (q.x + Math.sin(t * 0.5 + q.ph) * 30 + 1080) % 1080); q.e.setAttribute('cy', ((q.y - t * q.v) % 1920 + 1920) % 1920); });
      const k = seg(t, 0, o.dur, 'none');
      bg.style.transform = `scale(${1 + 0.012 * k})`;
      stage.style.transform = `scale(${1 + 0.04 * k})`;
      // wipes
      let d = '', d2 = '';
      const curve = (X, dir) => dir > 0 ? `M -500,-100 L ${X},-100 Q ${X + 260},960 ${X},2020 L -500,2020 Z` : `M ${X},-100 Q ${X + 260},960 ${X},2020 L 1600,2020 L 1600,-100 Z`;
      const vcurve = (Y, dir) => dir > 0 ? `M -100,2400 L -100,${Y} Q 540,${Y - 260} 1180,${Y} L 1180,2400 Z` : `M -100,-500 L -100,${Y} Q 540,${Y - 260} 1180,${Y} L 1180,-500 Z`;
      const iris = (r) => `M 540,960 m ${-r},0 a ${r},${r} 0 1,0 ${2 * r},0 a ${r},${r} 0 1,0 ${-2 * r},0`;
      const pin = o.in ? 1 - seg(t, 0, 0.4, 'power2.inOut') : 0, pout = o.out ? seg(t, o.dur - 0.4, 0.4, 'power2.inOut') : 0;
      const W = (kind, pc, entering) => {
        if (!pc) return ['', ''];
        if (kind === 'left') { const X = entering ? mix(1400, -400, pc) : mix(-400, 1400, pc); return [curve(X, entering ? -1 : 1), curve(X - (entering ? -120 : 120), entering ? -1 : 1)]; }
        if (kind === 'up') { const Y = entering ? mix(-300, 2200, pc) : mix(2200, -300, pc); return [vcurve(Y, entering ? -1 : 1), vcurve(Y + (entering ? -120 : 120), entering ? -1 : 1)]; }
        if (kind === 'iris') { const r = 1200 * pc; return [iris(r), iris(r * 0.9)]; }
        return ['', ''];
      };
      if (pin) [d, d2] = W(o.in, pin, true); else if (pout) [d, d2] = W(o.out, pout, false);
      wpath.setAttribute('d', d); wpath2.setAttribute('d', d2);
    };
    return P;
  }
  // kicker
  function kicker(P, text, top) { const d = document.createElement('div'); d.className = 'kick'; d.style.top = (top || 250) + 'px'; d.innerHTML = '<b>//</b> ' + text.replace(/^\/\/\s*/, ''); P.txt.appendChild(d);
    return { set(t, a, b) { const p = seg(t, a || 0, 0.4, 'power2.out'), q = b == null ? 0 : seg(t, b, 0.4); d.style.opacity = p * (1 - q); d.style.transform = `translateX(${(1 - p) * -30}px)`; } }; }
  // title: words come in one by one, leave with fade + blur. markup: <r>red</r> <e>gold italic</e>
  function title(P, html, o) {
    o = o || {}; const d = document.createElement('div'); d.className = 'ttl ' + (o.cls || ''); d.style.top = (o.top || 300) + 'px'; if (o.size) d.style.fontSize = o.size + 'px';
    const tok = html.replace(/<(r|e|b)>(.*?)<\/\1>/g, (m, k, s) => s.split(' ').map(w => `\u0001${k}${w}`).join(' '));
    d.innerHTML = tok.split(/(\s+|<br>)/).filter(x => x && !/^\s+$/.test(x)).map(w => {
      if (w === '<br>') return '<br>';
      if (w[0] === '\u0001') { const k = w[1], s = w.slice(2); return `<span class="w ${k === 'r' ? 'red' : k === 'e' ? 'em' : 'big'}">${s}</span>`; }
      return `<span class="w">${w}</span>`;
    }).join(' ');
    P.txt.appendChild(d); const ws = [...d.querySelectorAll('.w')];
    return { el: d, set(t, a, b) {
      ws.forEach((w, i) => { const p = seg(t, a + i * 0.06, 0.35, 'back.out(1.8)'); w.style.opacity = Math.min(1, p * 1.4); w.style.transform = `translateY(${(1 - p) * 20}px)`; });
      const q = b == null ? 0 : seg(t, b, 0.35, 'power1.in'); d.style.opacity = 1 - q; d.style.filter = q > 0 ? `blur(${q * 6}px)` : 'none';
    } };
  }
  // the big shining gold text: set(t, a, b) shine sweeps every 2 s
  function big(P, html, o) {
    o = o || {}; const d = document.createElement('div'); d.className = 'bigt'; d.style.top = (o.top || 300) + 'px'; d.style.fontSize = (o.size || 104) + 'px';
    d.innerHTML = html.split('<br>').map(l => `<div class="bl"><span class="gt">${l}</span></div>`).join(''); P.txt.appendChild(d);
    const gts = [...d.querySelectorAll('.gt')];
    return { el: d, set(t, a, b) { const p = seg(t, a, 0.55, 'back.out(1.7)'); const q = b == null ? 0 : seg(t, b, 0.35);
      d.style.opacity = Math.min(1, p * 1.5) * (1 - q); d.style.transform = `scale(${0.8 + 0.2 * p})`; d.style.filter = q > 0 ? `blur(${q * 6}px)` : 'none';
      const sh = ((t - a) % 2) / 2; gts.forEach(g2 => g2.style.backgroundPosition = `${mix(130, -30, clamp(sh * 1.6, 0, 1))}% 0`); } };
  }
  function sub(P, html, top, cls) { const d = document.createElement('div'); d.className = 'sub ' + (cls || ''); d.style.top = top + 'px'; d.innerHTML = html; P.txt.appendChild(d);
    return { el: d, set(t, a, b) { const p = seg(t, a, 0.4, 'power2.out'), q = b == null ? 0 : seg(t, b, 0.3); d.style.opacity = p * (1 - q); d.style.transform = `translateY(${(1 - p) * 20}px)`; } }; }
  const idle = (t, ph, amp) => ({ y: Math.sin((t + (ph || 0)) * 2.094) * (amp || 8), r: Math.sin((t + (ph || 0)) * 1.6) * 2 });
  const pop = (t, a, d) => seg(t, a, d || 0.5, 'back.out(1.9)');

  window.CL = { C, el, g, tf, clamp, seg, mix, layer, shadow, box, coin, disc, stack, calendar, sheet, arrowUp, arrowDown, house, padlock, months, clipboard, magnifier, scroll, idcard, envelope, folder, tray, check, gift, phone, bubble, dots, sparkles, confetti, qbubble, page, kicker, title, big, sub, idle, pop };
})();
