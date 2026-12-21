// jp.js: "Jalan Pulang" rig. Minimal flat shapes, teal #00A39D + gold #F7A81B + cream.
// Car (side view), people (front view, also used as busts in car windows), road world with
// parallax and tilt, CICILAN gauge, road signs, house, headline words. Needs studio.js.
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const C = {
    teal: '#00A39D', tealD: '#0B6E6A', tealDD: '#0B4F4C', tealL: '#8FD3CC', gold: '#F7A81B', goldD: '#C9820B',
    cream: '#FFF4E0', creamD: '#EFDDBB', skin: '#F7D2B4', skinD: '#E9B794', ink: '#21302F', white: '#FFFFFF',
    road: '#5E676A', roadD: '#4C5457', grass: '#7CC46A', grassD: '#5DAE55', rice: '#A6D66B', leaf: '#4FA35A',
    leafD: '#3A8A4A', trunk: '#8A5A3B', sky1: '#8ED3F2', sky2: '#FFE7B5',
  };
  let uid = 0;
  const id = p => `${p}${++uid}`;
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
  function lerpC(a, b, p) {
    const A = a.slice(1), B = b.slice(1);
    return '#' + [0, 2, 4].map(i => Math.round(parseInt(A.substr(i, 2), 16) * (1 - p) + parseInt(B.substr(i, 2), 16) * p)
      .toString(16).padStart(2, '0')).join('');
  }
  function svgLayer(root, z) {
    const s = el('svg', { width: 1080, height: 1920, viewBox: '0 0 1080 1920' });
    s.style.cssText = `position:absolute;left:0;top:0;z-index:${z || 0}`;
    root.appendChild(s);
    return s;
  }

  // ---------------------------------------------------------------- people
  // spec: {kind, skin, top, bottom, dress, hijab, hair, beard, glasses, kid, scale, prop}
  const PEOPLE = {
    raka: { top: C.teal, bottom: '#E8D8B8', hair: '#1F1B1A', beard: true, shoes: '#FFFFFF' },
    sari: { dress: '#7FC7BF', hijab: '#E6C98A', hem: C.gold, shoes: '#F3EBDD' },
    alya: { kid: true, dress: C.teal, hijab: '#F2C14E', bow: true, hem: C.gold, shoes: '#FFFFFF', prop: 'house' },
    alyaTeen: { dress: C.teal, hijab: '#F2C14E', hem: C.gold, shoes: '#FFFFFF', scale: 0.92 },
    alyaAdult: { dress: '#2E9C94', hijab: '#E9B949', hem: C.gold, shoes: '#F3EBDD', prop: 'baby' },
    kakek: { top: C.teal, vest: '#F1E3C6', bottom: '#E8D8B8', hair: '#D9D9D6', beard: true, beardGrey: true, glasses: true, shoes: '#6B4A33' },
    nenek: { dress: '#F4EAD6', hijab: '#FBF6EA', hem: '#D8B76A', glasses: true, shoes: '#E9DCC6' },
    suami: { top: '#167F79', batik: true, bottom: '#2D3436', hair: '#24201E', shoes: '#5A3E2B' },
    nara: { kid: true, dress: '#F4EAD6', hijab: '#2FB3AA', bow: true, hem: C.teal, shoes: '#FFFFFF', scale: 0.82 },
    bima: { kid: true, top: C.teal, bottom: '#E8D8B8', hair: '#2A2321', shoes: '#FFFFFF', scale: 0.7, tee: true },
    bimaAdult: { top: '#FFFFFF', bottom: '#E8D8B8', hair: '#2A2321', shoes: '#FFFFFF' },
    presenter: { top: '#0E9A93', bottom: '#EFE0C2', hijab: '#E9CF97', shoes: '#FFFFFF', prop: 'tablet', blouse: true },
    baby: { kid: true, top: '#F4EAD6', bottom: '#F4EAD6', hair: '#2A2321', scale: 0.45, tee: true },
  };

  function person(parent, kind, extra) {
    const sp = Object.assign({ skin: C.skin }, PEOPLE[kind] || {}, extra || {});
    const root = g(parent), body = g(root);
    const kid = !!sp.kid;
    const H = kid ? 0.78 : 1;               // body height factor
    const hipY = -150 * H, shY = -320 * H;
    const out = `stroke="${C.ink}" stroke-width="0" `;
    // legs
    const legs = [];
    for (const sx of [-1, 1]) {
      const lg = g(body);
      tf(lg, sx * 26, hipY);
      el('rect', { x: -19, y: 0, width: 38, height: -hipY - 14, rx: 16, fill: sp.dress ? sp.dress : sp.bottom }, lg);
      el('ellipse', { cx: sx * 6, cy: -hipY - 8, rx: 30, ry: 15, fill: sp.shoes || '#fff' }, lg);
      legs.push(lg);
    }
    // torso
    const tor = g(body);
    if (sp.dress) {
      el('path', { d: `M -62,${shY + 10} Q -70,${shY} -50,${shY - 6} L 50,${shY - 6} Q 70,${shY} 62,${shY + 10} L 98,-26 Q 0,-10 -98,-26 Z`, fill: sp.dress }, tor);
      el('path', { d: `M -96,-34 Q 0,-18 96,-34 L 98,-26 Q 0,-10 -98,-26 Z`, fill: sp.hem || C.gold }, tor);
      el('path', { d: `M -10,${shY + 30} L -6,-30`, stroke: '#000', 'stroke-opacity': 0.06, 'stroke-width': 10 }, tor);
    } else {
      el('path', { d: `M -66,${shY + 14} Q -70,${shY} -48,${shY - 6} L 48,${shY - 6} Q 70,${shY} 66,${shY + 14} L 60,${hipY + 8} L -60,${hipY + 8} Z`, fill: sp.top }, tor);
      if (sp.vest) el('path', { d: `M -50,${shY + 4} L -14,${shY + 70} L 14,${shY + 70} L 50,${shY + 4} L 56,${hipY + 6} L -56,${hipY + 6} Z`, fill: sp.vest }, tor);
      if (sp.batik) for (let i = 0; i < 7; i++) el('path', { d: `M ${-40 + (i % 3) * 36},${shY + 30 + Math.floor(i / 3) * 52} q 12,-16 24,0 q -12,16 -24,0`, fill: 'none', stroke: '#E9C46A', 'stroke-width': 4 }, tor);
      if (!sp.tee) {
        el('path', { d: `M -20,${shY - 4} L 0,${shY + 22} L 20,${shY - 4}`, fill: 'none', stroke: sp.vest ? sp.top : '#000', 'stroke-opacity': sp.vest ? 1 : 0.14, 'stroke-width': 7, 'stroke-linejoin': 'round' }, tor);
        el('path', { d: `M 0,${shY + 22} L 0,${hipY}`, stroke: '#000', 'stroke-opacity': 0.08, 'stroke-width': 4 }, tor);
      }
      if (sp.blouse) { el('path', { d: `M -62,${hipY - 4} Q 0,${hipY + 40} 62,${hipY - 4} L 60,${hipY + 8} L -60,${hipY + 8} Z`, fill: sp.top }, tor); for (let i = 0; i < 4; i++) el('circle', { cx: 0, cy: shY + 50 + i * 40, r: 5, fill: '#0B6E6A' }, tor); }
      if (kind === 'bima') el('path', { d: `M -16,${shY + 70} l 16,-14 l 16,14 v 18 h -32 z`, fill: C.gold }, tor);
    }
    // arms: shoulder pivot, upper + forearm (elbow pivot)
    const arms = [];
    for (const sx of [-1, 1]) {
      const sh = g(body);
      tf(sh, sx * 58, shY + 14);
      const sleeve = sp.dress || sp.top;
      el('rect', { x: -15, y: -6, width: 30, height: 86 * H, rx: 15, fill: sleeve }, sh);
      const el2 = g(sh);
      tf(el2, 0, 74 * H);
      el('rect', { x: -13, y: -4, width: 26, height: 76 * H, rx: 13, fill: sp.dress ? sleeve : (sp.tee ? sp.skin : sleeve) }, el2);
      el('circle', { cx: 0, cy: 76 * H, r: 15, fill: sp.skin }, el2);
      if (sp.dress) el('rect', { x: -14, y: 52 * H, width: 28, height: 8, rx: 4, fill: sp.hem || C.gold }, el2);
      arms.push({ sh, el: el2, sx });
    }
    // head
    const head = g(body);
    const hy = shY - 70;
    tf(head, 0, hy);
    const R = 74;
    if (sp.hijab) {
      el('path', { d: `M -96,8 Q -104,-96 0,-104 Q 104,-96 96,8 Q 112,96 70,118 Q 0,140 -70,118 Q -112,96 -96,8 Z`, fill: sp.hijab }, head);
      el('path', { d: `M -70,118 Q 0,150 70,118 L 76,150 Q 0,176 -76,150 Z`, fill: sp.hijab }, head);
    }
    el('rect', { x: -16, y: 50, width: 32, height: 40, fill: sp.skinD || C.skinD }, head);
    el('ellipse', { cx: 0, cy: 0, rx: sp.hijab ? 66 : R, ry: sp.hijab ? 72 : R + 2, fill: sp.skin }, head);
    if (!sp.hijab) { el('ellipse', { cx: -R + 2, cy: 6, rx: 11, ry: 16, fill: sp.skin }, head); el('ellipse', { cx: R - 2, cy: 6, rx: 11, ry: 16, fill: sp.skin }, head); }
    if (sp.hijab) el('path', { d: `M -70,-20 Q -64,-86 0,-88 Q 64,-86 70,-20 Q 50,-60 0,-62 Q -50,-60 -70,-20 Z`, fill: sp.hijab }, head);
    if (sp.bow) { el('circle', { cx: -66, cy: -56, r: 12, fill: lerpC(sp.hijab, '#000000', 0.1) }, head); el('path', { d: 'M -66,-56 l -24,-14 v 28 z M -66,-56 l 22,-16 v 30 z', fill: lerpC(sp.hijab, '#000000', 0.1) }, head); }
    if (sp.hair) el('path', { d: kid
      ? `M -72,-6 Q -80,-74 -10,-82 Q 66,-86 74,-10 Q 60,-44 20,-52 Q -20,-40 -72,-6 Z`
      : `M -76,-2 Q -86,-70 -30,-88 Q 30,-108 72,-70 Q 92,-46 76,-4 Q 70,-40 44,-50 Q 10,-30 -40,-50 Q -64,-40 -76,-2 Z`, fill: sp.hair }, head);
    if (sp.beard) el('path', { d: 'M -14,48 Q 0,66 14,48 Q 0,56 -14,48 Z', fill: sp.beardGrey ? '#CFCFCB' : '#2a2321' }, head);
    // face parts (animated)
    const eyes = g(head), mouth = el('path', { fill: '#8B3A2E' }, head), brows = g(head);
    for (const sx of [-1, 1]) {
      const e = g(eyes);
      tf(e, sx * 26, -2);
      el('ellipse', { cx: 0, cy: 0, rx: 11, ry: 13, fill: C.ink }, e);
      el('circle', { cx: 3, cy: -4, r: 3.6, fill: '#fff' }, e);
      el('path', { d: `M -14,-22 Q 0,${sx > 0 ? -30 : -30} 14,-22`, stroke: sp.hair && sp.hair !== '#D9D9D6' ? sp.hair : '#6b5a50', 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round' }, brows).setAttribute('transform', `translate(${sx * 26},-6)`);
      el('ellipse', { cx: sx * 44, cy: 24, rx: 12, ry: 7, fill: '#F28B82', opacity: 0.35 }, head);
    }
    if (sp.glasses) { for (const sx of [-1, 1]) el('circle', { cx: sx * 26, cy: -2, r: 20, fill: 'none', stroke: '#3b3b3b', 'stroke-width': 4 }, head); el('path', { d: 'M -6,-4 h 12', stroke: '#3b3b3b', 'stroke-width': 4 }, head); }
    if (sp.beardGrey && sp.hair) el('path', { d: 'M -30,40 Q 0,34 30,40', stroke: '#CFCFCB', 'stroke-width': 6, fill: 'none', 'stroke-linecap': 'round' }, head);
    // props
    let prop = null;
    if (sp.prop === 'tablet') {
      prop = g(body);
      tf(prop, 30, shY + 120);
      el('rect', { x: -44, y: -58, width: 88, height: 116, rx: 12, fill: '#0B6E6A', transform: 'rotate(-12)' }, prop);
      el('rect', { x: -36, y: -50, width: 72, height: 100, rx: 8, fill: '#5FD3CB', transform: 'rotate(-12)' }, prop);
      el('path', { d: 'M -30,-40 L 10,-48 L 20,-30 L -24,-22 Z', fill: '#fff', opacity: 0.35, transform: 'rotate(-12)' }, prop);
    }
    if (sp.prop === 'house') {
      prop = g(body);
      tf(prop, 0, shY + 70);
      el('path', { d: 'M -34,0 L 0,-30 L 34,0 V 34 H -34 Z', fill: C.teal, stroke: C.gold, 'stroke-width': 5, 'stroke-linejoin': 'round' }, prop);
      el('rect', { x: -9, y: 6, width: 18, height: 18, fill: C.cream }, prop);
    }
    if (sp.prop === 'baby') {
      prop = g(body);
      tf(prop, 10, shY + 60);
      el('ellipse', { cx: 0, cy: 10, rx: 52, ry: 34, fill: '#F4EAD6' }, prop);
      el('circle', { cx: 18, cy: -22, r: 28, fill: C.skin }, prop);
      el('path', { d: 'M -6,-34 Q 18,-60 44,-30 Q 30,-44 -6,-34 Z', fill: '#2A2321' }, prop);
      el('circle', { cx: 10, cy: -22, r: 3.5, fill: C.ink }, prop); el('circle', { cx: 28, cy: -22, r: 3.5, fill: C.ink }, prop);
      el('path', { d: 'M 12,-10 Q 19,-4 26,-10', stroke: '#8B3A2E', 'stroke-width': 3, fill: 'none' }, prop);
    }
    const sc = (sp.scale || 1);
    const P = { root, head, sp, kind, legs, arms };
    P.set = function (o) {
      o = o || {};
      const s = (o.s == null ? 1 : o.s) * sc;
      const bob = o.bob || 0, hop = o.hop || 0;
      root.setAttribute('transform', `translate(${o.x || 0},${(o.y || 0) - hop}) scale(${(o.flip ? -1 : 1) * s},${s})`);
      body.setAttribute('transform', `translate(0,${bob}) rotate(${o.lean || 0})`);
      tf(head, 0, hy + (o.nod || 0), o.tilt || 0);
      const A = [o.armL || [10, 10], o.armR || [10, 10]];
      arms.forEach((a, i) => {
        const [raise, bend] = A[i];
        tf(a.sh, a.sx * 58, shY + 14, a.sx * raise);
        tf(a.el, 0, 74 * H, a.sx * bend);
      });
      legs.forEach((lg, i) => {
        const lift = i === 0 ? (o.legL || 0) : (o.legR || 0);
        tf(lg, (i ? 1 : -1) * 26, hipY - Math.max(0, lift) * 0.3, lift * (i ? -1 : 1) * 0.4);
      });
      const bl = o.blink == null ? 1 : o.blink;
      eyes.setAttribute('transform', `translate(${(o.look || 0) * 6},0) scale(1,${Math.max(0.08, bl)})`);
      eyes.style.transformOrigin = '0px -2px';
      const m = o.mouth == null ? 0.25 : o.mouth, hap = o.happy == null ? 1 : o.happy;
      const w = 22 + 6 * hap, dy = 34;
      if (m < 0.1) mouth.setAttribute('d', `M ${-w},${dy} Q 0,${dy + 18 * hap - 6} ${w},${dy} Q 0,${dy + 14 * hap - 4} ${-w},${dy} Z`);
      else mouth.setAttribute('d', `M ${-w},${dy} Q 0,${dy - 4} ${w},${dy} Q ${w * 0.6},${dy + 10 + 34 * m} 0,${dy + 12 + 34 * m} Q ${-w * 0.6},${dy + 10 + 34 * m} ${-w},${dy} Z`);
      brows.setAttribute('transform', `translate(0,${-(o.brow || 0) * 8})`);
      if (prop && o.propY != null) tf(prop, sp.prop === 'baby' ? 10 : 0, shY + 70 + o.propY);
      if (prop && sp.prop === 'tablet') { tf(prop, 30 + (o.propX || 0), shY + 120 + (o.propDY || 0), o.propR || 0); prop.setAttribute('opacity', o.propOp == null ? 1 : o.propOp); }
    };
    P.set({});
    return P;
  }
  const blink = (t, seed) => { const p = (t + (seed || 0) * 1.37) % 3.1; return p < 0.12 ? Math.abs(p - 0.06) / 0.06 : 1; };
  const talk = (t, on) => on ? 0.15 + 0.35 * Math.abs(Math.sin(t * 13)) * (0.6 + 0.4 * Math.sin(t * 5.3)) : 0;
  // walk cycle: returns {legL, legR, bob, armL, armR}
  const walk = (t, k) => { const p = Math.sin(t * 9 * (k || 1)); return { legL: 40 * p, legR: -40 * p, bob: -Math.abs(Math.cos(t * 9 * (k || 1))) * 8, armL: [10 + 14 * p, 12], armR: [10 - 14 * p, 12] }; };

  // ---------------------------------------------------------------- car (side view, facing right)
  function car(parent, opt) {
    opt = opt || {};
    const root = g(parent), body = g(root);
    const clipId = id('win');
    const defs = el('defs', {}, root);
    el('clipPath', { id: clipId }, defs, `
      <path d="M -214,-212 Q -214,-232 -190,-232 L -78,-232 L -78,-150 L -214,-150 Z"/>
      <path d="M -62,-232 L 58,-232 Q 84,-232 104,-206 L 138,-152 L -62,-152 Z"/>`);
    const paint = opt.paint || C.teal;
    // shadow
    const shadow = el('ellipse', { cx: 0, cy: 2, rx: 270, ry: 18, fill: '#000', opacity: 0.14 }, root);
    root.insertBefore(shadow, body);
    // roof rack + luggage
    const rack = g(body);
    el('path', { d: 'M -200,-248 L 110,-248', stroke: '#3a3a3a', 'stroke-width': 12, 'stroke-linecap': 'round' }, rack);
    el('path', { d: 'M -170,-248 v 14 M 80,-248 v 14', stroke: '#3a3a3a', 'stroke-width': 10 }, rack);
    el('rect', { x: -176, y: -332, width: 160, height: 84, rx: 16, fill: C.cream }, rack);
    el('rect', { x: -176, y: -302, width: 160, height: 10, fill: C.creamD }, rack);
    el('path', { d: 'M -118,-332 q 22,-26 44,0', stroke: '#C9A15A', 'stroke-width': 9, fill: 'none' }, rack);
    el('rect', { x: -6, y: -318, width: 118, height: 70, rx: 6, fill: '#D9A86A' }, rack);
    el('text', { x: 53, y: -276, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': 26, fill: '#7A5230' }, rack).textContent = 'RUMAH';
    el('path', { d: 'M -150,-340 L -140,-246 M -40,-338 L -46,-246 M 4,-322 L 0,-246 M 106,-322 L 110,-246', stroke: C.gold, 'stroke-width': 6, 'stroke-linecap': 'round' }, rack);
    // body
    const bodyPath = 'M -262,-60 Q -270,-150 -248,-214 Q -236,-252 -186,-254 L 64,-254 Q 108,-252 134,-214 L 170,-160 Q 250,-150 264,-110 Q 274,-76 266,-52 Q 262,-30 236,-28 L -238,-28 Q -262,-30 -262,-60 Z';
    const bodyEl = el('path', { d: bodyPath, fill: paint }, body);
    el('path', { d: 'M -250,-130 Q -200,-138 60,-136 L 250,-122', stroke: '#fff', 'stroke-opacity': 0.14, 'stroke-width': 10, fill: 'none' }, body);
    el('path', { d: 'M -258,-74 L 262,-86', stroke: C.gold, 'stroke-width': 8, 'stroke-linecap': 'round' }, body);
    el('path', { d: 'M -70,-150 L -70,-40 M 150,-130 L 150,-60', stroke: '#000', 'stroke-opacity': 0.12, 'stroke-width': 4 }, body);
    el('rect', { x: -30, y: -126, width: 34, height: 8, rx: 4, fill: '#000', opacity: 0.18 }, body);
    el('rect', { x: 92, y: -122, width: 30, height: 8, rx: 4, fill: '#000', opacity: 0.18 }, body);
    // windows: interior, occupants (clipped), glare
    const win = g(body);
    el('path', { d: 'M -214,-212 Q -214,-232 -190,-232 L -78,-232 L -78,-150 L -214,-150 Z M -62,-232 L 58,-232 Q 84,-232 104,-206 L 138,-152 L -62,-152 Z', fill: '#E9F4F1' }, win);
    const seats = g(win, { 'clip-path': `url(#${clipId})` });
    el('rect', { x: -214, y: -232, width: 360, height: 90, fill: '#D8C7A8', opacity: 0.35 }, seats);
    const occ = g(win, { 'clip-path': `url(#${clipId})` });
    const glare = el('path', { d: 'M -200,-150 L -150,-232 L -120,-232 L -170,-150 Z M -20,-152 L 30,-232 L 50,-232 L 0,-152 Z', fill: '#fff', opacity: 0.28 }, win);
    el('path', { d: 'M -78,-232 v 82 M -62,-232 v 80', stroke: paint, 'stroke-width': 16 }, win);
    // mirror, eye (headlight), smile, signal, bumper
    el('path', { d: 'M 124,-176 q 22,-10 30,6 q -10,10 -30,6 z', fill: lerpC(paint, '#000000', 0.15) }, body);
    const eye = g(body);
    tf(eye, 222, -110);
    el('circle', { r: 34, fill: '#FFF8E6', stroke: C.gold, 'stroke-width': 6 }, eye);
    const pupil = el('circle', { cx: 10, cy: 0, r: 15, fill: C.ink }, eye);
    el('circle', { cx: 15, cy: -6, r: 5, fill: '#fff' }, eye);
    const lid = el('path', { d: 'M -36,-36 H 36 V -36 H -36 Z', fill: paint }, eye);
    el('path', { d: 'M 196,-60 Q 226,-46 254,-66', stroke: C.ink, 'stroke-width': 6, fill: 'none', 'stroke-linecap': 'round', opacity: 0.7 }, body);
    const sig = el('ellipse', { cx: 256, cy: -142, rx: 10, ry: 7, fill: '#F59E0B', opacity: 0.35 }, body);
    el('rect', { x: -268, y: -58, width: 40, height: 22, rx: 8, fill: '#E2584B' }, body);
    el('path', { d: 'M -262,-34 H 266', stroke: '#000', 'stroke-opacity': 0.18, 'stroke-width': 8, 'stroke-linecap': 'round' }, body);
    // wheels
    const wheels = [];
    for (const wx of [-158, 160]) {
      const w = g(root);
      tf(w, wx, -30);
      el('circle', { r: 58, fill: '#2C2F31' }, w);
      const hub = g(w);
      el('circle', { r: 33, fill: '#F2E9D6' }, hub);
      for (let k = 0; k < 6; k++) el('rect', { x: -4, y: -31, width: 8, height: 22, rx: 3, fill: '#D9CDB4', transform: `rotate(${k * 60})` }, hub);
      el('circle', { r: 9, fill: '#C9BB9C' }, hub);
      wheels.push({ w, hub });
      // arch
      el('path', { d: `M ${wx - 74},-34 A 74 74 0 0 1 ${wx + 74},-34`, fill: 'none', stroke: lerpC(paint, '#000000', 0.25), 'stroke-width': 10 }, body);
    }
    // exhaust puffs
    const puffs = g(root);
    const puffEls = [0, 1, 2, 3].map(() => el('circle', { r: 10, fill: '#fff', opacity: 0 }, puffs));
    const people = [];
    const Car = { root, body, occ, rack, eye, wheels, people, bodyEl };
    Car.seat = function (kind, x, extra, s) {  // x in car coords; heads show through windows
      const p = person(occ, kind, extra);
      p.seatX = x; p.seatS = s || 0.34;
      people.push(p);
      return p;
    };
    Car.set = function (o) {
      o = o || {};
      const s = o.s == null ? 1 : o.s;
      root.setAttribute('transform', `translate(${o.x || 0},${o.y || 0}) rotate(${o.rot || 0}) scale(${(o.flip ? -1 : 1) * s},${s})`);
      const bob = o.bob || 0;
      body.setAttribute('transform', `translate(0,${bob}) rotate(${o.pitch || 0},0,-40)`);
      wheels.forEach(W => W.hub.setAttribute('transform', `rotate(${o.wheel || 0})`));
      pupil.setAttribute('cx', 10 + (o.look || 0) * 8);
      const bl = o.blink == null ? 1 : o.blink;
      lid.setAttribute('d', `M -38,-38 H 38 V ${-38 + 76 * (1 - bl)} H -38 Z`);
      sig.setAttribute('opacity', o.signal ? (Math.floor(o.signal * 2.5) % 2 ? 1 : 0.3) : 0.3);
      sig.setAttribute('fill', o.signal ? '#FFB020' : '#F59E0B');
      if (o.paint) { bodyEl.setAttribute('fill', o.paint); }
      rack.style.display = o.noRack ? 'none' : '';
      const sm = o.smoke == null ? 1 : o.smoke, T = o.t || 0;
      puffEls.forEach((p, i) => {
        const ph = ((T * 1.3 + i / 4) % 1);
        p.setAttribute('cx', -270 - ph * 90); p.setAttribute('cy', -44 - ph * 30);
        p.setAttribute('r', 8 + ph * 22); p.setAttribute('opacity', sm * 0.35 * (1 - ph));
      });
    };
    Car.set({});
    return Car;
  }

  // ---------------------------------------------------------------- world (side view, parallax)
  function tree(parent, x, y, k, col) {
    const t = g(parent);
    tf(t, x, y, 0, k);
    el('path', { d: 'M -10,0 L -6,-120 Q -40,-150 -70,-160 M -6,-120 Q 30,-150 70,-170 M -6,-120 L 10,0 Z', stroke: C.trunk, 'stroke-width': 16, fill: C.trunk, 'stroke-linecap': 'round' }, t);
    const c = col || [C.leafD, C.leaf, '#6BBF62'];
    el('ellipse', { cx: 0, cy: -190, rx: 150, ry: 60, fill: c[0] }, t);
    el('ellipse', { cx: -70, cy: -210, rx: 90, ry: 50, fill: c[1] }, t);
    el('ellipse', { cx: 60, cy: -222, rx: 100, ry: 52, fill: c[1] }, t);
    el('ellipse', { cx: 0, cy: -236, rx: 80, ry: 40, fill: c[2] }, t);
    return t;
  }
  function world(svg, opt) {
    opt = Object.assign({ horizon: 1060, road: 1390, trees: true, lamps: false, field: 'rice', seed: 3 }, opt || {});
    const W = { opt };
    const defs = el('defs', {}, svg);
    const sg = id('sky');
    const skyGrad = el('linearGradient', { id: sg, x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
    W.s1 = el('stop', { offset: '0%', 'stop-color': C.sky1 }, skyGrad);
    W.s2 = el('stop', { offset: '100%', 'stop-color': C.sky2 }, skyGrad);
    W.sky = el('rect', { x: -600, y: -600, width: 2400, height: 3200, fill: `url(#${sg})` }, svg);
    W.sun = g(svg);
    el('circle', { r: 150, fill: '#FFF3C4', opacity: 0.45 }, W.sun);
    el('circle', { r: 80, fill: '#FFF7DA' }, W.sun);
    tf(W.sun, opt.sunX || 840, opt.sunY || 520);
    W.clouds = g(svg);
    const R = STUDIO.rng(opt.seed);
    for (let i = 0; i < 6; i++) {
      const c = g(W.clouds);
      const cx = i * 420 - 400, cy = 260 + R() * 360, k = 0.6 + R() * 0.6;
      tf(c, cx, cy, 0, k);
      el('path', { d: 'M -120,0 Q -120,-50 -60,-50 Q -40,-100 20,-90 Q 80,-110 100,-50 Q 150,-46 140,0 Z', fill: '#fff', opacity: 0.85 }, c);
    }
    W.tilt = g(svg);                       // everything that tilts on a slope
    W.hills = g(W.tilt);
    W.far = g(W.tilt);
    W.field = g(W.tilt);
    W.mid = g(W.tilt);
    W.roadG = g(W.tilt);
    W.props = g(W.tilt);                   // signs etc. (moved by the scene)
    W.carL = g(W.tilt);                    // the car goes here
    W.near = g(W.tilt);
    const X0 = -2200, X1 = 3400, TW = 1200;
    const hz = opt.horizon, rd = opt.road;
    // hills
    let d = `M ${X0},${hz + 40}`;
    for (let x = X0; x <= X1; x += 300) d += ` Q ${x + 150},${hz - 120 - ((x / 300) % 2 ? 40 : 0)} ${x + 300},${hz + 10}`;
    W.hillEl = el('path', { d: d + ` L ${X1},${hz + 400} L ${X0},${hz + 400} Z`, fill: '#9FD3B0' }, W.hills);
    // far tree line
    for (let x = X0; x < X1; x += 140) el('ellipse', { cx: x + R() * 40, cy: hz + 10, rx: 80, ry: 34 + R() * 12, fill: '#6FBF83' }, W.far);
    // field
    W.fieldEl = el('rect', { x: X0, y: hz + 20, width: X1 - X0, height: rd - hz, fill: opt.field === 'rice' ? C.rice : C.grass }, W.field);
    for (let k = 0; k < 6; k++) el('path', { d: `M ${X0},${hz + 50 + k * ((rd - hz) / 6)} H ${X1}`, stroke: '#8CC45A', 'stroke-width': 6, opacity: 0.5 }, W.field);
    // mid: trees / lamps (repeating tile)
    W.midTile = g(W.mid);
    for (let rep = -2; rep <= 3; rep++) {
      const base = rep * TW;
      if (opt.trees) {
        tree(W.midTile, base + 160, rd - 40, 0.9);
        tree(W.midTile, base + 760, rd - 50, 1.05);
      }
      if (opt.lamps) {
        const L = g(W.midTile);
        tf(L, base + 460, rd - 20);
        el('path', { d: 'M 0,0 V -330 Q 0,-360 40,-360', stroke: '#6b7072', 'stroke-width': 10, fill: 'none' }, L);
        el('circle', { cx: 48, cy: -350, r: 16, fill: '#FFD98A' }, L);
        el('circle', { cx: 48, cy: -350, r: 40, fill: '#FFD98A', opacity: 0.25, class: 'glow' }, L);
      }
    }
    // road
    W.roadEl = el('rect', { x: X0, y: rd, width: X1 - X0, height: 900, fill: C.road }, W.roadG);
    el('rect', { x: X0, y: rd, width: X1 - X0, height: 10, fill: '#EDEDED', opacity: 0.8 }, W.roadG);
    W.dash = g(W.roadG);
    for (let x = X0; x < X1; x += 200) el('rect', { x, y: rd + 120, width: 110, height: 10, rx: 5, fill: '#fff', opacity: 0.85 }, W.dash);
    el('rect', { x: X0, y: rd + 230, width: X1 - X0, height: 700, fill: C.grassD }, W.roadG);
    // near bushes
    W.nearTile = g(W.near);
    for (let rep = -2; rep <= 3; rep++) for (let k = 0; k < 3; k++)
      el('ellipse', { cx: rep * TW + k * 400 + 120, cy: rd + 300, rx: 150, ry: 70, fill: k % 2 ? '#5DAE55' : '#4F9E4C' }, W.nearTile);
    W.TW = TW;
    W.update = function (o) {
      const dist = o.dist || 0;
      const m = (v, f) => -((v * f) % TW);
      W.midTile.setAttribute('transform', `translate(${m(dist, 0.6)},0)`);
      W.dash.setAttribute('transform', `translate(${-((dist) % 200)},0)`);
      W.nearTile.setAttribute('transform', `translate(${m(dist, 1.35)},0)`);
      W.far.setAttribute('transform', `translate(${-((dist * 0.15) % 140)},0)`);
      W.hills.setAttribute('transform', `translate(${-((dist * 0.05) % 600)},0)`);
      W.clouds.setAttribute('transform', `translate(${-((dist * 0.03 + (o.t || 0) * (o.cloud || 8)) % 420)},0)`);
      W.tilt.setAttribute('transform', `rotate(${-(o.slope || 0)},${o.px || 540},${o.py || rd})`);
      if (o.sky) { W.s1.setAttribute('stop-color', o.sky[0]); W.s2.setAttribute('stop-color', o.sky[1]); }
      if (o.sunY != null) tf(W.sun, o.sunX || 840, o.sunY);
      if (o.dim != null) { W.fieldEl.setAttribute('fill', lerpC(opt.field === 'rice' ? C.rice : C.grass, '#8FA58A', o.dim)); W.hillEl.setAttribute('fill', lerpC('#9FD3B0', '#A7B5AD', o.dim)); }
    };
    return W;
  }

  // ---------------------------------------------------------------- signs
  function sign(parent, o) {
    const s = g(parent);
    const w = o.w || 520, h = o.h || 200, post = o.post == null ? 260 : o.post;
    if (post) for (const px of [-w * 0.3, w * 0.3]) el('rect', { x: px - 9, y: -post, width: 18, height: post, fill: '#9AA3A6' }, s);
    if (o.diamond) {
      el('rect', { x: -h / 2, y: -post - h - 10, width: h, height: h, rx: 18, fill: o.fill || '#F5C518', stroke: '#2b2b2b', 'stroke-width': 8, transform: `rotate(45,0,${-post - h / 2 - 10})` }, s);
    } else {
      el('rect', { x: -w / 2, y: -post - h, width: w, height: h, rx: 26, fill: o.fill || C.teal, stroke: o.stroke || C.gold, 'stroke-width': 10 }, s);
    }
    const lines = (o.text || '').split('\n');
    lines.forEach((ln, i) => {
      el('text', { x: o.arrow ? -40 : 0, y: -post - h / 2 + (i - (lines.length - 1) / 2) * (o.size || 50) * 1.1 + (o.size || 50) * 0.36,
        'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': o.size || 50, fill: o.color || '#fff' }, s).textContent = ln;
    });
    if (o.arrow) el('path', { d: `M ${w / 2 - 150},${-post - h / 2 - 16} h 60 v -26 l 50,42 l -50,42 v -26 h -60 z`, fill: C.gold }, s);
    if (o.up) el('path', { d: `M 0,${-post - h / 2 - 70} l 44,52 h -26 v 60 h -36 v -60 h -26 z`, fill: '#2b2b2b' }, s);
    return s;
  }

  // ---------------------------------------------------------------- gauge (CICILAN)
  function gauge(parent, r) {
    r = r || 300;
    const G = g(parent);
    el('circle', { r: r + 34, fill: C.gold }, G);
    el('circle', { r: r + 20, fill: '#E9A21A' }, G);
    el('circle', { r: r + 8, fill: C.cream }, G);
    const pol = (a, rr) => [rr * Math.sin(a * Math.PI / 180), -rr * Math.cos(a * Math.PI / 180)];
    const arc = (a0, a1, col) => {
      const [x0, y0] = pol(a0, r * 0.78), [x1, y1] = pol(a1, r * 0.78);
      el('path', { d: `M ${x0},${y0} A ${r * 0.78} ${r * 0.78} 0 0 1 ${x1},${y1}`, stroke: col, 'stroke-width': r * 0.16, fill: 'none', 'stroke-linecap': 'butt' }, G);
    };
    arc(-120, -60, '#2FA84F'); arc(-60, -5, '#9BCB3C'); arc(-5, 45, '#F6C21C'); arc(45, 85, '#F59B23'); arc(85, 120, '#EF6A1E');
    el('text', { x: 0, y: r * 0.42, 'text-anchor': 'middle', 'font-family': 'Poppins', 'font-weight': 800, 'font-size': r * 0.17, fill: C.tealDD, 'letter-spacing': 4 }, G).textContent = 'CICILAN';
    const needle = g(G);
    el('path', { d: `M -${r * 0.05},0 L 0,${-r * 0.74} L ${r * 0.05},0 Z`, fill: '#fff', stroke: '#C9BFAF', 'stroke-width': 3, 'stroke-linejoin': 'round' }, needle);
    el('circle', { r: r * 0.12, fill: C.teal, stroke: C.gold, 'stroke-width': 8 }, G);
    const lock = g(G);
    el('path', { d: `M -${r * 0.09},-${r * 0.08} v -${r * 0.08} a ${r * 0.09} ${r * 0.09} 0 0 1 ${r * 0.18} 0 v ${r * 0.08}`, stroke: C.goldD, 'stroke-width': r * 0.035, fill: 'none' }, lock);
    el('rect', { x: -r * 0.14, y: -r * 0.1, width: r * 0.28, height: r * 0.22, rx: r * 0.04, fill: C.gold }, lock);
    el('circle', { cx: 0, cy: r * 0.0, r: r * 0.03, fill: C.goldD }, lock);
    const spark = g(G);
    for (let k = 0; k < 8; k++) el('path', { d: `M 0,${-r * 0.3} v ${-r * 0.1}`, stroke: '#FFE08A', 'stroke-width': 8, 'stroke-linecap': 'round', transform: `rotate(${k * 45})` }, spark);
    const Gg = { root: G, needle, lock, spark };
    Gg.set = function (o) {
      const v = clamp(o.v || 0, 0, 1);
      const a = -120 + 240 * v + (o.wob || 0);
      needle.setAttribute('transform', `rotate(${a})`);
      const lp = o.lock || 0;
      const [lx, ly] = pol(a, r * 0.42);
      lock.setAttribute('transform', `translate(${lx},${ly - (1 - lp) * 260}) scale(${0.6 + 0.4 * lp})`);
      lock.setAttribute('opacity', lp > 0 ? 1 : 0);
      const sp = o.spark || 0;
      spark.setAttribute('transform', `translate(${lx},${ly}) scale(${0.5 + sp})`);
      spark.setAttribute('opacity', sp > 0 && sp < 1 ? 1 - sp : 0);
      G.setAttribute('transform', `translate(${o.x || 0},${o.y || 0}) scale(${o.s == null ? 1 : o.s})`);
    };
    return Gg;
  }
  // dashboard POV: teal dash band, vents, steering wheel, hands
  function dash(parent, o) {
    const D = g(parent);
    el('path', { d: 'M -100,1180 Q 540,1080 1180,1180 L 1180,2000 L -100,2000 Z', fill: '#16827C' }, D);
    el('path', { d: 'M -100,1180 Q 540,1080 1180,1180', stroke: '#2AB0A7', 'stroke-width': 14, fill: 'none' }, D);
    for (const vx of [70, 930]) { el('rect', { x: vx - 60, y: 1330, width: 120, height: 230, rx: 26, fill: '#2C3335', stroke: C.gold, 'stroke-width': 8 }, D); for (let k = 0; k < 5; k++) el('rect', { x: vx - 48, y: 1352 + k * 42, width: 96, height: 12, rx: 6, fill: '#475052' }, D); }
    const wheel = g(D);
    el('path', { d: 'M 120,2050 Q 120,1650 540,1650 Q 960,1650 960,2050', stroke: '#2C3335', 'stroke-width': 70, fill: 'none' }, wheel);
    const hands = g(D);
    for (const hx of [230, 850]) { el('ellipse', { cx: hx, cy: 1760, rx: 58, ry: 46, fill: C.skin }, hands); el('rect', { x: hx - 60, y: 1790, width: 120, height: 200, rx: 40, fill: C.teal }, hands); }
    return { root: D, wheel, hands };
  }

  // ---------------------------------------------------------------- house (front view)
  function house(parent, o) {
    o = o || {};
    const H = g(parent);
    el('rect', { x: -330, y: -330, width: 660, height: 330, fill: o.wall || '#FFF1DA' }, H);
    el('path', { d: 'M -380,-320 L 0,-520 L 380,-320 Z', fill: o.roof || C.teal }, H);
    el('path', { d: 'M -380,-320 L 0,-520 L 380,-320', stroke: lerpC(o.roof || C.teal, '#000000', 0.25), 'stroke-width': 14, fill: 'none', 'stroke-linejoin': 'round' }, H);
    const door = g(H);
    el('rect', { x: 60, y: -230, width: 120, height: 230, rx: 8, fill: '#8B5A3C' }, H);
    const doorLeaf = el('rect', { x: 60, y: -230, width: 120, height: 230, rx: 8, fill: '#A86F48' }, door);
    el('circle', { cx: 160, cy: -110, r: 7, fill: C.gold }, door);
    for (const wx of [-240, -100]) { el('rect', { x: wx, y: -230, width: 110, height: 110, rx: 8, fill: '#FFD98A', stroke: '#8B5A3C', 'stroke-width': 10 }, H); el('path', { d: `M ${wx + 55},-230 v 110 M ${wx},-175 h 110`, stroke: '#8B5A3C', 'stroke-width': 6 }, H); }
    const lamp = el('circle', { cx: 210, cy: -260, r: 14, fill: '#FFE3A1' }, H);
    const glow = el('circle', { cx: 210, cy: -260, r: 60, fill: '#FFE3A1', opacity: 0.35 }, H);
    el('rect', { x: -360, y: 0, width: 720, height: 22, fill: '#D9C7A6' }, H);
    return { root: H, door, doorLeaf, lamp, glow,
      open(p) { door.setAttribute('transform', `translate(${60},0) scale(${1 - 0.85 * p},1) translate(-60,0)`); } };
  }

  // ---------------------------------------------------------------- HTML text helpers
  // headline: "Text with *gold words*". Words pop in one by one (0.2 s), fade out at tOut.
  function headline(root, cls, text, style) {
    const d = document.createElement('div');
    d.className = 'hl ' + (cls || '');
    if (style) d.style.cssText = style;
    let gold = false;
    d.innerHTML = text.split(/\s+/).map(w => {
      let s = w, open = s.startsWith('*'), close = s.endsWith('*');
      s = s.replace(/\*/g, '');
      if (open) gold = true;
      const h = `<span class="w${gold ? ' g' : ''}">${s}</span>`;
      if (close) gold = false;
      return h;
    }).join(' ');
    root.appendChild(d);
    const ws = [...d.querySelectorAll('.w')];
    return {
      el: d,
      set(t, tIn, tOut) {
        ws.forEach((w, i) => {
          const p = STUDIO.seg(t, tIn + i * 0.07, 0.22, 'back.out(2)');
          w.style.opacity = Math.min(1, p * 1.5);
          w.style.transform = `translateY(${(1 - p) * 26}px) scale(${0.86 + 0.14 * p})`;
        });
        const f = tOut == null ? 1 : 1 - STUDIO.seg(t, tOut, 0.35, 'power1.in');
        d.style.opacity = f;
      },
    };
  }
  function handle(root, text) {
    const d = document.createElement('div');
    d.className = 'handle';
    d.textContent = text || '@pulangkerumahid';
    root.appendChild(d);
    return d;
  }
  // light leak + golden dust (in an svg)
  function dust(svg, n, seed, color) {
    const R = STUDIO.rng(seed || 11), ps = [];
    const G = g(svg);
    for (let i = 0; i < (n || 26); i++) ps.push({ e: el('circle', { r: 2 + R() * 5, fill: color || '#FFE6A3' }, G), x: R() * 1080, y: R() * 1920, sp: 10 + R() * 30, ph: R() * 6 });
    return { root: G, set(t, op) { ps.forEach(p => { p.e.setAttribute('cx', (p.x + Math.sin(t * 0.6 + p.ph) * 30) % 1080); p.e.setAttribute('cy', (p.y - t * p.sp + 1920 * 4) % 1920); p.e.setAttribute('opacity', (op == null ? 0.6 : op) * (0.4 + 0.6 * Math.abs(Math.sin(t + p.ph)))); }); } };
  }
  function leak(svg, x, y, col) {
    const gid = id('leak');
    const defs = el('defs', {}, svg);
    const rg = el('radialGradient', { id: gid }, defs);
    el('stop', { offset: '0%', 'stop-color': col || '#FFD27A', 'stop-opacity': 0.75 }, rg);
    el('stop', { offset: '100%', 'stop-color': col || '#FFD27A', 'stop-opacity': 0 }, rg);
    const e = el('ellipse', { cx: x, cy: y, rx: 700, ry: 900, fill: `url(#${gid})` }, svg);
    return e;
  }
  function rays(svg, x, y, n, col) {
    const G = g(svg);
    for (let k = 0; k < (n || 7); k++) el('path', { d: `M 0,0 L ${-60 + k * 10},1600 L ${40 + k * 10},1600 Z`, fill: col || '#FFF1B8', opacity: 0.22, transform: `rotate(${-30 + k * 9})` }, G);
    tf(G, x, y);
    return G;
  }

  window.JP = { C, el, g, tf, lerpC, clamp, svgLayer, person, car, world, tree, sign, gauge, dash, house, headline, handle, dust, leak, rays, blink, talk, walk, NS };
})();
