#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the three language pages, sitemap and robots from content/*.py."""

import os
from PIL import Image

import content
from content import LANGS, LANG_PATH, SITE_URL
import build_parts as P1
import build_parts2 as P2

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "assets", "img")


def image_dims():
    dims = {}
    for f in os.listdir(IMG):
        if f.endswith("-900.jpg") or f.endswith("-900.webp"):
            slug = f.replace("-900.jpg", "").replace("-900.webp", "")
            if slug in dims:
                continue
            with Image.open(os.path.join(IMG, f)) as im:
                dims[slug] = im.size
    return dims


def render(lang, dims):
    c = content.load(lang)
    prefix = "../" if lang != "en" else ""
    html = [P1.head(lang, c, prefix, dims), "<body>", P1.header(lang, c, prefix), '<main id="main">',
            P1.hero(lang, c, prefix), P1.about(lang, c, prefix), P1.products(lang, c, prefix, dims),
            P2.cap(lang, c, prefix), P2.process(lang, c, prefix), P2.quality(lang, c, prefix),
            P2.markets(lang, c, prefix), P2.contact(lang, c, prefix), "</main>",
            P2.footer(lang, c, prefix)]
    return "\n".join(html)


def main():
    dims = image_dims()
    for lang in LANGS:
        out_dir = os.path.join(ROOT, LANG_PATH[lang]) if LANG_PATH[lang] else ROOT
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "index.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(lang, dims))
        print("wrote", os.path.relpath(path, ROOT), os.path.getsize(path), "bytes")

    urls = []
    for lang in LANGS:
        p = "/" + LANG_PATH[lang]
        alt = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{code}" href="{SITE_URL}/{LANG_PATH[code]}"/>'
            for code in LANGS)
        urls.append(f"""  <url>
    <loc>{SITE_URL}{p}</loc>
    <lastmod>2026-12-17</lastmod>
    <changefreq>monthly</changefreq>
    <priority>{'1.0' if lang == 'en' else '0.9'}</priority>
{alt}
  </url>""")
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
               + "\n".join(urls) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
