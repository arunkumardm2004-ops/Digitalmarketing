(function () {
  "use strict";
  var d = document, root = d.documentElement;
  root.classList.add("js");

  // mobile menu
  var btn = d.getElementById("navToggle"), nav = d.getElementById("nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) { nav.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); }
    });
  }

  // WhatsApp enquiry form: same behaviour as the old site (opens a pre-filled chat)
  d.querySelectorAll("[data-wa-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var lines = [];
      new FormData(form).forEach(function (v, k) {
        v = String(v || "").trim();
        if (v) lines.push(k.charAt(0).toUpperCase() + k.slice(1) + ": " + v);
      });
      var text = "New website enquiry" + (lines.length ? ":\n\n" + lines.join("\n") : "");
      window.open("https://wa.me/" + form.getAttribute("data-wa") + "?text=" + encodeURIComponent(text), "_blank", "noopener");
    });
  });

  // track WhatsApp clicks (kept from the old click-to-chat plugin)
  d.addEventListener("click", function (e) {
    var a = e.target.closest('[data-social="whatsapp"]');
    if (a && typeof window.gtag === "function") {
      window.gtag("event", "click to chat", { number: "919344068650", url: location.href });
    }
  });

  // scroll reveal
  var items = d.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  // footer year
  d.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
