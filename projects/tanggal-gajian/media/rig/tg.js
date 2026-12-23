// tg.js: shared pieces for the "Tanggal Gajian" scenes.
// Everything is drawn from t alone (render(t)), so frames are exact and seekable.
(function () {
  const S = STUDIO;
  const root = () => S.root;
  const W = 1080, H = 1920;
  const el = (tag, cls, parent, html) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    (parent || root()).appendChild(e);
    return e;
  };
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const seg = (t, a, d, e) => S.seg(t, a, d, e);

  const TG = { el, clamp, seg, W, H };

  // full-screen soft backdrop: the same picture, blurred and brightened
  TG.backdrop = function (src, tint) {
    const b = el('div', 'backdrop');
    b.style.backgroundImage = `url(${src})`;
    if (tint) el('div', 'tint', null).style.background = tint;
    return b;
  };

  // a picture seen through a camera. iw/ih = picture size in px.
  // box = where it is framed {x,y,w,h,r}. view(cx,cy,z): point (cx,cy) of the picture
  // (0..1) goes to the box centre; z = 1 is "cover the box".
  TG.shot = function (src, iw, ih, box, opts) {
    opts = opts || {};
    const fr = el('div', 'shot' + (opts.card ? ' card' : ''));
    Object.assign(fr.style, { left: box.x + 'px', top: box.y + 'px', width: box.w + 'px', height: box.h + 'px', borderRadius: (box.r || 0) + 'px' });
    const im = el('img', '', fr);
    im.src = src;
    const cover = Math.max(box.w / iw, box.h / ih);
    const api = {
      fr, im, cover, box,
      view(cx, cy, z, free) {
        const s = cover * z, w = iw * s, h = ih * s;
        let x = box.w / 2 - cx * w, y = box.h / 2 - cy * h;
        if (!free) { x = clamp(x, box.w - w, 0); y = clamp(y, box.h - h, 0); }
        im.style.width = w + 'px'; im.style.height = h + 'px';
        im.style.transform = `translate(${x}px,${y}px)`;
        api._x = x; api._y = y; api._s = s;
        return api;
      },
      // screen position of a picture point (after view)
      at(px, py) { return [box.x + api._x + px * iw * api._s, box.y + api._y + py * ih * api._s]; },
      // a cut-out layer of the same picture (same size, transparent around the subject) that can
      // move on its own: o = {dx, dy, s, r, ox, oy} (ox/oy = pivot, 0..1 of the picture). Call after view.
      layer(lsrc) {
        const li = el('img', '', fr);
        li.src = lsrc;
        return {
          li,
          set(o) {
            o = o || {};
            const w = iw * api._s, h = ih * api._s;
            li.style.width = w + 'px'; li.style.height = h + 'px';
            li.style.transformOrigin = `${(o.ox == null ? 0.5 : o.ox) * w}px ${(o.oy == null ? 0.9 : o.oy) * h}px`;
            li.style.transform = `translate(${api._x + (o.dx || 0)}px,${api._y + (o.dy || 0)}px) rotate(${o.r || 0}deg) scale(${o.s || 1})`;
          },
        };
      },
    };
    return api;
  };

  // shining headline: dark outline layer + gold gradient + glow + white sweep
  TG.main = function (html, o) {
    o = Object.assign({ top: 230, size: 88, kind: 'gold' }, o || {});
    const w = el('div', 'main k-' + o.kind);
    Object.assign(w.style, { top: o.top + 'px', fontSize: o.size + 'px' });
    if (o.left != null) { w.style.left = o.left + 'px'; w.style.right = 'auto'; w.style.textAlign = 'left'; }
    if (o.italic) w.style.fontStyle = 'italic';
    const back = el('div', 'l back', w, html);
    const fill = el('div', 'l fill', w, html);
    const sweep = el('div', 'l sweep', w, html);
    [fill, sweep].forEach((l) => l.querySelectorAll('.emo').forEach((e) => (e.style.visibility = 'hidden')));
    return {
      w,
      set(t, at, sweeps, every) {
        const p = seg(t, at, 0.35, 'back.out(2.2)');
        w.style.opacity = clamp((t - at) / 0.15, 0, 1);
        w.style.transform = `scale(${0.8 + 0.2 * p})`;
        let k = -1;
        const n = sweeps || 1, gap = every || 1.2;
        for (let i = 0; i < n; i++) if (t >= at + 0.1 + i * gap) k = i;
        const q = k < 0 ? 0 : clamp((t - (at + 0.1 + k * gap)) / 0.6, 0, 1);
        sweep.style.backgroundPosition = `${130 - 160 * q}% 0`;
        sweep.style.opacity = k < 0 || q >= 1 ? 0 : 1;
      },
      hide(t, at) { if (t > at) w.style.opacity = clamp(1 - (t - at) / 0.3, 0, 1); },
    };
  };

  // small note text
  TG.note = function (text, top) {
    const n = el('div', 'note', null, text);
    n.style.top = top + 'px';
    return { n, set(t, at) { n.style.opacity = clamp((t - at) / 0.4, 0, 1); n.style.transform = `translateY(${12 * (1 - seg(t, at, 0.5))}px)`; } };
  };

  // a label chip that pops in
  TG.chip = function (text, cls) {
    const c = el('div', 'chip ' + (cls || ''), null, text);
    return {
      c,
      set(t, at, x, y, lit) {
        const p = seg(t, at, 0.4, 'back.out(2.6)');
        c.style.opacity = clamp((t - at) / 0.12, 0, 1);
        c.style.transform = `translate(${x}px,${y}px) translate(-50%,-50%) scale(${0.5 + 0.5 * p})`;
        if (lit != null) c.classList.toggle('lit', lit);
      },
    };
  };

  // twinkling gold sparkles in an area
  TG.sparkles = function (n, area, seed) {
    const r = S.rng(seed || 3), list = [];
    for (let i = 0; i < n; i++) {
      const s = el('div', 'spark', null, '<svg viewBox="0 0 20 20"><path d="M10 0C11 7 13 9 20 10C13 11 11 13 10 20C9 13 7 11 0 10C7 9 9 7 10 0Z" fill="#FFD66B"/></svg>');
      const sz = 18 + r() * 30;
      Object.assign(s.style, { left: area.x + r() * area.w + 'px', top: area.y + r() * area.h + 'px', width: sz + 'px', height: sz + 'px' });
      list.push({ s, ph: r(), sp: 0.6 + r() * 0.8 });
    }
    return { set(t, k) { list.forEach((o) => { const v = 0.5 + 0.5 * Math.sin((t * o.sp + o.ph) * Math.PI * 2); o.s.style.opacity = (k == null ? 1 : k) * v; o.s.style.transform = `scale(${0.5 + 0.6 * v}) rotate(${t * 40}deg)`; }); } };
  };

  // gold confetti falling
  TG.confetti = function (n, seed) {
    const r = S.rng(seed || 9), list = [];
    const cols = ['#F7A81B', '#FFD66B', '#00A39D', '#FFFFFF', '#E9B949'];
    for (let i = 0; i < n; i++) {
      const c = el('div', 'conf');
      c.style.background = cols[i % cols.length];
      list.push({ c, x: r() * W, d: r() * 1.4, sp: 260 + r() * 260, sw: 20 + r() * 50, rot: r() * 360, w: 12 + r() * 14 });
    }
    return { set(t, at) { list.forEach((o) => { const u = t - at - o.d; o.c.style.opacity = u > 0 ? 1 : 0; const y = -60 + u * o.sp; o.c.style.width = o.w + 'px'; o.c.style.transform = `translate(${o.x + Math.sin(u * 3) * o.sw}px,${y}px) rotate(${o.rot + u * 300}deg) scaleX(${Math.cos(u * 6)})`; }); } };
  };

  // soft dip between shots (in at the start, out at the end)
  TG.dip = function (opts) {
    const d = el('div', 'dip');
    return { set(t) { const D = S.D; const a = (opts && opts.noIn) ? 0 : clamp(1 - t / 0.2, 0, 1); const b = (opts && opts.noOut) ? 0 : clamp((t - (D - 0.2)) / 0.2, 0, 1); d.style.opacity = 0.6 * Math.max(a, b); } };
  };

  window.TG = TG;
})();
