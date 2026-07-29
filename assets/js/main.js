/* EasyTrack landing — scroll-driven behaviour.
 *
 * Ported from the design handoff's runtime logic to framework-free ES modules:
 *   - entrance reveals (IntersectionObserver)
 *   - count-up stats (IntersectionObserver + rAF)
 *   - a pinned Features section whose phone screen swaps with scroll progress
 *   - a pinned Gallery whose card track scrolls horizontally with scroll progress
 *   - a subtle hero phone parallax
 *
 * All scroll work is throttled through requestAnimationFrame; listeners are
 * passive. Honours prefers-reduced-motion by showing the final state and
 * skipping the scroll-driven effects. */
(() => {
  'use strict';

  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const reduceMotion =
    window.matchMedia &&
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Entrance reveals ---------- */
  const revealEls = document.querySelectorAll('[data-reveal]');
  if (reduceMotion) {
    revealEls.forEach((el) => el.classList.add('is-visible'));
  } else if ('IntersectionObserver' in window) {
    const revObs = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add('is-visible');
            revObs.unobserve(e.target);
          }
        });
      },
      { threshold: 0.15, rootMargin: '0px 0px -8% 0px' },
    );
    revealEls.forEach((el) => revObs.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('is-visible'));
  }

  /* ---------- Count-up stats ---------- */
  const countEls = document.querySelectorAll('[data-count]');
  const finalText = (el) =>
    parseFloat(el.dataset.target) + (el.dataset.suffix || '');

  if (reduceMotion || !('IntersectionObserver' in window)) {
    countEls.forEach((el) => (el.textContent = finalText(el)));
  } else {
    const countObs = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (!e.isIntersecting || e.target.dataset.done) return;
          const el = e.target;
          el.dataset.done = '1';
          const target = parseFloat(el.dataset.target);
          const suffix = el.dataset.suffix || '';
          const dur = 1400;
          const t0 = performance.now();
          const tick = (now) => {
            const p = clamp((now - t0) / dur, 0, 1);
            const eased = 1 - Math.pow(1 - p, 3);
            el.textContent = Math.round(target * eased) + suffix;
            if (p < 1) requestAnimationFrame(tick);
          };
          requestAnimationFrame(tick);
        });
      },
      { threshold: 0.6 },
    );
    countEls.forEach((el) => countObs.observe(el));
  }

  /* ---------- Scroll-driven pins + parallax ---------- */
  const featurePin = document.getElementById('featurePin');
  const screens = document.querySelectorAll('[data-fscreen]');
  const texts = document.querySelectorAll('[data-ftext]');
  const galleryPin = document.getElementById('galleryPin');
  const gSticky = galleryPin && galleryPin.querySelector('[data-gsticky]');
  const gTrack = document.getElementById('galleryTrack');
  const heroPhone = document.querySelector('[data-herophone]');

  // With reduced motion the pinned sections still read fine as static stacks;
  // just leave the first feature step active and the gallery unshifted.
  if (reduceMotion) return;

  let lastIdx = -1;
  let ticking = false;

  const setActive = (nodes, idx) => {
    nodes.forEach((n, i) => n.classList.toggle('is-active', i === idx));
  };

  const update = () => {
    ticking = false;
    const vh = window.innerHeight;

    if (heroPhone) {
      // Parallax only on wide screens. On phones the hero is a column with
      // little slack, and nudging the phone down pushes its bottom past the
      // hero's clipped (overflow:hidden) green edge.
      if (window.innerWidth > 760) {
        const y = Math.min(window.scrollY * 0.08, 70);
        heroPhone.style.transform = 'translateY(' + y + 'px)';
      } else if (heroPhone.style.transform) {
        heroPhone.style.transform = '';
      }
    }

    if (featurePin && screens.length) {
      const rect = featurePin.getBoundingClientRect();
      const total = featurePin.offsetHeight - vh;
      let p = total > 0 ? -rect.top / total : 0;
      p = clamp(p, 0, 1);
      let idx = Math.min(2, Math.floor(p * 3));
      if (p >= 0.999) idx = 2;
      if (idx !== lastIdx) {
        lastIdx = idx;
        setActive(screens, idx);
        setActive(texts, idx);
      }
    }

    if (galleryPin && gSticky && gTrack) {
      const rect = galleryPin.getBoundingClientRect();
      const total = galleryPin.offsetHeight - vh;
      let p = total > 0 ? -rect.top / total : 0;
      p = clamp(p, 0, 1);
      const dist = Math.max(0, gTrack.scrollWidth - gSticky.clientWidth);
      gTrack.style.transform = 'translate3d(' + -p * dist + 'px,0,0)';
    }
  };

  const onScroll = () => {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(update);
    }
  };

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();
})();
