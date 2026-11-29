(() => {
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const revealItems = document.querySelectorAll(".reveal");
    const countItems = document.querySelectorAll("[data-countup]");

    document.body.classList.add("ui-ready");

    const animateCount = (element) => {
      if (element.dataset.counted === "true") return;
      element.dataset.counted = "true";

      const target = Number(element.dataset.countup);
      const decimals = Number(element.dataset.countDecimals || 0);
      if (!Number.isFinite(target)) return;

      if (reducedMotion) {
        element.textContent = target.toLocaleString("ru-RU", {
          minimumFractionDigits: decimals,
          maximumFractionDigits: decimals,
        });
        return;
      }

      const duration = 950;
      const start = performance.now();
      const format = (value) => value.toLocaleString("ru-RU", {
        minimumFractionDigits: decimals,
        maximumFractionDigits: decimals,
      });

      const tick = (now) => {
        const progress = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 4);
        element.textContent = format(target * eased);
        if (progress < 1) window.requestAnimationFrame(tick);
      };

      window.requestAnimationFrame(tick);
    };

    const showItem = (element) => {
      element.classList.add("is-visible");
      if (element.matches("[data-countup]")) animateCount(element);
      element.querySelectorAll("[data-countup]").forEach(animateCount);
    };

    if (reducedMotion || !("IntersectionObserver" in window)) {
      revealItems.forEach(showItem);
      countItems.forEach(animateCount);
      return;
    }

    const observer = new IntersectionObserver((entries, activeObserver) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        showItem(entry.target);
        activeObserver.unobserve(entry.target);
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -36px 0px" });

    revealItems.forEach((element) => observer.observe(element));

    countItems.forEach((element) => {
      if (element.closest(".reveal")) return;
      observer.observe(element);
    });
  })();
