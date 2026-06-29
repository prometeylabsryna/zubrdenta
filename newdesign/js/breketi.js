(function () {
  "use strict";

  var cards = document.querySelectorAll(".breketi-card__header");

  cards.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var card = btn.closest(".breketi-card");
      var section = card.closest(".breketi-section");
      var isOpen = card.classList.contains("is-open");

      if (section) {
        section.querySelectorAll(".breketi-card.is-open").forEach(function (openCard) {
          if (openCard !== card) {
            openCard.classList.remove("is-open");
            var openBtn = openCard.querySelector(".breketi-card__header");
            if (openBtn) {
              openBtn.setAttribute("aria-expanded", "false");
            }
          }
        });
      }

      card.classList.toggle("is-open", !isOpen);
      btn.setAttribute("aria-expanded", String(!isOpen));
    });
  });

  document.querySelectorAll(".breketi-section").forEach(function (section) {
    var first = section.querySelector(".breketi-card");
    if (!first) {
      return;
    }
    first.classList.add("is-open");
    var firstBtn = first.querySelector(".breketi-card__header");
    if (firstBtn) {
      firstBtn.setAttribute("aria-expanded", "true");
    }
  });
})();
