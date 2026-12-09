/* Lumidari site behaviour. Animations use anime.js (assets/vendor). */
(() => {
  'use strict';
  const A = window.anime || null;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const FINE = matchMedia('(pointer: fine)').matches;
  const WA = '916305051175';
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const anim = (t, p) => (A && !RM) ? A.animate(t, p) : null;
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fmt = s => esc(s).replace(/\*([^*\n]+)\*/g, '<b>$1</b>');
  const now = () => new Date().toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit' });
  const onView = (els, fn, opts = { threshold: 0.18 }) => {
    if (!('IntersectionObserver' in window)) { els.forEach(fn); return; }
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); fn(e.target); } }), opts);
    els.forEach(el => io.observe(el));
  };

  /* ---------- header ---------- */
  $$('.dd').forEach(dd => {
    const btn = $('.ddbtn', dd);
    const set = open => { dd.classList.toggle('open', open); btn.setAttribute('aria-expanded', open); };
    btn.addEventListener('click', () => set(!dd.classList.contains('open')));
    if (FINE) { dd.addEventListener('mouseenter', () => set(true)); dd.addEventListener('mouseleave', () => set(false)); }
    document.addEventListener('click', e => { if (!dd.contains(e.target)) set(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
  });
  const mb = $('.menubtn'), mn = $('#mobnav');
  if (mb && mn) {
    const set = open => {
      mn.hidden = !open; mb.setAttribute('aria-expanded', open);
      mb.innerHTML = `<svg class="ico" aria-hidden="true"><use href="#i-${open ? 'close' : 'menu'}"/></svg>`; mb.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      document.body.style.overflow = open ? 'hidden' : '';
      if (open) anim($$('a,.moblab', mn), { opacity: [0, 1], translateY: [14, 0], delay: A ? A.stagger(25) : 0, duration: 420, ease: 'outCubic' });
    };
    mb.addEventListener('click', () => set(mn.hidden));
    mn.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !mn.hidden) set(false); });
  }

  /* ---------- scroll progress ---------- */
  const bar = $('.progress i');
  if (bar) {
    let tick = false;
    const upd = () => { const h = document.documentElement; const p = h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight); bar.style.transform = `scaleX(${p})`; tick = false; };
    addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true });
    upd();
  }

  /* ---------- reveal on scroll ---------- */
  onView($$('[data-r]'), el => el.classList.add('in'), { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

  /* ---------- split headings ---------- */
  $$('.split').forEach(h => {
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(part => {
            if (!part) return;
            if (/^\s+$/.test(part)) frag.appendChild(document.createTextNode(part));
            else { const s = document.createElement('span'); s.className = 'w'; s.textContent = part; frag.appendChild(s); }
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    walk(h);
  });
  onView($$('.split'), h => {
    const ws = $$('.w', h);
    if (!A || RM) { h.classList.add('done'); return; }
    A.animate(ws, { opacity: [0, 1], translateY: ['0.6em', '0em'], rotate: [5, 0], delay: A.stagger(55), duration: 800, ease: 'outExpo', onComplete: () => h.classList.add('done') });
  });

  /* ---------- counters ---------- */
  onView($$('[data-count]'), el => {
    const n = +el.dataset.count; if (!A || RM) return;
    const o = { v: 0 };
    A.animate(o, { v: n, duration: 1600, ease: 'outExpo', onUpdate: () => { el.textContent = Math.round(o.v).toLocaleString('en-IN'); } });
  });

  /* ---------- lightbox ---------- */
  const lb = $('#lb');
  if (lb) {
    document.addEventListener('click', e => {
      const z = e.target.closest('[data-zoom]'); if (!z) return;
      e.preventDefault();
      $('#lbImg').src = z.dataset.zoom; $('#lbImg').alt = z.dataset.cap || ''; $('#lbCap').textContent = z.dataset.cap || '';
      lb.showModal(); anim($('#lbImg'), { scale: [.92, 1], opacity: [0, 1], duration: 400, ease: 'outCubic' });
    });
    $('#lbClose').addEventListener('click', () => lb.close());
    lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
  }

  /* ---------- videos ---------- */
  $$('.playbtn').forEach(b => b.addEventListener('click', () => {
    const v = b.parentElement.querySelector('video'); if (!v) return;
    v.controls = true; v.muted = false; v.play().catch(() => { v.muted = true; v.play(); });
    b.remove();
  }));

  /* ---------- clinic tabs ---------- */
  const tabs = $$('[role=tab]');
  if (tabs.length) {
    const show = t => {
      tabs.forEach(x => { const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; const p = $('#' + x.getAttribute('aria-controls')); if (p) p.hidden = !on; });
      const p = $('#' + t.getAttribute('aria-controls'));
      $$('video[data-auto]', p).forEach(v => { v.preload = 'auto'; v.play().catch(() => {}); });
      anim($$('.shots>*, h3, li, .thumbs', p), { opacity: [0, 1], translateY: [18, 0], delay: A ? A.stagger(40) : 0, duration: 600, ease: 'outCubic' });
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => show(t));
      t.addEventListener('keydown', e => {
        const d = e.key === 'ArrowDown' || e.key === 'ArrowRight' ? 1 : e.key === 'ArrowUp' || e.key === 'ArrowLeft' ? -1 : 0;
        if (d) { e.preventDefault(); const n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); show(n); }
      });
    });
    onView($$('video[data-auto]').filter(v => !v.closest('[hidden]')), v => { v.preload = 'auto'; v.play().catch(() => {}); });
  }

  /* ---------- WhatsApp chat demos ---------- */
  const pop = el => anim(el, { opacity: [0, 1], translateY: [12, 0], scale: [.97, 1], duration: 420, ease: 'outBack(1.4)' });
  $$('.chatphone').forEach(ph => {
    const script = JSON.parse($('[data-chat-script]', ph).textContent);
    const box = $('[data-chat]', ph);
    const hint = $('.bar .in', ph);
    const ping = ph.parentElement.querySelector('[data-owner-ping]');
    let run = 0;
    const scroll = () => box.scrollTo({ top: box.scrollHeight, behavior: RM ? 'auto' : 'smooth' });
    const add = (html, cls) => { const m = document.createElement('div'); m.className = 'm ' + cls; m.innerHTML = html; box.appendChild(m); pop(m); scroll(); return m; };
    const typing = async id => {
      const t = document.createElement('div'); t.className = 'typing'; t.innerHTML = '<i></i><i></i><i></i>'; box.appendChild(t); scroll();
      await sleep(RM ? 150 : 750); t.remove(); return id === run;
    };
    const turn = async (i, id) => {
      if (!(await typing(id))) return;
      const tn = script.turns[i];
      let html = fmt(tn.bot);
      if (tn.foot) html += `<span class="mf">${esc(tn.foot)}</span>`;
      html += `<span class="t">${now()}</span>`;
      if (tn.opts && tn.opts.length) {
        html += '<div class="opts">' + tn.opts.map((o, k) => `<button type="button" class="${k === tn.pick ? 'go' : ''}" ${k === tn.pick ? '' : 'disabled title="This sample follows one path"'}>${esc(o)}</button>`).join('') + '</div>';
      }
      const m = add(html, 'bot');
      if (!tn.opts || !tn.opts.length) {
        hint.textContent = 'Done. Tap ↻ to try again';
        if (ping) { await sleep(500); if (id !== run) return; ping.classList.add('show'); ping.style.opacity = 1; anim(ping, { opacity: [0, 1], translateY: [16, 0], scale: [.96, 1], duration: 700, ease: 'outElastic(1,.7)' }) || (ping.style.transform = 'none'); }
        return;
      }
      hint.textContent = 'Tap the green reply';
      const go = $('.opts button.go', m);
      go.addEventListener('click', async () => {
        $$('.opts button', m).forEach(b => { b.disabled = true; });
        go.classList.remove('go'); go.classList.add('picked');
        add(`${esc(tn.opts[tn.pick])}<span class="t">${now()} ✓✓</span>`, 'me');
        await turn(i + 1, id);
      }, { once: true });
    };
    const start = () => {
      run++; box.innerHTML = '';
      if (ping) { ping.classList.remove('show'); ping.style.opacity = 0; ping.style.transform = ''; }
      turn(0, run);
    };
    $('[data-restart]', ph).addEventListener('click', start);
    onView([ph], start, { threshold: 0.3 });
  });

  /* ---------- architecture diagrams ---------- */
  const NS = 'http://www.w3.org/2000/svg';
  $$('[data-arch]').forEach(ar => {
    const svg = $('.archsvg', ar);
    const lanes = $$('.lane', ar).map(l => $$('.node', l));
    const det = $('.archdetail', ar);
    let edges = [];
    const draw = () => {
      svg.innerHTML = ''; edges = [];
      if (getComputedStyle(svg).display === 'none') return;
      const r0 = ar.getBoundingClientRect();
      for (let i = 0; i < lanes.length - 1; i++) {
        lanes[i].forEach(a => lanes[i + 1].forEach(b => {
          const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
          if (Math.abs(ra.top - rb.top) > 0 && ra.right > rb.left) return; // wrapped layout: skip
          const x1 = ra.right - r0.left, y1 = ra.top + ra.height / 2 - r0.top, x2 = rb.left - r0.left, y2 = rb.top + rb.height / 2 - r0.top;
          const mx = (x1 + x2) / 2;
          const p = document.createElementNS(NS, 'path');
          p.setAttribute('d', `M${x1} ${y1}C${mx} ${y1} ${mx} ${y2} ${x2} ${y2}`);
          svg.appendChild(p); edges.push({ p, a, b, lane: i });
        }));
      }
    };
    draw();
    if ('ResizeObserver' in window) new ResizeObserver(() => draw()).observe(ar);
    const pick = arr => arr[Math.floor(Math.random() * arr.length)];
    const travel = (edge) => new Promise(res => {
      const c = document.createElementNS(NS, 'circle'); c.setAttribute('r', 4.5); svg.appendChild(c);
      const L = edge.p.getTotalLength(); edge.p.classList.add('hot');
      const o = { t: 0 };
      const step = () => { const pt = edge.p.getPointAtLength(o.t * L); c.setAttribute('cx', pt.x); c.setAttribute('cy', pt.y); };
      const done = () => { c.remove(); edge.p.classList.remove('hot'); edge.b.classList.add('lit'); setTimeout(() => edge.b.classList.remove('lit'), 700); res(); };
      if (A) A.animate(o, { t: 1, duration: 1100, ease: 'inOutSine', onUpdate: step, onComplete: done });
      else { const t0 = performance.now(); const f = n => { o.t = Math.min(1, (n - t0) / 1100); step(); o.t < 1 ? requestAnimationFrame(f) : done(); }; requestAnimationFrame(f); }
    });
    let visible = false;
    const loop = async () => {
      while (true) {
        if (!visible || document.hidden) { await sleep(600); continue; }
        if (!edges.length) { for (const l of lanes) { const n = pick(l); n.classList.add('lit'); await sleep(450); n.classList.remove('lit'); } await sleep(300); continue; }
        let node = pick(lanes[0]); node.classList.add('lit'); setTimeout(() => node.classList.remove('lit'), 700);
        for (let i = 0; i < lanes.length - 1; i++) {
          const opts = edges.filter(e => e.a === node); if (!opts.length) break;
          const e = pick(opts); await travel(e); node = e.b;
        }
        await sleep(250);
      }
    };
    if (!RM) {
      if ('IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(e => { visible = e.isIntersecting; })).observe(ar);
      else visible = true;
      loop(); setTimeout(loop, 1500);
    }
    const nodes = lanes.flat();
    nodes.forEach(n => n.addEventListener('click', () => {
      nodes.forEach(x => x.classList.toggle('on', x === n));
      edges.forEach(e => e.p.style.stroke = (e.a === n || e.b === n) ? 'rgba(142,194,250,.95)' : '');
      if (getComputedStyle(svg).display === 'none') n.after(det); else if (det.parentElement !== ar) ar.appendChild(det);
      det.innerHTML = `<b>${esc($('span', n).textContent)}</b><span>${esc(n.dataset.detail)}</span>`;
      anim(det, { opacity: [0, 1], translateY: [8, 0], duration: 400, ease: 'outCubic' });
    }));
    onView([ar], () => anim(nodes, { opacity: [0, 1], scale: [.9, 1], delay: A ? A.stagger(60) : 0, duration: 600, ease: 'outBack(1.5)' }));
  });

  /* ---------- problem cards (tap on touch) ---------- */
  $$('.pcard').forEach(c => {
    c.tabIndex = 0;
    c.addEventListener('click', e => { if (!e.target.closest('a')) c.classList.toggle('on'); });
    c.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); c.classList.toggle('on'); } });
  });

  /* ---------- tilt cards ---------- */
  if (FINE && A && !RM) $$('[data-tilt]').forEach(c => {
    c.addEventListener('pointermove', e => {
      const r = c.getBoundingClientRect(); const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      A.animate(c, { rotateY: x * 6, rotateX: -y * 6, translateY: -4, duration: 400, ease: 'outCubic' });
    });
    c.addEventListener('pointerleave', () => A.animate(c, { rotateY: 0, rotateX: 0, translateY: 0, duration: 700, ease: 'outElastic(1,.6)' }));
  });

  /* ---------- WhatsApp enquiry builder ---------- */
  let DATA = {};
  try { DATA = JSON.parse($('#waData').textContent); } catch (e) { /* ignore */ }
  const pageBiz = document.body.dataset.biz in DATA ? document.body.dataset.biz : 'other';
  const message = f => {
    const d = DATA[f.biz.value] || DATA.other;
    const town = f.town.value.trim(), name = f.name.value.trim();
    const p = (f.querySelector('input[name=problem]:checked') || {}).value;
    const who = d.label === 'business' ? 'I run a business' : `I run a ${d.label}`;
    let t = `Hi Lumidari, ${who}${town ? ' in ' + town : ''}.`;
    if (p) t += `\nMy main problem: ${p}.`;
    t += '\nI would like a free business audit.';
    if (name) t += `\n- ${name}`;
    return t;
  };
  $$('[data-wa-form]').forEach(f => {
    const sel = $('[data-biz-select]', f), chips = $('[data-problems]', f), pv = $('[data-preview]', f);
    sel.innerHTML = Object.entries(DATA).map(([k, v]) => `<option value="${k}">${esc(v.menu)}</option>`).join('');
    sel.value = pageBiz;
    const fill = () => {
      const d = DATA[sel.value] || DATA.other;
      chips.innerHTML = [...d.problems, 'Not sure yet, please advise'].map((p, i) =>
        `<label><input type="radio" name="problem" value="${esc(p)}"${i === 0 ? ' checked' : ''}><span>${esc(p)}</span></label>`).join('');
      anim($$('label', chips), { opacity: [0, 1], translateY: [8, 0], delay: A ? A.stagger(30) : 0, duration: 350, ease: 'outCubic' });
      upd();
    };
    const upd = () => { pv.textContent = message(f); $$('label', chips).forEach(l => l.classList.toggle('sel', l.querySelector('input').checked)); };
    sel.addEventListener('change', fill);
    f.addEventListener('input', upd); f.addEventListener('change', upd);
    f.addEventListener('submit', e => {
      if (e.submitter && e.submitter.value === 'close') return;
      e.preventDefault();
      const a = document.createElement('a'); a.href = `https://wa.me/${WA}?text=${encodeURIComponent(message(f))}`; a.target = '_blank'; a.rel = 'noopener'; document.body.appendChild(a); a.click(); a.remove();
      const dlg = f.closest('dialog'); if (dlg) dlg.close();
    });
    fill();
  });
  const fab = $('.fab'), enq = $('#enq');
  if (fab && enq) {
    fab.addEventListener('click', () => { enq.showModal(); anim(enq, { opacity: [0, 1], translateY: [24, 0], scale: [.96, 1], duration: 450, ease: 'outBack(1.3)' }); });
    enq.addEventListener('click', e => { if (e.target === enq) enq.close(); });
    anim(fab, { translateY: [90, 0], opacity: [0, 1], delay: 900, duration: 900, ease: 'outElastic(1,.7)' });
  }

  /* ---------- TimberTrack: lorry on the route ---------- */
  const road = $('#ttroad'), lorry = $('#ttlorry');
  if (road && lorry) {
    const stops = $$('.ttroute .stop'), nowEl = $('#ttnow');
    const words = ['Loading: CFT, weight, freight and invoice recorded before the lorry leaves',
      'On the way: the office sees the stage and the documents, no calls needed',
      'Delivered: bill, payments and the party ledger update together'];
    const L = road.getTotalLength();
    const place = t => {
      const p = road.getPointAtLength(t * L), q = road.getPointAtLength(Math.min(L, t * L + 1));
      const ang = Math.atan2(q.y - p.y, q.x - p.x) * 180 / Math.PI;
      lorry.setAttribute('transform', `translate(${p.x} ${p.y}) rotate(${ang})`);
      stops.forEach(s => s.classList.toggle('on', t >= +s.dataset.at));
      const k = t < .4 ? 0 : t < .9 ? 1 : 2;
      if (nowEl && nowEl.dataset.k != k) { nowEl.dataset.k = k; nowEl.textContent = words[k]; anim(nowEl, { opacity: [0, 1], translateY: [6, 0], duration: 400 }); }
    };
    place(0);
    if (A && !RM) onView([road.closest('svg')], () => {
      const o = { t: 0 };
      A.animate(o, { t: 1, duration: 9000, ease: 'inOutQuad', loop: true, loopDelay: 1200, onUpdate: () => place(o.t) });
    });
    else place(1);
  }

  /* ---------- TimberTrack: finish-a-load demo ---------- */
  const app = $('#ttApp'), ochat = $('#ttChat');
  if (app && ochat) {
    let s = 0, run = 0;
    const cards = [
      { t: 'Driver photo', a: 'Take driver photo', r: 'Driver photo beside the truck ✓' },
      { t: 'Sawmill 1 · sample mill A', a: 'Upload weigh slip', r: '48 pcs · 312 CFT · weigh slip ✓' },
      { t: 'Sawmill 2 · sample mill B', a: 'Upload weigh slip', r: '41 pcs · 268 CFT · weigh slip ✓' },
    ];
    const render = toast => {
      const loaded = s >= 4;
      let h = `<div class="tstage"><span class="done">Planning</span><span class="${loaded ? 'done' : 'on'}">Loading</span><span class="${loaded ? 'on' : ''}">Loaded</span></div>`;
      cards.forEach((c, i) => {
        if (i > s) return;
        const ok = i < s;
        h += `<div class="tcard${ok ? ' ok' : ''}"><div class="tt"><span class="n">${ok ? '✓' : i + 1}</span>${c.t}</div>${ok ? `<div class="res">${c.r}</div>` : `<button class="tbtn solid go" type="button" data-step>${c.a}</button>`}</div>`;
      });
      if (s >= 3 && !loaded) h += `<div class="tend"><button class="tbtn" type="button" data-save>Save load</button><button class="tbtn solid go" type="button" data-done>Load is completed</button></div>`;
      if (loaded) h += `<div class="tcard ok"><div class="tt"><span class="n">✓</span>Truck is Loaded</div><div class="res">The owner has the dispatch PDF</div></div>`;
      h += `<p class="ttoast">${toast || ''}</p><p class="tnote">Sample truck and sawmills. No prices on staff phones.</p>`;
      app.innerHTML = h;
      const last = app.querySelector('.tcard:last-of-type, .tend');
      pop(last);
    };
    const owner = async id => {
      ochat.innerHTML = '';
      const t = document.createElement('div'); t.className = 'typing'; t.innerHTML = '<i></i><i></i><i></i>'; ochat.appendChild(t);
      await sleep(900); if (id !== run) return; t.remove();
      const m = document.createElement('div'); m.className = 'm bot';
      m.innerHTML = `<div class="doc"><i>PDF</i><div><b>L-0054 Loading and dispatch.pdf</b><small>2 pages · driver photo and weigh slips</small></div></div>Truck AP39TB5678 is loaded.\n2 sawmills · 89 pcs · 580 CFT\nStage: Loaded<span class="t">${now()}</span>`;
      ochat.appendChild(m); pop(m);
    };
    const reset = () => { run++; s = 0; ochat.innerHTML = '<p class="wait">Waiting for the yard staff to complete the load…</p>'; render(''); };
    app.addEventListener('click', e => {
      if (e.target.closest('[data-step]')) { s++; render(s === 3 ? 'All sawmills done. Choose Save load or Load is completed.' : ''); }
      else if (e.target.closest('[data-save]')) { render('Saved. Is the loading finished? Tap Load is completed when the truck is full.'); }
      else if (e.target.closest('[data-done]')) { s = 4; render('Stage changed to Loaded. The owner has been sent the PDF.'); owner(run); }
    });
    const rb = $('#ttRestart'); if (rb) rb.addEventListener('click', reset);
    reset();
  }

  /* ---------- per-business dashboards ---------- */
  onView($$('.dash'), d => {
    if (!A || RM) return;
    $$('[data-draw]', d).forEach(el => {
      if (el.tagName === 'path' && !el.getAttribute('stroke-dasharray')) {
        const L = el.getTotalLength(); el.style.strokeDasharray = L; el.style.strokeDashoffset = L;
        A.animate(el, { strokeDashoffset: [L, 0], duration: 1600, ease: 'inOutQuad' });
      } else A.animate(el, { opacity: [0, 1], duration: 900, ease: 'outCubic' });
    });
    A.animate($$('.occ i, .tmap span', d), { scale: [0, 1], delay: A.stagger(12), duration: 400, ease: 'outBack(2)' });
    A.animate($$('.hb i, .lt i, .mbar i, .share i, .gb', d), { scaleX: [0, 1], delay: A.stagger(60), duration: 900, ease: 'outExpo' });
    A.animate($$('.steps5 i, .wt i', d), { scaleY: [0, 1], delay: A.stagger(120), duration: 900, ease: 'outExpo' });
    A.animate($$('.fs', d), { opacity: [0, 1], translateY: [-10, 0], delay: A.stagger(110), duration: 600, ease: 'outCubic' });
    A.animate($$('.tkt, .pin2', d), { opacity: [0, 1], translateY: [10, 0], delay: A.stagger(80), duration: 500, ease: 'outCubic' });
  });

  /* ---------- dashboard bars ---------- */
  onView($$('.bars'), b => anim($$('i', b), { scaleY: [0, 1], delay: A ? A.stagger(70) : 0, duration: 900, ease: 'outExpo' }));
  onView($$('.kpi b'), el => anim(el, { opacity: [0, 1], translateY: [10, 0], duration: 600, ease: 'outCubic' }));

  /* ---------- promotion orbit ---------- */
  const orb = $('.orbit');
  if (orb && A && !RM) {
    A.animate(orb, { rotate: 360, duration: 40000, ease: 'linear', loop: true });
    A.animate($$('span', orb), { rotate: -360, duration: 40000, ease: 'linear', loop: true });
    A.animate($('.core', orb), { scale: [1, 1.06], duration: 1800, ease: 'inOutSine', loop: true, alternate: true });
  }

  /* ---------- hero entrance ---------- */
  if (A && !RM) {
    const scene = $('.scene');
    if (scene) A.animate(scene, { opacity: [0, 1], translateY: [30, 0], duration: 1200, delay: 300, ease: 'outExpo' });
    const ph = $('.bhphone .dphone');
    if (ph) A.animate(ph, { opacity: [0, 1], translateY: [40, 0], rotate: [3, 0], duration: 1100, delay: 200, ease: 'outExpo' });
  }
})();

/* ---------- opening card (home page) ---------- */
(() => {
  const box = document.getElementById('lmIntro');
  if (!box || document.documentElement.classList.contains('lmi-seen')) { if (box) box.hidden = true; return; }
  const A = window.anime || null;
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const anim = (t, p) => (A && !RM) ? A.animate(t, p) : null;
  const cover = box.querySelector('.lmi-cover');
  const root = document.documentElement;
  root.classList.add('lmi-on');
  const remember = () => { try { sessionStorage.setItem('lmi', '1'); } catch (e) {} };
  anim(box.querySelector('.lmi-card'), { opacity: [0, 1], translateY: [40, 0], scale: [.92, 1], duration: 1100, ease: 'outExpo' });
  anim(box.querySelectorAll('.lmi-txt, .lmi-tag, .lmi-mean'), { opacity: [0, 1], translateY: [10, 0], delay: A ? A.stagger(160, { start: 350 }) : 0, duration: 800, ease: 'outCubic' });
  anim(box.querySelector('.lmi-candle'), { opacity: [0, 1], scale: [.6, 1], duration: 900, delay: 200, ease: 'outBack(2)' });
  let opened = false;
  const open = () => {
    if (opened) return; opened = true; remember();
    box.classList.add('open');
    cover.setAttribute('aria-expanded', 'true');
    if (A && !RM) {
      box.classList.add('anim');
      const items = box.querySelectorAll('.lmi-h, .lmi-in li, .lmi-ct, .lmi-acts .btn');
      box.querySelectorAll('.lmi-in > *').forEach(e => { e.style.opacity = 1; });
      A.animate(items, { opacity: [0, 1], translateX: [-14, 0], delay: A.stagger(45, { start: 650 }), duration: 600, ease: 'outCubic' });
    }
    setTimeout(() => { const b = box.querySelector('[data-lmi-close].btn'); if (b) b.focus({ preventScroll: true }); }, 1300);
  };
  const close = () => {
    remember();
    box.classList.add('out');
    root.classList.remove('lmi-on');
    setTimeout(() => { box.hidden = true; }, RM ? 0 : 650);
  };
  cover.addEventListener('click', open);
  box.querySelectorAll('[data-lmi-close]').forEach(b => b.addEventListener('click', close));
  box.querySelectorAll('.lmi-in a').forEach(a => a.addEventListener('click', remember));
  document.addEventListener('keydown', e => { if (box.hidden) return; if (e.key === 'Escape') close(); });
})();
