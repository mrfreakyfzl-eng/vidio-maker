// kit.js: wooden toy blocks, the cream dotted background and small helpers for the
// murabahah vs MMQ story. Needs studio.js (STUDIO) loaded first.
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const OUT = '#2b2117';
  const COL = {
    red: '#e2483d', blue: '#2f6fd6', teal: '#1fb8a6', yellow: '#f2c230', green: '#4caf50',
    orange: '#f08a24', sky: '#8fc9d9', wood: '#e6bf86', gold: '#f6b92b',
  };
  const hex = c => COL[c] || c;
  function shade(c, k) { // k > 0 lighter, < 0 darker
    const h = hex(c).replace('#', '');
    const n = [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16));
    const m = n.map(v => Math.round(k > 0 ? v + (255 - v) * k : v * (1 + k)));
    return '#' + m.map(v => Math.max(0, Math.min(255, v)).toString(16).padStart(2, '0')).join('');
  }
  function lerpColor(a, b, p) {
    const A = hex(a).slice(1), B = hex(b).slice(1);
    const r = [0, 2, 4].map(i => Math.round(parseInt(A.substr(i, 2), 16) * (1 - p) + parseInt(B.substr(i, 2), 16) * p));
    return '#' + r.map(v => v.toString(16).padStart(2, '0')).join('');
  }
  const D = 16; // depth of the fake 3D side

  // one block. type: cube | window | door | plank | roof | chimney. (x, y) = bottom centre.
  function block(parent, type, color, w, h) {
    const g = document.createElementNS(NS, 'g');
    parent.appendChild(g);
    const b = { el: g, type, w, h, color: null };
    b.paint = function (c) {
      if (c === b.color) return;
      b.color = c;
      const f = hex(c), top = shade(c, 0.28), side = shade(c, -0.22), hole = shade(c, -0.45);
      const sw = 'stroke="' + OUT + '" stroke-width="4" stroke-linejoin="round"';
      let s = '';
      if (type === 'roof') {
        s += `<path d="M ${-w / 2 + D},${-D} L ${D},${-h - D} L ${w / 2 + D},${-D} Z" fill="${side}" ${sw}/>`;
        s += `<path d="M ${-w / 2},0 L 0,${-h} L ${D},${-h - D} L ${-w / 2 + D},${-D} Z" fill="${top}" ${sw}/>`;
        s += `<path d="M ${-w / 2},0 L 0,${-h} L ${w / 2},0 Z" fill="${f}" ${sw}/>`;
        s += `<path d="M ${-w / 2 + 26},-10 L 0,${-h + 24}" stroke="${top}" stroke-width="8" stroke-linecap="round" opacity=".5"/>`;
      } else {
        s += `<path d="M ${w / 2},0 L ${w / 2 + D},${-D} L ${w / 2 + D},${-h - D} L ${w / 2},${-h} Z" fill="${side}" ${sw}/>`;
        s += `<path d="M ${-w / 2},${-h} L ${-w / 2 + D},${-h - D} L ${w / 2 + D},${-h - D} L ${w / 2},${-h} Z" fill="${top}" ${sw}/>`;
        s += `<rect x="${-w / 2}" y="${-h}" width="${w}" height="${h}" rx="6" fill="${f}" ${sw}/>`;
        if (type === 'window') {
          const q = Math.min(w, h) * 0.17, gp = q * 0.35;
          [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([i, j]) =>
            s += `<rect x="${i * (gp / 2 + q / 2) - q / 2}" y="${-h / 2 + j * (gp / 2 + q / 2) - q / 2}" width="${q}" height="${q}" rx="3" fill="${hole}"/>`);
        } else if (type === 'door') {
          const dw = w * 0.42, dh = h * 0.68;
          s += `<path d="M ${-dw / 2},0 L ${-dw / 2},${-dh + dw / 2} A ${dw / 2},${dw / 2} 0 0 1 ${dw / 2},${-dh + dw / 2} L ${dw / 2},0 Z" fill="${shade('wood', 0.1)}" ${sw}/>`;
          s += `<circle cx="${dw * 0.25}" cy="${-dh * 0.42}" r="5" fill="${OUT}"/>`;
        } else if (type === 'plank' || type === 'chimney') {
          s += `<path d="M ${-w / 2 + 12},${-h * 0.35} H ${w / 2 - 12} M ${-w / 2 + 24},${-h * 0.7} H ${w / 2 - 30}" stroke="${shade(c, -0.12)}" stroke-width="3" stroke-linecap="round"/>`;
        } else {
          s += `<rect x="${-w / 2 + 10}" y="${-h + 10}" width="${w * 0.25}" height="8" rx="4" fill="${top}" opacity=".7"/>`;
        }
      }
      g.innerHTML = s;
    };
    b.set = function (x, y, rot, s, op) {
      g.setAttribute('transform', `translate(${x},${y}) rotate(${rot || 0}) scale(${s == null ? 1 : s})`);
      g.setAttribute('opacity', op == null ? 1 : op);
    };
    b.paint(color);
    return b;
  }

  // A house as a list of blocks: [type, x, y, w, h] with (x, y) bottom centre from the house
  // origin. Two layouts: 'small' (7 blocks) and 'ten' (10 blocks, for 10% steps).
  const LAYOUT = {
    small: [
      ['door', -70, 0, 140, 140], ['window', 70, 0, 140, 140],
      ['plank', 0, -140, 300, 44], ['window', -70, -184, 140, 120], ['cube', 70, -184, 140, 120],
      ['chimney', 92, -304, 50, 70], ['roof', 0, -304, 320, 140],
    ],
    ten: [
      ['window', -130, 0, 130, 130], ['door', 0, 0, 130, 130], ['window', 130, 0, 130, 130],
      ['cube', -130, -130, 130, 120], ['window', 0, -130, 130, 120], ['cube', 130, -130, 130, 120],
      ['window', -65, -250, 130, 115], ['window', 65, -250, 130, 115],
      ['chimney', 120, -365, 54, 80], ['roof', 0, -365, 330, 150],
    ],
  };
  function house(parent, layout, colors) {
    const g = document.createElementNS(NS, 'g');
    parent.appendChild(g);
    const spec = LAYOUT[layout] || LAYOUT.small;
    const blocks = spec.map((d, i) => {
      const b = block(g, d[0], Array.isArray(colors) ? colors[i % colors.length] : colors, d[3], d[4]);
      b.hx = d[1]; b.hy = d[2];
      return b;
    });
    return { el: g, blocks, place(x, y, s) { g.setAttribute('transform', `translate(${x},${y}) scale(${s == null ? 1 : s})`); } };
  }
  // a block drops in at t0: returns {dy, rot, s, op} for that block
  function drop(t, t0, dur, seed) {
    dur = dur || 0.5;
    if (t < t0) return { dy: -900, rot: 0, s: 1, op: 0 };
    const p = STUDIO.seg(t, t0, dur, 'bounce.out');
    const r = ((seed || 0) % 2 ? 1 : -1) * 14 * (1 - STUDIO.seg(t, t0, dur * 0.8, 'power2.out'));
    const sq = t - t0 > dur * 0.6 && t - t0 < dur * 0.9 ? 0.96 : 1;
    return { dy: -700 * (1 - p), rot: r, s: sq, op: 1 };
  }

  // background: warm cream with a soft dot grid and a table edge
  function backdrop(root, opts) {
    opts = opts || {};
    const d = document.createElement('div');
    d.style.cssText = 'position:absolute;inset:0;background:' + (opts.bg || '#fbf1df') +
      ';background-image:radial-gradient(rgba(120,90,50,.16) 2.4px, transparent 2.6px);background-size:44px 44px';
    root.appendChild(d);
    if (opts.floor !== false) {
      const f = document.createElement('div');
      f.style.cssText = `position:absolute;left:0;right:0;top:${opts.floorY || 1480}px;bottom:0;` +
        'background:linear-gradient(#f3dfbd,#ecd2a8);border-top:6px solid #e2c08e';
      root.appendChild(f);
    }
    return d;
  }
  function svgLayer(root) {
    const s = document.createElementNS(NS, 'svg');
    s.setAttribute('width', 1080); s.setAttribute('height', 1920); s.setAttribute('viewBox', '0 0 1080 1920');
    s.style.cssText = 'position:absolute;left:0;top:0;overflow:visible';
    root.appendChild(s);
    return s;
  }
  // pop-in helper for HTML elements
  function pop(el, t, t0, from) {
    const a = STUDIO.seg(t, t0, 0.55, 'back.out(2.2)');
    el.style.opacity = STUDIO.seg(t, t0, 0.12);
    el.style.transform = `scale(${(from == null ? 0.4 : from) + (1 - (from == null ? 0.4 : from)) * a})`;
  }
  window.KIT = { COL, hex, shade, lerpColor, block, house, drop, backdrop, svgLayer, pop, LAYOUT, NS };
})();
