// to.js: "5 Hal Take Over" rig. Bright clean 3D-look studio (white + mint, teal #00A39D, gold #F7A81B),
// presenter Sari from cut-out pictures, glossy SVG objects, headline/number/chip text. Needs studio.js.
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const C = {
    teal: '#00A39D', tealL: '#5FD3CB', tealLL: '#BDEDE8', tealD: '#047A75', tealDD: '#0B4F4C', ink: '#12403E',
    gold: '#F7A81B', goldL: '#FFE08A', goldD: '#C9820B', green: '#1FBF6A', greenD: '#12924F', coral: '#E85D3F',
    grey: '#B8C4C6', greyD: '#8B989B', paper: '#FFFFFF', paperD: '#E3EEEC', mint: '#E6F6F3',
  };
  let uid = 0;
  const nid = p => `${p}${++uid}`;
  function el(tag, attrs, parent, html) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (html) e.innerHTML = html;
    if (parent) parent.appendChild(e);
    return e;
  }
  const g = (parent, attrs) => el('g', attrs, parent);
  const tf = (e, x, y, r, s, sy) => e.setAttribute('transform',
    `translate(${x || 0},${y || 0}) rotate(${r || 0}) scale(${s == null ? 1 : s},${sy == null ? (s == null ? 1 : s) : sy})`);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const seg = (...a) => STUDIO.seg(...a);
  const E = n => STUDIO.ease(n);

  // ------------------------------------------------------------ svg layer with shared gradients
  function svgLayer(root, z, parent) {
    const s = el('svg', { width: 1080, height: 1920, viewBox: '0 0 1080 1920' });
    s.style.cssText = `position:absolute;left:0;top:0;z-index:${z || 0};overflow:visible`;
    (parent || root).appendChild(s);
    const d = el('defs', {}, s);
    const lin = (id, stops, x2, y2) => {
      const lg = el('linearGradient', { id, x1: 0, y1: 0, x2: x2 == null ? 0 : x2, y2: y2 == null ? 1 : y2 }, d);
      stops.forEach(([o, c, op]) => el('stop', { offset: o, 'stop-color': c, 'stop-opacity': op == null ? 1 : op }, lg));
    };
    const rad = (id, stops, cx, cy, r) => {
      const lg = el('radialGradient', { id, cx: cx || 0.5, cy: cy || 0.5, r: r || 0.5 }, d);
      stops.forEach(([o, c, op]) => el('stop', { offset: o, 'stop-color': c, 'stop-opacity': op == null ? 1 : op }, lg));
    };
    s.u = {};
    const reg = (k) => (s.u[k] = nid(k));
    lin(reg('teal'), [[0, '#3ED0C6'], [0.5, C.teal], [1, C.tealD]]);
    lin(reg('tealSide'), [[0, '#05807A'], [1, '#03605C']]);
    lin(reg('gold'), [[0, C.goldL], [0.45, C.gold], [1, C.goldD]]);
    lin(reg('goldH'), [[0, C.goldL], [0.5, C.gold], [1, C.goldD]], 1, 0);
    lin(reg('goldSide'), [[0, '#C98A12'], [1, '#9C6608']]);
    lin(reg('white'), [[0, '#FFFFFF'], [1, '#EAF4F2']]);
    lin(reg('whiteSide'), [[0, '#D3E2DF'], [1, '#B9CCC8']]);
    lin(reg('grey'), [[0, '#DCE3E4'], [1, '#AEB9BB']]);
    lin(reg('green'), [[0, '#4BE08F'], [1, C.greenD]]);
    lin(reg('gloss'), [[0, '#FFFFFF', 0.85], [1, '#FFFFFF', 0]]);
    lin(reg('coral'), [[0, '#FF8A6B'], [1, '#D2472B']]);
    rad(reg('glow'), [[0, '#FFF6C8', 0.95], [0.5, '#FFE08A', 0.35], [1, '#FFE08A', 0]]);
    rad(reg('glowT'), [[0, '#CFFAF5', 0.9], [0.55, '#7EE0D6', 0.3], [1, '#7EE0D6', 0]]);
    rad(reg('shadow'), [[0, '#0B4F4C', 0.28], [1, '#0B4F4C', 0]]);
    const f = el('filter', { id: reg('sh'), x: '-30%', y: '-30%', width: '160%', height: '170%' }, d);
    el('feDropShadow', { dx: 0, dy: 16, stdDeviation: 14, 'flood-color': '#0B4F4C', 'flood-opacity': 0.18 }, f);
    const f2 = el('filter', { id: reg('blur'), x: '-50%', y: '-50%', width: '200%', height: '200%' }, d);
    el('feGaussianBlur', { stdDeviation: 18 }, f2);
    s.url = k => `url(#${s.u[k]})`;
    return s;
  }

  // ------------------------------------------------------------ studio background
  function studio(root) {
    const bg = document.createElement('div');
    bg.className = 'cut';
    bg.style.background = 'radial-gradient(120% 70% at 60% 38%, #FFFFFF 0%, #F2FBF9 45%, #DDF2EE 100%)';
    root.appendChild(bg);
    const s = svgLayer(root, 1);
    const U = s.url;
    // big arcs top-left
    const arcs = g(s);
    el('circle', { cx: 980, cy: 760, r: 1060, fill: 'none', stroke: '#BFEAE4', 'stroke-width': 120, opacity: 0.55 }, arcs);
    el('circle', { cx: 980, cy: 760, r: 1000, fill: 'none', stroke: U('goldH'), 'stroke-width': 13 }, arcs);
    el('circle', { cx: 980, cy: 760, r: 975, fill: 'none', stroke: '#FFFFFF', 'stroke-width': 6, opacity: 0.8 }, arcs);
    // soft back panel
    el('rect', { x: 520, y: 360, width: 620, height: 1080, rx: 60, fill: '#FFFFFF', opacity: 0.35 }, s);
    // floor
    el('rect', { x: 0, y: 1555, width: 1080, height: 400, fill: '#E3F5F2' }, s);
    el('rect', { x: 0, y: 1555, width: 1080, height: 400, fill: U('gloss'), opacity: 0.6 }, s);
    el('ellipse', { cx: 540, cy: 1700, rx: 720, ry: 150, fill: 'none', stroke: U('goldH'), 'stroke-width': 6, opacity: 0.8 }, s);
    // podium right
    const pod = g(s);
    el('rect', { x: 760, y: 1470, width: 420, height: 140, fill: U('white') }, pod);
    el('ellipse', { cx: 970, cy: 1610, rx: 210, ry: 40, fill: '#D9ECE9' }, pod);
    el('ellipse', { cx: 970, cy: 1470, rx: 210, ry: 42, fill: '#FFFFFF' }, pod);
    el('ellipse', { cx: 970, cy: 1480, rx: 210, ry: 42, fill: 'none', stroke: U('goldH'), 'stroke-width': 8 }, pod);
    // plant left
    const plant = g(s);
    tf(plant, 70, 1560);
    const leaves = g(plant);
    const LV = [[-30, -250, -38, 1.0], [10, -270, 18, 1.05], [40, -215, 52, 0.9], [-60, -200, -70, 0.85], [-10, -190, -5, 0.8], [60, -160, 75, 0.8], [-80, -150, -95, 0.75]];
    const lvs = LV.map(([x, y, r, k]) => {
      const l = g(leaves);
      el('path', { d: 'M 0,0 C -38,-30 -40,-110 0,-150 C 40,-110 38,-30 0,0 Z', fill: '#5CB85C' }, l);
      el('path', { d: 'M 0,0 C -22,-40 -18,-100 0,-138', stroke: '#3E9443', 'stroke-width': 4, fill: 'none' }, l);
      el('path', { d: 'M 0,-10 C 20,-40 24,-100 0,-140 C 28,-100 26,-40 0,-10 Z', fill: '#7DD07A', opacity: 0.7 }, l);
      return { l, x, y: y + 150, r, k };
    });
    el('path', { d: 'M -78,-80 L 78,-80 L 64,40 Q 0,60 -64,40 Z', fill: U('white') }, plant);
    el('rect', { x: -80, y: -92, width: 160, height: 18, rx: 9, fill: U('goldH') }, plant);
    // sparkles
    const R = STUDIO.rng(5);
    const sp = [];
    for (let i = 0; i < 14; i++) {
      const e = el('path', { d: 'M 0,-14 Q 2,-2 14,0 Q 2,2 0,14 Q -2,2 -14,0 Q -2,-2 0,-14 Z', fill: i % 3 ? '#FFFFFF' : C.goldL }, s);
      sp.push({ e, x: 80 + R() * 920, y: 300 + R() * 1200, ph: R() * 6, k: 0.5 + R() * 0.9 });
    }
    return {
      svg: s, bg,
      set(t) {
        tf(arcs, 0, 0, Math.sin(t * 0.25) * 1.2);
        lvs.forEach((v, i) => tf(v.l, v.x, v.y, v.r + Math.sin(t * 1.3 + i) * 3, v.k));
        sp.forEach(p => { const a = 0.5 + 0.5 * Math.sin(t * 2 + p.ph); tf(p.e, p.x + Math.sin(t * 0.5 + p.ph) * 12, p.y - ((t * 14 * p.k) % 60), t * 30, p.k * (0.4 + 0.6 * a)); p.e.setAttribute('opacity', 0.25 + 0.6 * a); });
      },
    };
  }

  // ------------------------------------------------------------ presenter (flat rig from jp.js)
  const ARMS = {
    hold: { L: [10, 10], R: [10, 10] },
    present: { L: [10, 10], R: [-62, -8] },
    point: { L: [10, 10], R: [-88, 18] },
    up: { L: [10, 10], R: [-128, 4] },
    wave: { L: [10, 10], R: [-148, -24] },
    both: { L: [-140, -22], R: [-140, -22] },
    open: { L: [-55, -6], R: [-55, -6] },
  };
  ARMS.front = ARMS.hold; ARMS.tq = ARMS.hold;
  function sari(root, z) {
    const s = svgLayer(root, z || 10);
    const P = JP.person(s, 'presenter');
    return {
      P, svg: s,
      // o: {t, pose, pose2, mix, x, y (feet), h, walk, talk, hop, look, rot, bob, wave}
      set(o) {
        const t = o.t || 0;
        const a = ARMS[o.pose] || ARMS.hold, b = ARMS[o.pose2 || o.pose] || a, m = clamp(o.mix || 0, 0, 1);
        const lerp = (u, v) => [u[0] + (v[0] - u[0]) * m, u[1] + (v[1] - u[1]) * m];
        let L = lerp(a.L, b.L), R = lerp(a.R, b.R);
        const isWave = o.pose === 'wave' || (o.pose2 === 'wave' && m > 0.5);
        if (isWave) R = [R[0] + Math.sin(t * 9) * 12, R[1] + Math.sin(t * 9) * 22];
        if (o.pose === 'both') { L = [L[0] + Math.sin(t * 8) * 10, L[1]]; R = [R[0] + Math.sin(t * 8 + 1) * 10, R[1]]; }
        if (o.pose === 'present' || o.pose2 === 'present') R = [R[0] + Math.sin(t * 2.2) * 4, R[1] + Math.sin(t * 2.6) * 6];
        const talking = o.talk != null ? o.talk : (typeof AT !== 'undefined' && typeof LEN !== 'undefined' && AT.some((x, i) => t > x && t < x + LEN[i] - 0.1));
        const w = o.walk ? JP.walk(t, 0.95) : null;
        P.set({
          x: o.x, y: o.y, s: (o.h || 1000) / 500, hop: o.hop || 0,
          bob: (w ? w.bob : Math.sin(t * 2.4) * 3) + (o.bob || 0) * 0.5, lean: (o.rot || 0) + (w ? 2 : 0),
          tilt: Math.sin(t * 1.3) * 3 + (talking ? Math.sin(t * 3.1) * 2.5 : 0), nod: talking ? Math.abs(Math.sin(t * 4.2)) * 3 : 0,
          armL: w && !o.keepArms ? w.armL : L, armR: w && !o.keepArms && !isWave ? w.armR : R,
          legL: w ? w.legL : 0, legR: w ? w.legR : 0,
          blink: JP.blink(t, 2), mouth: talking ? JP.talk(t, true) : 0.05, happy: o.happy == null ? 1 : o.happy,
          look: o.look || 0, brow: talking ? 0.3 + 0.3 * Math.sin(t * 2.3) : 0,
          propOp: o.tablet == null ? 1 : o.tablet,
        });
        s.style.opacity = o.op == null ? 1 : o.op;
      },
    };
  }

  // ------------------------------------------------------------ glossy pieces
  // slab: rounded rect with a darker side (depth) and a gloss band. returns group
  function slab(p, s, o) {
    const G = g(p);
    const w = o.w, h = o.h, r = o.r == null ? 26 : o.r, d = o.d == null ? 14 : o.d;
    el('rect', { x: -w / 2, y: -h / 2 + d, width: w, height: h, rx: r, fill: o.side || s.url('whiteSide') }, G);
    el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: r, fill: o.fill || s.url('white'), stroke: o.stroke || 'none', 'stroke-width': o.sw || 0 }, G);
    if (o.gloss !== false) el('rect', { x: -w / 2 + r * 0.5, y: -h / 2 + 6, width: w - r, height: Math.min(h * 0.32, 60), rx: Math.min(r, 20), fill: s.url('gloss'), opacity: 0.7 }, G);
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function shadowBlob(p, s, w) {
    return el('ellipse', { cx: 0, cy: 0, rx: w / 2, ry: w / 9, fill: s.url('shadow') }, p);
  }

  // checklist tile with green check (set: check 0..1, glow 0..1)
  function tile(p, s, size) {
    const G = g(p), k = (size || 130) / 130;
    const inner = g(G);
    tf(inner, 0, 0, 0, k);
    slab(inner, s, { w: 130, h: 130, r: 30, d: 10, fill: s.url('white'), side: s.url('tealSide'), stroke: s.url('teal'), sw: 9 });
    const glow = el('circle', { cx: 0, cy: 0, r: 110, fill: s.url('glowT'), opacity: 0 }, inner);
    inner.insertBefore(glow, inner.firstChild);
    const ck = el('path', { d: 'M -36,2 L -10,28 L 40,-30', fill: 'none', stroke: s.url('green'), 'stroke-width': 22, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-dasharray': 150, 'stroke-dashoffset': 150 }, inner);
    return { g: G, set(o) { ck.setAttribute('stroke-dashoffset', 150 * (1 - clamp(o.check || 0, 0, 1))); glow.setAttribute('opacity', o.glow || 0); } };
  }
  // row of 5 tiles. set(t, {inAt, checks:[t0..], glowAll})
  function checklist(p, s, x, y, size, gap) {
    const G = g(p);
    tf(G, x, y);
    const ts = [0, 1, 2, 3, 4].map(i => { const T = tile(G, s, size); T.x = (i - 2) * (size + gap); return T; });
    return {
      g: G, tiles: ts,
      set(t, o) {
        ts.forEach((T, i) => {
          const a = o.inAt == null ? 1 : seg(t, o.inAt + i * (o.step || 0.32), 0.45, 'back.out(2.2)');
          const ca = o.checks && o.checks[i] != null ? o.checks[i] : null;
          const c = ca == null ? 0 : (ca <= -1 ? 1 : seg(t, ca, 0.35, 'power2.out'));
          const pop = ca != null && ca > -1 ? Math.sin(Math.PI * clamp((t - ca) / 0.45, 0, 1)) * 0.22 : 0;
          const cur = o.current === i ? 1 + 0.04 * Math.sin(t * 5) : 1;
          const bob = Math.sin(t * 2 + i * 0.9) * 4;
          tf(T.g, T.x, bob + (1 - a) * 60, 0, Math.max(0.001, a * (1 + pop) * cur));
          T.g.setAttribute('opacity', o.dim != null && o.current !== i && c < 1 ? o.dim : 1);
          T.set({ check: c, glow: Math.max(o.glowAll || 0, pop * 3) });
        });
      },
    };
  }

  // document icon (kind: 'grey'|'teal'|'paper')
  function doc(p, s, kind, w, h) {
    w = w || 220; h = h || 280;
    const G = g(p);
    const fill = kind === 'teal' ? s.url('teal') : kind === 'grey' ? s.url('grey') : s.url('white');
    const side = kind === 'teal' ? s.url('tealSide') : kind === 'grey' ? '#8F9C9E' : s.url('whiteSide');
    slab(G, s, { w, h, r: 24, d: 12, fill, side });
    const ink = kind === 'paper' ? '#C9D8D5' : 'rgba(255,255,255,.75)';
    el('path', { d: `M ${w / 2 - 70},${-h / 2} L ${w / 2},${-h / 2 + 70} L ${w / 2 - 70},${-h / 2 + 70} Z`, fill: kind === 'paper' ? '#DCE9E6' : 'rgba(255,255,255,.35)' }, G);
    for (let i = 0; i < 4; i++) el('rect', { x: -w / 2 + 36, y: -h / 2 + 100 + i * 40, width: (i === 3 ? 0.45 : 0.75) * (w - 72), height: 16, rx: 8, fill: ink }, G);
    return G;
  }
  function arrowCurve(p, s, x1, y1, x2, y2, bend) {
    const G = g(p);
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 - (bend || 160);
    const d = `M ${x1},${y1} Q ${mx},${my} ${x2},${y2}`;
    const len = Math.hypot(x2 - x1, y2 - y1) * 1.25 + (bend || 160) * 0.6;
    const path = el('path', { d, fill: 'none', stroke: s.url('goldH'), 'stroke-width': 24, 'stroke-linecap': 'round', 'stroke-dasharray': len, 'stroke-dashoffset': len }, G);
    const head = el('path', { d: 'M -30,-30 L 22,0 L -30,30 Z', fill: C.gold, stroke: C.goldD, 'stroke-width': 3, 'stroke-linejoin': 'round' }, G);
    const ang = Math.atan2(y2 - (my + y2) / 2, x2 - (mx + x2) / 2) * 180 / Math.PI;
    return { g: G, set(pr) { path.setAttribute('stroke-dashoffset', len * (1 - pr)); tf(head, x2, y2, ang, pr > 0.95 ? (pr - 0.95) * 20 : 0.001); } };
  }
  function magnifier(p, s, r) {
    const G = g(p);
    r = r || 60;
    el('rect', { x: r * 0.6, y: r * 0.55, width: r * 1.1, height: r * 0.34, rx: r * 0.17, fill: s.url('goldSide'), transform: `rotate(45 ${r * 0.6} ${r * 0.55})` }, G);
    el('circle', { r: r, fill: 'rgba(214,247,243,.55)', stroke: s.url('gold'), 'stroke-width': r * 0.22 }, G);
    el('path', { d: `M ${-r * 0.55},${-r * 0.2} A ${r * 0.6} ${r * 0.6} 0 0 1 ${-r * 0.1},${-r * 0.6}`, stroke: '#fff', 'stroke-width': r * 0.12, fill: 'none', 'stroke-linecap': 'round', opacity: 0.9 }, G);
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function bars(p, s, w, h) {   // report sheet with two bars. set(p1,p2)
    const G = g(p);
    slab(G, s, { w, h, r: 30, d: 14 });
    el('path', { d: `M ${w / 2 - 80},${-h / 2} L ${w / 2},${-h / 2 + 80} L ${w / 2 - 80},${-h / 2 + 80} Z`, fill: '#DCE9E6' }, G);
    el('rect', { x: -w / 2 + 50, y: h / 2 - 70, width: w - 100, height: 8, rx: 4, fill: '#C9D8D5' }, G);
    const b1 = el('rect', { x: -w / 2 + 70, width: 110, rx: 14, fill: s.url('teal') }, G);
    const b2 = el('rect', { x: -w / 2 + 210, width: 110, rx: 14, fill: s.url('teal') }, G);
    const base = h / 2 - 70, H1 = h * 0.36, H2 = h * 0.6;
    const l1 = el('text', { x: -w / 2 + 125, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 30, fill: C.tealDD }, G);
    const l2 = el('text', { x: -w / 2 + 265, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 30, fill: C.tealDD }, G);
    return {
      g: G, label(a, b) { l1.textContent = a; l2.textContent = b; },
      set(p1, p2) {
        const h1 = Math.max(2, H1 * p1), h2 = Math.max(2, H2 * p2);
        b1.setAttribute('y', base - h1); b1.setAttribute('height', h1);
        b2.setAttribute('y', base - h2); b2.setAttribute('height', h2);
        l1.setAttribute('y', base + 44); l2.setAttribute('y', base + 44);
        l1.setAttribute('opacity', p1 > 0.6 ? 1 : 0); l2.setAttribute('opacity', p2 > 0.6 ? 1 : 0);
      },
    };
  }
  function contract(p, s, w, h) {   // open agreement with a glowing section. set(open, glow)
    const G = g(p);
    const L = g(G), R = g(G);
    const page = (P, dx) => {
      slab(P, s, { w: w / 2, h, r: 20, d: 12 });
      for (let i = 0; i < 7; i++) el('rect', { x: -w / 4 + 26, y: -h / 2 + 50 + i * 44, width: (i % 3 === 2 ? 0.5 : 0.8) * (w / 2 - 52), height: 14, rx: 7, fill: '#C9D8D5' }, P);
    };
    page(L); page(R);
    const hl = el('rect', { x: -w / 4 + 14, y: -h / 2 + 168, width: w / 2 - 28, height: 76, rx: 14, fill: '#FFD84D', opacity: 0 }, R);
    const hl2 = el('rect', { x: -w / 4 + 14, y: -h / 2 + 168, width: w / 2 - 28, height: 76, rx: 14, fill: 'none', stroke: C.coral, 'stroke-width': 6, opacity: 0 }, R);
    R.insertBefore(hl, R.children[3]);
    return {
      g: G,
      set(o, gl) {
        tf(L, -w / 4 * o, 0, 0, Math.max(0.02, o), 1);
        tf(R, w / 4 * o, 0, 0, 1);
        hl.setAttribute('opacity', 0.85 * gl); hl2.setAttribute('opacity', gl);
      },
    };
  }
  function hourglass(p, s, k) {
    const G = g(p);
    const sc = g(G);
    tf(sc, 0, 0, 0, k || 1);
    el('rect', { x: -60, y: -92, width: 120, height: 18, rx: 9, fill: s.url('goldH') }, sc);
    el('rect', { x: -60, y: 74, width: 120, height: 18, rx: 9, fill: s.url('goldH') }, sc);
    el('path', { d: 'M -46,-74 L 46,-74 Q 46,-20 6,0 Q 46,20 46,74 L -46,74 Q -46,20 -6,0 Q -46,-20 -46,-74 Z', fill: 'rgba(214,247,243,.65)', stroke: '#FFFFFF', 'stroke-width': 5 }, sc);
    const top = el('path', { d: 'M -34,-40 L 34,-40 Q 20,-14 0,-4 Q -20,-14 -34,-40 Z', fill: C.gold }, sc);
    const bot = el('path', { d: 'M -36,70 Q 0,30 36,70 Z', fill: C.gold }, sc);
    G.setAttribute('filter', s.url('sh'));
    return { g: G, set(t) { const f = (t * 0.5) % 1; top.setAttribute('transform', `translate(0,${-4 * f}) scale(1,${1 - 0.6 * f})`); bot.setAttribute('transform', `translate(0,${70 * (1 - (0.5 + f * 0.5))}) scale(1,${0.5 + f * 0.5})`); } };
  }
  function calculator(p, s) {   // set(t) presses keys in rhythm
    const G = g(p);
    slab(G, s, { w: 230, h: 300, r: 34, d: 16, fill: s.url('teal'), side: s.url('tealSide') });
    el('rect', { x: -86, y: -122, width: 172, height: 64, rx: 14, fill: '#E9FFFB' }, G);
    const num = el('text', { x: 72, y: -76, 'text-anchor': 'end', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 40, fill: C.tealDD }, G);
    const keys = [];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) {
      const k = el('rect', { x: -86 + c * 60, y: -36 + r * 54, width: 50, height: 42, rx: 12, fill: (r === 2 && c === 2) ? C.gold : '#FFFFFF' }, G);
      keys.push(k);
    }
    return {
      g: G,
      set(t, active, txt) {
        const beat = Math.floor(t * 3.9);
        keys.forEach((k, i) => { const on = active && (beat * 5 + 3) % 9 === i; k.setAttribute('transform', on ? `translate(0,4)` : ''); k.setAttribute('opacity', on ? 0.75 : 1); });
        num.textContent = txt || '';
      },
    };
  }
  const ICONS = {
    search: (G, s) => { el('path', { d: 'M -22,4 L 0,-16 L 22,4 L 22,26 L -22,26 Z', fill: '#fff' }, G); el('circle', { cx: 12, cy: 0, r: 13, fill: 'none', stroke: C.goldD, 'stroke-width': 6 }, G); el('path', { d: 'M 21,10 L 30,20', stroke: C.goldD, 'stroke-width': 7, 'stroke-linecap': 'round' }, G); },
    pen: (G) => { el('path', { d: 'M -20,22 L -14,4 L 14,-24 L 24,-14 L -4,14 Z', fill: '#fff' }, G); el('path', { d: 'M -20,22 L -14,4 L -4,14 Z', fill: C.goldD }, G); },
    shield: (G) => { el('path', { d: 'M 0,-26 L 22,-16 Q 22,14 0,28 Q -22,14 -22,-16 Z', fill: '#fff' }, G); el('path', { d: 'M -9,0 L -2,8 L 11,-8', stroke: C.goldD, 'stroke-width': 6, fill: 'none', 'stroke-linecap': 'round' }, G); },
    paper: (G) => { el('rect', { x: -18, y: -24, width: 36, height: 48, rx: 6, fill: '#fff' }, G); for (let i = 0; i < 3; i++) el('rect', { x: -10, y: -12 + i * 12, width: 20, height: 5, rx: 2, fill: C.goldD }, G); },
    chat: (G) => { el('path', { d: 'M -26,-18 Q -26,-26 -18,-26 L 18,-26 Q 26,-26 26,-18 L 26,8 Q 26,16 18,16 L -4,16 L -16,28 L -14,16 L -18,16 Q -26,16 -26,8 Z', fill: '#fff' }, G); for (let i = -1; i <= 1; i++) el('circle', { cx: i * 12, cy: -5, r: 4, fill: C.teal }, G); },
    folder: (G) => { el('path', { d: 'M -26,-18 L -6,-18 L 0,-10 L 26,-10 L 26,22 L -26,22 Z', fill: '#fff' }, G); el('rect', { x: -26, y: -4, width: 52, height: 26, rx: 4, fill: '#FFE6A8' }, G); },
    cert: (G) => { el('rect', { x: -24, y: -22, width: 48, height: 36, rx: 5, fill: '#fff' }, G); el('circle', { cx: 12, cy: 12, r: 10, fill: C.gold }, G); el('path', { d: 'M 6,18 L 4,32 L 12,26 L 20,32 L 18,18', fill: C.goldD }, G); for (let i = 0; i < 2; i++) el('rect', { x: -16, y: -12 + i * 10, width: 26, height: 4, rx: 2, fill: C.teal }, G); },
    house: (G) => { el('path', { d: 'M -24,0 L 0,-22 L 24,0 L 24,24 L -24,24 Z', fill: '#fff' }, G); el('rect', { x: -6, y: 8, width: 12, height: 16, fill: C.teal }, G); },
  };
  function coin(p, s, icon, r) {
    const G = g(p);
    r = r || 62;
    el('ellipse', { cx: 0, cy: 10, rx: r, ry: r, fill: s.url('goldSide') }, G);
    el('circle', { r, fill: s.url('gold') }, G);
    el('circle', { r: r * 0.78, fill: 'none', stroke: C.goldL, 'stroke-width': 4, opacity: 0.8 }, G);
    const ic = g(G); tf(ic, 0, 0, 0, r / 48);
    ICONS[icon](ic, s);
    el('ellipse', { cx: -r * 0.3, cy: -r * 0.45, rx: r * 0.4, ry: r * 0.16, fill: '#fff', opacity: 0.5, transform: `rotate(-25 ${-r * 0.3} ${-r * 0.45})` }, G);
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function iconBall(p, s, icon, r) {
    const G = g(p);
    r = r || 70;
    el('circle', { cy: 10, r, fill: s.url('tealSide') }, G);
    el('circle', { r, fill: s.url('teal'), stroke: s.url('gold'), 'stroke-width': 9 }, G);
    const ic = g(G); tf(ic, 0, 0, 0, r / 40);
    ICONS[icon](ic, s);
    el('ellipse', { cx: -r * 0.3, cy: -r * 0.5, rx: r * 0.42, ry: r * 0.16, fill: '#fff', opacity: 0.45, transform: `rotate(-25 ${-r * 0.3} ${-r * 0.5})` }, G);
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function scale(p, s) {   // balance scale; set(tilt deg) ; returns plates groups for content
    const G = g(p);
    el('rect', { x: -14, y: -230, width: 28, height: 250, rx: 10, fill: s.url('goldH') }, G);
    el('path', { d: 'M -90,40 Q 0,-10 90,40 Z', fill: s.url('gold') }, G);
    el('circle', { cx: 0, cy: -232, r: 20, fill: s.url('gold') }, G);
    const beam = g(G);
    el('rect', { x: -240, y: -244, width: 480, height: 22, rx: 11, fill: s.url('gold') }, beam);
    const mk = (x) => {
      const hang = g(beam);
      const inner = g(hang);
      el('path', { d: 'M 0,-232 L -80,-80 M 0,-232 L 80,-80', stroke: C.goldD, 'stroke-width': 5 }, inner);
      el('ellipse', { cx: 0, cy: -78, rx: 110, ry: 22, fill: s.url('gold') }, inner);
      el('ellipse', { cx: 0, cy: -84, rx: 104, ry: 16, fill: C.goldL, opacity: 0.6 }, inner);
      const load = g(inner);
      return { hang, inner, load, x };
    };
    const A = mk(-230), B = mk(230);
    G.setAttribute('filter', s.url('sh'));
    return {
      g: G, A, B,
      set(tilt) {
        tf(beam, 0, 0, tilt);
        // plates hang straight: counter-rotate around their hook
        [A, B].forEach(P => { tf(P.hang, P.x, 0); tf(P.inner, 0, 232, -tilt); P.inner.setAttribute('transform', `translate(0,0) rotate(${-tilt} 0 -232)`); });
      },
    };
  }
  function padlock(p, s, k) {   // set(close 0..1)
    const G = g(p);
    const sc = g(G); tf(sc, 0, 0, 0, k || 1);
    const sh = el('path', { d: 'M -34,0 L -34,-36 A 34 34 0 0 1 34,-36 L 34,0', fill: 'none', stroke: '#C9D3D4', 'stroke-width': 16, 'stroke-linecap': 'round' }, sc);
    el('rect', { x: -56, y: -6, width: 112, height: 90, rx: 18, fill: s.url('gold') }, sc);
    el('rect', { x: -56, y: 72, width: 112, height: 12, rx: 6, fill: C.goldD }, sc);
    el('circle', { cx: 0, cy: 30, r: 11, fill: '#9C6608' }, sc);
    el('rect', { x: -5, y: 34, width: 10, height: 24, rx: 4, fill: '#9C6608' }, sc);
    el('rect', { x: -44, y: 2, width: 90, height: 16, rx: 8, fill: '#fff', opacity: 0.45 }, sc);
    G.setAttribute('filter', s.url('sh'));
    return { g: G, set(c) { sh.setAttribute('transform', `translate(0,${-26 * (1 - c)})`); } };
  }
  function priceTag(p, s, txt) {
    const G = g(p);
    el('path', { d: 'M -70,-46 L 50,-46 L 96,0 L 50,46 L -70,46 Q -84,46 -84,32 L -84,-32 Q -84,-46 -70,-46 Z', fill: s.url('gold'), stroke: C.goldD, 'stroke-width': 4 }, G);
    el('circle', { cx: 56, cy: 0, r: 10, fill: '#fff' }, G);
    el('text', { x: -14, y: 14, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 40, fill: '#5B3A05' }, G).textContent = txt || 'Rp';
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  function folder(p, s, kind) {   // set(open)
    const G = g(p);
    const back = kind === 'gold' ? s.url('gold') : s.url('teal');
    el('path', { d: 'M -130,-90 L -40,-90 L -20,-64 L 130,-64 L 130,100 L -130,100 Z', fill: back }, G);
    const papers = g(G);
    const front = g(G);
    el('rect', { x: -130, y: -40, width: 260, height: 140, rx: 16, fill: back }, front);
    el('rect', { x: -110, y: -32, width: 220, height: 30, rx: 12, fill: '#fff', opacity: 0.35 }, front);
    G.setAttribute('filter', s.url('sh'));
    return { g: G, papers, set(o) { tf(front, 0, 100, 0, 1, 1 - 0.35 * o); front.firstChild.setAttribute('y', -140); front.lastChild.setAttribute('y', -132); } };
  }
  function calendar(p, s) {   // set(t, start, step) month checks
    const G = g(p);
    slab(G, s, { w: 330, h: 300, r: 30, d: 14 });
    el('rect', { x: -165, y: -150, width: 330, height: 70, rx: 30, fill: s.url('teal') }, G);
    el('rect', { x: -165, y: -110, width: 330, height: 30, fill: s.url('teal') }, G);
    for (let i = -1; i <= 1; i += 2) el('rect', { x: i * 90 - 9, y: -172, width: 18, height: 46, rx: 9, fill: s.url('goldH') }, G);
    const cks = [];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) {
      const x = -120 + c * 80, y = -40 + r * 64;
      el('rect', { x: x - 30, y: y - 24, width: 60, height: 50, rx: 12, fill: '#EAF5F3' }, G);
      cks.push(el('path', { d: `M ${x - 14},${y} L ${x - 3},${y + 11} L ${x + 16},${y - 12}`, fill: 'none', stroke: C.green, 'stroke-width': 9, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-dasharray': 50, 'stroke-dashoffset': 50 }, G));
    }
    return { g: G, set(t, t0, step) { cks.forEach((c, i) => c.setAttribute('stroke-dashoffset', 50 * (1 - seg(t, t0 + i * step, 0.18, 'power2.out')))); } };
  }
  function confetti(p, n, seed) {
    const R = STUDIO.rng(seed || 3), ps = [];
    const G = g(p);
    const cols = [C.gold, C.teal, '#FF8A6B', C.green, '#FFFFFF', C.tealL];
    for (let i = 0; i < (n || 70); i++) {
      const e = el('rect', { x: -8, y: -5, width: 16, height: 10, rx: 3, fill: cols[i % cols.length] }, G);
      ps.push({ e, x: R() * 1080, y0: -60 - R() * 500, v: 260 + R() * 260, sw: 30 + R() * 50, ph: R() * 6, rs: 200 + R() * 400 });
    }
    return { g: G, set(t) { ps.forEach(q => { if (t < 0) { q.e.setAttribute('opacity', 0); return; } q.e.setAttribute('opacity', 1); tf(q.e, q.x + Math.sin(t * 3 + q.ph) * q.sw, q.y0 + q.v * t, t * q.rs, 1, Math.cos(t * 6 + q.ph)); }); } };
  }
  function key(p, s) {
    const G = g(p);
    el('circle', { cx: -60, cy: 0, r: 40, fill: 'none', stroke: s.url('gold'), 'stroke-width': 22 }, G);
    el('rect', { x: -22, y: -11, width: 130, height: 22, rx: 11, fill: s.url('goldH') }, G);
    el('rect', { x: 70, y: 6, width: 16, height: 30, rx: 5, fill: C.gold }, G);
    el('rect', { x: 96, y: 6, width: 14, height: 22, rx: 5, fill: C.gold }, G);
    G.setAttribute('filter', s.url('sh'));
    return G;
  }
  // flat house with a gold ring (own svg layer)
  function house(root, z) {
    const s = svgLayer(root, z || 6);
    const G = g(s), in_ = g(G);
    el('ellipse', { cx: 0, cy: 118, rx: 150, ry: 26, fill: '#0B4F4C', opacity: 0.12 }, in_);
    el('ellipse', { cx: 0, cy: 70, rx: 170, ry: 44, fill: 'none', stroke: C.gold, 'stroke-width': 10 }, in_);
    el('rect', { x: -95, y: -40, width: 190, height: 150, rx: 10, fill: '#FFF7E8' }, in_);
    el('rect', { x: -95, y: 92, width: 190, height: 18, fill: C.teal }, in_);
    el('rect', { x: 50, y: -130, width: 34, height: 70, fill: C.gold }, in_);
    el('path', { d: 'M -130,-20 L 0,-125 L 130,-20 Q 136,-6 120,-6 L -120,-6 Q -136,-6 -130,-20 Z', fill: C.teal }, in_);
    el('path', { d: 'M -100,-30 L 0,-110 L 30,-86', stroke: '#5FD3CB', 'stroke-width': 10, fill: 'none', 'stroke-linecap': 'round' }, in_);
    el('rect', { x: -66, y: 20, width: 56, height: 50, rx: 8, fill: '#FFD45C' }, in_);
    el('path', { d: 'M -38,20 v 50 M -66,45 h 56', stroke: '#E0A92A', 'stroke-width': 5 }, in_);
    el('path', { d: 'M 18,110 V 44 Q 18,20 42,20 Q 66,20 66,44 V 110 Z', fill: C.tealD }, in_);
    el('circle', { cx: 56, cy: 70, r: 5, fill: C.gold }, in_);
    const front = el('path', { d: 'M -170,70 A 170 44 0 0 0 170,70', fill: 'none', stroke: C.gold, 'stroke-width': 10 }, in_);
    return { el: s, g: G, set(x, y, sc, r, op) { tf(G, x, y, r || 0, Math.max(0.001, sc * 0.8)); G.setAttribute('opacity', op == null ? 1 : op); } };
  }

  // ------------------------------------------------------------ text
  // *gold*  _teal_  ~coral~ marks. Words pop in one by one.
  function words(root, cls, text, style) {
    const d = document.createElement('div');
    d.className = cls;
    if (style) d.style.cssText = style;
    let mode = '';
    d.innerHTML = text.split(/\s+/).map(w => {
      let s = w;
      const m0 = s[0];
      if ('*_~'.includes(m0)) { mode = m0; s = s.slice(1); }
      let end = false;
      const last = s.replace(/[.,!?:;]+$/, '').slice(-1);
      if (mode && '*_~'.includes(last)) { end = true; s = s.replace(/[*_~](?=[.,!?:;]*$)/, ''); }
      const c = mode === '*' ? ' g' : mode === '_' ? ' tl' : mode === '~' ? ' co' : '';
      const h = `<span class="w${c}">${s}</span>`;
      if (end) mode = '';
      return h;
    }).join(' ');
    root.appendChild(d);
    const ws = [...d.querySelectorAll('.w')];
    return {
      el: d,
      set(t, tIn, tOut, step) {
        ws.forEach((w, i) => {
          const p = seg(t, tIn + i * (step == null ? 0.06 : step), 0.3, 'back.out(2.4)');
          w.style.opacity = Math.min(1, p * 1.6);
          w.style.transform = `translateY(${(1 - p) * 30}px) scale(${0.7 + 0.3 * p})`;
        });
        const f = tOut == null ? 1 : 1 - seg(t, tOut, 0.3, 'power1.in');
        d.style.opacity = f;
      },
    };
  }
  function bigNum(root, n, x, y) {
    const d = document.createElement('div');
    d.className = 'num';
    d.textContent = n;
    d.style.left = x + 'px';
    d.style.top = y + 'px';
    root.appendChild(d);
    return { el: d, set(t, tIn) { const p = seg(t, tIn, 0.55, 'bounce.out'), a = seg(t, tIn, 0.15); d.style.opacity = a; d.style.transform = `translateY(${-(1 - p) * 420}px) rotate(${(1 - p) * -12 + Math.sin(t * 1.8) * 2}deg) scale(${1 + Math.sin(t * 2.2) * 0.02})`; } };
  }
  function chip(root, html, style) {
    const d = document.createElement('div');
    d.className = 'chip';
    d.innerHTML = html;
    if (style) d.style.cssText = style;
    root.appendChild(d);
    return { el: d, set(t, tIn, tOut) { const p = seg(t, tIn, 0.4, 'back.out(1.8)'); const f = tOut == null ? 1 : 1 - seg(t, tOut, 0.3); d.style.opacity = Math.min(p * 1.4, f); d.style.transform = `translateY(${(1 - p) * 24}px) scale(${0.85 + 0.15 * p})`; } };
  }
  function handle(root, text) {
    const d = document.createElement('div');
    d.className = 'handle';
    d.textContent = text || '@pulangkerumahid';
    root.appendChild(d);
    return d;
  }
  // pop helper for svg groups: scale in with overshoot at tIn, gentle float afterwards
  function pop(e, t, tIn, x, y, s, o) {
    o = o || {};
    const p = seg(t, tIn, o.dur || 0.5, o.ease || 'back.out(2)');
    const out = o.tOut == null ? 1 : 1 - seg(t, o.tOut, 0.3, 'power2.in');
    const fl = o.float == null ? 8 : o.float;
    tf(e, x + (o.dx || 0) * (1 - p), y + Math.sin(t * 1.9 + (o.ph || 0)) * fl + (o.dy == null ? 50 : o.dy) * (1 - p), (o.r || 0) + (1 - p) * (o.spin || 0) + Math.sin(t * 1.3 + (o.ph || 0)) * (o.wob || 0), Math.max(0.001, s * p * out));
    e.setAttribute('opacity', Math.min(1, p * 2) * out);
    return p;
  }

  window.TO = { C, el, g, tf, clamp, svgLayer, studio, sari, slab, shadowBlob, tile, checklist, doc, arrowCurve, magnifier, bars, contract, hourglass, calculator, coin, iconBall, scale, padlock, priceTag, folder, calendar, confetti, key, house, words, bigNum, chip, handle, pop, ICONS };
})();
