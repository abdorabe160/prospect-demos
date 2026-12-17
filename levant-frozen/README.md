# Levant Frozen — demo site (AR / EN / RU)

A static, mobile-first site for Levant Frozen (export brand of Levant Agricultural Investment,
Al Sharkia, Egypt). No frameworks, no build step needed to view: open `index.html`.

## Structure
```
index.html            English (root)
ar/index.html         Arabic, RTL
ru/index.html         Russian
assets/css/style.css  all styles (logical properties, so RTL needs no separate sheet)
assets/css/fonts.css  self-hosted @font-face (Inter, Playfair Display, IBM Plex Sans Arabic)
assets/js/main.js     nav, reveal, counters, product filter, enquiry form
assets/img/           responsive WebP (480/900/1400) + 900 JPG fallbacks, favicon, OG cover
content/              copy for the three languages (single source of truth)
build.py              generates the three pages + sitemap.xml + robots.txt
tools/                image + font fetch/optimise scripts used to assemble the assets
```
Rebuild after editing `content/*.py` or the section templates:
```
python3 build.py
```

## Facts used (from the company's own sites)
Founded 2018 (Egyptian joint-stock), brands Levant Frozen / Levant Mwasem, IQF 3 t/h,
60 t/day over a 20-hour day, blast freezing 70 t/day (5 tunnels), 3,500 t cold storage at −18 °C
(7 warehouses), up to 150 containers/month, certifications BRC / FDA / ISO 22000 / ISO 9001 / Halal,
markets Russia, Europe, Gulf. Contact: Second Industrial Zone, Al Salhia Al Gedida, Al Sharkia;
+20 100 054 0959; info@levantfrozen.com.

## Before publishing
- `content/__init__.py` → `SITE_URL` is set to `https://www.levantfrozen.com` (canonical, hreflang,
  sitemap, OG). Change it in one place if the site lives elsewhere.
- Product photography is free stock (Pexels licence) standing in for the client's own product shots.
  Swap the files in `assets/img/` with the same names to keep the build intact.
- The enquiry form opens the visitor's mail app with the details filled in (no backend). Point it at a
  form handler or CRM endpoint when the site goes live.
