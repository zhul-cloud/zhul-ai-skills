/* effects.js: decoration only. With this file missing, or with reduced motion on, every page is complete.
   Hooks: .progress, .sticky-cta, .reveal (optional style="--i:N" for stagger), [data-count] (with optional
   data-suffix and data-plain), [data-spotlight], [data-tilt], [data-magnetic]. */
(() => {
  const root = document.documentElement;
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;

  // Reading progress, and the quote bar that appears once the first screen has passed.
  const progress = document.querySelector(".progress");
  const sticky = document.querySelector(".sticky-cta");
  const onScroll = () => {
    const max = root.scrollHeight - innerHeight;
    if (progress) progress.style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
    if (sticky) sticky.classList.toggle("on", scrollY > 420);
  };
  addEventListener("scroll", onScroll, { passive: true }); onScroll();

  if (calm) return; // everything below moves; the page is complete without it

  // Scroll reveal. The hidden state exists only under .js, so a page without script shows everything.
  root.classList.add("js");
  const seen = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); }
  }, { rootMargin: "0px 0px -8% 0px" });
  document.querySelectorAll(".reveal").forEach((el) => seen.observe(el));

  // Count up to the value already written in the page. data-plain keeps a year from getting a thousands separator.
  const format = (n, plain) => plain ? String(Math.round(n)) : Math.round(n).toLocaleString(root.lang || "en");
  const counted = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      const el = e.target, end = Number(el.dataset.count), suffix = el.dataset.suffix || "", plain = "plain" in el.dataset;
      const from = plain ? end - 15 : 0, t0 = performance.now(), dur = 1100;
      const tick = (t) => {
        const p = Math.min(1, (t - t0) / dur), eased = 1 - Math.pow(1 - p, 3);
        el.textContent = format(from + (end - from) * eased, plain) + suffix;
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick); counted.unobserve(el);
    }
  }, { threshold: .6 });
  document.querySelectorAll("[data-count]").forEach((el) => counted.observe(el));

  if (!fine) return; // pointer effects are for mouse users only

  document.querySelectorAll("[data-spotlight]").forEach((hero) => {
    hero.addEventListener("pointermove", (e) => {
      const r = hero.getBoundingClientRect();
      hero.style.setProperty("--mx", `${e.clientX - r.left}px`); hero.style.setProperty("--my", `${e.clientY - r.top}px`);
      hero.style.setProperty("--spot-on", "1");
    });
    hero.addEventListener("pointerleave", () => hero.style.setProperty("--spot-on", "0"));
  });

  document.querySelectorAll("[data-tilt]").forEach((card) => {
    card.addEventListener("pointermove", (e) => {
      if (!["classic", "bento"].includes(root.dataset.layout || "classic")) return; // rows and strips do not tilt
      const r = card.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      card.style.transform = `perspective(900px) rotateX(${(-y * 5).toFixed(2)}deg) rotateY(${(x * 6).toFixed(2)}deg) translateY(-4px)`;
    });
    card.addEventListener("pointerleave", () => { card.style.transform = ""; });
  });

  document.querySelectorAll("[data-magnetic]").forEach((btn) => {
    btn.addEventListener("pointermove", (e) => {
      const r = btn.getBoundingClientRect();
      btn.style.transform = `translate(${((e.clientX - r.left - r.width / 2) * .18).toFixed(1)}px, ${((e.clientY - r.top - r.height / 2) * .28).toFixed(1)}px)`;
    });
    btn.addEventListener("pointerleave", () => { btn.style.transform = ""; });
  });
})();
