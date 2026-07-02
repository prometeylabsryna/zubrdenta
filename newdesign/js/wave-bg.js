(function () {
  "use strict";

  var layers = document.querySelectorAll(".wave-bg");
  if (!layers.length) {
    return;
  }

  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var perfLite = document.documentElement.classList.contains("is-perf-lite");
  var coarsePointer = window.matchMedia("(hover: none), (pointer: coarse)").matches;
  var hero = document.querySelector(".hero");
  var heroInner = hero ? hero.querySelector(".wave-bg--hero .wave-bg__inner") : null;
  var isMobile = window.matchMedia("(max-width: 767px)").matches;
  var parallaxEnabled = !reducedMotion && !perfLite && !coarsePointer && heroInner;
  var parallaxFactor = isMobile ? 0.42 : 1;
  var targetX = 0;
  var targetY = 0;
  var currentX = 0;
  var currentY = 0;
  var rafId = 0;
  var isVisible = true;

  layers.forEach(function (layer) {
    if (layer.classList.contains("wave-bg--footer")) {
      return;
    }
    layer.classList.add("is-wave-ready");
  });

  function setParallax(x, y, scale) {
    if (!heroInner) {
      return;
    }
    heroInner.style.setProperty("--wave-parallax-x", x.toFixed(2) + "px");
    heroInner.style.setProperty("--wave-parallax-y", y.toFixed(2) + "px");
    heroInner.style.setProperty("--wave-parallax-scale", scale.toFixed(4));
  }

  function tick() {
    currentX += (targetX - currentX) * 0.14;
    currentY += (targetY - currentY) * 0.14;
    var dist = Math.sqrt(currentX * currentX + currentY * currentY);
    var scale = 1 + Math.min(dist / 220, 0.065);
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
    if (!parallaxEnabled || !isVisible || !hero) {
      return;
    }

    var rect = hero.getBoundingClientRect();
    var relX = (event.clientX - rect.left) / rect.width - 0.5;
    var relY = (event.clientY - rect.top) / rect.height - 0.5;

    targetX = relX * 56 * parallaxFactor;
    targetY = relY * 38 * parallaxFactor;
    startTick();
  }

  function onPointerLeave() {
    targetX = 0;
    targetY = 0;
    startTick();
  }

  function onVisibilityChange() {
    isVisible = !document.hidden;
    layers.forEach(function (layer) {
      if (layer.classList.contains("wave-bg--footer")) {
        return;
      }
      layer.classList.toggle("is-wave-paused", !isVisible);
    });
  }

  function updateSvgAnchor() {
    var heroSvg = hero ? hero.querySelector(".wave-bg__svg") : null;
    if (!heroSvg) {
      return;
    }

    heroSvg.setAttribute(
      "preserveAspectRatio",
      isMobile ? "xMinYMid slice" : "xMaxYMid slice"
    );
  }

  function onResize() {
    isMobile = window.matchMedia("(max-width: 767px)").matches;
    parallaxEnabled = !reducedMotion && !perfLite && !coarsePointer && heroInner;
    parallaxFactor = isMobile ? 0.42 : 1;
    updateSvgAnchor();

    if (!parallaxEnabled) {
      targetX = 0;
      targetY = 0;
      currentX = 0;
      currentY = 0;
      setParallax(0, 0, 1);
    }
  }

  if (parallaxEnabled && hero) {
    hero.addEventListener("pointermove", onPointerMove, { passive: true });
    hero.addEventListener("pointerleave", onPointerLeave, { passive: true });
  }

  document.addEventListener("visibilitychange", onVisibilityChange);
  window.addEventListener("resize", onResize, { passive: true });
  updateSvgAnchor();
  onVisibilityChange();
})();
