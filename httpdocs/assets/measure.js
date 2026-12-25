/* Edualist measurement: consent, attribution and GA4 events in one place.
   Uses the existing GA4, Google Ads and Clarity accounts. ASK_CONSENT decides whether
   tags wait for the visitor to accept. Never pass names, emails, phones or free text to track(). */
(function () {
  "use strict";
  if (window.edMeasure) return;

  var GA4 = "G-5KG3GY4CNJ", ADS = "AW-18221941570", CLARITY = "yf8tc516c9";
  var ADS_LABEL = {
    enquiry:  ADS + "/A9mqCOy81MQcEMKG8_BD",
    webinar:  ADS + "/nVpmCL_R1MQcEMKG8_BD",
    whatsapp: ADS + "/UASSCN7p18QcEMKG8_BD"
  };
  var CONSENT_KEY = "edualist_consent", FIRST_KEY = "edualist_first", SESSION_KEY = "edualist_session", CTA_KEY = "edualist_cta";
  // false (owner's decision, 25 Dec 2026): no cookie bar; tags run unless the visitor turned them off
  // in "Cookie settings". true: show the bar and load nothing until "Accept". The privacy policy
  // in both languages must match this setting.
  var ASK_CONSENT = false;
  var CONSENT_DAYS = 180, FIRST_DAYS = 90, DAY = 864e5;

  var doc = document, loc = window.location, path = loc.pathname;
  var lang = doc.documentElement.lang === "en" ? "en" : "tr";

  // ── storage helpers (private mode can throw) ─────────────────────────
  function read(store, key) { try { return JSON.parse(window[store].getItem(key)); } catch (e) { return null; } }
  function write(store, key, val) { try { window[store].setItem(key, JSON.stringify(val)); } catch (e) {} }
  function drop(store, key) { try { window[store].removeItem(key); } catch (e) {} }

  // ── page context, derived from the URL only ──────────────────────────
  function context() {
    var p = decodeURIComponent(path).toLowerCase(), c = { page_language: lang, page_path: path };
    var ad = /abu-dhabi/.test(p), dxb = /dubai|dubay|khda/.test(p);
    c.page_type = /\/blog\/[^/]+/.test(p) ? "article"
      : /\/blog\/?$/.test(p) ? "blog_index"
      : /^\/(tr\/|en\/)?$/.test(p) ? "home"
      : /hesaplayici|calculator|edubot|school-finder|karsilastirma|comparison/.test(p) ? "tool"
      : /danismanligi|consulting|kocluk|coaching|\/(dubai|abu-dhabi)\/|eduentry|potansiyel|potential/.test(p) ? "service" : "info";
    c.service_type = /okul-degistirme|school-transfer/.test(p) ? "school_transfer"
      : /kocluk|koc[-\/]|kocu|coach/.test(p) ? "academic_coaching"
      : /eduentry|potansiyel|potential/.test(p) ? "assessment"
      : /maas|salar|meslek|jobs|cost-of-living|yasam-maliyeti/.test(p) ? "general_information"
      : "school_admissions";
    if (ad && dxb) c.emirate = "dubai_abu_dhabi"; else if (ad) c.emirate = "abu_dhabi"; else if (dxb) c.emirate = "dubai";
    var cur = /(^|[/-])ib([/-]|$)/.test(p) ? "ib" : /british|ingiliz|a-level|igcse/.test(p) ? "british"
      : /american|amerikan|(^|[/-])ap([/-]|$)/.test(p) ? "american" : "";
    if (cur) c.curriculum = cur;
    var cat = /yatili|boarding/.test(p) ? "boarding" : /anaokul|nursery|kindergarten|fs1/.test(p) ? "early_years"
      : /ilkokul|primary/.test(p) ? "primary" : /ortaokul|lise|secondary/.test(p) ? "secondary" : "";
    if (cat) c.school_category = cat;
    return c;
  }
  var ctx = context(), lastCta = null;

  // ── where this visit came from ───────────────────────────────────────
  // Sent as lead_* because GA4 reserves campaign_source/medium/name: sending those
  // would overwrite GA4's own session attribution.
  function clean(v) { return String(v || "").replace(/[^\w .\-\/]/g, "").slice(0, 60); }
  function externalReferrer() {
    try {
      var h = new URL(doc.referrer).hostname.replace(/^www\./, "");
      return /(^|\.)edualist\.com$/.test(h) || h === loc.hostname ? "" : h;
    } catch (e) { return ""; }
  }
  function visitSource() {
    var q = new URLSearchParams(loc.search), ref = externalReferrer(), s = { landing: path };
    if (q.get("utm_source")) {
      s.source = clean(q.get("utm_source")); s.medium = clean(q.get("utm_medium")) || "campaign"; s.campaign = clean(q.get("utm_campaign"));
    } else if (q.get("gclid") || q.get("gbraid") || q.get("wbraid")) { s.source = "google"; s.medium = "cpc"; }
    else if (/chatgpt|openai|perplexity|claude\.ai|copilot|gemini/.test(ref)) { s.source = ref; s.medium = "ai_assistant"; }
    else if (/(^|\.)(google|bing|yandex|yahoo|duckduckgo|ecosia|baidu)\./.test(ref) || /search\.brave/.test(ref)) { s.source = ref.replace(/^.*?(google|bing|yandex|yahoo|duckduckgo|ecosia|baidu|brave).*$/, "$1"); s.medium = "organic"; }
    else if (/facebook|instagram|linkedin|lnkd|twitter|t\.co$|x\.com$|youtube|pinterest|tiktok|whatsapp/.test(ref)) { s.source = ref; s.medium = "social"; }
    else if (ref) { s.source = ref; s.medium = "referral"; }
    else { s.source = "direct"; s.medium = "none"; }
    return s;
  }
  var here = visitSource();

  function rememberSource() {
    var first = read("localStorage", FIRST_KEY);
    if (!first || Date.now() - first.at > FIRST_DAYS * DAY) { here.at = Date.now(); write("localStorage", FIRST_KEY, here); }
    if (!read("sessionStorage", SESSION_KEY)) write("sessionStorage", SESSION_KEY, here);
  }

  // Spam trap: a field people never see. Automatic form fillers complete it and mail.php then refuses the message.
  function trapValue() {
    var v = "";
    doc.querySelectorAll(".ed-extra input").forEach(function (i) { v = v || i.value; });
    return v.slice(0, 60);
  }
  function addTraps() {
    doc.querySelectorAll("form").forEach(function (f) {
      if (!f.querySelector('input[type="email"]') || f.querySelector(".ed-extra")) return;
      var d = doc.createElement("div"); d.className = "ed-extra"; d.setAttribute("aria-hidden", "true");
      d.style.cssText = "position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden";
      d.innerHTML = '<input type="text" name="ed_extra" tabindex="-1" autocomplete="off" data-lpignore="true" data-1p-ignore>';
      f.appendChild(d);
    });
  }

  // Added to enquiry emails. With tags off it only describes the current page.
  window.edAttribution = function () {
    var ok = granted(), first = ok && read("localStorage", FIRST_KEY), now = (ok && read("sessionStorage", SESSION_KEY)) || here;
    var cta = (ok && read("sessionStorage", CTA_KEY)) || lastCta || {};
    return {
      page: path, language: lang, service: ctx.service_type, emirate: ctx.emirate || "",
      landing: now.landing, source: now.source, medium: now.medium, campaign: now.campaign || "",
      first_landing: first ? first.landing : "", first_source: first ? first.source + " / " + first.medium : "",
      cta: cta.cta_location || "", "package": cta.package_type || "",
      extra: trapValue()
    };
  };

  // ── consent ──────────────────────────────────────────────────────────
  function decision() {
    var c = read("localStorage", CONSENT_KEY);
    return c && Date.now() - c.at < CONSENT_DAYS * DAY ? c.v : null;
  }
  function granted() {
    var d = decision();
    return ASK_CONSENT ? d === "granted" : d !== "denied";
  }

  // ── tags ─────────────────────────────────────────────────────────────
  var started = false, loaded = false;
  function safeLocation() {   // drop unknown query parameters: they can carry personal data
    var q = new URLSearchParams(loc.search), keep = new URLSearchParams();
    q.forEach(function (v, k) { if (/^(utm_\w+|gclid|gbraid|wbraid|gad_\w+|msclkid|fbclid|_gl)$/.test(k)) keep.append(k, v); });
    var s = keep.toString();
    return loc.origin + path + (s ? "?" + s : "");
  }
  function start(immediately) {
    if (started) return;
    started = true;
    rememberSource();
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    gtag("consent", "default", { analytics_storage: "granted", ad_storage: "granted", ad_user_data: "granted", ad_personalization: "denied" });
    gtag("set", { page_location: safeLocation() });   // applies to Analytics and Ads
    gtag("js", new Date());
    var cfg = {}, s = read("sessionStorage", SESSION_KEY) || here;
    for (var k in ctx) cfg[k] = ctx[k];
    cfg.landing_page = s.landing; cfg.lead_source = s.source; cfg.lead_medium = s.medium;
    if (s.campaign) cfg.lead_campaign = s.campaign;
    if (/[?&]ga_debug=1/.test(loc.search)) cfg.debug_mode = true;
    gtag("config", GA4, cfg);
    gtag("config", ADS);
    pageEvents();
    if (immediately) return load();
    ["pointerdown", "touchstart", "mousemove", "scroll", "keydown"].forEach(function (e) { doc.addEventListener(e, load, { once: true, passive: true }); });
    if (doc.readyState === "complete") setTimeout(load, 2500);
    else window.addEventListener("load", function () { setTimeout(load, 2500); });
  }
  function load() {
    if (loaded) return;
    loaded = true;
    var s = doc.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA4; doc.head.appendChild(s);
    setTimeout(function () {
      window.clarity = window.clarity || function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
      window.clarity("consentv2", { ad_Storage: "denied", analytics_Storage: "granted" });
      var c = doc.createElement("script"); c.async = true; c.src = "https://www.clarity.ms/tag/" + CLARITY; doc.head.appendChild(c);
    }, 3000);
  }

  function track(name, params) {
    if (!started) return;               // tags off, no event
    var p = { send_to: GA4 };
    for (var k in params || {}) if (params[k]) p[k] = params[k];
    gtag("event", name, p);
  }
  function adsConversion(label) { if (started) gtag("event", "conversion", { send_to: label }); }
  function oncePerSession(key, fn) {
    var k = "edualist_once_" + key;
    if (read("sessionStorage", k)) return;
    write("sessionStorage", k, 1); fn();
  }
  window.edMeasure = { track: track };

  // ── confirmed enquiries: call only after mail.php answered ok ────────
  window.edLead = function (formId, type) {
    var cta = lastCta || read("sessionStorage", CTA_KEY) || {};
    var p = { form_id: formId, lead_channel: "form", cta_location: cta.cta_location, package_type: cta.package_type };
    if (type === "webinar") { track("webinar_form_submit", p); track("form_submit", p); adsConversion(ADS_LABEL.webinar); return; }
    track("generate_lead", p);          // the only key event for a form enquiry
    track("form_submit", p);            // diagnostic, not a key event
    adsConversion(ADS_LABEL.enquiry);
  };

  // ── page level events ────────────────────────────────────────────────
  function pageEvents() {
    if (ctx.page_type === "service") oncePerSession("service_" + path, function () { track("view_service"); });
    var pricing = doc.querySelector(".pricing-table, .consult-packages-grid");
    if (pricing && "IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (en) {
        if (!en.some(function (x) { return x.isIntersecting; })) return;
        io.disconnect();
        oncePerSession("pricing_" + path, function () { track("view_pricing"); });
      }, { rootMargin: "0px 0px -20% 0px" });
      io.observe(pricing);
    }
  }

  // ── clicks: each click produces one event at most ────────────────────
  var lastClick = { key: "", at: 0 };
  function placeOf(el) {
    if (el.closest(".whatsapp-sticky, .whatsapp-float")) return "floating_button";
    if (el.closest("footer")) return "footer";
    if (el.closest("header, .header-nav, nav")) return "header";
    if (el.closest(".pricing-table, .consult-packages-grid, .pricing-featured")) return "pricing_section";
    if (el.closest("#contact, #iletisim")) return "contact_section";
    if (el.closest(".hero, #hero, [class*='hero']")) return "hero_section";
    if (el.closest("article")) return "article_body";
    return "page_body";
  }
  function packageOf(el) {
    var cell = el.closest(".col-starter, .col-pro"), coaching = ctx.service_type === "academic_coaching";
    if (cell) return cell.classList.contains("col-pro") ? (coaching ? "coaching_full_support" : "school_90_day") : (coaching ? "coaching_core" : "school_30_day");
    var card = el.closest(".consult-package"), h = card && card.querySelector("h3");
    if (h) return /^30/.test(h.textContent.trim()) ? "school_30_day" : /^90/.test(h.textContent.trim()) ? "school_90_day" : "";
    return "";
  }
  function onClick(e) {
    if (!e.target.closest) return;
    var btn = e.target.closest(".lang-btn");
    if (btn) { track("language_switch", { to_language: lang === "tr" ? "en" : "tr" }); return; }
    var a = e.target.closest("a[href]");
    if (!a) return;
    var href = a.getAttribute("href"), now = Date.now();
    if (lastClick.key === href && now - lastClick.at < 800) return;   // double tap
    lastClick = { key: href, at: now };
    var where = placeOf(a), url;
    try { url = new URL(href, loc.href); } catch (x) { return; }

    if (/(^|\.)whatsapp\.com$|^wa\.me$/.test(url.hostname)) {
      track("whatsapp_click", { cta_location: where, lead_channel: "whatsapp" }); adsConversion(ADS_LABEL.whatsapp); return;
    }
    if (url.protocol === "mailto:") { track("email_click", { cta_location: where, lead_channel: "email" }); return; }

    var pack = packageOf(a);
    var isBtn = /\b(btn|nav-cta-btn)\b/.test(a.className);
    var consult = /^#(contact|iletisim)$/.test(url.hash) ||
      (isBtn && /^\/(tr\/uluslararasi-okul-danismanligi|en\/international-school-consulting)\/$/.test(url.pathname) && url.pathname !== path);
    if (pack || consult) {
      lastCta = { cta_location: where, package_type: pack };
      if (started) write("sessionStorage", CTA_KEY, lastCta);
      track(pack ? "select_package" : "consultation_click", lastCta); return;
    }
    if (isBtn && !a.hasAttribute("onclick") && url.pathname !== path &&
        (/(^|\.)eduentry\.com$/.test(url.hostname) || /\/(dubai|abu-dhabi|uluslararasi-akademik-kocluk|academic-coaching|eduentry)\//.test(url.pathname) && !/\/blog\//.test(url.pathname))) {
      track("cta_click", { cta_location: where, link_target: url.hostname === loc.hostname ? url.pathname : url.hostname });
    }
  }
  doc.addEventListener("click", onClick, true);

  // Edua runs in a frame on another domain, so its messages can't be read. The visitor
  // clicking into the chat is the closest signal that a conversation has started.
  window.addEventListener("blur", function () {
    setTimeout(function () {
      var f = doc.activeElement;
      if (f && f.tagName === "IFRAME" && /\/\/ai\.edualist\.com/.test(f.src) && started)
        oncePerSession("edubot", function () { track("edubot_start", { cta_location: f.closest(".chatbot-popup") ? "floating_button" : "page_body" }); });
    }, 0);
  });

  // ── consent bar ──────────────────────────────────────────────────────
  var T = lang === "en" ? {
    label: "Cookie choice", text: "With your permission, we use cookies to see which pages help families and whether our ads work.",
    more: "Privacy policy", url: "/en/privacy-policy/", yes: "Accept", no: "Reject", settings: "Cookie settings"
  } : {
    label: "Çerez tercihi", text: "İzninizle, hangi sayfaların ailelere yardımcı olduğunu ve reklamlarımızın işe yarayıp yaramadığını görmek için çerez kullanıyoruz.",
    more: "Gizlilik politikası", url: "/tr/gizlilik-politikasi/", yes: "Kabul et", no: "Reddet", settings: "Çerez ayarları"
  };
  if (!ASK_CONSENT) T.text = lang === "en"
    ? "We use cookies to see which pages help families and whether our ads work. You can turn them off here."
    : "Hangi sayfaların ailelere yardımcı olduğunu ve reklamlarımızın işe yarayıp yaramadığını görmek için çerez kullanıyoruz. Buradan kapatabilirsiniz.";
  var bar;
  function lift() {   // keep the WhatsApp and Edua buttons reachable above the bar
    doc.documentElement.style.setProperty("--ed-bar", bar ? bar.offsetHeight + "px" : "0px");
  }
  function openBar() {
    if (bar) return;
    if (!doc.getElementById("ed-consent-css")) {
      var st = doc.createElement("style"); st.id = "ed-consent-css";
      st.textContent = "#ed-consent{position:fixed;left:0;right:0;bottom:0;z-index:10000;background:hsl(212,66%,13%);color:#fff;padding:.85rem 1.25rem;display:flex;flex-wrap:wrap;gap:.75rem 1.25rem;align-items:center;justify-content:center;font-size:.92rem;line-height:1.45;box-shadow:0 -4px 20px rgba(11,33,58,.25)}" +
        "#ed-consent p{margin:0;max-width:680px;color:#fff;font-size:inherit}#ed-consent a{color:hsl(43,60%,62%);text-decoration:underline}" +
        "#ed-consent div{display:flex;gap:.6rem}#ed-consent button{font:inherit;font-weight:600;min-height:44px;min-width:104px;padding:.5rem 1.1rem;border-radius:8px;cursor:pointer;background:#fff;color:hsl(212,66%,13%);border:1px solid #fff}" +
        "#ed-consent button:focus-visible{outline:3px solid hsl(43,60%,52%);outline-offset:2px}" +
        "html.ed-bar-open .whatsapp-sticky,html.ed-bar-open .whatsapp-float,html.ed-bar-open .chatbot-btn{margin-bottom:var(--ed-bar,0)}" +
        ".ed-cookie-link{background:none;border:0;padding:0;font:inherit;color:inherit;opacity:.7;cursor:pointer;text-decoration:underline}";
      doc.head.appendChild(st);
    }
    bar = doc.createElement("div"); bar.id = "ed-consent"; bar.setAttribute("role", "region"); bar.setAttribute("aria-label", T.label);
    bar.innerHTML = "<p>" + T.text + ' <a href="' + T.url + '">' + T.more + "</a></p><div><button type=\"button\" data-v=\"denied\">" + T.no + "</button><button type=\"button\" data-v=\"granted\">" + T.yes + "</button></div>";
    bar.addEventListener("click", function (e) { var v = e.target.getAttribute("data-v"); if (v) decide(v); });
    doc.body.appendChild(bar);
    doc.documentElement.classList.add("ed-bar-open");
    lift(); window.addEventListener("resize", lift);
  }
  function closeBar() {
    if (!bar) return;
    bar.remove(); bar = null; doc.documentElement.classList.remove("ed-bar-open"); window.removeEventListener("resize", lift);
  }
  function decide(v) {
    write("localStorage", CONSENT_KEY, { v: v, at: Date.now() });
    closeBar();
    if (v === "granted") { start(true); return; }
    drop("localStorage", FIRST_KEY); drop("sessionStorage", SESSION_KEY); drop("sessionStorage", CTA_KEY);
    doc.cookie.split(";").forEach(function (c) {
      var n = c.split("=")[0].trim();
      if (/^(_ga|_gcl|_clck|_clsk)/.test(n)) ["", ";domain=" + loc.hostname, ";domain=." + loc.hostname.replace(/^www\./, "")].forEach(function (d) { doc.cookie = n + "=;path=/;max-age=0" + d; });
    });
    if (started) loc.reload();          // consent withdrawn: stop the tags already running
  }

  if (granted()) start(false);
  function ready() {
    addTraps();
    if (ASK_CONSENT && !decision()) openBar();
    doc.querySelectorAll(".footer-bottom").forEach(function (f) {
      var d = doc.createElement("div"), b = doc.createElement("button");
      b.type = "button"; b.className = "ed-cookie-link"; b.textContent = T.settings; b.style.cssText = "background:none;border:0;padding:0;font:inherit;color:inherit;opacity:.7;cursor:pointer;text-decoration:underline";
      d.appendChild(b); f.appendChild(d);
    });
    doc.addEventListener("click", function (e) { if (e.target.closest && e.target.closest(".ed-cookie-link")) openBar(); });
  }
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", ready); else ready();
})();
