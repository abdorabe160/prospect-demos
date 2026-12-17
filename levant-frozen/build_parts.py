# -*- coding: utf-8 -*-
"""HTML fragments: head, header, hero, about, products."""

from content import PRODUCTS, FEATURED, LANG_PATH, LANG_SHORT, LANG_LABEL, SITE_URL, ADDRESS, EMAIL, PHONE_DISPLAY, PHONE_TEL, MWASEM_URL

LOGO_SVG = """<svg class="brand-mark" viewBox="0 0 40 40" width="34" height="34" aria-hidden="true" focusable="false">
<circle cx="20" cy="20" r="19" fill="currentColor"/>
<path d="M12.6 27.6c0-8.4 6-14.4 14.8-14.8.2 8.6-6 14.6-14.8 14.8Z" fill="#b7e75e"/>
<path d="M12.6 27.6c3.6-3.9 7-7 11.6-9.6" fill="none" stroke="#0d2b21" stroke-width="1.5" stroke-linecap="round"/>
</svg>"""

ARROW = """<svg class="i-arrow" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path d="M5 12h13M12.5 5.5 19 12l-6.5 6.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>"""


def href(lang, target, prefix):
    """Absolute-ish in-site link for the current page depth."""
    if target == "home":
        return prefix + "index.html" if prefix else "index.html"
    return f"{prefix}index.html#{target}"


def head(lang, c, prefix, images):
    path = "/" + LANG_PATH[lang]
    canon = SITE_URL + (path if path != "/" else "/")
    alts = []
    for code in ("en", "ar", "ru"):
        p = "/" + LANG_PATH[code]
        alts.append(f'<link rel="alternate" hreflang="{code}" href="{SITE_URL}{p}">')
    alts.append(f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">')
    alts = "\n  ".join(alts)
    og_locale = {"en": "en_US", "ar": "ar_EG", "ru": "ru_RU"}[lang]
    return f"""<!doctype html>
<html lang="{c['html_lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['meta']['title']}</title>
<meta name="description" content="{c['meta']['desc']}">
<link rel="canonical" href="{canon}">
  {alts}
<meta name="theme-color" content="#0d2b21">
<meta name="robots" content="noindex, follow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Levant Frozen">
<meta property="og:locale" content="{og_locale}">
<meta property="og:title" content="{c['meta']['og_title']}">
<meta property="og:description" content="{c['meta']['og_desc']}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}/assets/img/og-cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{c['hero']['img_alt']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{c['meta']['og_title']}">
<meta name="twitter:description" content="{c['meta']['og_desc']}">
<meta name="twitter:image" content="{SITE_URL}/assets/img/og-cover.jpg">
<link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefix}assets/img/apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="{prefix}assets/fonts/{'ibm-plex-sans-arabic-700-arabic.woff2' if lang == 'ar' else 'inter-600-latin.woff2'}" crossorigin>
<link rel="preload" as="image" href="{prefix}assets/img/hero-frozen-mix-900.webp" imagesrcset="{prefix}assets/img/hero-frozen-mix-480.webp 480w, {prefix}assets/img/hero-frozen-mix-900.webp 900w, {prefix}assets/img/hero-frozen-mix-1400.webp 1400w" imagesizes="(min-width: 960px) 48vw, 100vw" type="image/webp">
<link rel="stylesheet" href="{prefix}assets/css/fonts.css">
<link rel="stylesheet" href="{prefix}assets/css/style.css">
<script type="application/ld+json">{org_jsonld(c, images)}</script>
<script type="application/ld+json">{site_jsonld(c)}</script>
</head>"""


def org_jsonld(c, images):
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": SITE_URL + "/#organization",
        "name": "Levant Agricultural Investment",
        "alternateName": "Levant Frozen",
        "url": SITE_URL + "/",
        "logo": SITE_URL + "/assets/img/logo-512.png",
        "image": SITE_URL + "/assets/img/og-cover.jpg",
        "description": c["meta"]["desc"],
        "foundingDate": "2018",
        "email": EMAIL,
        "telephone": PHONE_TEL,
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Second Industrial Zone, Al Salhia Al Gedida",
            "addressLocality": "Al Sharkia",
            "addressCountry": "EG",
        },
        "brand": [{"@type": "Brand", "name": "Levant Frozen"}, {"@type": "Brand", "name": "Levant Mwasem"}],
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": PHONE_TEL,
            "email": EMAIL,
            "contactType": "sales",
            "availableLanguage": ["ar", "en", "ru"],
        },
    }
    return json.dumps(data, ensure_ascii=False)


def site_jsonld(c):
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": SITE_URL + "/#website",
        "name": "Levant Frozen",
        "url": SITE_URL + "/",
        "inLanguage": ["en", "ar", "ru"],
        "publisher": {"@id": SITE_URL + "/#organization"},
    }
    return json.dumps(data, ensure_ascii=False)


def header(lang, c, prefix):
    links = []
    for key in ("about", "products", "capabilities", "quality", "markets", "contact"):
        links.append(f'<li><a class="nav-link" href="#{key}">{c["nav"][key]}</a></li>')
    links = "".join(links)
    langs = []
    for code in ("en", "ar", "ru"):
        cur = ' aria-current="true"' if code == lang else ""
        langs.append(f'<a class="lang-opt" href="{prefix}{LANG_PATH[code]}index.html" hreflang="{code}" lang="{code}"{cur}>{LANG_SHORT[code]}<span class="sr-only"> — {LANG_LABEL[code]}</span></a>')
    return f"""<a class="skip-link" href="#main">{c['a11y']['skip']}</a>
<header class="site-head" id="siteHead">
  <div class="wrap head-inner">
    <a class="brand" href="{prefix}index.html" aria-label="Levant Frozen">
      {LOGO_SVG}
      <span class="brand-text"><b>Levant</b> Frozen</span>
    </a>
    <nav class="nav" id="primaryNav" aria-label="{c['a11y']['main_nav']}">
      <ul class="nav-list">{links}</ul>
      <div class="nav-foot">
        <a class="btn btn-primary btn-block" href="#contact">{c['nav_cta']}</a>
        <div class="lang-switch lang-switch--mobile" role="group" aria-label="{c['a11y']['lang']}">{''.join(langs)}</div>
      </div>
    </nav>
    <div class="head-actions">
      <div class="lang-switch" role="group" aria-label="{c['a11y']['lang']}">{''.join(langs)}</div>
      <a class="btn btn-primary btn-sm head-cta" href="#contact">{c['nav_cta']}</a>
      <button class="burger" type="button" aria-expanded="false" aria-controls="primaryNav" aria-label="{c['a11y']['menu_open']}" data-open-label="{c['a11y']['menu_open']}" data-close-label="{c['a11y']['menu_close']}">
        <span class="burger-box" aria-hidden="true"><span></span><span></span></span>
      </button>
    </div>
  </div>
</header>"""


def hero(lang, c, prefix):
    h = c["hero"]
    def disp(v):
        return f"{int(v):,}" if v.isdigit() else v
    stats = "".join(
        f'<li class="stat"><span class="stat-v" data-value="{s["value"]}" dir="ltr">{disp(s["value"])}</span>'
        f'<span class="stat-u" dir="ltr">{s["suffix"]}</span><span class="stat-l">{s["label"]}</span></li>'
        for s in c["stats"])
    return f"""<section class="hero" id="top">
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{h['eyebrow']}</p>
      <h1 class="hero-title"><span class="hl">{h['title_a']}</span> <span class="hl hl-2">{h['title_b']}</span></h1>
      <p class="lead">{h['lead']}</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="#contact">{h['cta1']}{ARROW}</a>
        <a class="btn btn-ghost" href="#products">{h['cta2']}</a>
      </div>
    </div>
    <div class="hero-media">
      <picture>
        <source type="image/webp" srcset="{prefix}assets/img/hero-frozen-mix-480.webp 480w, {prefix}assets/img/hero-frozen-mix-900.webp 900w, {prefix}assets/img/hero-frozen-mix-1400.webp 1400w" sizes="(min-width: 960px) 48vw, 100vw">
        <img src="{prefix}assets/img/hero-frozen-mix-900.jpg" width="900" height="600" alt="{h['img_alt']}" fetchpriority="high" decoding="async">
      </picture>
      <div class="badge-card">
        <span class="badge-k">{h['badge_label']}</span>
        <span class="badge-v">{h['badge_value']}</span>
      </div>
      <div class="float-card">
        <span class="float-k">{h['float_k']}</span>
        <span class="float-v" dir="ltr">{h['float_v']}</span>
      </div>
    </div>
  </div>
  <div class="wrap">
    <ul class="stats">{stats}</ul>
  </div>
</section>
<div class="marquee" aria-hidden="true">
  <div class="marquee-track">{''.join(f'<span class="marquee-item">{m}</span>' for m in c['marquee'] * 2)}</div>
</div>"""


def about(lang, c, prefix):
    a = c["about"]
    facts = "".join(f'<li><span class="fact-k">{f["k"]}</span><span class="fact-v">{f["v"]}</span></li>' for f in a["facts"])
    return f"""<section class="section about" id="about">
  <div class="wrap about-grid">
    <div class="about-media">
      <figure class="about-fig">
        <img src="{prefix}assets/img/field-egypt-900.webp" width="900" height="506" alt="{a['img_alt']}" loading="lazy" decoding="async">
      </figure>
      <figure class="about-fig about-fig--small">
        <img src="{prefix}assets/img/production-line-480.webp" width="480" height="270" alt="{a['img2_alt']}" loading="lazy" decoding="async">
      </figure>
    </div>
    <div class="about-copy">
      <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{a['eyebrow']}</p>
      <h2 class="section-title">{a['title']}</h2>
      <p class="section-lead">{a['body']}</p>
      <p>{a['body2']}</p>
      <ul class="facts">{facts}</ul>
    </div>
  </div>
</section>"""


def products(lang, c, prefix, dims):
    p = c["products"]
    cards = []
    for slug, img, cat, names in PRODUCTS:
        name = names[lang]
        w, h = dims[img]
        feature = " card--feature" if slug in FEATURED else ""
        sizes = "(min-width: 1100px) 46vw, (min-width: 720px) 30vw, 46vw" if slug in FEATURED else "(min-width: 1100px) 22vw, (min-width: 720px) 30vw, 46vw"
        cards.append(f"""      <li class="card{feature}" data-cat="{cat}">
        <picture>
          <source type="image/webp" srcset="{prefix}assets/img/{img}-480.webp 480w, {prefix}assets/img/{img}-900.webp 900w" sizes="{sizes}">
          <img src="{prefix}assets/img/{img}-900.jpg" srcset="{prefix}assets/img/{img}-480.webp 480w, {prefix}assets/img/{img}-900.webp 900w" sizes="{sizes}" width="{w}" height="{h}" alt="{name}" loading="lazy" decoding="async">
        </picture>
        <div class="card-body">
          <span class="chip">{p['chip']}</span>
          <h3 class="card-t">{name}</h3>
          <span class="card-c">{p['cat'][cat]}</span>
        </div>
      </li>""")
    tabs = [("all", p["tabs"]["all"]), ("veg", p["tabs"]["veg"]), ("fruit", p["tabs"]["fruit"])]
    tab_html = "".join(
        f'<button type="button" class="tab{" is-on" if k == "all" else ""}" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{label}</button>'
        for k, label in tabs)
    return f"""<section class="section products" id="products">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{p['eyebrow']}</p>
      <h2 class="section-title">{p['title']}</h2>
      <p class="section-lead">{p['lead']}</p>
    </div>
    <div class="tabs" role="group" aria-label="{p['eyebrow']}">{tab_html}</div>
    <ul class="bento" id="productGrid">
{chr(10).join(cards)}
    </ul>
  </div>
</section>"""
