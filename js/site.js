(function () {
  var toggle = document.querySelector(".nav-toggle");
  var menu = document.getElementById("nav-menu");

  function closeMenu() {
    if (!menu || !toggle) return;
    menu.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
    document.body.classList.remove("nav-open");
  }

  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      var open = menu.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.classList.toggle("nav-open", open);
    });
    menu.addEventListener("click", function (event) {
      if (event.target.closest("a")) closeMenu();
    });
  }

  document.querySelectorAll(".nav-drop-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var drop = btn.parentElement;
      var open = drop.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") closeMenu();
  });

  var dialog = document.getElementById("lightbox");
  if (dialog) {
    var track = dialog.querySelector(".lb-track");
    var lbTitle = dialog.querySelector(".lb-title");
    var lbCap = dialog.querySelector(".lb-cap");
    var lbCount = dialog.querySelector(".lb-count");
    var lbDots = dialog.querySelector(".lb-dots");
    var items = [];
    var index = 0;
    var scrollFrame = 0;

    function paint(i) {
      if (!items.length) return;
      index = (i + items.length) % items.length;
      var item = items[index];
      var cap = item.cap || "";
      lbCap.textContent = cap;
      lbCap.hidden = !cap;
      lbCount.textContent = (index + 1) + " / " + items.length;
      Array.prototype.forEach.call(lbDots.children, function (dot, n) {
        var on = n === index;
        dot.classList.toggle("is-on", on);
        if (on) dot.setAttribute("aria-current", "true");
        else dot.removeAttribute("aria-current");
      });
    }

    function goTo(i, smooth) {
      if (!items.length) return;
      var next = (i + items.length) % items.length;
      var width = track.clientWidth || 1;
      paint(next);
      track.scrollTo({ left: next * width, behavior: smooth ? "smooth" : "auto" });
    }

    function syncFromScroll() {
      if (!items.length) return;
      var width = track.clientWidth || 1;
      var next = Math.round(track.scrollLeft / width);
      if (next < 0) next = 0;
      if (next > items.length - 1) next = items.length - 1;
      if (next !== index) paint(next);
    }

    function openSlides(slides, title) {
      items = slides;
      index = 0;
      lbTitle.textContent = title || "";
      track.textContent = "";
      lbDots.textContent = "";
      slides.forEach(function (slide, n) {
        var cell = document.createElement("div");
        cell.className = "lb-slide";
        var img = document.createElement("img");
        img.src = slide.src;
        img.alt = slide.alt || "";
        img.draggable = false;
        img.width = 1200;
        img.height = 900;
        cell.appendChild(img);
        track.appendChild(cell);
        var dot = document.createElement("button");
        dot.type = "button";
        dot.className = "lb-dot";
        dot.setAttribute("aria-label", "Photo " + (n + 1));
        dot.addEventListener("click", function () { goTo(n, true); });
        lbDots.appendChild(dot);
      });
      paint(0);
      document.documentElement.classList.add("lb-open");
      dialog.showModal();
      track.scrollLeft = 0;
      requestAnimationFrame(function () {
        track.scrollLeft = 0;
        syncFromScroll();
      });
    }

    document.querySelectorAll(".cover-open").forEach(function (button) {
      button.addEventListener("click", function () {
        var slides = [];
        try {
          slides = JSON.parse(button.getAttribute("data-slides") || "[]");
        } catch (error) {
          slides = [];
        }
        if (!slides.length) return;
        openSlides(slides, button.getAttribute("data-title") || "");
      });
    });

    track.addEventListener("scroll", function () {
      if (scrollFrame) return;
      scrollFrame = requestAnimationFrame(function () {
        scrollFrame = 0;
        syncFromScroll();
      });
    }, { passive: true });

    dialog.querySelector(".lb-close").addEventListener("click", function () { dialog.close(); });
    dialog.querySelector(".lb-prev").addEventListener("click", function () { goTo(index - 1, true); });
    dialog.querySelector(".lb-next").addEventListener("click", function () { goTo(index + 1, true); });
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) dialog.close();
    });
    dialog.addEventListener("close", function () {
      document.documentElement.classList.remove("lb-open");
      track.textContent = "";
      items = [];
      index = 0;
    });

    document.addEventListener("keydown", function (event) {
      if (!dialog.open) return;
      if (event.key === "ArrowRight") {
        event.preventDefault();
        goTo(index + 1, true);
      }
      if (event.key === "ArrowLeft") {
        event.preventDefault();
        goTo(index - 1, true);
      }
    });
  }

  var form = document.getElementById("quote-form");
  if (!form) return;
  form.setAttribute("novalidate", "novalidate");

  var status = document.getElementById("form-status");
  var submit = form.querySelector('button[type="submit"]');

  function field(name) {
    return form.elements[name];
  }

  function setInvalid(el, message) {
    var wrap = el.closest(".field");
    if (!wrap) return;
    var hint = wrap.querySelector(".hint");
    if (message) {
      wrap.classList.add("is-invalid");
      el.setAttribute("aria-invalid", "true");
      if (hint) hint.textContent = message;
    } else {
      wrap.classList.remove("is-invalid");
      el.removeAttribute("aria-invalid");
    }
  }

  function validEmail(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
  }

  function mailtoHref(data) {
    var body = [
      "Name: " + data.name,
      "Phone: " + data.phone,
      "Email: " + data.email,
      "Location: " + data.location,
      "Service: " + data.service,
      "",
      data.message || ""
    ].join("\n");
    return "mailto:Clearflowsepticbc@gmail.com?subject=" +
      encodeURIComponent("Quote request — Clearflow Septic") +
      "&body=" + encodeURIComponent(body);
  }

  function showStatus(kind, html) {
    status.className = "form-status show " + kind;
    status.innerHTML = html;
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var data = {
      name: field("name").value.trim(),
      phone: field("phone").value.trim(),
      email: field("email").value.trim(),
      location: field("location").value.trim(),
      service: field("service").value,
      message: field("message").value.trim(),
      honey: field("_honey").value
    };
    var ok = true;
    setInvalid(field("name"), data.name.length >= 2 ? "" : "Enter your name.");
    if (data.name.length < 2) ok = false;
    var digits = data.phone.replace(/\D/g, "");
    setInvalid(field("phone"), digits.length >= 10 ? "" : "Enter a phone number we can call.");
    if (digits.length < 10) ok = false;
    setInvalid(field("email"), validEmail(data.email) ? "" : "Enter a valid email.");
    if (!validEmail(data.email)) ok = false;
    setInvalid(field("location"), data.location.length >= 2 ? "" : "Tell us the town or property location.");
    if (data.location.length < 2) ok = false;
    setInvalid(field("service"), data.service ? "" : "Choose a service.");
    if (!data.service) ok = false;
    if (data.message.length > 4000) {
      setInvalid(field("message"), "Keep the details under 4,000 characters.");
      ok = false;
    } else {
      setInvalid(field("message"), "");
    }
    if (!ok) {
      var first = form.querySelector(".is-invalid input, .is-invalid select, .is-invalid textarea");
      if (first) first.focus();
      return;
    }

    if (data.honey) {
      showStatus("ok", "Message sent. If it’s urgent, call <a href=\"tel:+17783926313\">778-392-6313</a>.");
      form.reset();
      return;
    }

    submit.disabled = true;
    var original = submit.textContent;
    submit.textContent = "Sending…";

    var fallback = mailtoHref(data);
    fetch("https://formsubmit.co/ajax/Clearflowsepticbc@gmail.com", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Accept": "application/json"
      },
      body: JSON.stringify({
        name: data.name,
        phone: data.phone,
        email: data.email,
        location: data.location,
        service: data.service,
        message: data.message,
        page: window.location.href,
        _subject: "Quote request — Clearflow Septic",
        _template: "table",
        _captcha: "false",
        _replyto: data.email,
        _honey: data.honey
      })
    }).then(function (res) {
      return res.json().catch(function () { return {}; }).then(function (body) {
        return { ok: res.ok, body: body };
      });
    }).then(function (result) {
      var success = result.body && (result.body.success === true || result.body.success === "true");
      if (result.ok && success) {
        showStatus("ok", "Message sent. We’ll reply within one business day. If it’s urgent, call <a href=\"tel:+17783926313\">778-392-6313</a>.");
        form.reset();
      } else {
        showStatus("err", "That didn’t send. Call <a href=\"tel:+17783926313\">778-392-6313</a> or <a href=\"" + fallback + "\">email us</a> and we’ll get it.");
      }
    }).catch(function () {
      showStatus("err", "That didn’t send. Call <a href=\"tel:+17783926313\">778-392-6313</a> or <a href=\"" + fallback + "\">email us</a> and we’ll get it.");
    }).then(function () {
      submit.disabled = false;
      submit.textContent = original;
    });
  });
})();
