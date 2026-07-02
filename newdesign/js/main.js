(function () {
  "use strict";

  document.addEventListener("touchstart", function () {}, { passive: true });

  var header = document.querySelector(".header");
  var burger = document.querySelector(".header__burger");
  var mobileMenu = document.querySelector(".mobile-menu");
  var mobileLinks = document.querySelectorAll(".mobile-menu__link, .mobile-menu__cta, .header__link, .mobile-menu a[href^='tel:']");
  var scrollScheduled = false;

  function onScroll() {
    if (scrollScheduled) {
      return;
    }
    scrollScheduled = true;
    window.requestAnimationFrame(function () {
      scrollScheduled = false;
      if (window.scrollY > 20) {
        header.classList.add("is-scrolled");
      } else {
        header.classList.remove("is-scrolled");
      }
    });
  }

  function closeMenu() {
    burger.classList.remove("is-open");
    mobileMenu.classList.remove("is-open");
    burger.setAttribute("aria-expanded", "false");
    document.body.classList.remove("menu-open");
  }

  function openMenu() {
    burger.classList.add("is-open");
    mobileMenu.classList.add("is-open");
    burger.setAttribute("aria-expanded", "true");
    document.body.classList.add("menu-open");
  }

  if (burger && mobileMenu) {
    burger.addEventListener("click", function () {
      if (mobileMenu.classList.contains("is-open")) {
        closeMenu();
      } else {
        openMenu();
      }
    });

    mobileLinks.forEach(function (link) {
      link.addEventListener("click", closeMenu);
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && mobileMenu.classList.contains("is-open")) {
        closeMenu();
      }
    });
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var sections = document.querySelectorAll("section[id]");
  var navLinks = document.querySelectorAll(".header__link");

  if ("IntersectionObserver" in window && sections.length) {
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            var id = entry.target.getAttribute("id");
            navLinks.forEach(function (link) {
              link.classList.toggle(
                "is-active",
                link.getAttribute("href") === "#" + id
              );
            });
          }
        });
      },
      { rootMargin: "-40% 0px -40% 0px" }
    );

    sections.forEach(function (section) {
      observer.observe(section);
    });
  }
})();
