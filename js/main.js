/* Progressive enhancement only: the page reads and the film plays without this file. */
(() => {
  const root = document.documentElement;
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  // Contents panel
  const toggle = $('.masthead__toggle');
  const panel = $('#contents');
  const setOpen = (open) => {
    toggle.setAttribute('aria-expanded', String(open));
    panel.classList.toggle('is-open', open);
  };
  toggle.addEventListener('click', () => setOpen(toggle.getAttribute('aria-expanded') !== 'true'));
  panel.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && panel.classList.contains('is-open')) { setOpen(false); toggle.focus(); }
  });
  document.addEventListener('click', (e) => { if (!e.target.closest('.masthead nav')) setOpen(false); });
  $('.masthead nav').addEventListener('focusout', (e) => {
    if (e.relatedTarget && !e.currentTarget.contains(e.relatedTarget)) setOpen(false);
  });

  // Chapter indicator, progress line, cover drift (one rAF-throttled scroll handler)
  const chapters = $$('[data-chapter]');
  const nOut = $('[data-chapter-n]');
  const nameOut = $('[data-chapter-name]');
  const cover = $('.cover');
  let queued = false, current;
  const update = () => {
    queued = false;
    const max = root.scrollHeight - innerHeight;
    root.style.setProperty('--progress', max > 0 ? (scrollY / max).toFixed(4) : 0);
    const line = innerHeight * 0.4;
    let active = chapters[0];
    for (const c of chapters) if (c.getBoundingClientRect().top <= line) active = c;
    if (max - scrollY < 4) active = chapters[chapters.length - 1];
    if (active !== current) {
      current = active;
      const [n, name] = active.dataset.chapter.split('|');
      nOut.textContent = n;
      nameOut.textContent = name;
      $$('a', panel).forEach((a) => a.setAttribute('aria-current', String(a.hash === `#${active.id}`)));
    }
    if (!still.matches && scrollY < innerHeight) cover.style.setProperty('--drift', `${(scrollY * 0.12).toFixed(1)}px`);
  };
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue);
  update();

  // Timecode cues: the link scrolls to the player; this seeks and plays. Nothing autoplays.
  const video = $('#advert');
  document.addEventListener('click', (e) => {
    const cue = e.target.closest('[data-seek]');
    if (!cue) return;
    const t = Number(cue.dataset.seek);
    const seek = () => { video.currentTime = t; };
    if (video.readyState > 0) seek();
    else { video.addEventListener('loadedmetadata', seek, { once: true }); video.load(); }
    video.play().catch(() => {});
    video.focus({ preventScroll: true });
  });

  // Reveals
  const reveals = $$('.reveal');
  if ('IntersectionObserver' in window && !still.matches) {
    const io = new IntersectionObserver((entries) => {
      for (const en of entries) if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    }, { rootMargin: '0px 0px -8% 0px' });
    reveals.forEach((el) => io.observe(el));
  } else reveals.forEach((el) => el.classList.add('is-in'));

  // "Cut the grid": cuts once on first view (not with reduced motion), then it is the visitor's switch
  const gc = $('[data-gridcut]');
  const sw = $('.switch', gc);
  const [onImg, offImg] = [$('.grid-cut__on', gc), $('.grid-cut__off', gc)];
  let timer;
  const setOff = (off) => {
    gc.classList.toggle('is-off', off);
    sw.setAttribute('aria-pressed', String(off));
    onImg.setAttribute('aria-hidden', String(off));
    offImg.setAttribute('aria-hidden', String(!off));
  };
  sw.hidden = false;
  setOff(false);
  sw.addEventListener('click', () => { clearTimeout(timer); setOff(!gc.classList.contains('is-off')); });
  if ('IntersectionObserver' in window && !still.matches) {
    const once = new IntersectionObserver(([en]) => {
      if (!en.isIntersecting) return;
      once.disconnect();
      timer = setTimeout(() => setOff(true), 1400);
    }, { threshold: 0.6 });
    once.observe($('.grid-cut__frames', gc));
  }
})();
