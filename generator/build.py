#!/usr/bin/env python3
"""Build The Law Offices of Anwar “Andy” O. Snober, P.A. static demo."""
from __future__ import annotations
import json, shutil, html
from pathlib import Path
import data as D

GEN = Path(__file__).resolve().parent
ROOT = GEN.parent
FONTS_SRC = GEN / "fonts"
FONTS_DST = ROOT / "fonts"

PAGES = [
    ("index.html", "Home", True),
    ("practice.html", "Practice", False),
    ("attorney.html", "Attorney", False),
    ("reviews.html", "Reviews", False),
    ("contact.html", "Contact & Fees", False),
]

def esc(s):
    return html.escape(s, quote=True)

def stars_row(rating=5.0):
    pct = max(0, min(100, float(rating) / 5.0 * 100))
    return (
        f'<span class="stars" aria-label="{rating} out of 5 stars">'
        f'<span class="stars-bg" aria-hidden="true">★★★★★</span>'
        f'<span class="stars-fg" style="width:{pct}%" aria-hidden="true">★★★★★</span>'
        f'</span>'
    )

def chip(text):
    return f'<span class="chip-src">{esc(text)}</span>'

def nav(here):
    links = []
    for fn, label, _ in PAGES:
        cur = ' aria-current="page"' if fn == here else ""
        links.append(f'<a href="{fn}"{cur}>{label}</a>')
    return "\n".join(links)

def intro():
    return '''
<div id="intro" class="intro" role="dialog" aria-label="Introduction" tabindex="0">
  <div class="intro-stage">
    <div class="intro-plate" aria-hidden="true"><span>AOS</span></div>
    <p class="intro-word">The Law Offices of Anwar “Andy” O. Snober, P.A.</p>
    <p class="intro-skip">Click or press Esc to skip</p>
  </div>
</div>'''

def header(here):
    return f'''
<a class="skip" href="#main">Skip to content</a>
{intro() if here == "index.html" else ""}
<header class="nav">
  <a class="nav-logo" href="index.html">
    <img src="img/emblem.png" alt="" width="64" height="40">
    <span>
      <strong>SNOBER LAW</strong>
      <em>JACKSONVILLE, FL</em>
    </span>
  </a>
  <nav class="nav-links" aria-label="Primary">{nav(here)}</nav>
  <div class="nav-cta">
    <a class="btn ghost call" href="tel:{D.PHONE_TEL}">Call</a>
    <a class="btn solid" href="contact.html">Consult</a>
    <button class="nav-burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span></button>
  </div>
  <div id="menu" class="nav-menu" hidden>
    {nav(here)}
    <a class="btn solid" href="tel:{D.PHONE_TEL}">Call {D.PHONE_VANITY}</a>
  </div>
</header>'''

def footer():
    links = "".join(f'<a href="{fn}">{label}</a>' for fn, label, _ in PAGES)
    return f'''
<footer class="foot">
  <div class="wrap foot-grid">
    <div>
      <a class="foot-brand" href="index.html">
        <img src="img/emblem.png" alt="" width="64" height="40">
        <span><strong>SNOBER LAW</strong><em>Jacksonville, Florida</em></span>
      </a>
      <p>{esc(D.STREET)}<br>{esc(D.LOCALITY)}, {esc(D.REGION)} {esc(D.POSTAL)}<br>{esc(D.PLAZA)}</p>
      <p><a href="tel:{D.PHONE_TEL}">{esc(D.PHONE_VANITY)}</a><br>
      <a href="tel:{D.PHONE_TEL}">{esc(D.PHONE)}</a><br>
      <a href="mailto:{esc(D.EMAIL)}">{esc(D.EMAIL)}</a></p>
    </div>
    <div>
      <h2>Visit</h2>
      <nav class="foot-links">{links}</nav>
    </div>
    <div>
      <h2>The office</h2>
      <p>Responsible attorney<br>{esc(D.ATTORNEY_BAR)}<br>Florida Bar No. {esc(D.BAR_NO)}</p>
      <p class="tiny"><a href="{esc(D.BAR_URL)}">Florida Bar profile</a></p>
      <p class="tiny">{esc(D.NAME_NOTE)}</p>
    </div>
    <div>
      <h2>Availability</h2>
      <p>{esc(D.AVAIL_LINE)}</p>
      <p class="tiny">{chip("Their original website, archived July 14, 2025")} {esc(D.HOURS_NOTE)}</p>
    </div>
  </div>
  <div class="wrap foot-legal">
    <p>{esc(D.LEGAL_HIRE)}</p>
    <p>{esc(D.LEGAL_ADVICE)}</p>
    <p>{esc(D.LEGAL_RESPONSIBLE)}</p>
  </div>
  <p class="wrap foot-copy">© {esc(D.NAME)}. This page is a design preview by RGWebD — not the business’s live site.</p>
</footer>
<div class="mbar" id="mbar">
  <a class="btn solid" href="tel:{D.PHONE_TEL}">Call {D.PHONE_VANITY}</a>
  <a class="btn ox" href="contact.html">Consult</a>
</div>
<aside class="demo" data-demo>Design preview by RGWebD <button type="button" aria-label="Dismiss">×</button></aside>
<div class="progress" aria-hidden="true"><span></span></div>
'''

def page_head(title, desc, here, extra_json=None):
    canon = D.SITE_CANON + ("" if here == "index.html" else here)
    ld = [legal_service_ld()]
    if extra_json:
        ld.extend(extra_json)
    ld_html = "\n".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>'
        for x in ld
    )
    if here not in ("index.html", "404.html"):
        crumbs = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": D.SITE_CANON},
                {"@type": "ListItem", "position": 2, "name": title.split(" | ")[0], "item": canon},
            ],
        }
        ld_html += f'\n<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{D.SITE_CANON}img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{D.SITE_CANON}img/og.png">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="styles.css">
{ld_html}
</head>
<body data-page="{here}">
'''

def legal_service_ld():
    reviews = []
    for r in D.REVIEWS:
        item = {
            "@type": "Review",
            "author": {"@type": "Person", "name": r["name"]},
            "reviewBody": r["text"],
            "publisher": {"@type": "Organization", "name": r["src"]},
        }
        if r.get("stars"):
            item["reviewRating"] = {
                "@type": "Rating",
                "ratingValue": r["stars"],
                "bestRating": 5,
            }
        reviews.append(item)
    return {
        "@context": "https://schema.org",
        "@type": ["LegalService", "Attorney"],
        "name": D.NAME,
        "alternateName": [D.NAME_SHORT, D.NAME_GOOGLE, D.ATTORNEY_STYLE],
        "description": (
            "The Law Offices of Anwar “Andy” O. Snober, P.A. is a Jacksonville law office "
            "at South Point Office Center. Criminal defense and family law are the areas listed "
            "on their original website."
        ),
        "telephone": D.PHONE_TEL,
        "email": D.EMAIL,
        "url": D.SITE_CANON,
        "image": D.SITE_CANON + "img/og.png",
        "logo": D.SITE_CANON + "img/emblem.png",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": D.STREET,
            "addressLocality": D.LOCALITY,
            "addressRegion": D.REGION,
            "postalCode": D.POSTAL,
            "addressCountry": "US",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": D.LAT, "longitude": D.LNG},
        "hasMap": D.GMAPS,
        "sameAs": [D.GMAPS, D.BAR_URL],
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": str(D.RATING),
            "reviewCount": str(D.REVIEW_COUNT),
            "bestRating": "5",
            "worstRating": "1",
        },
        "review": reviews,
        "employee": {
            "@type": "Person",
            "name": D.ATTORNEY_BAR,
            "alternateName": D.ATTORNEY_STYLE,
            "jobTitle": "Attorney",
            "url": D.SITE_CANON + "attorney.html",
        },
        "areaServed": {"@type": "City", "name": "Jacksonville"},
        "knowsAbout": ["Criminal Defense", "Family Law"],
    }

def faq_ld():
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in D.FAQS
        ],
    }

def cta_band(title, lead):
    return f'''
<section class="cta-band">
  <div class="wrap">
    <p class="eyebrow">The direct line</p>
    <h2>{esc(title)}</h2>
    <p>{esc(lead)}</p>
    <div class="ctas">
      <a class="btn solid xl" href="tel:{D.PHONE_TEL}">Call {esc(D.PHONE_VANITY)}</a>
      <a class="btn ghost xl" href="contact.html">Request a consultation</a>
    </div>
  </div>
</section>'''

def review_card(r):
    results = ""
    if r.get("results"):
        results = f'<p class="tiny">{esc(D.LEGAL_RESULTS)}</p>'
    return f'''
<figure class="rev-card" data-r>
  <figcaption>
    <div class="rev-meta">{stars_row(r["stars"])} {chip(r.get("src_chip") or r["src_note"])}</div>
    <strong>{esc(r["name"])}</strong>
    <span>{esc(r["when"])} · {esc(r["src"])}</span>
  </figcaption>
  <blockquote><p>{esc(r["text"])}</p></blockquote>
  {results}
</figure>'''

def keypad():
    keys = [
        ("1", ""), ("2", "ABC"), ("3", "DEF"),
        ("4", "GHI"), ("5", "JKL"), ("6", "MNO"),
        ("7", "PQRS"), ("8", "TUV"), ("9", "WXYZ"),
        ("*", ""), ("0", "+"), ("#", ""),
    ]
    cells = []
    for d, letters in keys:
        small = f"<small>{esc(letters)}</small>" if letters else "<small>&nbsp;</small>"
        cells.append(f'<button type="button" class="key" data-d="{esc(d)}" aria-label="Key {esc(d)} {esc(letters)}"><b>{esc(d)}</b>{small}</button>')
    return f'''
<div class="keypad" aria-label="Vanity number keypad. This is a demo. Use the Call button to dial.">
  <div class="screen" aria-live="polite">{esc(D.PHONE_VANITY)}</div>
  <div class="grid">
    {"".join(cells)}
  </div>
  <p class="hint">A vanity keypad for {esc(D.PHONE_VANITY)}. This is a demo — Call dials {esc(D.PHONE)}.</p>
</div>'''

def home():
    home_reviews = "".join(review_card(r) for r in D.REVIEWS if r.get("home"))
    matters = []
    for s in D.SVCS:
        for _g, items in s["groups"]:
            matters.extend(items)
    tape = "".join(f"<span>{esc(m)}</span>" for m in (matters * 2))
    return f'''
<section class="hero">
  <div class="hero-copy">
    <p class="eyebrow">{esc(D.HERO_KICKER)}</p>
    <h1>{esc(D.HERO_TITLE)}</h1>
    <p class="quote-their">{esc(D.THEIR_OPEN)}</p>
    <p>{chip("Their original website, archived July 14, 2025")}</p>
    <div class="trust">
      <div class="trust-score">
        {stars_row(D.RATING)}
        <strong>{D.RATING}</strong> from {D.REVIEW_COUNT} Google reviews
        <span class="tiny"> as of November 30, 2026</span>
      </div>
    </div>
    <div class="avail">
      <strong>Availability</strong>
      {esc(D.AVAIL_LINE)}
      <p class="tiny" style="margin:.4rem 0 0">{esc(D.HOURS_NOTE)}</p>
    </div>
    <div class="ctas" style="margin-top:1.15rem">
      <a class="btn solid xl" href="tel:{D.PHONE_TEL}">Call {esc(D.PHONE_VANITY)}</a>
      <a class="btn ghost xl" href="contact.html">Request a consultation</a>
    </div>
  </div>
  <div class="hero-art">
    {keypad()}
  </div>
</section>
<div class="strip" aria-hidden="true">
  <div class="marq"><div>{tape}</div></div>
</div>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <p class="eyebrow">The office</p>
      <h2>A Jacksonville law office at South Point.</h2>
      <p>{esc(D.HERO_SUB)}</p>
      <p>{esc(D.DIRECTIONS)}</p>
      <p>{chip("Directions page, archived July 14, 2025")}</p>
      <div class="ctas" style="margin-top:1rem">
        <a class="btn ink" href="practice.html">Practice areas</a>
        <a class="btn ink" href="attorney.html">Why Andy</a>
      </div>
    </div>
    <figure class="sign-frame" data-r>
      <picture>
        <source srcset="img/office-sign.webp" type="image/webp">
        <img src="img/office-sign.jpg" width="840" height="256" alt="Office sign for The Law Offices of Anwar O. Snober, P.A., reading Your Personal Attorney On Your Side.">
      </picture>
      <figcaption>Their office sign, as it appeared on the firm’s original website. Low-resolution source, shown in a frame.</figcaption>
    </figure>
  </div>
</section>
<section class="sec tight" style="background:var(--cream)">
  <div class="wrap">
    <p class="eyebrow">How a call can start</p>
    <h2>Call. Consult. Counsel.</h2>
    <div class="process">
      <div class="step" data-r>
        <p class="num">01</p>
        <h3>Call</h3>
        <p>Dial {esc(D.PHONE_VANITY)} — that’s {esc(D.PHONE)}. Their original website said Andy is available around the clock. Hours are not listed on Google.</p>
      </div>
      <div class="step" data-r>
        <p class="num">02</p>
        <h3>Consult</h3>
        <p>Andy will discuss the fees with you upfront before you sign any retainer. Figures from the archived site are on the contact page; call to confirm current fees.</p>
      </div>
      <div class="step" data-r>
        <p class="num">03</p>
        <h3>Counsel</h3>
        <p>{esc(D.PERSONAL)}</p>
        <p>{chip("Their original website, archived July 14, 2025")}</p>
      </div>
    </div>
  </div>
</section>
<section class="sec tight">
  <div class="wrap">
    <div class="counters">
      <div class="counter" data-r><b>{D.RATING}</b><span>Google rating</span></div>
      <div class="counter" data-r><b>{D.REVIEW_COUNT}</b><span>Google reviews</span></div>
      <div class="counter" data-r><b>1994</b><span>Admitted in Florida</span></div>
    </div>
    <p class="tiny" style="text-align:center;margin-top:1rem">Rating as of November 30, 2026. Admission date from The Florida Bar profile for Anwar Odeh Snobar, Bar No. {esc(D.BAR_NO)}.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <p class="eyebrow">From clients</p>
    <h2>What people wrote about the work.</h2>
    <p class="tiny">Process-focused Google reviews. Reviews that describe case results are on the reviews page, with a past-results notice.</p>
    <div class="rev-grid">{home_reviews}</div>
    <p style="margin-top:1.2rem"><a class="btn ink" href="reviews.html">All selected reviews</a></p>
  </div>
</section>
{cta_band("The number is (904) 281-ANDY.", "Call, or write, when you are ready to talk about a criminal or family-law matter.")}
'''

def practice():
    cards = []
    for s in D.SVCS:
        groups = []
        for title, items in s["groups"]:
            lis = "".join(f"<li>{esc(i)}</li>" for i in items)
            groups.append(f"<div><h3>{esc(title)}</h3><ul>{lis}</ul></div>")
        cards.append(f'''
<article class="file-card" id="{esc(s["id"])}" data-r>
  <p class="eyebrow">{esc(s["id"])}</p>
  <h2>{esc(s["name"])}</h2>
  <p class="lede">{esc(s["prompt"])}</p>
  <p>{chip("Their original website, archived July 14, 2025")}</p>
  <div class="svc-lists">{"".join(groups)}</div>
  <p>{esc(s["more"])}</p>
</article>''')
    return f'''
<section class="phero">
  <div class="wrap">
    <p class="eyebrow">Practice</p>
    <h1>Criminal defense and family law, as they listed them.</h1>
    <p class="lede">The matters on this page come from the firm’s original website, archived July 14, 2025.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap" style="display:grid;gap:1.4rem">
    {"".join(cards)}
  </div>
</section>
{cta_band("Talk through the matter.", "Call " + D.PHONE_VANITY + " or write for a consultation.")}
'''

def attorney():
    return f'''
<section class="phero">
  <div class="wrap">
    <p class="eyebrow">Attorney</p>
    <h1>Why Andy.</h1>
    <p class="lede">{esc(D.WHY_LINE)}</p>
    <p>{chip("Why Andy page, archived July 14, 2025")}</p>
  </div>
</section>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <h2>{esc(D.ATTORNEY_STYLE)}</h2>
      <p>{esc(D.WHY_BODY)}</p>
      <p>{esc(D.PERSONAL)}</p>
      <p>The Florida Bar lists the attorney as {esc(D.ATTORNEY_BAR)}, Bar No. {esc(D.BAR_NO)}. {esc(D.BAR_STATUS)}. Admitted {esc(D.ADMITTED)}. {esc(D.DISCIPLINE)} Circuit 04, Duval County. The profile retrieved for this demo did not list a board certification.</p>
      <p class="tiny">{esc(D.NAME_NOTE)}</p>
      <p><a class="btn ink" href="{esc(D.BAR_URL)}">Florida Bar profile</a></p>
    </div>
    <figure class="sign-frame" data-r>
      <picture>
        <source srcset="img/office-sign.webp" type="image/webp">
        <img src="img/office-sign.jpg" width="840" height="256" alt="Office sign for The Law Offices of Anwar O. Snober, P.A.">
      </picture>
      <figcaption>Their office sign, as it appeared on the firm’s original website. The slogan on the sign is “Your Personal Attorney On Your Side.”</figcaption>
    </figure>
  </div>
</section>
{cta_band("A personal attorney, on the line.", "Call " + D.PHONE_VANITY + " when you are ready to talk.")}
'''

def reviews():
    cards = "".join(review_card(r) for r in D.REVIEWS)
    return f'''
<section class="phero">
  <div class="wrap">
    <p class="eyebrow">Reviews</p>
    <h1>{D.RATING} from {D.REVIEW_COUNT} Google reviews.</h1>
    <p class="lede">Selected Google reviews, with full text as also published on 904biz, captured November 30, 2026.</p>
    <p class="disclaimer">{esc(D.LEGAL_RESULTS)}</p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="rev-grid">{cards}</div>
  </div>
</section>
{cta_band("Ready when you are.", "Call " + D.PHONE_VANITY + ", or write to the office.")}
'''

def contact():
    faqs = "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>"
        for q, a in D.FAQS
    )
    return f'''
<section class="phero">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h1>The direct line is {esc(D.PHONE_VANITY)}.</h1>
    <p class="lede">{esc(D.STREET)}, {esc(D.LOCALITY)}, {esc(D.REGION)} {esc(D.POSTAL)}, in the {esc(D.PLAZA)}.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <h2>Request a consultation</h2>
      <p>This form opens a message to {esc(D.EMAIL)}, the address listed on their original website and on The Florida Bar profile. Nothing is sent until you send it from your own mail.</p>
      <form data-consult>
        <label>Name <input name="name" type="text" autocomplete="name" required></label>
        <label>Phone <input name="phone" type="tel" autocomplete="tel" required></label>
        <label>Email <input name="email" type="email" autocomplete="email"></label>
        <label>Preferred contact
          <select name="matter">
            <option>Call me</option>
            <option>Email me</option>
            <option>Either is fine</option>
          </select>
        </label>
        <fieldset style="border:0;padding:0;margin:0">
          <legend class="tiny">Area of interest</legend>
          <div class="checks">
            <label><input type="checkbox" name="kind" value="Criminal defense"> Criminal defense</label>
            <label><input type="checkbox" name="kind" value="Family law"> Family law</label>
            <label><input type="checkbox" name="kind" value="Something else"> Something else</label>
          </div>
        </fieldset>
        <label>A short note <textarea name="note" rows="5"></textarea></label>
        <p class="tiny">Submitting opens your email to {esc(D.EMAIL)}. This is a design preview, not the firm’s live site.</p>
        <button class="btn solid xl" type="submit">Open a message</button>
      </form>
    </div>
    <div data-r>
      <h2>The office</h2>
      <p>{esc(D.DIRECTIONS)}</p>
      <p>{chip("Directions page, archived July 14, 2025")}</p>
      <p><a href="tel:{D.PHONE_TEL}">{esc(D.PHONE_VANITY)}</a><br>
      <a href="tel:{D.PHONE_TEL}">{esc(D.PHONE)}</a><br>
      <a href="mailto:{esc(D.EMAIL)}">{esc(D.EMAIL)}</a></p>
      <div class="avail light" style="margin:1rem 0">
        <strong>Availability</strong>
        {esc(D.AVAIL_LINE)}
        <p class="tiny" style="margin:.4rem 0 0">{esc(D.HOURS_NOTE)}</p>
      </div>
      <p class="tiny">Google lists a wheelchair-accessible entrance, parking lot, and restroom.</p>
      <div class="map-wrap">
        <iframe title="Map of 6817 Southpoint Parkway, Jacksonville" src="{esc(D.MAP_EMBED)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
      <p class="tiny"><a href="{esc(D.GMAPS)}">Open the Google listing</a></p>
    </div>
  </div>
</section>
<section class="sec tight" style="background:var(--cream)" id="fees">
  <div class="wrap" data-r>
    <p class="eyebrow">Fees</p>
    <h2>What the original site said about fees.</h2>
    <p>{esc(D.FEES_INTRO)}</p>
    <p>{esc(D.FEES_300)}</p>
    <p>{esc(D.FEES_200)}</p>
    <p>{esc(D.FEES_150)}</p>
    <p class="disclaimer">{esc(D.FEES_NOTE)}</p>
    <p>{chip("Fees and family-law pages, archived July 14, 2025")}</p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <p class="eyebrow">Questions</p>
    <h2>Before you call.</h2>
    <div class="acc">{faqs}</div>
  </div>
</section>
{cta_band("Call when you are ready.", "The number is " + D.PHONE_VANITY + " — " + D.PHONE + ".")}
'''

def not_found():
    return f'''
<section class="notfound">
  <div>
    <div class="plate" aria-hidden="true">AOS</div>
    <h1>This line isn’t in service.</h1>
    <p class="lede">The address you opened is not a page on this preview.</p>
    <div class="ctas" style="justify-content:center">
      <a class="btn solid" href="index.html">Back to the office</a>
      <a class="btn ink" href="tel:{D.PHONE_TEL}">Call {esc(D.PHONE_VANITY)}</a>
    </div>
  </div>
</section>
'''

def write_page(fn, title, desc, body, extra=None):
    path = ROOT / fn
    html_out = (
        page_head(title, desc, fn, extra)
        + header(fn)
        + f'<main id="main">{body}</main>'
        + footer()
        + '<script src="script.js" defer></script>\n</body></html>\n'
    )
    path.write_text(html_out, encoding="utf-8")
    print("wrote", fn, "bytes", path.stat().st_size)

def write_404():
    fn = "404.html"
    title = "Page not found | Snober Law"
    desc = "This line isn’t in service. Return to the Snober Law preview."
    html_out = (
        page_head(title, desc, fn)
        + header(fn)
        + f'<main id="main">{not_found()}</main>'
        + footer()
        + '<script src="script.js" defer></script>\n</body></html>\n'
    )
    (ROOT / fn).write_text(html_out, encoding="utf-8")
    print("wrote 404.html")

def write_meta():
    (ROOT / "styles.css").write_text((GEN / "styles.css").read_text(), encoding="utf-8")
    (ROOT / "script.js").write_text((GEN / "script.js").read_text(), encoding="utf-8")
    FONTS_DST.mkdir(exist_ok=True)
    for f in FONTS_SRC.iterdir():
        if f.suffix == ".woff2":
            shutil.copy2(f, FONTS_DST / f.name)
    pages = [
        "index.html", "practice.html", "attorney.html", "reviews.html", "contact.html"
    ]
    urls = []
    for p in pages:
        loc = D.SITE_CANON if p == "index.html" else D.SITE_CANON + p
        urls.append(f"  <url><loc>{loc}</loc></url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nSitemap: " + D.SITE_CANON + "sitemap.xml\n",
        encoding="utf-8",
    )
    llms = f"""# {D.NAME}

This is a design preview by RGWebD, not the firm’s live website.
Live preview: {D.SITE_CANON}

{D.NAME} is a law office at {D.STREET}, {D.LOCALITY}, {D.REGION} {D.POSTAL} ({D.PLAZA}).
Phone: {D.PHONE_VANITY} ({D.PHONE}). Email: {D.EMAIL}.
Responsible attorney: {D.ATTORNEY_BAR}, Florida Bar No. {D.BAR_NO}, member in good standing, admitted {D.ADMITTED}.
The firm’s original website listed criminal defense and family law.
Google rating as of November 30, 2026: {D.RATING} from {D.REVIEW_COUNT} reviews.
Hours are not listed on Google. Their original website said Andy is available 24 hours a day, 7 days a week.

The Florida Bar roster lists the attorney’s name as Anwar Odeh Snobar. The firm name, his original website, and the Google listing use Snober.

The information on this site is general information, not legal advice. Viewing it does not create an attorney-client relationship.
The hiring of a lawyer is an important decision that should not be based solely upon advertisements.
Past results do not guarantee a similar outcome.
"""
    (ROOT / "llms.txt").write_text(llms, encoding="utf-8")
    print("meta written")

def main():
    write_page(
        "index.html",
        "The Law Offices of Anwar “Andy” O. Snober, P.A. | Jacksonville, Florida",
        "The Law Offices of Anwar “Andy” O. Snober, P.A. is a Jacksonville law office at South Point Office Center. Call (904) 281-ANDY.",
        home(),
    )
    write_page(
        "practice.html",
        "Practice Areas | Snober Law",
        "Practice areas listed by The Law Offices of Anwar “Andy” O. Snober, P.A. in Jacksonville: criminal defense and family law.",
        practice(),
    )
    write_page(
        "attorney.html",
        'Anwar “Andy” O. Snober | Snober Law',
        "Anwar “Andy” O. Snober practices at The Law Offices of Anwar “Andy” O. Snober, P.A. in Jacksonville. The Florida Bar lists Anwar Odeh Snobar, Bar No. 997617.",
        attorney(),
    )
    write_page(
        "reviews.html",
        "Reviews | Snober Law",
        "Client reviews of Anwar O Snober Law Offices in Jacksonville, Florida. 4.9 from 31 Google reviews as of November 30, 2026.",
        reviews(),
    )
    write_page(
        "contact.html",
        "Contact & Fees | Snober Law",
        "Request a consultation with The Law Offices of Anwar “Andy” O. Snober, P.A. at 6817 Southpoint Parkway, Suite 204, Jacksonville. Call (904) 281-ANDY.",
        contact(),
        extra=[faq_ld()],
    )
    write_404()
    write_meta()
    print("build complete")

if __name__ == "__main__":
    main()
