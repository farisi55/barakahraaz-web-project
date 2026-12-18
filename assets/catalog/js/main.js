/* Katalog gaya video: perilaku halaman. Vanilla JS, tanpa dependensi. */
(() => {
  'use strict';

  const root = document.documentElement;
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));
  const fill = (tpl, vars) => String(tpl).replace(/\{(\w+)\}/g, (_, k) => (k in vars ? vars[k] : ''));
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* 1. Momen pembuka: judul naik sekali, setelah font siap */
  const ready = () => requestAnimationFrame(() => root.classList.add('is-ready'));
  if (document.fonts && document.fonts.load) {
    Promise.race([
      document.fonts.load('700 1em "Bricolage Grotesque"'),
      new Promise((resolve) => setTimeout(resolve, 900)),
    ]).then(ready, ready);
  } else {
    ready();
  }

  const grid = $('.grid');
  if (!grid) return; // halaman tanpa katalog (beranda)

  const items = $$('.item', grid);
  const ui = grid.dataset; // copied, failed, play, pause

  /* ------------------------------------------------------------------
     2. Pemutar klip
     - klip berputar saat >= 50% terlihat, berhenti saat keluar layar
     - maksimal MAX_LIVE klip hidup bersamaan (yang paling dekat ke tengah layar)
     - pengunjung bisa menjeda/memutar manual; pengaturan "kurangi gerak" dihormati
     ------------------------------------------------------------------ */
  const MAX_LIVE = 8;
  const visible = new Set();
  const held = new WeakSet();   // dijeda manual oleh pengunjung
  const forced = new WeakSet(); // diputar manual saat "kurangi gerak" aktif
  const videoOf = (item) => item.querySelector('video');

  let raf = 0;
  function tick() {
    raf = 0;
    let any = false;
    for (const item of items) {
      if (!item.classList.contains('is-playing')) continue;
      const v = videoOf(item);
      if (v && v.duration) {
        item.style.setProperty('--p', (v.currentTime / v.duration).toFixed(4));
        any = true;
      }
    }
    if (any) raf = requestAnimationFrame(tick);
  }
  const syncTicker = () => {
    if (!raf) raf = requestAnimationFrame(tick);
  };

  function setPlaying(item, on) {
    if (item.classList.contains('is-playing') === on) return;
    item.classList.toggle('is-playing', on);
    const btn = $('.toggle', item);
    if (btn) btn.setAttribute('aria-label', fill(on ? ui.pause : ui.play, { name: btn.dataset.name }));
    const v = videoOf(item);
    if (v) {
      if (on) {
        v.muted = true;
        const p = v.play();
        if (p && p.catch) p.catch(() => item.classList.remove('is-playing'));
      } else {
        v.pause();
      }
    }
    syncTicker();
  }

  function refresh() {
    const auto = !reduced.matches && !document.hidden;
    const mid = window.innerHeight / 2;
    const ranked = [...visible]
      .filter((el) => !el.hidden && !held.has(el))
      .map((el) => {
        const r = el.getBoundingClientRect();
        return [el, Math.abs(r.top + r.height / 2 - mid)];
      })
      .sort((a, b) => a[1] - b[1])
      .map(([el]) => el);
    const allow = new Set(auto ? ranked.slice(0, MAX_LIVE) : ranked.filter((el) => forced.has(el)));
    for (const el of items) setPlaying(el, allow.has(el));
  }

  let queued = false;
  const schedule = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => {
      queued = false;
      refresh();
    });
  };

  const io = new IntersectionObserver(
    (entries) => {
      for (const e of entries) {
        const item = e.target.closest('.item');
        const enough =
          e.isIntersecting && (e.intersectionRatio >= 0.5 || e.intersectionRect.height >= window.innerHeight * 0.5);
        if (enough) visible.add(item);
        else visible.delete(item);
      }
      schedule();
    },
    { threshold: [0, 0.25, 0.5, 0.75] }
  );
  items.forEach((item) => io.observe($('.media', item)));

  for (const item of items) {
    const v = videoOf(item);
    if (!v) continue;
    v.muted = true;
    v.addEventListener('playing', () => {
      v.classList.add('is-ready');
      syncTicker();
    });
    v.addEventListener('loadedmetadata', syncTicker);
  }

  grid.addEventListener('click', (e) => {
    const btn = e.target.closest('.toggle');
    if (!btn) return;
    const item = btn.closest('.item');
    if (item.classList.contains('is-playing')) {
      held.add(item);
      forced.delete(item);
      item.classList.add('is-held');
      setPlaying(item, false);
    } else {
      held.delete(item);
      forced.add(item);
      item.classList.remove('is-held');
      visible.add(item);
      setPlaying(item, true);
      schedule();
    }
  });

  document.addEventListener('visibilitychange', schedule);
  window.addEventListener('resize', schedule, { passive: true });
  if (reduced.addEventListener) reduced.addEventListener('change', schedule);

  /* ------------------------------------------------------------------
     3. Saring: kontrol segmen dengan indikator geser + animasi FLIP
     ------------------------------------------------------------------ */
  const bar = $('.filters');
  const seg = $('.seg', bar);
  const buttons = $$('button[data-filter]', seg);
  const status = $('.status', bar);
  const announcer = document.createElement('div');
  announcer.className = 'sr-only';
  announcer.setAttribute('aria-live', 'polite');
  document.body.append(announcer);
  let current = 'all';

  function placeThumb() {
    const active = buttons.find((b) => b.getAttribute('aria-pressed') === 'true');
    if (!active) return;
    seg.style.setProperty('--x', `${active.offsetLeft}px`);
    seg.style.setProperty('--w', `${active.offsetWidth}px`);
  }
  seg.classList.add('is-placing');
  placeThumb();
  requestAnimationFrame(() =>
    requestAnimationFrame(() => {
      seg.classList.remove('is-placing');
      seg.classList.add('is-ready');
    })
  );
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(placeThumb);
  if (window.ResizeObserver) new ResizeObserver(placeThumb).observe(seg);

  function applyFilter(kind) {
    if (kind === current) return;
    current = kind;

    // jika daftar sedang di-scroll jauh, kembali ke awal daftar supaya hasil saringan terlihat
    const top = grid.getBoundingClientRect().top + window.scrollY - bar.offsetHeight;
    if (window.scrollY > top) window.scrollTo(0, top);

    const first = new Map();
    for (const el of items) if (!el.hidden) first.set(el, el.getBoundingClientRect());

    let shown = 0;
    for (const el of items) {
      const show = kind === 'all' || el.dataset.kind === kind;
      el.hidden = !show;
      if (show) shown += 1;
    }

    if (!reduced.matches && typeof Element.prototype.animate === 'function') {
      const opts = { duration: 520, easing: 'cubic-bezier(.2,.7,.1,1)' };
      for (const el of items) {
        if (el.hidden) continue;
        const was = first.get(el);
        const now = el.getBoundingClientRect();
        if (was) {
          const dx = was.left - now.left;
          const dy = was.top - now.top;
          if (dx || dy) el.animate([{ transform: `translate(${dx}px, ${dy}px)` }, { transform: 'none' }], opts);
        } else {
          el.animate(
            [{ opacity: 0, transform: 'scale(.94)' }, { opacity: 1, transform: 'none' }],
            { ...opts, duration: 460, delay: 80, fill: 'backwards' }
          );
        }
      }
    }

    const text = fill(bar.dataset.showing, { shown, total: items.length });
    status.textContent = text;
    for (const b of buttons) b.setAttribute('aria-pressed', String(b.dataset.filter === kind));
    placeThumb();
    schedule();
  }
  seg.addEventListener('click', (e) => {
    const b = e.target.closest('button[data-filter]');
    if (b) applyFilter(b.dataset.filter);
  });

  // bayangan tipis saat bilah saring menempel di atas
  const sentinel = $('.sentinel');
  if (sentinel) {
    new IntersectionObserver(([e]) => {
      bar.classList.toggle('is-stuck', !e.isIntersecting && e.boundingClientRect.top < 0);
    }).observe(sentinel);
  }

  /* ------------------------------------------------------------------
     4. Salin kalimat
     ------------------------------------------------------------------ */
  async function copyText(text) {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
        return true;
      }
    } catch (_) {
      /* lanjut ke cara lama */
    }
    try {
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;top:0;left:-9999px;opacity:0';
      document.body.append(ta);
      ta.select();
      ta.setSelectionRange(0, text.length);
      const ok = document.execCommand('copy');
      ta.remove();
      return ok;
    } catch (_) {
      return false;
    }
  }

  grid.addEventListener('click', async (e) => {
    const btn = e.target.closest('.copy');
    if (!btn) return;
    const ok = await copyText(btn.dataset.copy);
    const label = $('.q-b', btn);
    label.textContent = ok ? ui.copied : ui.failed;
    btn.classList.toggle('is-failed', !ok);
    btn.classList.add('is-done');
    announcer.textContent = '';
    requestAnimationFrame(() => {
      announcer.textContent = `${label.textContent}: ${btn.dataset.copy}`;
    });
    clearTimeout(btn._t);
    btn._t = setTimeout(() => btn.classList.remove('is-done', 'is-failed'), 1900);
  });

  schedule();
})();
