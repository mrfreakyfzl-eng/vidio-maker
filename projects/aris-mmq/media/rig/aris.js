// aris.js: an animated Aris (the agent character) as an SVG puppet.
// ARIS.create(parent, {color: 'red'|'blue'|'black'}) -> rig; rig.set(pose) each frame.
// Pose (all optional): x, y (feet, px), s (scale), flip (true = mirror), lean (deg),
//   head (deg), nod (px), armL/armR: [raise, elbow] in deg (0,0 = hanging; raise > 0 lifts the
//   arm out and up; elbow > 0 bends the forearm in/up), legL/legR: lift in px (walking),
//   blink 0..1, mouth 0..1 (open), brow -1..1, happy 0..1 (closed smiling eyes), hop px.
// Helpers: ARIS.walk(t, speed) and ARIS.talk(t, on) and ARIS.blink(t, seed) give pose parts.
// rig.handL / rig.handR are <g> in the hands: append things to carry them.
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const OUT = '#1d1d1d', SKIN = '#f8d2b0', SKIN2 = '#ebb894', HAIR = '#3a2516';
  const PAL = {
    red:   { j: '#e0463d', j2: '#b3322b', p: '#8a2a25' },
    blue:  { j: '#2f6fd6', j2: '#2353a6', p: '#203f75' },
    black: { j: '#262626', j2: '#121212', p: '#1e1e1e' },
  };
  let uid = 0;
  const st = `stroke="${OUT}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"`;

  function arm(side, c) {
    // drawn hanging down from the shoulder (0,0); elbow at (0,104)
    return `
    <g data-k="up${side}">
      <rect x="-24" y="-14" width="48" height="128" rx="24" fill="${c.j}" ${st}/>
      <g data-k="lo${side}" transform="translate(0,104)">
        <rect x="-22" y="-12" width="44" height="104" rx="22" fill="${c.j}" ${st}/>
        <rect x="-20" y="80" width="40" height="16" rx="6" fill="#fff" ${st}/>
        <g data-k="hand${side}" transform="translate(0,118)">
          <circle r="24" fill="${SKIN}" ${st}/>
          <path d="M ${side === 'L' ? 14 : -14},-8 q ${side === 'L' ? 14 : -14},-6 ${side === 'L' ? 16 : -16},6" fill="none" ${st}/>
        </g>
      </g>
    </g>`;
  }

  function leg(c) {
    return `
      <rect x="-31" y="-6" width="62" height="200" rx="22" fill="${c.p}" ${st}/>
      <ellipse cx="0" cy="204" rx="46" ry="22" fill="#1a1a1a" ${st}/>
      <ellipse cx="-12" cy="196" rx="14" ry="5" fill="#555" opacity=".6"/>`;
  }

  function svg(c, id) {
    return `
<g data-k="root">
  <ellipse cx="0" cy="12" rx="150" ry="20" fill="#000" opacity=".16" data-k="shadow"/>
  <g data-k="body">
    <g data-k="legL" transform="translate(-38,-238)">${leg(c)}</g>
    <g data-k="legR" transform="translate(38,-238)">${leg(c)}</g>
    <g data-k="torso" transform="translate(0,-238)">
      <g data-k="shL" transform="translate(-86,-200)">${arm('L', c)}</g>
      <rect x="-22" y="-262" width="44" height="40" fill="${SKIN2}" ${st}/>
      <path d="M -92,-212 Q -104,-110 -80,14 L 80,14 Q 104,-110 92,-212 Q 52,-244 0,-240 Q -52,-244 -92,-212 Z" fill="${c.j}" ${st}/>
      <path d="M -36,-238 L 36,-238 L 0,-142 Z" fill="#fff" ${st}/>
      <path d="M -9,-234 L 9,-234 L 6,-214 L 15,-128 L 0,-108 L -15,-128 L -6,-214 Z" fill="#f6b92b" ${st}/>
      <path d="M -36,-238 L 0,-142 L -14,-118 L -56,-206 Z" fill="${c.j2}" ${st}/>
      <path d="M 36,-238 L 0,-142 L 14,-118 L 56,-206 Z" fill="${c.j2}" ${st}/>
      <circle cx="0" cy="-80" r="5" fill="${OUT}"/><circle cx="0" cy="-40" r="5" fill="${OUT}"/>
      <rect x="30" y="-190" width="46" height="18" rx="3" fill="#f6b92b" stroke="${OUT}" stroke-width="3"/>
      <text data-k="tag" x="53" y="-176.5" font-family="Poppins,Arial" font-weight="800" font-size="11" text-anchor="middle" fill="#3a2a00">AGENT</text>
      <g data-k="shR" transform="translate(86,-200)">${arm('R', c)}</g>
      <g data-k="head" transform="translate(0,-236)"><g transform="scale(1.2)">
        <circle cx="-94" cy="-98" r="20" fill="${SKIN}" ${st}/>
        <circle cx="94" cy="-98" r="20" fill="${SKIN}" ${st}/>
        <ellipse cx="0" cy="-104" rx="96" ry="104" fill="${SKIN}" ${st}/>
        <path d="M -78,-48 Q -60,4 0,8 Q 60,4 78,-48 Q 60,-16 0,-14 Q -60,-16 -78,-48 Z" fill="#c79a7c" opacity=".45"/>
        <path d="M -104,-88 Q -132,-160 -102,-200 Q -112,-228 -76,-234 Q -66,-266 -24,-258 Q -4,-284 32,-264 Q 72,-276 90,-240 Q 126,-234 112,-196 Q 134,-158 108,-90
                 Q 100,-124 90,-140 Q 78,-166 50,-172 Q 64,-152 58,-140 Q 28,-172 -8,-170 Q 4,-154 -2,-146
                 Q -38,-172 -72,-152 Q -90,-136 -96,-100 Z" fill="${HAIR}" ${st}/>
        <path d="M -60,-222 q 26,-26 60,-16 M 18,-238 q 34,-12 58,14 M -86,-170 q 4,-26 26,-40" fill="none" stroke="#5c3b25" stroke-width="6" stroke-linecap="round"/>
        <g data-k="browL" transform="translate(-38,-136)"><path d="M -22,4 Q 0,-10 22,0" fill="none" stroke="${HAIR}" stroke-width="10" stroke-linecap="round"/></g>
        <g data-k="browR" transform="translate(38,-136)"><path d="M -22,0 Q 0,-10 22,4" fill="none" stroke="${HAIR}" stroke-width="10" stroke-linecap="round"/></g>
        <g data-k="eyes">
          ${[-36, 36].map((x, i) => `
          <g transform="translate(${x},-98)">
            <g data-k="eyeOpen${i}">
              <ellipse rx="18" ry="22" fill="#fff" stroke="${OUT}" stroke-width="4"/>
              <circle cx="${i ? -1 : 1}" cy="3" r="13" fill="#2a1a12"/>
              <circle cx="${i ? -5 : -3}" cy="-3" r="4.5" fill="#fff"/>
              <rect data-k="lid${i}" x="-22" y="-26" width="44" height="0" fill="${SKIN}"/>
            </g>
            <path data-k="eyeHappy${i}" d="M -16,4 Q 0,-14 16,4" fill="none" stroke="${OUT}" stroke-width="6" stroke-linecap="round" opacity="0"/>
          </g>`).join('')}
        </g>
        <path d="M -6,-72 q 6,8 12,0" fill="none" stroke="#c48a6a" stroke-width="5" stroke-linecap="round"/>
        <ellipse cx="-62" cy="-58" rx="16" ry="9" fill="#ff9c8a" opacity=".45"/>
        <ellipse cx="62" cy="-58" rx="16" ry="9" fill="#ff9c8a" opacity=".45"/>
        <path d="M -30,-52 Q -16,-62 0,-56 Q 16,-62 30,-52 Q 14,-54 0,-50 Q -14,-54 -30,-52 Z" fill="${HAIR}"/>
        <path data-k="mouth" d="" fill="#7a2a24" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>
        <path d="M -8,-6 Q 0,6 8,-6 Z" fill="${HAIR}"/>
      </g></g>
    </g>
  </g>
</g>`;
  }

  function create(parent, opts) {
    opts = opts || {};
    const c = PAL[opts.color || 'blue'] || PAL.blue;
    const g = document.createElementNS(NS, 'g');
    g.innerHTML = svg(c, uid++);
    parent.appendChild(g);
    const k = {};
    g.querySelectorAll('[data-k]').forEach(e => { k[e.dataset.k] = e; });
    const rig = { el: g, handL: k.handL, handR: k.handR, parts: k };
    rig.set = function (p) {
      p = p || {};
      const s = p.s == null ? 1 : p.s, fx = p.flip ? -1 : 1;
      const hop = p.hop || 0;
      g.setAttribute('transform', `translate(${p.x || 0},${p.y || 0}) scale(${s * fx},${s})`);
      k.body.setAttribute('transform', `translate(0,${-hop})`);
      k.tag.setAttribute('transform', fx < 0 ? 'translate(106,0) scale(-1,1)' : '');
      k.shadow.setAttribute('transform', `scale(${1 - Math.min(0.4, hop / 300)},1)`);
      k.torso.setAttribute('transform', `translate(0,${-238 + (p.bob || 0)}) rotate(${p.lean || 0})`);
      k.head.setAttribute('transform', `translate(0,${-236 + (p.nod || 0)}) rotate(${p.head || 0})`);
      const aL = p.armL || [0, 0], aR = p.armR || [0, 0];
      k.upL.setAttribute('transform', `rotate(${aL[0] + 6})`);
      k.loL.setAttribute('transform', `translate(0,104) rotate(${-aL[1]})`);
      k.upR.setAttribute('transform', `rotate(${-aR[0] - 6})`);
      k.loR.setAttribute('transform', `translate(0,104) rotate(${aR[1]})`);
      const lL = p.legL || 0, lR = p.legR || 0;
      k.legL.setAttribute('transform', `translate(-38,${-238 - lL})`);
      k.legR.setAttribute('transform', `translate(38,${-238 - lR})`);
      const bl = Math.max(0, Math.min(1, p.blink || 0)), hp = p.happy || 0;
      [0, 1].forEach(i => {
        k['lid' + i].setAttribute('height', 52 * bl);
        k['eyeOpen' + i].setAttribute('opacity', hp > 0.5 ? 0 : 1);
        k['eyeHappy' + i].setAttribute('opacity', hp > 0.5 ? 1 : 0);
      });
      const br = (p.brow || 0) * -10;
      k.browL.setAttribute('transform', `translate(-38,${-136 + br}) rotate(${(p.brow || 0) * -6})`);
      k.browR.setAttribute('transform', `translate(38,${-136 + br}) rotate(${(p.brow || 0) * 6})`);
      const o = 0.25 + 0.75 * Math.max(0, Math.min(1, p.mouth == null ? 0.35 : p.mouth));
      const w = 30 - 6 * o;
      k.mouth.setAttribute('d', `M ${-w},-36 Q 0,-30 ${w},-36 Q ${w * 0.7},${-36 + 30 * o} 0,${-36 + 34 * o} Q ${-w * 0.7},${-36 + 30 * o} ${-w},-36 Z`);
    };
    rig.set({});
    return rig;
  }

  // walking in front view: legs lift in turn, body bobs and sways, arms swing
  function walk(t, speed) {
    const f = (speed || 1) * 2 * Math.PI * 1.8 * t;
    const a = Math.sin(f);
    return {
      legL: Math.max(0, a) * 30, legR: Math.max(0, -a) * 30,
      bob: -Math.abs(Math.cos(f)) * 8, lean: a * 2.5,
      armL: [10 + a * 18, 10], armR: [10 - a * 18, 10], head: -a * 2,
    };
  }
  // mouth movement for speech; `on` 0..1 fades it
  function talk(t, on) {
    if (!on) return 0.3;
    const v = 0.5 + 0.5 * Math.sin(t * 23) * Math.sin(t * 7.3 + 1) + 0.25 * Math.sin(t * 41);
    return 0.3 + on * Math.max(0, Math.min(1, v));
  }
  // natural blinks every ~2.5-4 s
  function blink(t, seed) {
    const per = 3.1 + (seed || 0) * 0.37, ph = ((t + (seed || 0) * 1.3) % per) / per;
    const d = (ph - 0.97) / 0.03;
    return d > 0 ? 1 - Math.abs(d * 2 - 1) : 0;
  }
  window.ARIS = { create, walk, talk, blink };
})();
