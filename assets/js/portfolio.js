(function () {
  "use strict";
  var d = document, root = d.documentElement;
  root.classList.add("js");

  // intro: headline lines slide up once fonts/layout are ready
  var go = function () { root.classList.add("go"); };
  if (d.fonts && d.fonts.ready) { d.fonts.ready.then(function () { requestAnimationFrame(go); }); setTimeout(go, 1200); }
  else { go(); }

  // header state + scroll progress
  var head = d.querySelector(".pf-head"), prog = d.getElementById("prog");
  var onScroll = function () {
    var y = window.scrollY || 0;
    if (head) head.classList.toggle("scrolled", y > 24);
    if (prog) {
      var max = d.documentElement.scrollHeight - window.innerHeight;
      prog.style.transform = "scaleX(" + (max > 0 ? Math.min(1, y / max) : 0) + ")";
    }
  };
  onScroll(); window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll, { passive: true });

  // mobile menu
  var btn = d.getElementById("menuBtn"), nav = d.getElementById("pfNav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? "Close" : "Menu";
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) { nav.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); btn.textContent = "Menu"; }
    });
  }

  // local time (Ramanathapuram, IST)
  var clock = d.querySelector("[data-clock]");
  if (clock && window.Intl) {
    var fmt = new Intl.DateTimeFormat("en-IN", { hour: "2-digit", minute: "2-digit", hour12: true, timeZone: "Asia/Kolkata" });
    var tick = function () { clock.textContent = fmt.format(new Date()).toUpperCase(); };
    tick(); setInterval(tick, 30000);
  }

  // reveal on scroll
  var items = d.querySelectorAll(".rv");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -7% 0px", threshold: 0.06 });
    items.forEach(function (el) {
      // reveal anything already in (or near) the first screen immediately; animate the rest on scroll
      if (el.getBoundingClientRect().top < window.innerHeight * 1.3) el.classList.add("in");
      else io.observe(el);
    });
  } else { items.forEach(function (el) { el.classList.add("in"); }); }

  // WhatsApp enquiry form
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
  d.addEventListener("click", function (e) {
    var a = e.target.closest('[data-social="whatsapp"]');
    if (a && typeof window.gtag === "function") window.gtag("event", "click to chat", { number: "919344068650", url: location.href });
  });

  // email fallback: build a mailto from the same form fields
  d.querySelectorAll("[data-mail-form]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      var form = a.closest("form"); if (!form) return;
      e.preventDefault();
      var lines = [];
      new FormData(form).forEach(function (v, k) {
        v = String(v || "").trim();
        if (v) lines.push(k.charAt(0).toUpperCase() + k.slice(1) + ": " + v);
      });
      var qs = "?subject=" + encodeURIComponent("Website enquiry") + (lines.length ? "&body=" + encodeURIComponent(lines.join("\n")) : "");
      window.location.href = "mailto:" + a.getAttribute("data-mail") + qs;
    });
  });

  d.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
