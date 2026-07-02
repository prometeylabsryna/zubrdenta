(function () {
  "use strict";

  if (!window.matchMedia("(prefers-reduced-motion: no-preference)").matches) {
    return;
  }

  if (document.documentElement.classList.contains("is-perf-lite")) {
    return;
  }

  var root = document.documentElement;
  var groups = [
    { selector: ".section-head", variant: "up" },
    { selector: ".about__text", variant: "up" },
    { selector: ".about__image", variant: "left" },
    { selector: ".feature-card", variant: "up", stagger: 100 },
    { selector: ".service-card", variant: "up", stagger: 70 },
    { selector: ".contacts__item", variant: "up", stagger: 90 },
    { selector: ".contacts__map", variant: "up" },
    { selector: ".breketi-group__title", variant: "up" },
    { selector: ".breketi-card", variant: "up", stagger: 80 }
  ];

  var items = [];

  groups.forEach(function (group) {
    var nodes = document.querySelectorAll(group.selector);
    nodes.forEach(function (node, index) {
      node.classList.add("reveal");
      if (group.variant === "left") {
        node.classList.add("reveal--left");
      }
      if (group.variant === "scale") {
        node.classList.add("reveal--scale");
      }
      if (group.stagger) {
        node.style.setProperty(
          "--reveal-delay",
          Math.min(index, 7) * group.stagger + "ms"
        );
      }
      items.push(node);
    });
  });

  if (!items.length) {
    return;
  }

  root.classList.add("reveal-ready");

  function show(el) {
    el.classList.add("is-visible");
  }

  function isInView(el) {
    var rect = el.getBoundingClientRect();
    return rect.top < window.innerHeight * 0.92 && rect.bottom > 0;
  }

  if (!("IntersectionObserver" in window)) {
    items.forEach(show);
    return;
  }

  var observer = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          show(entry.target);
          observer.unobserve(entry.target);
        }
      });
    },
    { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
  );

  items.forEach(function (item) {
    if (isInView(item)) {
      show(item);
      return;
    }
    observer.observe(item);
  });
})();
