# -*- coding: utf-8 -*-
"""HTML fragments: capabilities, process, quality, markets, contact, footer."""

from content import ADDRESS, EMAIL, PHONE_DISPLAY, PHONE_TEL, MWASEM_URL, PRODUCTS
from build_parts import ARROW


def cap(lang, c, prefix):
    s = c["cap"]
    rows = "".join(
        f'<li class="cap-row"><span class="cap-v" dir="ltr">{r["v"]}</span>'
        f'<span class="cap-u" dir="ltr">{r["u"]}</span>'
        f'<span class="cap-t">{r["t"]}</span><span class="cap-d">{r["d"]}</span></li>'
        for r in s["rows"])
    return f"""<section class="section cap" id="capabilities">
  <div class="cap-bg" aria-hidden="true"></div>
  <div class="wrap cap-grid">
    <div class="cap-copy">
      <p class="eyebrow eyebrow--light"><span class="dot" aria-hidden="true"></span>{s['eyebrow']}</p>
      <h2 class="section-title">{s['title']}</h2>
      <p class="section-lead">{s['lead']}</p>
      <figure class="cap-fig">
        <img src="{prefix}assets/img/cold-storage-900.webp" width="900" height="600" alt="{s['img_alt']}" loading="lazy" decoding="async">
      </figure>
    </div>
    <ul class="cap-rows">{rows}</ul>
  </div>
</section>"""


def process(lang, c, prefix):
    p = c["process"]
    items = []
    for i, st in enumerate(p["steps"]):
        im = p["imgs"][i]
        items.append(f"""      <li class="step">
        <figure class="step-fig"><img src="{prefix}assets/img/{im['src']}-480.webp" width="480" height="320" alt="{im['alt']}" loading="lazy" decoding="async"></figure>
        <span class="step-n" dir="ltr">{st['n']}</span>
        <h3 class="step-t">{st['t']}</h3>
        <p class="step-d">{st['d']}</p>
      </li>""")
    return f"""<section class="section process" id="process">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{p['eyebrow']}</p>
      <h2 class="section-title">{p['title']}</h2>
      <p class="section-lead">{p['lead']}</p>
    </div>
    <ol class="steps">
{chr(10).join(items)}
    </ol>
  </div>
</section>"""


def quality(lang, c, prefix):
    q = c["quality"]
    certs = "".join(
        f'<li class="cert"><span class="cert-n" dir="ltr">{x["n"]}</span><span class="cert-d">{x["d"]}</span></li>'
        for x in q["certs"])
    return f"""<section class="section quality" id="quality">
  <div class="wrap quality-grid">
    <div class="quality-copy">
      <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{q['eyebrow']}</p>
      <h2 class="section-title">{q['title']}</h2>
      <p class="section-lead">{q['lead']}</p>
      <p>{q['body']}</p>
      <h3 class="mini-h">{q['certs_label']}</h3>
      <ul class="certs">{certs}</ul>
    </div>
    <figure class="quality-fig">
      <img src="{prefix}assets/img/fruit-conveyor-900.webp" width="900" height="675" alt="{q['img_alt']}" loading="lazy" decoding="async">
    </figure>
  </div>
</section>"""


def markets(lang, c, prefix):
    m = c["markets"]
    cards = "".join(
        f'<li class="market"><h3 class="market-t">{x["t"]}</h3><p class="market-d">{x["d"]}</p></li>'
        for x in m["cards"])
    return f"""<section class="section markets" id="markets">
  <img class="markets-bg" src="{prefix}assets/img/frost-macro-1400.webp" width="1400" height="2100" alt="" aria-hidden="true" loading="lazy" decoding="async">
  <div class="wrap markets-inner">
    <div class="section-head section-head--light">
      <p class="eyebrow eyebrow--light"><span class="dot" aria-hidden="true"></span>{m['eyebrow']}</p>
      <h2 class="section-title">{m['title']}</h2>
      <p class="section-lead">{m['lead']}</p>
    </div>
    <ul class="market-cards">{cards}</ul>
  </div>
</section>"""


def contact(lang, c, prefix):
    k = c["contact"]
    f = k["form"]
    opts = "".join(f'<option value="{names[lang]}">{names[lang]}</option>' for slug, img, cat, names in PRODUCTS)
    return f"""<section class="section contact" id="contact">
  <div class="wrap contact-grid">
    <div class="contact-copy">
      <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{k['eyebrow']}</p>
      <h2 class="section-title">{k['title']}</h2>
      <p class="section-lead">{k['lead']}</p>
      <dl class="info">
        <div class="info-row">
          <dt>{k['addr_label']}</dt>
          <dd>{ADDRESS[lang]}</dd>
        </div>
        <div class="info-row">
          <dt>{k['phone_label']}</dt>
          <dd><a href="tel:{PHONE_TEL}" dir="ltr">{PHONE_DISPLAY}</a></dd>
        </div>
        <div class="info-row">
          <dt>{k['email_label']}</dt>
          <dd><a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></dd>
        </div>
        <div class="info-row">
          <dt>{k['hours_label']}</dt>
          <dd>{k['hours']}</dd>
        </div>
      </dl>
    </div>
    <form class="rfq" id="rfq" action="mailto:{EMAIL}" method="post" enctype="text/plain" novalidate data-required="{f['required']}" data-sent="{f['sent']}">
      <fieldset>
        <legend class="rfq-legend">{f['legend']}</legend>
        <div class="field">
          <label for="f-name">{f['name']} <span class="req" aria-hidden="true">*</span></label>
          <input id="f-name" name="name" type="text" autocomplete="name" required aria-required="true">
        </div>
        <div class="field">
          <label for="f-company">{f['company']}</label>
          <input id="f-company" name="company" type="text" autocomplete="organization">
        </div>
        <div class="field">
          <label for="f-email">{f['email']} <span class="req" aria-hidden="true">*</span></label>
          <input id="f-email" name="email" type="email" autocomplete="email" required aria-required="true" dir="ltr">
        </div>
        <div class="field">
          <label for="f-country">{f['country']}</label>
          <input id="f-country" name="country" type="text" autocomplete="country-name">
        </div>
        <div class="field">
          <label for="f-product">{f['product']}</label>
          <select id="f-product" name="product">
            <option value="">{f['product_any']}</option>
            {opts}
          </select>
        </div>
        <div class="field">
          <label for="f-volume">{f['volume']}</label>
          <input id="f-volume" name="volume" type="text" inputmode="text">
        </div>
        <div class="field field--full">
          <label for="f-message">{f['message']}</label>
          <textarea id="f-message" name="message" rows="4"></textarea>
        </div>
        <div class="field--full">
          <button class="btn btn-primary btn-block" type="submit">{f['submit']}{ARROW}</button>
          <p class="form-note">{f['note']}</p>
          <p class="form-status" id="rfqStatus" role="status" aria-live="polite"></p>
        </div>
      </fieldset>
    </form>
  </div>
</section>"""


def footer(lang, c, prefix):
    ft = c["footer"]
    nav = "".join(f'<li><a href="#{k}">{c["nav"][k]}</a></li>' for k in ("about", "products", "capabilities", "quality", "markets", "contact"))
    return f"""<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <span class="brand brand--foot">
        <span class="brand-text"><b>Levant</b> Frozen</span>
      </span>
      <p>{ft['blurb']}</p>
      <p class="foot-addr">{ADDRESS[lang]}</p>
    </div>
    <nav class="foot-col" aria-label="{c['a11y']['footer_nav']}">
      <h2 class="foot-h">{ft['explore']}</h2>
      <ul>{nav}</ul>
    </nav>
    <div class="foot-col">
      <h2 class="foot-h">{ft['brands']}</h2>
      <ul>
        <li><a href="{prefix}index.html">Levant Frozen</a></li>
        <li><a href="{MWASEM_URL}" rel="noopener">Levant Mwasem</a></li>
      </ul>
    </div>
    <div class="foot-col">
      <h2 class="foot-h">{ft['contact']}</h2>
      <ul>
        <li><a href="tel:{PHONE_TEL}" dir="ltr">{PHONE_DISPLAY}</a></li>
        <li><a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-bottom">
    <p>{ft['rights']}</p>
    <a class="to-top" href="#top">{c['a11y']['to_top']}</a>
  </div>
</footer>
<script src="{prefix}assets/js/main.js" defer></script>
</body>
</html>"""
