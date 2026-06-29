(function () {
  "use strict";

  var hero = document.querySelector(".hero");
  if (!hero) {
    return;
  }

  var wrap = hero.querySelector(".hero__waves-wrap");
  var waves = hero.querySelector(".hero__waves");
  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var isMobile = window.matchMedia("(max-width: 767px)").matches;
  var parallaxEnabled = !reducedMotion && !isMobile && wrap;
  var targetX = 0;
  var targetY = 0;
  var currentX = 0;
  var currentY = 0;
  var rafId = 0;
  var isVisible = true;

  function setParallax(x, y, scale) {
    if (!wrap) {
      return;
    }
    wrap.style.setProperty("--hero-parallax-x", x.toFixed(2) + "px");
    wrap.style.setProperty("--hero-parallax-y", y.toFixed(2) + "px");
    wrap.style.setProperty("--hero-parallax-scale", scale.toFixed(4));
  }

  function tick() {
    currentX += (targetX - currentX) * 0.12;
    currentY += (targetY - currentY) * 0.12;
    var dist = Math.sqrt(currentX * currentX + currentY * currentY);
    var scale = 1 + Math.min(dist / 280, 0.045);
    setParallax(currentX, currentY, scale);

    if (Math.abs(targetX - currentX) > 0.05 || Math.abs(targetY - currentY) > 0.05) {
      rafId = window.requestAnimationFrame(tick);
      return;
    }

    rafId = 0;
  }

  function startTick() {
    if (!rafId) {
      rafId = window.requestAnimationFrame(tick);
    }
  }

  function onPointerMove(event) {
    if (!parallaxEnabled || !isVisible) {
      return;
    }

    var rect = hero.getBoundingClientRect();
    var relX = (event.clientX - rect.left) / rect.width - 0.5;
    var relY = (event.clientY - rect.top) / rect.height - 0.5;

    targetX = relX * 42;
    targetY = relY * 28;
    startTick();
  }

  function onPointerLeave() {
    targetX = 0;
    targetY = 0;
    startTick();
  }

  function onVisibilityChange() {
    isVisible = !document.hidden;
    hero.classList.toggle("is-hero-paused", !isVisible);
  }

  function updateSvgAnchor() {
    if (!waves) {
      return;
    }

    waves.setAttribute(
      "preserveAspectRatio",
      isMobile ? "xMidYMid slice" : "xMaxYMid slice"
    );
  }

  function onResize() {
    isMobile = window.matchMedia("(max-width: 767px)").matches;
    parallaxEnabled = !reducedMotion && !isMobile && wrap;
    updateSvgAnchor();

    if (!parallaxEnabled) {
      targetX = 0;
      targetY = 0;
      currentX = 0;
      currentY = 0;
      setParallax(0, 0, 1);
    }
  }

  if (parallaxEnabled) {
    hero.addEventListener("pointermove", onPointerMove, { passive: true });
    hero.addEventListener("pointerleave", onPointerLeave, { passive: true });
  }

  document.addEventListener("visibilitychange", onVisibilityChange);
  window.addEventListener("resize", onResize, { passive: true });
  updateSvgAnchor();
  onVisibilityChange();
})();
