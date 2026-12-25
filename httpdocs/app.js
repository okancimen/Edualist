document.addEventListener("DOMContentLoaded", () => {

  // ── CRITICAL (runs immediately): lang + mobile menu ─────────────────
  // Each page is a single language (Turkish at the root, English under /en/);
  // the TR/EN buttons are wired by the inline setLang() script on every page.

  const currentLang = document.documentElement.getAttribute("lang") === "en" ? "en" : "tr";

  const placeholders = {
    tr: { name: "Örn: Ahmet Yılmaz", phone: "+90 555 123 4567", details: "Çocuğunuzun yaşını, sınıfını ve eğitim geçmişini belirtiniz..." },
    en: { name: "e.g. John Doe", phone: "e.g. +971 50 123 4567", details: "Please share child's age, grade, language background, etc..." }
  };
  const p = placeholders[currentLang];
  const fields = ["form-name","form-phone","form-details","webinar-name","webinar-phone"];
  const vals   = [p.name,    p.phone,    p.details,    p.name,        p.phone       ];
  fields.forEach((id, i) => { const el = document.getElementById(id); if (el) el.placeholder = vals[i]; });

  const formErrors = {
    tr: { send: "Mesaj gönderilemedi. Lütfen WhatsApp veya e-posta ile ulaşın.", contact: "Lütfen telefon numaranızı veya e-posta adresinizi yazın.", network: "Bağlantı hatası. Lütfen WhatsApp veya e-posta ile ulaşın." },
    en: { send: "Your message could not be sent. Please contact us on WhatsApp or by email.", contact: "Please enter your phone number or email address.", network: "Connection error. Please contact us on WhatsApp or by email." }
  }[currentLang];

  const menuToggle = document.getElementById("menu-toggle");
  const navMenu = document.getElementById("nav-menu");
  const navLinks = navMenu ? navMenu.querySelectorAll("a") : [];
  if (menuToggle && navMenu) {
    menuToggle.addEventListener("click", e => {
      e.stopPropagation();
      navMenu.classList.toggle("open");
      menuToggle.classList.toggle("active");
    });
    document.addEventListener("click", e => {
      if (!navMenu.contains(e.target) && !menuToggle.contains(e.target)) {
        navMenu.classList.remove("open");
        menuToggle.classList.remove("active");
      }
    });
    navLinks.forEach(link => {
      link.addEventListener("click", () => {
        navMenu.classList.remove("open");
        menuToggle.classList.remove("active");
      });
    });
  }

  // ── DEFERRED: split into multiple small tasks so no single task blocks INP ──

  // Task A: visual UI (navbar scroll + scroll-reveal) — first deferred task
  setTimeout(() => {

    // Navbar scroll effect
    const navbar = document.getElementById("navbar");
    if (navbar && !CSS.supports("(animation-timeline: scroll()) and (animation-range: 0% 100%)")) {
      let ticking = false;
      window.addEventListener("scroll", () => {
        if (!ticking) {
          requestAnimationFrame(() => {
            navbar.classList.toggle("header-scrolled", window.scrollY > 50);
            ticking = false;
          });
          ticking = true;
        }
      }, { passive: true });
    }

    // Scroll-reveal
    const revealEls = document.querySelectorAll(".scroll-reveal");
    if (revealEls.length && !CSS.supports("(animation-timeline: view()) and (animation-range: entry)")) {
      const revealObs = new IntersectionObserver(entries => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            entry.target.classList.add("reveal-active");
            revealObs.unobserve(entry.target);
          }
        });
      }, { root: null, threshold: 0.15, rootMargin: "0px 0px -50px 0px" });
      requestAnimationFrame(() => {
        revealEls.forEach(el => el.classList.add("reveal-init"));
        requestAnimationFrame(() => { revealEls.forEach(el => revealObs.observe(el)); });
      });
    }

  }, 0); // end Task A

  // Task B: forms + countdown + blog tracking + chatbot — separate task
  setTimeout(() => {

    // Consultation form
    const consultForm = document.getElementById("consultation-form");
    const consultAlert = document.getElementById("form-alert");
    if (consultForm) {
      // Forms marked data-contact="either" need a phone number or an email, not both
      const emailEl = document.getElementById("form-email");
      const phoneEl = document.getElementById("form-phone");
      const checkContact = () => {
        if (consultForm.dataset.contact !== "either") return;
        const reachable = emailEl.value.trim() || phoneEl.value.replace(/\D/g, "").length >= 7;
        phoneEl.setCustomValidity(reachable ? "" : formErrors.contact);
      };
      [emailEl, phoneEl].forEach(el => { if (el) el.addEventListener("input", checkContact); });
      consultForm.addEventListener("submit", e => {
        e.preventDefault();
        checkContact();
        if (!consultForm.checkValidity()) { consultForm.reportValidity(); return; }
        const submitBtn = consultForm.querySelector('[type="submit"]');
        if (submitBtn) submitBtn.disabled = true;
        const data = {
          type: "consultation",
          name: document.getElementById("form-name").value,
          email: document.getElementById("form-email").value,
          phone: document.getElementById("form-phone").value,
          relocation: document.getElementById("form-relocation").value,
          details: document.getElementById("form-details").value,
          attribution: window.edAttribution ? window.edAttribution() : null
        };
        const url = "/mail.php";
        fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) })
          .then(r => r.json())
          .then(r => {
            if (r.ok && consultAlert) {
              consultAlert.style.display = "flex";
              consultForm.reset();
              consultForm.classList.remove("was-validated");
              consultAlert.scrollIntoView({ behavior: "smooth", block: "nearest" });
              setTimeout(() => { consultAlert.style.display = "none"; }, 5000);
              if (window.edLead) window.edLead("consultation-form");
            } else {
              if (submitBtn) submitBtn.disabled = false;
              alert(formErrors.send);
            }
          })
          .catch(() => {
            if (submitBtn) submitBtn.disabled = false;
            alert(formErrors.network);
          });
      });
    }

    // Webinar form
    const webinarForm = document.getElementById("webinar-form");
    const webinarAlert = document.getElementById("webinar-alert");
    if (webinarForm) {
      webinarForm.addEventListener("submit", e => {
        e.preventDefault();
        if (!webinarForm.checkValidity()) { webinarForm.reportValidity(); return; }
        const submitBtn = webinarForm.querySelector('[type="submit"]');
        if (submitBtn) submitBtn.disabled = true;
        const data = {
          type: "webinar",
          name: document.getElementById("webinar-name").value,
          email: document.getElementById("webinar-email").value,
          phone: document.getElementById("webinar-phone").value,
          attribution: window.edAttribution ? window.edAttribution() : null
        };
        const url = "/mail.php";
        fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) })
          .then(r => r.json())
          .then(r => {
            if (r.ok && webinarAlert) {
              webinarAlert.style.display = "flex";
              webinarForm.reset();
              webinarAlert.scrollIntoView({ behavior: "smooth", block: "nearest" });
              setTimeout(() => { webinarAlert.style.display = "none"; }, 5000);
              if (window.edLead) window.edLead("webinar-form", "webinar");
            } else {
              if (submitBtn) submitBtn.disabled = false;
              alert(formErrors.send);
            }
          })
          .catch(() => {
            if (submitBtn) submitBtn.disabled = false;
            alert(formErrors.network);
          });
      });
    }

    // Countdown + dialog
    const dialog = document.getElementById("opp-dialog");
    if (dialog) {
      function lastWednesdayOfMonth(y, m) {
        const last = new Date(y, m + 1, 0);
        const dow = last.getDay();
        const diff = dow >= 3 ? dow - 3 : 7 - (3 - dow);
        return new Date(y, m, last.getDate() - diff);
      }
      // Track when dialog is shown
      new MutationObserver((mutations, obs) => {
        if (dialog.hasAttribute("open")) {
          if (typeof gtag === "function") gtag("event", "webinar_dialog_open", { event_category: "engagement", event_label: "Webinar Countdown Dialog" });
          obs.disconnect();
        }
      }).observe(dialog, { attributes: true, attributeFilter: ["open"] });

      const dialogClose = document.getElementById("dialog-close");
      const dialogCta   = document.getElementById("dialog-cta");
      if (dialogClose) dialogClose.addEventListener("click", () => dialog.close());
      if (dialogCta) dialogCta.addEventListener("click", () => {
        const webinar = document.getElementById("webinar");
        if (webinar) webinar.scrollIntoView({ behavior: "smooth" });
        dialog.close();
      });
      const cdDays = document.getElementById("countdown-days");
      const cdHrs  = document.getElementById("countdown-hours");
      const cdMins = document.getElementById("countdown-minutes");
      const cdSecs = document.getElementById("countdown-seconds");
      function tickCountdown() {
        const now = new Date();
        const y = now.getFullYear(), m = now.getMonth();
        let target = lastWednesdayOfMonth(y, m);
        if (now > target) {
          const next = new Date(y, m + 1, 1);
          target = lastWednesdayOfMonth(next.getFullYear(), next.getMonth());
        }
        target.setHours(20, 0, 0, 0);
        const diff = Math.max(0, target - now);
        const totalSec = Math.floor(diff / 1000);
        const d = Math.floor(totalSec / 86400);
        const h = Math.floor(totalSec % 86400 / 3600);
        const min = Math.floor(totalSec % 3600 / 60);
        const s = totalSec % 60;
        if (cdDays) cdDays.textContent = d;
        if (cdHrs)  cdHrs.textContent  = String(h).padStart(2, "0");
        if (cdMins) cdMins.textContent  = String(min).padStart(2, "0");
        if (cdSecs) cdSecs.textContent  = String(s).padStart(2, "0");
      }
      tickCountdown();
      setInterval(tickCountdown, 1000);
    }

    // Blog CTA tracking (TR: /blog/slug/, EN: /en/blog/slug/)
    const blogMatch = window.location.pathname.match(/\/(?:en\/|tr\/)?blog\/([^/]+)\//);
    if (blogMatch) {
      const slug = blogMatch[1];

      // Scroll depth: 25 / 50 / 75 / 100% — 75%+ also fires blog_read_complete
      const article = document.querySelector("article");
      if (article) {
        const depthFired = new Set();
        const onScroll = () => {
          const rect = article.getBoundingClientRect();
          const scrolled = Math.max(0, -rect.top + window.innerHeight);
          const pct = Math.min(100, Math.round(scrolled / article.offsetHeight * 100));
          [25, 50, 75, 100].forEach(t => {
            if (pct >= t && !depthFired.has(t)) {
              depthFired.add(t);
              if (typeof gtag === "function") {
                gtag("event", "blog_scroll_depth", { event_category: "engagement", event_label: slug, value: t });
                if (t === 75) gtag("event", "blog_read_complete", { event_category: "engagement", event_label: slug });
              }
            }
          });
          if (depthFired.size === 4) window.removeEventListener("scroll", onScroll, { passive: true });
        };
        window.addEventListener("scroll", onScroll, { passive: true });
      }
      document.addEventListener("click", e => {
        const link = e.target.closest("a[href]");
        if (!link || !link.classList.contains("btn") || typeof gtag !== "function") return;
        const href = link.getAttribute("href") || "";
        if (href.includes("#contact") || href.includes("/uluslararasi-okul-danismanligi/") || href.includes("/en/international-school-consulting/") || href.includes("/uluslararasi-akademik-kocluk/") || href.includes("/en/academic-coaching/")) {
          gtag("event", "conversion", { send_to: "AW-18221941570/YZxyCOLI6cQcEMKG8_BD" });
        } else if (href.includes("eduentry.com") && href.includes("sample-report")) {
          gtag("event", "blog_eduentry_sample_report", { event_category: "lead", event_label: slug });
        } else if (href.includes("eduentry.com")) {
          gtag("event", "blog_eduentry_click", { event_category: "engagement", event_label: slug });
        }
      });
    }

    // Chatbot
    const chatBtn   = document.getElementById("chatbot-btn");
    const chatPopup = document.getElementById("chatbot-popup");
    const chatClose = document.getElementById("chatbot-close");
    if (chatBtn && chatPopup) {
      chatBtn.addEventListener("click", () => {
        const wasHidden = chatPopup.hidden;
        chatPopup.hidden = !wasHidden;
        if (wasHidden) {
          const iframe = chatPopup.querySelector("iframe[data-src]");
          if (iframe) { iframe.src = iframe.dataset.src; iframe.removeAttribute("data-src"); }
          if (typeof gtag === "function") gtag("event", "chatbot_open", { event_category: "engagement", event_label: "Edua" });
        }
      });
      if (chatClose) chatClose.addEventListener("click", () => { chatPopup.hidden = true; });
    }

    // Section active-nav observer — lowest priority, use idle callback
    const idle = window.requestIdleCallback || (cb => setTimeout(cb, 100));
    idle(() => {
      const sections = document.querySelectorAll("section[id]");
      if (!sections.length || !navLinks.length) return;
      const sectionObs = new IntersectionObserver(entries => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            const id = entry.target.getAttribute("id");
            navLinks.forEach(link => {
              link.getAttribute("href") === `#${id}`
                ? link.classList.add("active")
                : link.classList.remove("active");
            });
          }
        });
      }, { root: null, rootMargin: "-30% 0px -60% 0px", threshold: 0 });
      sections.forEach(s => sectionObs.observe(s));
    });

    // ── Pricing tab switcher (mobile) ──────────────────────────────────
    document.querySelectorAll(".pricing-tab-bar").forEach(function(bar) {
      bar.addEventListener("click", function(e) {
        const btn = e.target.closest(".pricing-tab");
        if (!btn) return;
        bar.querySelectorAll(".pricing-tab").forEach(function(b) { b.classList.remove("active"); });
        btn.classList.add("active");
        const table = bar.nextElementSibling && bar.nextElementSibling.querySelector(".pricing-table");
        if (table) table.classList.toggle("show-pro", btn.dataset.col === "pro");
        if (typeof gtag === "function") gtag("event", "pricing_tab_click", { event_category: "engagement", event_label: btn.dataset.col || btn.textContent.trim() });
      });
    });

  }, 0); // end Task B

});
