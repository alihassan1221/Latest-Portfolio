(() => {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const hasGsap = !!window.gsap;

  /* ---- nav: scrolled state + mobile toggle ---- */
  const nav = $('.site-nav');
  const onScroll = () => nav && nav.classList.toggle('is-scrolled', window.scrollY > 24);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  const toggle = $('.nav-toggle');
  const panel = $('.nav-panel');
  if (toggle && panel) {
    toggle.addEventListener('click', () => {
      const open = panel.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    panel.addEventListener('click', e => { if (e.target.closest('a')) { panel.classList.remove('is-open'); toggle.setAttribute('aria-expanded', 'false'); } });
  }

  /* ---- page transitions ---- */
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href]');
    if (!a || e.defaultPrevented || reduced || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank' || a.hasAttribute('download')) return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin || (url.pathname === location.pathname && url.hash)) return;
    if (!/\.html?$|\/$/.test(url.pathname)) return;
    e.preventDefault();
    document.body.classList.add('is-leaving');
    setTimeout(() => { location.href = a.href; }, 260);
  });
  window.addEventListener('pageshow', () => document.body.classList.remove('is-leaving'));

  const year = $('[data-year]');
  if (year) year.textContent = new Date().getFullYear();

  /* ---- animation (GSAP) ---- */
  if (hasGsap && !reduced) {
    gsap.registerPlugin(ScrollTrigger);
    const lines = el => $$('.line > span', el);

    // The one orchestrated moment: headline lines rise, then the rest settles in, while the 3D network assembles.
    const intro = $('.hero') || $('.page-head');
    if (intro) {
      const tl = gsap.timeline({ defaults: { ease: 'power4.out' }, delay: .15 });
      tl.fromTo(lines(intro), { y: 0, yPercent: 108 }, { y: 0, yPercent: 0, duration: 1.15, stagger: .13 })
        .fromTo($$('[data-fade]', intro), { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: .9, stagger: .1, clearProps: 'transform' }, '-=.7');
    }

    // Headings further down: each line rises once when it enters the viewport.
    $$('h2.reveal').forEach(h => {
      ScrollTrigger.create({
        trigger: h, start: 'top 86%', once: true,
        onEnter: () => gsap.fromTo(lines(h), { y: 0, yPercent: 108 }, { y: 0, yPercent: 0, duration: 1, stagger: .1, ease: 'power4.out' })
      });
    });

    // Hairlines draw across.
    $$('.rule').forEach(r => ScrollTrigger.create({
      trigger: r, start: 'top 92%', once: true,
      onEnter: () => gsap.to(r, { scaleX: 1, duration: 1.2, ease: 'power3.inOut' })
    }));

    // Ledger rows, steps, cases etc. settle in as a group.
    const groups = '.ledger-row, .rows > li, .steps li, .process li, .ct-next li, .sv, .wk, .mcard, .xp, .how, .skc, .edu, .skills > div, .facts > div, .contact-list li';
    const items = $$(groups);
    gsap.set(items, { opacity: 0, y: 24 });
    ScrollTrigger.batch(items, {
      start: 'top 92%', once: true,
      onEnter: batch => gsap.to(batch, { opacity: 1, y: 0, duration: .9, stagger: .09, ease: 'power3.out', overwrite: true })
    });

    // Project cards rise in one after another, with a slight scale.
    // Numbers count up from 0 the first time they come into view.
    $$('[data-count]').forEach(el => {
      const end = +el.dataset.count, o = { v: 0 };
      el.textContent = '0';
      ScrollTrigger.create({
        trigger: el, start: 'top 92%', once: true,
        onEnter: () => gsap.to(o, { v: end, duration: 1.8, ease: 'power3.out', delay: el.closest('.hero') ? 1.3 : .25, onUpdate: () => (el.textContent = Math.round(o.v)) })
      });
    });

    // Habit chips pop in one after another.
    const habits = $$('.habits li');
    if (habits.length) {
      gsap.set(habits, { opacity: 0, y: 14, scale: .94 });
      ScrollTrigger.create({
        trigger: '.habits', start: 'top 92%', once: true,
        onEnter: () => gsap.to(habits, { opacity: 1, y: 0, scale: 1, duration: .7, stagger: .12, ease: 'back.out(1.6)' })
      });
    }

    const cards = $$('.pcard, .scard, .stat');
    if (cards.length) {
      gsap.set(cards, { opacity: 0, y: 48, scale: .97 });
      ScrollTrigger.batch(cards, {
        start: 'top 90%', once: true,
        onEnter: batch => gsap.to(batch, { opacity: 1, y: 0, scale: 1, duration: 1.05, stagger: .12, ease: 'power4.out', clearProps: 'transform' })
      });
    }

    // Section copy that isn't in the hero
    $$('main [data-fade]').filter(el => !intro || !intro.contains(el)).forEach(el => {
      gsap.set(el, { opacity: 0, y: 16 });
      ScrollTrigger.create({ trigger: el, start: 'top 92%', once: true, onEnter: () => gsap.to(el, { opacity: 1, y: 0, duration: .9, ease: 'power3.out' }) });
    });

    // Buttons lean toward the pointer a little.
    if (window.matchMedia('(hover: hover)').matches) {
      $$('.btn-signal:not(.btn-send)').forEach(b => {
        const xTo = gsap.quickTo(b, 'x', { duration: .4, ease: 'power3' });
        const yTo = gsap.quickTo(b, 'y', { duration: .4, ease: 'power3' });
        b.addEventListener('pointermove', e => {
          const r = b.getBoundingClientRect();
          xTo((e.clientX - r.left - r.width / 2) * .22);
          yTo((e.clientY - r.top - r.height / 2) * .3);
        });
        b.addEventListener('pointerleave', () => { xTo(0); yTo(0); });
      });
    }

    // Slow parallax on the hero copy as you leave it.
    const heroCopy = $('.hero .wrap');
    if (heroCopy) gsap.to(heroCopy, { yPercent: -8, opacity: .25, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });
  }

  /* ---- phones: "Start a project" button shows once the top content has scrolled under the menu bar ---- */
  // Trigger point: the hero's own buttons (home) or the page title (other pages) sliding under the top menu bar.
  const mCta = $('.m-cta');
  const topEl = $('.hero .hero-actions') || $('.page-head h1') || $('.hero') || $('.page-head');
  const navEl = $('.site-nav');
  if (mCta && topEl) {
    let ticking = false;
    const check = () => {
      ticking = false;
      const navH = navEl ? navEl.getBoundingClientRect().bottom : 0;
      mCta.classList.toggle('is-on', topEl.getBoundingClientRect().bottom <= navH);
    };
    const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(check); } };
    addEventListener('scroll', onScroll, { passive: true });
    addEventListener('resize', onScroll);
    check();
  }

  /* ---- copy-to-clipboard buttons (email in the closing panel) ---- */
  $$('[data-copy]').forEach(btn => btn.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(btn.dataset.copy);
      btn.textContent = 'Copied';
      btn.classList.add('is-done');
      setTimeout(() => { btn.textContent = 'Copy'; btn.classList.remove('is-done'); }, 1800);
    } catch (e) {
      window.location.href = 'mailto:' + btn.dataset.copy;
    }
  }));

  /* ---- contact page: Ali's local time in Pakistan ---- */
  const localTime = $('[data-local-time]');
  if (localTime) {
    const tick = () => {
      try {
        localTime.textContent = 'It’s ' + new Intl.DateTimeFormat('en-US', { hour: 'numeric', minute: '2-digit', timeZone: 'Asia/Karachi' }).format(new Date()) + ' here';
      } catch (e) { /* keep the static text */ }
    };
    tick();
    setInterval(tick, 30000);
  }

  /* ---- auto-scroll speed: tall full-page captures 15s, shorter screens 11s ---- */
  $$('.shot img').forEach(img => {
    const set = () => { if (img.naturalHeight / img.naturalWidth > 1.5) img.style.setProperty('--dur', '15s'); };
    img.complete && img.naturalWidth ? set() : img.addEventListener('load', set, { once: true });
  });

  /* ---- screenshot lightbox (Work page gallery) ---- */
  $$('.hb-show').forEach(show => {
    const lb = $('.lb', show);
    const data = JSON.parse($('.lb-data', lb).textContent);
    const img = $('.lb-img img', lb), cap = $('.lb-cap', lb), count = $('.lb-count', lb), box = $('.lb-img', lb);
    let i = 0;
    const go = n => {
      i = (n + data.length) % data.length;
      img.src = data[i].src; img.alt = data[i].cap;
      cap.textContent = data[i].cap; count.textContent = (i + 1) + ' / ' + data.length;
      box.scrollTop = 0;
    };
    $$('.shot-thumb', show).forEach(b => b.addEventListener('click', () => { go(+b.dataset.lb); lb.showModal(); }));
    const caseEl = $('.mock--case, .wkx-open', show);
    if (caseEl) caseEl.addEventListener('click', () => { go(0); lb.showModal(); });
    $('.lb-prev', lb).addEventListener('click', () => go(i - 1));
    $('.lb-next', lb).addEventListener('click', () => go(i + 1));
    $('.lb-close', lb).addEventListener('click', () => lb.close());
    lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
    lb.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(i - 1); if (e.key === 'ArrowRight') go(i + 1); });
  });

  /* ---- hero frames: drift a little with the pointer, the front ones more ---- */
  const frames = $('.hero-frames');
  if (frames && !reduced && window.matchMedia('(hover: hover)').matches) {
    const hero = $('.hero');
    hero.addEventListener('pointermove', e => {
      const r = hero.getBoundingClientRect();
      frames.style.setProperty('--px', ((e.clientX - r.left) / r.width - .5).toFixed(3));
      frames.style.setProperty('--py', ((e.clientY - r.top) / r.height - .5).toFixed(3));
    });
    hero.addEventListener('pointerleave', () => { frames.style.setProperty('--px', 0); frames.style.setProperty('--py', 0); });
  }

  /* ---- project cards: spotlight that follows the pointer, previews animate only while on screen ---- */
  const pcards = $$('.pcard, .scard, .stat, .proof');
  if (pcards.length) {
    if (window.matchMedia('(hover: hover)').matches) {
      pcards.forEach(card => card.addEventListener('pointermove', e => {
        const r = card.getBoundingClientRect();
        card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        card.style.setProperty('--my', (e.clientY - r.top) + 'px');
      }));
    }
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver(entries => entries.forEach(en => en.target.classList.toggle('is-in', en.isIntersecting)), { threshold: .15 });
      pcards.forEach(c => io.observe(c));
    } else pcards.forEach(c => c.classList.add('is-in'));
  }

  /* ---- home projects carousel: swipe or scroll natively, arrow buttons, counter, tap a side card to bring it in ---- */
  $$('.pcar').forEach(car => {
    const track = $('.pcar-track', car), slides = $$('.pcar-slide', car);
    const prev = $('.pcar-prev', car), next = $('.pcar-next', car), num = $('.pcar-count b', car);
    let cur = -1, ticking = false;
    const go = i => {
      i = Math.max(0, Math.min(slides.length - 1, i));
      const s = slides[i];
      track.scrollTo({ left: s.offsetLeft - (track.clientWidth - s.offsetWidth) / 2, behavior: reduced ? 'auto' : 'smooth' });
    };
    // curved 3D row: each card turns toward the middle, tips and drops a little, based on its live distance from the centre
    const bend = mid => slides.forEach(s => {
      const w = s.offsetWidth || 1;
      const d = Math.max(-2.2, Math.min(2.2, (s.offsetLeft + w / 2 - mid) / w));
      const a = Math.abs(d);
      s.style.transform = `translateY(${Math.min(a * a, 4) * 22}px) rotateY(${-Math.max(-2, Math.min(2, d)) * 24}deg) rotateZ(${Math.max(-2, Math.min(2, d)) * 2.5}deg) scale(${Math.max(.86, 1 - a * .07)})`;
      s.style.zIndex = 10 - Math.round(a);
    });
    const update = () => {
      ticking = false;
      const mid = track.scrollLeft + track.clientWidth / 2;
      bend(mid);
      let best = 0, bd = Infinity;
      slides.forEach((s, i) => { const d = Math.abs(s.offsetLeft + s.offsetWidth / 2 - mid); if (d < bd) { bd = d; best = i; } });
      if (best === cur) return;
      cur = best;
      slides.forEach((s, i) => { s.classList.toggle('is-active', i === cur); s.classList.toggle('is-before', i < cur); s.classList.toggle('is-after', i > cur); });
      num.textContent = cur + 1;
      prev.disabled = cur === 0; next.disabled = cur === slides.length - 1;
      car.dispatchEvent(new CustomEvent('pcar:change', { detail: { index: cur, slide: slides[cur] } }));
    };
    track.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener('resize', () => { cur = -1; update(); });
    prev.addEventListener('click', () => go(cur - 1));
    next.addEventListener('click', () => go(cur + 1));
    slides.forEach((s, i) => s.addEventListener('click', e => { if (i !== cur) { e.preventDefault(); go(i); } }));
    // desktop: grab and drag the row with the mouse (touch already swipes natively)
    let dragX = null, dragLeft = 0, dragged = false;
    track.addEventListener('pointerdown', e => {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      dragX = e.clientX; dragLeft = track.scrollLeft; dragged = false;
    });
    window.addEventListener('pointermove', e => {
      if (dragX === null) return;
      const dx = e.clientX - dragX;
      if (!dragged && Math.abs(dx) > 5) { dragged = true; car.classList.add('is-dragging'); }
      if (dragged) track.scrollLeft = dragLeft - dx;
    });
    window.addEventListener('pointerup', () => {
      if (dragX === null) return;
      dragX = null;
      if (dragged) { car.classList.remove('is-dragging'); requestAnimationFrame(() => { update(); go(cur); }); }
    });
    track.addEventListener('click', e => { if (dragged) { e.preventDefault(); e.stopPropagation(); dragged = false; } }, true);
    track.addEventListener('dragstart', e => e.preventDefault());
    track.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); }
    });
    // open on the project named in the link (projects.html#playfootball), without a slide-in
    const jump = smooth => {
      const i = slides.findIndex(s => s.dataset.id && '#' + s.dataset.id === location.hash);
      if (i < 0 || !car.offsetParent) return;
      const s = slides[i];
      if (smooth) go(i); else { track.scrollLeft = s.offsetLeft - (track.clientWidth - s.offsetWidth) / 2; update(); }
      // the long case studies are hidden on phones, so bring the slider itself into view
      const sec = car.closest('section') || car;
      scrollTo({ top: sec.getBoundingClientRect().top + scrollY - 70, behavior: smooth && !reduced ? 'smooth' : 'auto' });
    };
    requestAnimationFrame(() => jump(false));
    addEventListener('hashchange', () => jump(true));
    car.pcarGo = go;
    update();
  });

  /* ---- Work page on phones: details of the project in the middle of the slider ---- */
  $$('.wk-m').forEach(sec => {
    const car = $('.pcar', sec), box = $('.wkd-box', sec), parts = $$('.wkd', sec);
    const show = id => parts.forEach(p => {
      const on = p.dataset.for === id;
      if (on && p.hidden) { p.hidden = false; if (!reduced) p.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 320, easing: 'ease-out' }); }
      else if (!on) p.hidden = true;
    });
    car.addEventListener('pcar:change', e => show(e.detail.slide.dataset.id));
    // links to the smaller builds (projects.html#inventory) land on their row in the list
    const toSmall = smooth => {
      const row = location.hash && document.getElementById('m-' + location.hash.slice(1));
      if (row && row.offsetParent) row.scrollIntoView({ behavior: smooth && !reduced ? 'smooth' : 'auto', block: 'start' });
    };
    requestAnimationFrame(() => toSmall(false));
    addEventListener('hashchange', () => toSmall(true));
    const first = $('.pcar-slide.is-active', car) || $('.pcar-slide', car);
    if (first) show(first.dataset.id);
    // tapping the card in the middle jumps down to its details instead of reloading the page
    $$('.pcar-slide', car).forEach(s => $('a', s).addEventListener('click', e => {
      if (!s.classList.contains('is-active') || e.defaultPrevented) return;
      e.preventDefault(); box.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth', block: 'start' });
    }));
  });

  /* ---- Work page on desktop: the list on the left follows the project you are reading ---- */
  $$('.wkx').forEach(sec => {
    const panels = $$('.wkx-p', sec), links = $$('.wkx-list a', sec), bar = $('.wkx-prog', sec);
    let cur = -1, ticking = false;
    const update = () => {
      ticking = false;
      const line = innerHeight * .45;
      let best = 0;
      panels.forEach((p, i) => { if (p.getBoundingClientRect().top <= line) best = i; });
      if (best !== cur) {
        cur = best;
        panels.forEach((p, i) => p.classList.toggle('is-active', i === cur));
        links.forEach((l, i) => { l.classList.toggle('is-active', i === cur); if (i === cur) l.setAttribute('aria-current', 'true'); else l.removeAttribute('aria-current'); });
      }
      if (bar) {
        const r = $('.wkx-panels', sec).getBoundingClientRect();
        const prog = Math.max(0, Math.min(1, (line - r.top) / Math.max(1, r.height - innerHeight * .5)));
        bar.style.setProperty('--p', prog.toFixed(3));
      }
    };
    addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    addEventListener('resize', update);
    update();
  });

  /* ---- project screenshots: tell the scroll animation how tall the visible window is ---- */
  const shots = $$('.hc-media--shot');
  if (shots.length) {
    const set = m => { if (m.clientHeight) m.style.setProperty('--mh', m.clientHeight + 'px'); };
    shots.forEach(set);
    /* the window's height can change after load (fonts, the cards beside it), so re-measure whenever it does */
    if ('ResizeObserver' in window) { const ro = new ResizeObserver(es => es.forEach(e => set(e.target))); shots.forEach(m => ro.observe(m)); }
    else { const all = () => shots.forEach(set); addEventListener('resize', all); addEventListener('load', all); }
  }

  /* ---- home services line: fills as you scroll, each dot lights up when its card reaches the middle ---- */
  $$('.svxs').forEach(list => {
    const items = $$('.svx', list);
    if (reduced) { items.forEach(i => i.classList.add('is-lit')); return; }
    let ticking = false;
    const run = () => {
      ticking = false;
      const r = list.getBoundingClientRect(), mid = innerHeight * .6;
      list.style.setProperty('--fill', Math.max(0, Math.min(1, (mid - r.top) / r.height)).toFixed(3));
      items.forEach(i => i.classList.toggle('is-lit', $('.svx-dot', i).getBoundingClientRect().top < mid));
    };
    addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(run); } }, { passive: true });
    addEventListener('resize', run);
    run();
  });

  /* ---- floating project preview on ledger rows ---- */
  const peek = $('.peek');
  if (peek && window.matchMedia('(hover: hover) and (min-width: 992px)').matches) {
    const mocks = $$('.mock', peek);
    const move = hasGsap
      ? [gsap.quickTo(peek, 'x', { duration: .55, ease: 'power3' }), gsap.quickTo(peek, 'y', { duration: .55, ease: 'power3' })]
      : [x => (peek.style.left = x + 'px'), y => (peek.style.top = y + 'px')];
    $$('.ledger-row[data-mock]').forEach(row => {
      row.addEventListener('mouseenter', () => {
        mocks.forEach(m => m.classList.toggle('is-on', m.dataset.id === row.dataset.mock));
        peek.classList.add('is-on');
      });
      row.addEventListener('mouseleave', () => peek.classList.remove('is-on'));
      row.addEventListener('mousemove', e => {
        const w = peek.offsetWidth, h = peek.offsetHeight;
        move[0](Math.min(e.clientX + 36, window.innerWidth - w - 16));
        move[1](Math.max(16, Math.min(e.clientY - h / 2, window.innerHeight - h - 16)));
      });
    });
  }

  /* ---- hero 3D (loaded after first paint) ---- */
  const holder = $('.hero-canvas-holder');
  if (holder) {
    const saveData = navigator.connection && navigator.connection.saveData;
    if (saveData) { holder.remove(); }
    else {
      const load = () => import('./hero3d.bundle.js')
        .then(m => { window.__hero = m.initHero($('canvas', holder), { reduced }); })
        .catch(() => holder.remove());
      'requestIdleCallback' in window ? requestIdleCallback(load, { timeout: 1200 }) : setTimeout(load, 300);
    }
  }

  /* ---- tech strip: scrolls by itself, and can be swiped or dragged either way (with a little momentum) ---- */
  $$('.marquee').forEach(m => {
    const track = $('.marquee-track', m);
    if (!track) return;
    m.classList.add('is-drag');
    let x = 0, half = 0, last = 0, vel = 0, dragging = false, hovering = false, visible = true;
    let startX = 0, startOff = 0, prevX = 0, prevT = 0, moved = 0;
    const measure = () => { half = track.scrollWidth / 2; };
    const wrap = () => { if (half > 0) { x %= half; if (x > 0) x -= half; } };
    const paint = () => { track.style.transform = `translate3d(${x}px, 0, 0)`; };
    const auto = () => (half / 38000);                 // same pace as before: half the track every 38 s
    const tick = now => {
      const dt = Math.min(now - (last || now), 64); last = now;
      if (!dragging) {
        if (Math.abs(vel) > 0.02) { x += vel * dt; vel *= Math.pow(0.9, dt / 16); }
        else if (!hovering && !reduced) x -= auto() * dt;
      }
      wrap(); paint();
      if (visible) requestAnimationFrame(tick); else last = 0;
    };
    measure();
    window.addEventListener('resize', measure);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
    new IntersectionObserver(([e]) => {
      const was = visible; visible = e.isIntersecting;
      if (visible && !was) requestAnimationFrame(tick);
    }).observe(m);
    requestAnimationFrame(tick);

    m.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') hovering = true; });
    m.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') hovering = false; });
    m.addEventListener('pointerdown', e => {
      dragging = true; moved = 0; vel = 0;
      startX = prevX = e.clientX; prevT = e.timeStamp; startOff = x;
      try { m.setPointerCapture(e.pointerId); } catch (err) { /* pointer already gone */ }
      m.classList.add('is-grabbing');
    });
    m.addEventListener('pointermove', e => {
      if (!dragging) return;
      x = startOff + (e.clientX - startX); moved = Math.max(moved, Math.abs(e.clientX - startX));
      const dt = e.timeStamp - prevT;
      if (dt > 0) vel = vel * 0.6 + ((e.clientX - prevX) / dt) * 0.4;
      prevX = e.clientX; prevT = e.timeStamp;
    });
    const end = e => {
      if (!dragging) return;
      dragging = false; m.classList.remove('is-grabbing');
      if (e.timeStamp - prevT > 90) vel = 0;           // finger held still before letting go: no fling
      vel = Math.max(-1.6, Math.min(1.6, vel));
    };
    m.addEventListener('pointerup', end);
    m.addEventListener('pointercancel', end);
  });

  /* ---- custom dropdowns: replace each native select in the form with a styled listbox ---- */
  $$('.field select').forEach((sel, n) => {
    const id = sel.id || 'sel' + n;
    const label = document.querySelector(`label[for="${id}"]`);
    const wrap = document.createElement('div');
    wrap.className = 'dd';
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'dd-btn';
    btn.id = id + '-btn';
    btn.setAttribute('aria-haspopup', 'listbox');
    btn.setAttribute('aria-expanded', 'false');
    btn.innerHTML = '<span class="dd-val"></span><svg class="dd-chev" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M4 6l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    const list = document.createElement('ul');
    list.className = 'dd-list';
    list.id = id + '-list';
    list.setAttribute('role', 'listbox');
    list.tabIndex = -1;
    btn.setAttribute('aria-controls', list.id);
    if (label) {
      label.id = label.id || id + '-label';
      label.setAttribute('for', btn.id);
      list.setAttribute('aria-labelledby', label.id);
      btn.setAttribute('aria-labelledby', label.id + ' ' + btn.id);
    }
    const opts = [...sel.options].map((o, i) => {
      const li = document.createElement('li');
      li.setAttribute('role', 'option');
      li.id = `${id}-opt${i}`;
      li.textContent = o.textContent;
      li.addEventListener('click', () => { choose(i); close(true); });
      li.addEventListener('mousemove', () => mark(i));
      list.appendChild(li);
      return li;
    });
    let active = sel.selectedIndex;
    const mark = i => {
      active = i;
      opts.forEach((li, k) => li.classList.toggle('is-active', k === i));
      list.setAttribute('aria-activedescendant', opts[i].id);
      // Scroll only inside the list, never the page.
      const li = opts[i];
      if (li.offsetTop < list.scrollTop) list.scrollTop = li.offsetTop;
      else if (li.offsetTop + li.offsetHeight > list.scrollTop + list.clientHeight) list.scrollTop = li.offsetTop + li.offsetHeight - list.clientHeight;
    };
    const sync = () => {
      opts.forEach((li, k) => li.setAttribute('aria-selected', k === sel.selectedIndex ? 'true' : 'false'));
      $('.dd-val', btn).textContent = sel.options[sel.selectedIndex].textContent;
    };
    const choose = i => { sel.selectedIndex = i; sel.dispatchEvent(new Event('change', { bubbles: true })); sync(); };
    const open = () => {
      wrap.classList.add('is-open');
      btn.setAttribute('aria-expanded', 'true');
      mark(sel.selectedIndex);
      list.focus({ preventScroll: true });
    };
    const close = refocus => {
      wrap.classList.remove('is-open');
      btn.setAttribute('aria-expanded', 'false');
      if (refocus) btn.focus({ preventScroll: true });
    };
    btn.addEventListener('click', () => (wrap.classList.contains('is-open') ? close(true) : open()));
    btn.addEventListener('keydown', e => {
      if (['ArrowDown', 'ArrowUp', 'Enter', ' '].includes(e.key)) { e.preventDefault(); open(); }
    });
    list.addEventListener('keydown', e => {
      const last = opts.length - 1;
      if (e.key === 'ArrowDown') { e.preventDefault(); mark(Math.min(active + 1, last)); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); mark(Math.max(active - 1, 0)); }
      else if (e.key === 'Home') { e.preventDefault(); mark(0); }
      else if (e.key === 'End') { e.preventDefault(); mark(last); }
      else if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); choose(active); close(true); }
      else if (e.key === 'Escape') { e.preventDefault(); close(true); }
      else if (e.key === 'Tab') { close(false); }
      else if (e.key.length === 1) {
        const k = opts.findIndex((li, j) => j > active && li.textContent.toLowerCase().startsWith(e.key.toLowerCase()));
        const f = k > -1 ? k : opts.findIndex(li => li.textContent.toLowerCase().startsWith(e.key.toLowerCase()));
        if (f > -1) mark(f);
      }
    });
    document.addEventListener('pointerdown', e => { if (!wrap.contains(e.target)) close(false); });
    sel.form && sel.form.addEventListener('reset', () => setTimeout(sync));
    sel.classList.add('dd-native');
    sel.tabIndex = -1;
    sel.setAttribute('aria-hidden', 'true');
    sel.parentNode.insertBefore(wrap, sel);
    wrap.append(btn, list, sel);
    sync();
  });

  /* ---- toast: short message in the top corner, gone after a few seconds ---- */
  const toast = (title, text, kind = 'ok') => {
    let wrap = $('.toasts');
    if (!wrap) {
      wrap = document.createElement('div');
      wrap.className = 'toasts';
      wrap.setAttribute('role', 'status');
      wrap.setAttribute('aria-live', 'polite');
      document.body.appendChild(wrap);
    }
    const icon = kind === 'ok'
      ? '<path d="M5 12.5l4.5 4.5L19 7.5"/>'
      : '<path d="M12 7v6M12 16.5v.01"/>';
    const el = document.createElement('div');
    el.className = 'toast-x toast-x--' + kind;
    el.innerHTML = `<span class="toast-ic"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${icon}</svg></span>`
      + '<div><b></b><p></p></div><button type="button" class="toast-close" aria-label="Dismiss">&times;</button><i class="toast-bar"></i>';
    $('b', el).textContent = title;
    $('p', el).textContent = text;
    const close = () => { el.classList.add('is-out'); setTimeout(() => el.remove(), 350); };
    $('.toast-close', el).addEventListener('click', close);
    wrap.appendChild(el);
    requestAnimationFrame(() => el.classList.add('is-in'));
    setTimeout(close, kind === 'ok' ? 5000 : 8000);
  };

  /* ---- contact form: strict checks on every field, clear inline errors ---- */
  const form = $('#contact-form');
  if (form) {
    const msg = $('.form-msg', form);
    const say = (t, cls) => { msg.textContent = t; msg.className = 'form-msg ' + (cls || ''); };
    const btn = $('button[type=submit]', form);
    const F = { name: $('#name', form), email: $('#email', form), message: $('#message', form) };
    const count = $('#message-count', form);
    const MAX = { name: 60, email: 254, message: 2000 };
    const MIN_MSG = 20;

    // Unicode-aware helpers.
    const CTRL = /[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F\u200B-\u200D\u2060\uFEFF]/g;   // control and zero-width characters
    const EMOJI = /\p{Extended_Pictographic}|\p{Regional_Indicator}|\u20E3|\uFE0F/u;
    const clean = v => (v || '').replace(CTRL, '');
    const squash = v => clean(v).replace(/\s+/g, ' ').trim();
    const letters = v => (v.match(/\p{L}/gu) || []).length;

    // A few common email-domain typos, offered as a hint (never blocks sending).
    const TYPO = { 'gmial.com': 'gmail.com', 'gmal.com': 'gmail.com', 'gmaill.com': 'gmail.com', 'gamil.com': 'gmail.com', 'gnail.com': 'gmail.com', 'gmail.co': 'gmail.com', 'gmail.con': 'gmail.com',
      'hotmial.com': 'hotmail.com', 'hotmal.com': 'hotmail.com', 'hotmail.co': 'hotmail.com', 'yaho.com': 'yahoo.com', 'yahooo.com': 'yahoo.com', 'yahoo.co': 'yahoo.com',
      'outlok.com': 'outlook.com', 'outloo.com': 'outlook.com', 'outlook.co': 'outlook.com', 'iclod.com': 'icloud.com', 'icloud.co': 'icloud.com' };

    const rules = {
      name(raw) {
        const v = squash(raw);
        if (!v) return 'Please enter your name.';
        if (EMOJI.test(v)) return 'Please remove emojis from your name.';
        if (/\d/.test(v)) return 'Your name should not contain numbers.';
        if (!/^[\p{L}\p{M}][\p{L}\p{M} '’.\-]*$/u.test(v)) return 'Use letters only. Spaces, hyphens ( - ), apostrophes ( \' ) and dots are fine.';
        if (/['’.\-]{2,}|\s[-'’]|[-'’]\s|[-'’]$/.test(v)) return 'That name doesn’t look right. Please check the punctuation.';
        if (letters(v) < 2) return 'Please enter at least 2 letters.';
        if (v.length > MAX.name) return `Please keep your name under ${MAX.name} characters.`;
        if (/^(.)\1+$/iu.test(v.replace(/\s/g, ''))) return 'Please enter your real name.';
        return '';
      },
      email(raw) {
        const v = clean(raw).trim();
        if (!v) return 'Please enter your email address.';
        if (/\s/.test(v)) return 'An email address can’t contain spaces.';
        if (EMOJI.test(v) || /[^\x21-\x7E]/.test(v)) return 'Please use only standard letters and numbers in your email.';
        if ((v.match(/@/g) || []).length !== 1) return 'An email address needs exactly one @, like jane@company.com.';
        const [local, domain] = v.split('@');
        if (!local) return 'Add the part before the @, like jane@company.com.';
        if (!domain) return 'Add the part after the @, like jane@company.com.';
        if (local.length > 64 || v.length > MAX.email) return 'That email address is too long.';
        if (/^\.|\.$|\.\./.test(local)) return 'The part before the @ can’t start or end with a dot, or have two dots in a row.';
        if (!/^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+$/.test(local)) return 'The part before the @ has a character that isn’t allowed.';
        if (!domain.includes('.')) return 'The email is missing its ending, like .com.';
        const labels = domain.split('.');
        if (labels.some(l => !l)) return 'The part after the @ can’t have empty sections or two dots in a row.';
        if (labels.some(l => !/^[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?$/.test(l))) return 'The part after the @ doesn’t look right.';
        if (!/^[A-Za-z]{2,24}$/.test(labels[labels.length - 1])) return 'The ending of the email (like .com) doesn’t look right.';
        return '';
      },
      message(raw) {
        const v = clean(raw).trim();
        if (!v) return 'Please tell me a little about the project.';
        if (v.length > MAX.message) return `Please keep it under ${MAX.message} characters.`;
        if (v.length < MIN_MSG) return `A little more detail, please: at least ${MIN_MSG} characters (${MIN_MSG - v.length} to go).`;
        if (letters(v) < 10) return 'Please describe the project in words.';
        if (new Set(v.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '')).size < 5) return 'Please describe the project in words.';
        if ((v.match(/https?:\/\/|www\./gi) || []).length > 3) return 'Please include no more than 3 links.';
        return '';
      },
    };

    const hint = el => {
      if (el !== F.email) return '';
      const d = (clean(el.value).trim().split('@')[1] || '').toLowerCase();
      return TYPO[d] ? `Did you mean ${clean(el.value).trim().split('@')[0]}@${TYPO[d]}?` : '';
    };

    const touched = new Set();
    const show = (el, err) => {
      const box = $('#' + el.id + '-err', form);
      const h = !err ? hint(el) : '';
      el.classList.toggle('is-invalid', !!err);
      el.classList.toggle('is-valid', !err && !!clean(el.value).trim());
      el.setAttribute('aria-invalid', err ? 'true' : 'false');
      el.closest('.field').classList.toggle('has-err', !!err);
      if (box) {
        box.textContent = err || h;
        box.className = 'field-err' + (err ? ' is-on' : h ? ' is-hint' : '');
        if (h && !err) {
          box.innerHTML = '';
          const b = document.createElement('button');
          b.type = 'button'; b.className = 'field-fix'; b.textContent = h;
          b.addEventListener('click', () => { el.value = h.replace(/^Did you mean |\?$/g, ''); check(el); el.focus(); });
          box.appendChild(b);
        }
      }
      return !err;
    };
    const check = el => show(el, rules[el.name](el.value));

    // Counter for the message.
    const recount = () => {
      const n = clean(F.message.value).trim().length;
      count.textContent = `${n} / ${MAX.message}`;
      count.classList.toggle('is-low', n > 0 && n < MIN_MSG);
      count.classList.toggle('is-high', n > MAX.message - 100);
    };
    recount();

    // The description box grows with the text up to its CSS max-height, then scrolls inside.
    const grow = () => {
      const t = F.message, max = parseFloat(getComputedStyle(t).maxHeight) || Infinity;
      if (t.scrollHeight <= t.clientHeight && t.style.height === '') return;
      t.style.height = 'auto';
      t.style.height = Math.min(t.scrollHeight + 2, max) + 'px';
    };
    F.message.addEventListener('input', grow);
    form.addEventListener('reset', () => setTimeout(() => { F.message.style.height = ''; }));

    Object.values(F).forEach(el => {
      // Check when the visitor leaves a field they have typed in, then keep checking as they fix it.
      el.addEventListener('blur', () => {
        if (el === F.name) el.value = squash(el.value);
        if (el === F.email) el.value = clean(el.value).trim();
        if (clean(el.value).trim() || touched.has(el)) { touched.add(el); check(el); }
      });
      el.addEventListener('input', () => {
        if (el === F.message) recount();
        if (touched.has(el)) check(el);
        if (msg.classList.contains('err')) say('');
      });
    });
    // Emojis never belong in a name, and spaces never belong in an email: take them out as they arrive
    // (typed, pasted or autofilled), keep everything else, and say what happened.
    const EMOJI_ALL = /\p{Extended_Pictographic}|\p{Regional_Indicator}|[\u20E3\uFE0F\u200D]|\p{Emoji_Modifier}/gu;
    const strip = (el, re, note) => {
      el.addEventListener('input', () => {
        const v = el.value, out = v.replace(re, '');
        if (out === v) return;
        const at = Math.max(0, (el.selectionStart || out.length) - (v.length - out.length));
        el.value = out;
        try { el.setSelectionRange(at, at); } catch { /* email inputs do not support selection */ }
        const box = $('#' + el.id + '-err', form);
        box.textContent = note; box.className = 'field-err is-hint';
        clearTimeout(el._noteT);
        if (touched.has(el)) { const e2 = rules[el.name](el.value); if (e2) show(el, e2); else { el.classList.remove('is-invalid'); el.setAttribute('aria-invalid', 'false'); el.closest('.field').classList.remove('has-err'); } }
        el._noteT = setTimeout(() => { if (box.textContent === note) { box.textContent = ''; box.className = 'field-err'; } }, 3500);
      });
    };
    strip(F.name, EMOJI_ALL, 'Emojis can’t be used in a name, so I removed them.');
    strip(F.email, /\s+/g, 'Spaces aren’t allowed in an email, so I removed them.');

    const ALLOWED = { type: [...$('#type', form).options].map(o => o.value), budget: [...$('#budget', form).options].map(o => o.value) };

    const busy = on => {
      btn.disabled = on;
      btn.classList.toggle('is-loading', on);
      // Lock every field (and the custom dropdown buttons) while the message is on its way.
      form.querySelector('.ct-fields').disabled = on;
      form.querySelectorAll('.dd-btn').forEach(d => { d.disabled = on; });
      form.classList.toggle('is-sending', on);
      form.setAttribute('aria-busy', on ? 'true' : 'false');
      btn.setAttribute('aria-busy', on ? 'true' : 'false');
      $('.btn-label', btn).textContent = on ? 'Sending…' : 'Send message';
    };
    let sending = false, lastSent = 0;

    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (sending) return;
      // Tidy the values, then check every field.
      F.name.value = squash(F.name.value);
      F.email.value = clean(F.email.value).trim();
      F.message.value = clean(F.message.value).replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
      recount();
      Object.values(F).forEach(el => touched.add(el));
      const bad = Object.values(F).filter(el => !check(el));
      if (bad.length) {
        say(bad.length === 1 ? 'Please fix the highlighted field.' : `Please fix the ${bad.length} highlighted fields.`, 'err');
        bad[0].focus({ preventScroll: true });
        bad[0].scrollIntoView({ behavior: 'smooth', block: 'center' });
        return;
      }
      const data = Object.fromEntries(new FormData(form).entries());
      if (!ALLOWED.type.includes(data.type)) data.type = ALLOWED.type[0];
      if (!ALLOWED.budget.includes(data.budget)) data.budget = ALLOWED.budget[0];
      // Spam bot filled the hidden box: act as if it worked, send nothing.
      if (data.botcheck) { form.reset(); say('Thanks. Your message is on its way.', 'ok'); return; }
      delete data.botcheck;
      if (Date.now() - lastSent < 30000) { say('Your message was just sent. Please wait a moment before sending another.', 'err'); return; }
      const key = data.access_key || '';
      if (!key || key.startsWith('YOUR_')) {
        // No form service connected yet: open the visitor's email app with the message filled in.
        const body = `Name: ${data.name}\nEmail: ${data.email}\nProject type: ${data.type}\nBudget: ${data.budget}\n\n${data.message}`;
        location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent('Project enquiry from ' + data.name)}&body=${encodeURIComponent(body)}`;
        say('Opening your email app. If nothing opens, write to ' + form.dataset.email + '.', 'ok');
        return;
      }
      if (!navigator.onLine) { say('You seem to be offline. Check your connection and try again.', 'err'); return; }
      data.from_name = data.name;
      data.replyto = data.email;
      say('');
      sending = true;
      busy(true);
      const ctrl = new AbortController();
      const timer = setTimeout(() => ctrl.abort(), 15000);
      try {
        const res = await fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data), signal: ctrl.signal });
        let json = {};
        try { json = await res.json(); } catch { /* not JSON */ }
        if (res.status === 429) throw Object.assign(new Error('rate'), { kind: 'rate' });
        if (!res.ok || !json.success) throw new Error(json.message || 'failed');
        lastSent = Date.now();
        form.reset();
        touched.clear();
        Object.values(F).forEach(el => { el.classList.remove('is-valid', 'is-invalid'); el.removeAttribute('aria-invalid'); el.closest('.field').classList.remove('has-err'); $('#' + el.id + '-err', form).textContent = ''; });
        recount();
        const first = data.name.split(' ')[0];
        const hi = first.charAt(0).toLocaleUpperCase() + first.slice(1);
        say('Thanks, ' + hi + '. Your message is sent and I will reply within one working day.', 'ok');
        toast('Message sent', 'Thanks, ' + hi + '. I reply within one working day.', 'ok');
      } catch (err) {
        const why = err.name === 'AbortError' ? 'The connection timed out.'
          : err.kind === 'rate' ? 'Too many messages were sent just now.'
          : 'Something went wrong on the way.';
        toast('Message not sent', why + ' Please try again, or email ' + form.dataset.email + '.', 'err');
        say(why + ' Your text is still here. Try again, or email ' + form.dataset.email + '.', 'err');
      } finally {
        clearTimeout(timer);
        sending = false;
        busy(false);
      }
    });
  }
})();
