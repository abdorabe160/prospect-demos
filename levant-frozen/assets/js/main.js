/* Levant Frozen — interaction layer (no dependencies) */
(function () {
  "use strict";
  var d = document, body = d.body;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* sticky header state */
  var head = d.getElementById("siteHead");
  function onScroll() {
    if (head) head.classList.toggle("is-stuck", window.scrollY > 8);
  }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* mobile menu */
  var burger = d.querySelector(".burger");
  var nav = d.getElementById("primaryNav");
  function setMenu(open) {
    body.classList.toggle("menu-open", open);
    if (!burger) return;
    burger.setAttribute("aria-expanded", open ? "true" : "false");
    burger.setAttribute("aria-label", open ? burger.dataset.closeLabel : burger.dataset.openLabel);
  }
  if (burger && nav) {
    burger.addEventListener("click", function () {
      setMenu(!body.classList.contains("menu-open"));
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setMenu(false);
    });
    d.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && body.classList.contains("menu-open")) {
        setMenu(false);
        burger.focus();
      }
    });
    var wide = window.matchMedia("(min-width: 901px)");
    var onWide = function (m) { if (m.matches) setMenu(false); };
    if (wide.addEventListener) wide.addEventListener("change", onWide);
    else if (wide.addListener) wide.addListener(onWide);
  }

  /* reveal on scroll */
  var targets = d.querySelectorAll(
    ".section-head, .about-media, .about-copy, .cap-copy, .cap-rows, .step, .quality-copy, .quality-fig, .market, .contact-copy, .rfq"
  );
  if (!reduce && "IntersectionObserver" in window && targets.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("is-in");
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    targets.forEach(function (el, i) {
      el.classList.add("reveal");
      el.style.transitionDelay = Math.min(i % 4, 3) * 60 + "ms";
      io.observe(el);
    });
  }

  /* number counters */
  var nf = new Intl.NumberFormat("en-US");
  var nums = d.querySelectorAll(".stat-v[data-value]");
  function runCount(el) {
    var target = parseInt(el.getAttribute("data-value"), 10);
    if (!isFinite(target)) return;
    if (reduce) { el.textContent = nf.format(target); return; }
    var start = null, dur = 1100;
    function step(ts) {
      if (start === null) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = nf.format(Math.round(target * eased));
      if (p < 1) window.requestAnimationFrame(step);
    }
    window.requestAnimationFrame(step);
  }
  if ("IntersectionObserver" in window && nums.length) {
    var io2 = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { runCount(en.target); io2.unobserve(en.target); }
      });
    }, { threshold: 0.4 });
    nums.forEach(function (n) { io2.observe(n); });
  }

  /* product filter */
  var tabs = d.querySelectorAll(".tab");
  var grid = d.getElementById("productGrid");
  if (tabs.length && grid) {
    grid.setAttribute("data-filter", "all");
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        var f = tab.getAttribute("data-filter");
        tabs.forEach(function (t) {
          var on = t === tab;
          t.classList.toggle("is-on", on);
          t.setAttribute("aria-pressed", on ? "true" : "false");
        });
        grid.setAttribute("data-filter", f);
        grid.querySelectorAll(".card").forEach(function (card) {
          var show = f === "all" || card.getAttribute("data-cat") === f;
          card.classList.toggle("is-hidden", !show);
        });
      });
    });
  }

  /* enquiry form -> mailto */
  var form = d.getElementById("rfq");
  if (form) {
    var status = d.getElementById("rfqStatus");
    var required = [d.getElementById("f-name"), d.getElementById("f-email")];
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var bad = null;
      required.forEach(function (el) {
        if (!el) return;
        var ok = el.value.trim().length > 0 && (el.type !== "email" || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()));
        el.setAttribute("aria-invalid", ok ? "false" : "true");
        if (!ok && !bad) bad = el;
      });
      if (bad) {
        if (status) {
          status.textContent = form.getAttribute("data-required") || "";
          status.classList.add("is-error");
        }
        bad.focus();
        return;
      }
      var label = function (id) {
        var el = d.getElementById(id);
        if (!el) return "";
        var lab = d.querySelector('label[for="' + id + '"]');
        return (lab ? lab.textContent.replace("*", "").trim() : el.name) + ": " + el.value.trim();
      };
      var lines = ["name", "company", "email", "country", "product", "volume", "message"].map(function (k) {
        return label("f-" + k);
      }).filter(function (l) { return l.split(": ")[1]; });
      var subject = "Enquiry — " + (d.getElementById("f-company").value.trim() || d.getElementById("f-name").value.trim() || "website");
      var href = form.getAttribute("action") +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(lines.join("\n"));
      if (status) {
        status.classList.remove("is-error");
        status.textContent = form.getAttribute("data-sent") || "";
      }
      window.location.href = href;
    });
  }
})();
