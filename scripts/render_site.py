#!/usr/bin/env python3
"""Render the static Clearflow Septic site. Vercel serves the HTML this writes."""

import html
import json
from pathlib import Path
from PIL import Image

ROOT = Path("/workspace")
PHOTOS = ROOT / "photos"
SITE = "https://www.clearflowseptic.ca"
EMAIL = "Clearflowsepticbc@gmail.com"
PHONE = "778-392-6313"
TEL = "+17783926313"
ASSET_V = "6"
PHONE_SVG = (
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
    '<path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.24 11 11 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 7a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1 11 11 0 0 0 .57 3.6 1 1 0 0 1-.25 1z"/>'
    '</svg>'
)


def dims(stem):
    with Image.open(PHOTOS / f"{stem}.jpg") as im:
        return im.size


def esc(value):
    return html.escape(value, quote=True)


def pic(stem, alt, eager=False):
    w, h = dims(stem)
    attrs = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (
        f'<picture><source type="image/webp" srcset="/photos/{stem}.webp">'
        f'<img src="/photos/{stem}.jpg" width="{w}" height="{h}" alt="{esc(alt)}" {attrs}></picture>'
    )


def hero_pic(alt):
    w, h = dims("pd-finished-1600")
    return (
        '<picture class="hero-photo">'
        '<source type="image/webp" srcset="/photos/pd-finished-800.webp 800w, /photos/pd-finished-1600.webp 1600w" sizes="100vw">'
        f'<img src="/photos/pd-finished-1600.jpg" srcset="/photos/pd-finished-800.jpg 800w, /photos/pd-finished-1600.jpg 1600w" '
        f'sizes="100vw" width="{w}" height="{h}" alt="{esc(alt)}" fetchpriority="high" decoding="async"></picture>'
    )


def figure(stem, alt):
    return f'<figure class="shot">{pic(stem, alt)}</figure>'


def ld(obj):
    raw = json.dumps(obj, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    return f'<script type="application/ld+json">\n{raw}\n</script>'


PLACES = [
    ("Wasa", "City"),
    ("Cranbrook", "City"),
    ("Kimberley", "City"),
    ("Gold Creek", "Place"),
    ("Ta Ta Creek", "Place"),
    ("Skookumchuck", "Place"),
    ("Fort Steele", "Place"),
    ("Wardner", "Place"),
    ("Jaffray", "Place"),
    ("Baynes Lake", "Place"),
    ("Fernie", "City"),
    ("Sparwood", "City"),
    ("Invermere", "City"),
    ("Radium Hot Springs", "City"),
    ("Golden", "City"),
    ("Prince George", "City"),
    ("East Kootenay", "AdministrativeArea"),
    ("Columbia Valley", "AdministrativeArea"),
    ("British Columbia", "AdministrativeArea"),
]


def business():
    return {
        "@context": "https://schema.org",
        "@type": ["HomeAndConstructionBusiness", "LocalBusiness"],
        "@id": f"{SITE}/#business",
        "name": "Clearflow Septic",
        "description": "Based in Wasa, British Columbia, in the East Kootenay. Clearflow Septic travels all across BC for septic installation, repairs, sand mounds, pressure distribution, and municipal utility excavation.",
        "url": f"{SITE}/",
        "telephone": "+1-778-392-6313",
        "email": EMAIL,
        "image": f"{SITE}/og-image.jpg",
        "logo": f"{SITE}/brand/clearflow-logo.png",
        "priceRange": "$$",
        "currenciesAccepted": "CAD",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Wasa",
            "addressRegion": "BC",
            "addressCountry": "CA",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": 49.7817, "longitude": -115.7358},
        "areaServed": [
            {"@type": "State", "name": "British Columbia"},
            {"@type": "AdministrativeArea", "name": "East Kootenay"},
            {"@type": "AdministrativeArea", "name": "Columbia Valley"},
        ] + [
            {"@type": kind, "name": name, "address": {"@type": "PostalAddress", "addressRegion": "BC", "addressCountry": "CA"}}
            for name, kind in PLACES
            if name not in ("British Columbia", "East Kootenay", "Columbia Valley")
        ],
        "knowsAbout": [
            "Septic system installation",
            "Pressure distribution timed dosing",
            "Sand mound septic systems",
            "Gold Creek Pressurized Sand Mound",
            "Engineered Septic System",
            "Septic repair and distribution box locate",
            "Sewer and septic camera inspections",
            "Municipal water and sewer connections",
            "Utility excavation",
        ],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Septic and utility services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Municipal utility excavation, water lines, and sewer tie-ins", "url": f"{SITE}/services/utilities"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "City waterline installation", "url": f"{SITE}/services/utilities#city-waterline"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Septic installation", "url": f"{SITE}/services/installation"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Pressure distribution timed dosing systems", "url": f"{SITE}/services/installation"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Sand mound septic systems", "url": f"{SITE}/services/installation"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Gold Creek Pressurized Sand Mound", "url": f"{SITE}/services/installation#gold-creek"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Engineered Septic System", "url": f"{SITE}/services/installation#engineered-septic"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Septic repair and distribution box locate", "url": f"{SITE}/services/repairs"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Sewer and septic camera inspections", "url": f"{SITE}/services/inspections"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Septic site evaluation", "url": f"{SITE}/services/site-evaluation-design"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Real estate septic assessments", "url": f"{SITE}/services/real-estate-assessments"}},
            ],
        },
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": "+1-778-392-6313",
            "email": EMAIL,
            "contactType": "customer service",
            "areaServed": "BC",
            "availableLanguage": "English",
        },
    }


def service_schema(name, description, path):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": name,
        "serviceType": name,
        "description": description,
        "url": f"{SITE}{path}",
        "provider": {"@id": f"{SITE}/#business"},
        "areaServed": [
            {"@type": "AdministrativeArea", "name": "East Kootenay"},
            {"@type": "State", "name": "British Columbia"},
        ],
    }


def crumbs_schema(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": f"{SITE}{path}"}
            for i, (name, path) in enumerate(items)
        ],
    }


NAV_MAIN = [
    ("/services/installation", "Septic systems"),
    ("/services/repairs", "Septic repairs"),
    ("/services/inspections", "Inspections"),
    ("/services/utilities", "City utilities"),
]
NAV_SERVICES = NAV_MAIN + [
    ("/services/site-evaluation-design", "Site evaluation"),
    ("/services/real-estate-assessments", "Real estate assessments"),
]
NAV_AREAS = [
    ("/locations/cranbrook-septic", "Cranbrook, Kimberley & Wasa", "Gold Creek, Fort Steele, Wardner"),
    ("/locations/fernie-sparwood-septic", "Fernie, Sparwood & Elk Valley", "Jaffray and Baynes Lake"),
    ("/locations/golden-radium-invermere-septic", "Invermere, Radium & Golden", "Columbia Valley"),
]


def nav(current):
    def link(href, label, desc=None):
        current_attr = ' aria-current="page"' if href == current else ""
        inner = esc(label) if not desc else f'{esc(label)}<small>{esc(desc)}</small>'
        return f'<a href="{href}"{current_attr}>{inner}</a>'

    main_links = "\n".join(link(href, label) for href, label in NAV_MAIN)
    return f'''<header>
  <a class="skip" href="#main">Skip to content</a>
  <nav class="nav wrap" aria-label="Main">
    <a class="brand" href="/"><img src="/brand/clearflow-logo.svg" alt="Clearflow Septic" width="158" height="45"></a>
    <div id="nav-menu" class="nav-menu">
      <a class="menu-call" href="tel:{TEL}">Call {PHONE}</a>
      {main_links}
      <a class="btn btn-primary nav-quote" href="#contact">Get a quote</a>
    </div>
    <div class="nav-tools">
      <a class="nav-phone" href="tel:{TEL}">{PHONE_SVG}<span>{PHONE}</span></a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-menu" aria-label="Open menu"><span></span><span></span><span></span></button>
    </div>
  </nav>
</header>'''


def footer():
    services = "\n".join(f'<li><a href="{href}">{esc(label)}</a></li>' for href, label in NAV_SERVICES)
    areas = "\n".join(f'<li><a href="{href}">{esc(label)}</a></li>' for href, label, _ in NAV_AREAS)
    return f'''<footer>
  <div class="wrap foot">
    <div>
      <h2>Clearflow Septic</h2>
      <p>Based in Wasa, BC, in the East Kootenay. We travel all across British Columbia for septic installation, repairs, and utility excavation.</p>
      <p>WorkSafeBC covered. Fully liability insured.</p>
    </div>
    <div>
      <h2>Services</h2>
      <ul>{services}</ul>
    </div>
    <div>
      <h2>Service area</h2>
      <ul>{areas}<li><a href="/projects">Project photos</a></li></ul>
    </div>
    <div>
      <h2>Contact</h2>
      <ul>
        <li><a href="tel:{TEL}">{PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>Wasa, British Columbia</li>
      </ul>
    </div>
  </div>
  <div class="wrap legal">© 2026 Clearflow Septic. Wasa, BC.</div>
</footer>
<div class="dock" role="region" aria-label="Quick contact">
  <a class="dock-call" href="tel:{TEL}"><span>Call</span><small>{PHONE}</small></a>
  <a class="dock-quote" href="#contact">Request quote</a>
</div>'''


def contact_block():
    return f'''<section class="section" id="contact">
  <div class="wrap contact-grid">
    <div>
      <h2>Request a quote</h2>
      <p class="lede">A call or text is the fastest way through. The form lands in the same inbox, and we reply within one business day.</p>
      <div class="contact-line"><strong>Phone / text</strong><a href="tel:{TEL}">{PHONE}</a></div>
      <div class="contact-line"><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div class="contact-line"><strong>Based in</strong><span>Wasa, BC — East Kootenay</span></div>
      <div class="contact-line"><strong>Coverage</strong><span>WorkSafeBC covered. Fully liability insured.</span></div>
    </div>
    <form id="quote-form" action="https://formsubmit.co/{EMAIL}" method="POST">
      <div id="form-status" class="form-status" role="status" aria-live="polite"></div>
      <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
      <input type="hidden" name="_subject" value="Quote request — Clearflow Septic">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_captcha" value="false">
      <input type="hidden" name="_next" value="{SITE}/?sent=1">
      <div class="field-row">
        <div class="field">
          <label for="f-name">Name</label>
          <input id="f-name" name="name" type="text" autocomplete="name" required>
          <div class="hint"></div>
        </div>
        <div class="field">
          <label for="f-phone">Phone</label>
          <input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required>
          <div class="hint"></div>
        </div>
      </div>
      <div class="field">
        <label for="f-email">Email</label>
        <input id="f-email" name="email" type="email" autocomplete="email" required>
        <div class="hint"></div>
      </div>
      <div class="field">
        <label for="f-loc">Property location / nearest town</label>
        <input id="f-loc" name="location" type="text" autocomplete="address-level2" placeholder="e.g. Gold Creek, or 20 minutes south of Golden" required>
        <div class="hint"></div>
      </div>
      <div class="field">
        <label for="f-type">What do you need?</label>
        <select id="f-type" name="service" required>
          <option value="">Choose one</option>
          <option>Municipal utility excavation — water, sewer, or storm</option>
          <option>New septic installation</option>
          <option>Septic repair, roots, or distribution box</option>
          <option>Tank or riser replacement</option>
          <option>Site evaluation and system design</option>
          <option>Real estate septic assessment</option>
          <option>Something else</option>
        </select>
        <div class="hint"></div>
      </div>
      <div class="field">
        <label for="f-msg">Details</label>
        <textarea id="f-msg" name="message" placeholder="Lot, timeline, wells or water nearby, and anything you already know about the system."></textarea>
        <div class="hint"></div>
      </div>
      <button class="btn btn-primary" type="submit" style="width:100%">Request a quote</button>
      <p class="form-note">Or <a href="mailto:{EMAIL}">email {EMAIL}</a> or call <a href="tel:{TEL}">{PHONE}</a>. We use this only to reply to you.</p>
      <noscript><p class="form-note">If the form cannot send, email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE}.</p></noscript>
    </form>
  </div>
</section>'''


def shell(path, title, description, main, schemas, preload=False, robots="index, follow"):
    canonical = SITE + ("/" if path == "/" else path)
    preload_tags = ""
    if preload:
        preload_tags = (
            '<link rel="preload" as="image" href="/photos/pd-finished-800.webp" type="image/webp" media="(max-width: 800px)" fetchpriority="high">\n'
            '<link rel="preload" as="image" href="/photos/pd-finished-1600.webp" type="image/webp" media="(min-width: 801px)" fetchpriority="high">\n'
        )
    schema_html = "\n".join(ld(item) for item in schemas)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="BdYbKnc7-5ZD0wt1tHv2afxEKEdu5Du-A-AxuqxOo6w">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0B3346">
<meta name="geo.region" content="CA-BC">
<meta name="geo.placename" content="Wasa, British Columbia">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_CA">
<meta property="og:site_name" content="Clearflow Septic">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{SITE}/og-image.jpg">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" href="/favicon-192.png">
{preload_tags}{schema_html}
<link rel="stylesheet" href="/css/site.css?v={ASSET_V}">
</head>
<body>
{nav(path)}
<main id="main">
{main}
{contact_block()}
</main>
{footer()}
<dialog id="lightbox" class="lightbox" aria-label="Photo gallery">
  <div class="lb-bar">
    <p class="lb-title"></p>
    <button class="lb-close" type="button">Close</button>
  </div>
  <div class="lb-track" tabindex="0"></div>
  <p class="lb-cap"></p>
  <p class="lb-count" aria-live="polite"></p>
  <div class="lb-dots"></div>
  <button class="lb-prev" type="button" aria-label="Previous photo">‹</button>
  <button class="lb-next" type="button" aria-label="Next photo">›</button>
</dialog>
<script src="/js/site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''


def page_hero(crumbs, kicker, title, lede, quote_label="Request a quote"):
    crumb_html = ' / '.join(
        f'<a href="{href}">{esc(label)}</a>' if href else esc(label) for label, href in crumbs
    )
    return f'''<div class="page-hero"><div class="wrap">
    <p class="crumbs">{crumb_html}</p>
    <h1>{title}</h1>
    <p class="lede">{lede}</p>
    <div class="cta-row"><a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a><a class="btn btn-ghost" href="#contact">{esc(quote_label)}</a></div>
  </div></div>'''


def cross(cards):
    items = "\n".join(
        f'<a href="{href}"><h3>{esc(title)}</h3><p>{esc(text)}</p></a>' for href, title, text in cards
    )
    return f'<div class="cross">{items}</div>'


ALT = {
    "pd-finished-1200": "Finished pressure distribution bed edged with boulders and white inspection ports, snow-capped Rocky Mountains at sunrise",
    "pd-laterals-1200": "Three pressurized PVC distribution laterals with ball valves laid over washed drain rock, Case mini excavator in the background",
    "pd-drain-rock-1200": "Excavated septic disposal bed filled with washed drain rock, rotary laser level and Case mini excavator",
    "pd-sand-grade-1200": "Laser-graded sand bed with a Case CX37C mini excavator and Bosch rotary laser, Rocky Mountains behind",
    "pg-log-home-1200": "Log home in Prince George with backfilled twin septic tanks and four green access risers flush to grade",
    "pg-mound-done-1200": "Completed raised sand mound framed by a forest corridor near Prince George",
    "pg-twin-tanks-1200": "Twin precast concrete tanks with four green risers set in the excavation for a Prince George sand mound",
    "pg-manifold-1200": "Pressurized manifold with ball valves and dual laterals over gravel on a Prince George sand mound, Wacker Neuson loader nearby",
    "pg-laterals-1200": "Long view down raised sand mound laterals with a Hyundai excavator and skid steer",
    "pg-sand-grade-1200": "String-lined, laser-graded flat top of a sand bed with a grade rod and six-foot level",
    "gc-geotextile-1200": "Geotextile fabric and inspection ports on the Gold Creek pressurized sand mound, Bobcat excavator beside the bed",
    "gc-lids-1200": "Tank and pump chamber risers beside a home on the Gold Creek pressurized sand mound",
    "gc-gravel-1200": "Drain rock bed on the Gold Creek pressurized sand mound with a rotary laser and Bobcat excavator",
    "gc-fence-1200": "Gold Creek pressurized sand mound along a fence line, Bobcat excavator at the far end",
    "repair-riser-dig-1200": "Wasa Lake D-box repair: mini excavator beside a green septic riser lid and access cover",
    "repair-roots-1200": "Wasa Lake D-box repair: tree roots packed through a concrete septic chamber",
    "repair-wood-box-1200": "Exposed septic access chamber with a wooden riser frame and concrete lid",
    "repair-cracked-pipe-1200": "Wasa Lake D-box repair: cracked four-inch PVC sanitary pipe with tree roots through the break",
    "repair-grade-1200": "Residential yard backfilled and graded after a septic repair, equipment still on site",
    "repair-riser-upgrade-1200": "Rotted wooden septic access box beside a new green poly riser ready to replace it",
    "repair-new-tank-1200": "New ribbed poly septic tank in a clean excavation, fitted with green risers and PVC inlet and outlet piping",
    "util-sewer-trench-1200": "Deep residential city sewer trench in snow with a Case CX37C mini excavator",
    "util-sewer-cleanout-1200": "Backfilled city sewer hookup with a new white PVC cleanout beside the porch and a Case CX37C grading the yard",
    "util-sewer-grade-1200": "Residential yard graded smooth after a city sewer tie-in",
    "util-waterline-trench-1200": "Deep city waterline trench excavated to a house foundation in British Columbia",
    "util-waterline-grade-1200": "Backfilled and graded city waterline beside a house and sidewalk in British Columbia",
    "inspect-camera-1200": "Sewer inspection camera and pipe locator beside an open septic access hatch at a British Columbia lakefront property",
    "inspect-monitor-1200": "Sewer camera monitor showing the inside of a septic pipe in British Columbia",
    "ess-geotextile-1200": "Stepped engineered septic modules wrapped in geotextile on a sand bed beside a lakeside road",
    "ess-modules-1200": "Laser-leveled engineered septic modules with white inspection pipes set in sand on a sloped lot",
    "ess-manifold-1200": "Pressurized distribution manifold feeding engineered septic modules on a sand bed",
    "ess-tank-bed-1200": "Septic tank lids set in sand bedding with a Case CX37C excavator beside the excavation",
    "ess-risers-1200": "Case CX37C mini excavator beside green septic tank lids and white riser pipes",
    "ess-excavator-1200": "Graded septic field with green tank lids, white risers, and a Case excavator by the road",
    "ess-chalet-1200": "Graded slope and gravel drive beside a wood chalet after an engineered septic install",
}


# Append a photo stem when new utility photos are added. Visible captions stay off.
SEWER_SHOTS = [
    ("util-sewer-trench-1200", ""),
    ("util-sewer-cleanout-1200", ""),
    ("util-sewer-grade-1200", ""),
]
WATERLINE_SHOTS = [
    ("util-waterline-trench-1200", ""),
    ("util-waterline-grade-1200", ""),
]
UTILITY_SHOTS = SEWER_SHOTS + WATERLINE_SHOTS
PD_SHOTS = [
    ("pd-finished-1200", ""),
    ("pd-laterals-1200", ""),
    ("pd-drain-rock-1200", ""),
    ("pd-sand-grade-1200", ""),
]
PG_SHOTS = [
    ("pg-mound-done-1200", ""),
    ("pg-log-home-1200", ""),
    ("pg-twin-tanks-1200", ""),
    ("pg-manifold-1200", ""),
    ("pg-laterals-1200", ""),
    ("pg-sand-grade-1200", ""),
]
GC_SHOTS = [
    ("gc-geotextile-1200", ""),
    ("gc-lids-1200", ""),
    ("gc-gravel-1200", ""),
    ("gc-fence-1200", ""),
]
ESS_SHOTS = [
    ("ess-geotextile-1200", ""),
    ("ess-modules-1200", ""),
    ("ess-manifold-1200", ""),
    ("ess-tank-bed-1200", ""),
    ("ess-risers-1200", ""),
    ("ess-excavator-1200", ""),
    ("ess-chalet-1200", ""),
]
INSPECT_SHOTS = [
    ("inspect-camera-1200", ""),
    ("inspect-monitor-1200", ""),
]
WASA_LAKE_SHOTS = [
    ("repair-riser-dig-1200", ""),
    ("repair-roots-1200", ""),
    ("repair-cracked-pipe-1200", ""),
]
REPAIR_SHOTS = [
    ("repair-riser-upgrade-1200", ""),
    ("repair-wood-box-1200", ""),
    ("repair-grade-1200", ""),
]


def slides_json(shots):
    payload = [
        {"src": f"/photos/{stem}.jpg", "alt": ALT[stem], "cap": ""}
        for stem, _cap in shots
    ]
    return esc(json.dumps(payload))


def cover(anchor, title, note, shots):
    stem, _cap = shots[0]
    count = len(shots)
    count_label = "1 photo" if count == 1 else f"{count} photos"
    note_html = f'<p class="note">{esc(note)}</p>' if note else ""
    return (
        f'<article class="cover" id="{anchor}">'
        f'<h2>{esc(title)}</h2>'
        f'{note_html}'
        f'<button class="cover-open" type="button" data-title="{esc(title)}" data-slides="{slides_json(shots)}" '
        f'aria-label="Open {esc(title)}, {count_label}">'
        f'{pic(stem, ALT[stem])}'
        f'<span class="count">{count_label}</span>'
        f'</button>'
        f'</article>'
    )


def cover_grid(projects):
    return '<div class="cover-grid">' + "".join(cover(*item) for item in projects) + "</div>"


def home():
    hero_alt = "Finished pressure distribution bed with boulder border and inspection ports, snow-capped Rocky Mountains at sunrise"
    towns = [
        ("/locations/cranbrook-septic", "Wasa"),
        ("/locations/cranbrook-septic", "Cranbrook"),
        ("/locations/cranbrook-septic", "Kimberley"),
        ("/locations/cranbrook-septic", "Gold Creek"),
        ("/locations/cranbrook-septic", "Ta Ta Creek"),
        ("/locations/cranbrook-septic", "Skookumchuck"),
        ("/locations/cranbrook-septic", "Fort Steele"),
        ("/locations/cranbrook-septic", "Wardner"),
        ("/locations/fernie-sparwood-septic", "Jaffray"),
        ("/locations/fernie-sparwood-septic", "Baynes Lake"),
        ("/locations/fernie-sparwood-septic", "Fernie"),
        ("/locations/fernie-sparwood-septic", "Sparwood"),
        ("/locations/golden-radium-invermere-septic", "Invermere"),
        ("/locations/golden-radium-invermere-septic", "Radium"),
        ("/locations/golden-radium-invermere-septic", "Golden"),
    ]
    town_html = "\n".join(f'<a href="{href}">{esc(name)}</a>' for href, name in towns)
    body = f'''<section class="hero">
  {hero_pic(hero_alt)}
  <div class="wrap hero-copy">
    <h1>Septic installation and repair in the East Kootenay</h1>
    <p class="lede">Based in Wasa, in the East Kootenay. Septic installation, D-box repair, sand mounds, and water and sewer excavation. We travel all across British Columbia.</p>
    <p class="trust-line">WorkSafeBC covered. Fully liability insured.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a>
      <a class="btn btn-ghost" href="#contact">Get a quote</a>
    </div>
    <p class="hero-note"><a href="/services/repairs">Sewage backup? Start with a D-box locate.</a></p>
  </div>
</section>
<section class="section" id="services">
  <div class="wrap">
    <h2>What we do</h2>
    <div class="svc-grid home-cards">
      <a class="svc" href="/services/installation">
        <div class="media">{pic("pd-laterals-1200", ALT["pd-laterals-1200"])}</div>
        <div class="svc-body"><h3>Septic systems</h3><p>Installations, pressure distribution, and sand mounds.</p></div>
      </a>
      <a class="svc" href="/services/repairs">
        <div class="media">{pic("repair-riser-upgrade-1200", ALT["repair-riser-upgrade-1200"])}</div>
        <div class="svc-body"><h3>Septic repairs</h3><p>D-box repairs, backups, and riser upgrades.</p></div>
      </a>
      <a class="svc" href="/services/inspections">
        <div class="media">{pic("inspect-camera-1200", ALT["inspect-camera-1200"])}</div>
        <div class="svc-body"><h3>Septic inspections</h3><p>Sewer and septic camera inspections and pipe locating.</p></div>
      </a>
      <a class="svc" href="/services/utilities">
        <div class="media">{pic("util-sewer-trench-1200", ALT["util-sewer-trench-1200"])}</div>
        <div class="svc-body"><h3>City utilities</h3><p>City sewer hookups, waterlines, and utility excavation.</p></div>
      </a>
    </div>
  </div>
</section>
<section class="section" id="coverage">
  <div class="wrap">
    <div class="section-head">
      <h2>Based in Wasa. We travel all across BC.</h2>
      <p class="lede">Home ground is the East Kootenay: Cranbrook, Kimberley, the communities between them, the Elk Valley, and the Columbia Valley. The same crew travels anywhere in British Columbia. The Prince George sand mound is one of those jobs.</p>
    </div>
    <div class="towns">{town_html}<span>Prince George, by project</span></div>
    <div class="area-grid">
      <a class="area-card" href="/locations/cranbrook-septic"><h3>Cranbrook, Kimberley &amp; Wasa</h3><p>Gold Creek, Ta Ta Creek, Skookumchuck, Fort Steele, and Wardner.</p></a>
      <a class="area-card" href="/locations/fernie-sparwood-septic"><h3>Fernie &amp; Sparwood</h3><p>Elk Valley acreages, plus Jaffray and Baynes Lake.</p></a>
      <a class="area-card" href="/locations/golden-radium-invermere-septic"><h3>Invermere, Radium &amp; Golden</h3><p>Columbia Valley lake and river property, and the highway towns between.</p></a>
    </div>
  </div>
</section>
<section class="section" id="about" style="background:#fff">
  <div class="wrap">
    <h2>Clearflow Septic, Wasa</h2>
    <p class="lede">You talk to the owner, and the owner is on site. We are based in Wasa and travel all across British Columbia. WorkSafeBC covered. Fully liability insured. You get a price before the digging starts.</p>
  </div>
</section>'''
    return body


def utilities_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Utilities", "")],
        "City & municipal utilities",
        "Water, sewer, and storm tie-ins in the East Kootenay",
        "Water lines, sanitary sewers, and storm connections. Based in Wasa. We travel all across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap">
  <p>Water lines, sewer tie-ins, and storm trenches for homes and commercial sites. Based in Wasa. We travel all across British Columbia.</p>
  <ul>
    <li>Water lines</li>
    <li>Sanitary and storm sewer tie-ins</li>
    <li>Municipal utility trenching</li>
  </ul>
  <p>WorkSafeBC covered. Fully liability insured. Lines are located before we dig.</p>
  {cover_grid([
    ("city-sewer", "City Sewer Hookup", "", SEWER_SHOTS),
    ("city-waterline", "City Waterline", "", WATERLINE_SHOTS),
  ])}
</div></section>'''


def installation_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Installation", "")],
        "Septic installation",
        "Septic installation in the East Kootenay",
        "Conventional fields, pressure distribution, sand mounds, and engineered systems. Based in Wasa. We travel all across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap">
  {cover_grid([
    ("pressure-distribution", "Pressure Distribution Timed Dosing", "Effluent is dosed evenly across the field.", PD_SHOTS),
    ("prince-george", "Prince George Sand Mound", "High water table and well and waterbody setbacks.", PG_SHOTS),
    ("gold-creek", "Gold Creek Pressurized Sand Mound", "", GC_SHOTS),
    ("engineered-septic", "Engineered Septic System", "", ESS_SHOTS),
  ])}
</div></section>'''


def repairs_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Repairs", "")],
        "Septic repairs & D-box locate",
        "Septic repair and D-box locate in the East Kootenay",
        "A backup does not automatically mean a new system. Often it is a buried, clogged, or root-choked distribution box. Based in Wasa. We travel all across British Columbia.",
        quote_label="Request a diagnostic locate",
    )
    return f'''{hero}
<section class="section" id="signs"><div class="wrap">
  <p>A backup does not automatically mean a new system. Often it is a clogged buried D-box restricting effluent flow. A targeted repair can save a full replacement.</p>
  <ul>
    <li>Locate the buried box</li>
    <li>Clear roots or replace cracked 4-inch pipe</li>
    <li>Upgrade the riser so it can be serviced</li>
  </ul>
  <div class="cta-row">
    <a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a>
    <a class="btn btn-line" href="#contact">Request a diagnostic locate</a>
  </div>
  {cover_grid([
    ("wasa-lake", "Wasa Lake D-Box Repair", "", WASA_LAKE_SHOTS),
    ("riser-upgrades", "Riser Upgrades", "", REPAIR_SHOTS),
  ])}
  <p class="note"><a href="/services/inspections">Sewer camera inspections</a> when the line needs to be seen before anyone digs. If the field will not take effluent with the box open, we say so.</p>
</div></section>'''


def inspections_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Inspections", "")],
        "Inspections",
        "Sewer and septic camera inspections in the East Kootenay",
        "Camera inspections and pipe locating. Find the problem before anyone guesses. Based in Wasa. We travel all across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap">
  <p>We camera sewer and septic lines and locate the pipe. Useful before a dig, a backup, or a real estate deal.</p>
  <ul>
    <li>Sewer and septic camera inspections</li>
    <li>Pipe locating</li>
    <li>Backup diagnosis</li>
  </ul>
  {cover_grid([
    ("sewer-inspections", "Sewer & Septic Camera Inspections", "Camera and pipe locator.", INSPECT_SHOTS),
  ])}
  <p class="note"><a href="/services/repairs">D-box repairs</a> if the camera shows a restriction.</p>
</div></section>'''


def design_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Site evaluation", "")],
        "Site evaluation & design",
        "Septic site evaluation in the East Kootenay",
        "Test pits, setbacks, and a system that fits the lot. Based in Wasa. We travel all across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>What we look at</h2>
  <ul>
    <li>Soil in test pits — depth, texture, and where the groundwater sits</li>
    <li>Setbacks to wells, water bodies, buildings, and property lines</li>
    <li>Slope and a place the machine can actually work</li>
    <li>The house, the shop, and how many people the system has to serve</li>
    <li>What is already in the ground, if this is a replacement</li>
  </ul>
  <p>Conventional field, pressure distribution, or a sand mound. See the <a href="/services/installation">system photos</a>. A repair starts with a <a href="/services/repairs">D-box locate</a>.</p>
</div>
<div class="wrap" style="margin-top:28px">{cross([
    ("/services/installation", "Installation", "The same crew comes back to build the system."),
    ("/services/utilities", "Utility excavation", "If the lot is tying into city water or sewer instead."),
    ("/projects", "Project photos", "Pressure beds and sand mounds we have already built."),
])}</div>
</section>'''


def realestate_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Real estate", "")],
        "Real estate assessments",
        "Real estate septic assessments in the East Kootenay",
        "Written notes and a repair-or-replace quote for rural sales. Based in Wasa. We travel all across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>Who asks for this</h2>
  <p>Realtors, buyers, and sellers on acreages from Cranbrook to Golden. The lender, the lawyer, or the other side wants something on paper, and the subject date is not going to move itself. A phone description of “it percs, I think” is not that document.</p>
  <h2>What you get</h2>
  <ul>
    <li>A site visit booked around the subject date when we can make it</li>
    <li>A look at the tank, the lids and risers, and obvious signs of backup or a wet field</li>
    <li>A distribution box locate when finding it is what the deal turns on</li>
    <li>Photos</li>
    <li>Written notes: what we could see, repair versus replace, and a quote with a timeline</li>
  </ul>
  <p>This is a contractor’s assessment of the system on that day. It is the notes and the number both sides can read. It is not a promise that a lender will accept it in place of whatever else their file asks for. If the visit shows the field is finished, we say so, and we can price the replacement.</p>
  <p>Call with the subject-removal date first. If we cannot make it in time, we will say so.</p>
  <div style="margin-top:22px">{figure("pg-log-home-1200", ALT["pg-log-home-1200"])}</div>
  <div style="margin-top:18px">{figure("repair-riser-upgrade-1200", ALT["repair-riser-upgrade-1200"])}</div>
</div>
<div class="wrap" style="margin-top:28px">{cross([
    ("/services/repairs", "Repairs", "If the assessment turns into a d-box, pipe, or tank job."),
    ("/services/installation", "Replacement", "If the field itself has to be rebuilt."),
    ("/faq", "Common questions", "Cost, pump-outs, and what filing looks like in BC."),
])}</div>
</section>'''


def projects_page():
    hero = page_hero(
        [("Home", "/"), ("Projects", "")],
        "Our work",
        "Septic job photos from the East Kootenay",
        "Pressure distribution, sand mounds, an engineered septic system, and D-box repairs.",
    )
    return f'''{hero}
<section class="section"><div class="wrap">
  {cover_grid([
    ("city-sewer", "City Sewer Hookup", "", SEWER_SHOTS),
    ("city-waterline", "City Waterline", "", WATERLINE_SHOTS),
    ("pressure-distribution", "Pressure Distribution Timed Dosing", "", PD_SHOTS),
    ("prince-george", "Prince George Sand Mound", "High water table and well and waterbody setbacks.", PG_SHOTS),
    ("gold-creek", "Gold Creek Pressurized Sand Mound", "", GC_SHOTS),
    ("engineered-septic", "Engineered Septic System", "", ESS_SHOTS),
    ("sewer-inspections", "Sewer & Septic Camera Inspections", "", INSPECT_SHOTS),
    ("wasa-lake", "Wasa Lake D-Box Repair", "", WASA_LAKE_SHOTS),
    ("riser-upgrades", "Riser Upgrades", "", REPAIR_SHOTS),
  ])}
</div></section>'''


def cranbrook_page():
    hero = page_hero(
        [("Home", "/"), ("Service area", "/#coverage"), ("Cranbrook & Kimberley", "")],
        "East Kootenay",
        "Septic and utility excavation in Cranbrook, Kimberley, and Wasa",
        "Home base is Wasa, between Cranbrook and Kimberley. Gold Creek, Ta Ta Creek, Skookumchuck, Fort Steele, and Wardner are the same run.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>The ground around Wasa</h2>
  <p>Based in Wasa. Cranbrook, Kimberley, Gold Creek, Ta Ta Creek, Skookumchuck, Fort Steele, and Wardner. We also travel all across British Columbia. See the <a href="/services/installation#gold-creek">Gold Creek Pressurized Sand Mound</a>.</p>
  <h2>In town: water, sewer, and storm</h2>
  <p>Cranbrook and Kimberley lots that are on municipal services do not need a septic field. They need a trench. We excavate water lines, sanitary sewer tie-ins, storm connections, and other service trenching for houses and commercial sites, then backfill so the yard or the boulevard can be finished. See <a href="/services/utilities">city and municipal utilities</a>.</p>
  <h2>What we do on this run</h2>
  <ul>
    <li><a href="/services/installation">Septic installation</a> — conventional, timed-dose pressure distribution, and sand mounds</li>
    <li><a href="/services/repairs">Repairs</a> — d-box locate, roots, pipe, risers, tank replacement</li>
    <li><a href="/services/site-evaluation-design">Site evaluation</a> before anyone prices the wrong system</li>
    <li><a href="/services/real-estate-assessments">Real estate assessments</a> when a rural sale is on the clock</li>
    <li><a href="/services/utilities">Utility excavation</a> where the city services are at the lot</li>
  </ul>
  <p>Based in Wasa. We travel all across British Columbia. WorkSafeBC covered. Fully liability insured. Call <a href="tel:{TEL}">{PHONE}</a>.</p>
  <div style="margin-top:22px">{figure("gc-fence-1200", ALT["gc-fence-1200"])}</div>
</div>
<div class="wrap" style="margin-top:28px">{cross([
    ("/locations/fernie-sparwood-septic", "Fernie & Sparwood", "Elk Valley, Jaffray, and Baynes Lake."),
    ("/locations/golden-radium-invermere-septic", "Columbia Valley", "Invermere, Radium, and Golden."),
    ("/projects", "Project photos", "Including the Gold Creek mound."),
])}</div>
</section>'''


def fernie_page():
    hero = page_hero(
        [("Home", "/"), ("Service area", "/#coverage"), ("Fernie & Sparwood", "")],
        "Elk Valley",
        "Septic and utility excavation in Fernie, Sparwood, Jaffray, and Baynes Lake",
        "The Elk Valley is part of the regular service area from our base in Wasa — mountain lots, valley homes, and the rural ground out to Jaffray and Baynes Lake.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>Elk Valley lots</h2>
  <p>Fernie, Sparwood, Jaffray, and Baynes Lake. In-town lots need <a href="/services/utilities">water and sewer trenches</a>. Acreages need <a href="/services/installation">septic systems</a> or a <a href="/services/repairs">D-box repair</a>.</p>
  <h2>What changes the design here</h2>
  <ul>
    <li>Slope and where the field can sit without concentrating effluent at the low end</li>
    <li>Setbacks to creeks, the Elk River, and wells</li>
    <li>Shallow soils and seasonal water that push a system into pressure distribution or a mound</li>
    <li>Winter access for tanks, sand, and rock</li>
  </ul>
  <p>Based in Wasa. Fernie and Sparwood are part of the regular East Kootenay run, and we travel all across British Columbia. WorkSafeBC covered. Fully liability insured.</p>
  <div style="margin-top:22px">{figure("pd-finished-1200", ALT["pd-finished-1200"])}</div>
</div>
<div class="wrap" style="margin-top:28px">{cross([
    ("/locations/cranbrook-septic", "Cranbrook & Wasa", "Home base, Gold Creek, and Kimberley."),
    ("/services/installation", "Installation", "Fields, pressure systems, and mounds."),
    ("/services/utilities", "Utility trenches", "Water, sewer, and storm connections in town."),
])}</div>
</section>'''


def columbia_page():
    hero = page_hero(
        [("Home", "/"), ("Service area", "/#coverage"), ("Columbia Valley", "")],
        "Columbia Valley",
        "Septic and utility excavation in Invermere, Radium, and Golden",
        "Lake and river property from Invermere and Radium Hot Springs through to Golden, including the rural lots and highway communities between.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>Wells, lakes, and setbacks</h2>
  <p>Invermere, Radium, Golden, Windermere, Fairmont, and Canal Flats. Wells and water bodies decide the system: conventional field, pressure distribution, or a sand mound.</p>
  <h2>Sales, shops, and town services</h2>
  <p>A lot of Columbia Valley calls start as a sale. <a href="/services/real-estate-assessments">Real estate assessments</a> are written notes, photos, and a repair-or-replace quote while subjects are still open. If the town has water or sewer at the lot — Invermere, Radium, Golden — <a href="/services/utilities">utility excavation</a> covers the service trench. Rural repairs, including distribution box locates and tank replacement, are on the <a href="/services/repairs">repairs page</a>.</p>
  <p>Based in Wasa. We travel all across British Columbia, including the Columbia Valley. WorkSafeBC covered. Fully liability insured. Call <a href="tel:{TEL}">{PHONE}</a>.</p>
  <div style="margin-top:22px">{figure("pg-mound-done-1200", ALT["pg-mound-done-1200"])}</div>
</div>
<div class="wrap" style="margin-top:28px">{cross([
    ("/services/site-evaluation-design", "Site evaluation", "Setbacks and water table before a price."),
    ("/services/real-estate-assessments", "Assessments", "For realtors and rural subjects."),
    ("/locations/cranbrook-septic", "East Kootenay home base", "Wasa, Cranbrook, Kimberley, Gold Creek."),
])}</div>
</section>'''


FAQS = [
    (
        "How much does a septic system cost?",
        "It depends on the system, the soil, the setbacks, and access. A gravity field on an easy lot costs less than a pressure distribution system or a sand mound that needs imported sand, pumps, and a control panel. We do not publish a single number that would be wrong for your ground. You get a firm quote after a site visit, before any digging starts.",
    ),
    (
        "How long does a septic system last?",
        "A conventional system that was built for the soil and then pumped on a sane schedule commonly lasts 20 to 30 years or more. Pumps, floats, and panels on a dosed system are wear items. They get serviced or replaced long before the field itself is finished. Roots, a buried distribution box, and a tank that was never given a riser shorten that life more often than the soil does.",
    ),
    (
        "What are the signs a septic system is failing?",
        "Slow drains in more than one fixture, sewage odour near the tank or the field, standing effluent or unusually green grass over the field, gurgling, or an alarm on a pump system. Sewage backing into the house means call now. A single slow sink is often just a drain, not a field.",
    ),
    (
        "Do you locate distribution boxes and clear roots?",
        "Yes. A backup is often a buried, clogged, root-choked, or shifted distribution box, not a dead field. We locate the box and check whether the restriction is there, at a tank baffle, or in a cracked four-inch line. The repair can be a cleaning, a new box, new pipe, and a watertight riser so it can be serviced later. That often saves the existing field and is tens of thousands of dollars less than a full replacement. If the field itself is finished, we say so.",
    ),
    (
        "Do you camera inspect sewer and septic lines?",
        "Yes. We run a sewer camera and locate the pipe so a backup is diagnosed before anyone digs. Based in Wasa, in the East Kootenay, and we travel all across British Columbia.",
    ),
    (
        "Do you install sand mounds and pressure distribution systems?",
        "Yes. Pressure distribution with timed dosing when the field needs an even, metered dose. Raised sand mounds when the water table is high or the setbacks to a well or a waterbody will not fit a conventional trench. Both are on the projects page, including a Gold Creek mound and a Prince George mound.",
    ),
    (
        "Do you dig municipal water and sewer lines?",
        "Yes. Water service lines, sanitary sewer tie-ins, storm sewer connections, and other residential and commercial utility trenching are a core service, alongside septic. We work in the serviced towns in our area, including Cranbrook, Kimberley, Fernie, Sparwood, Invermere, and Golden. Buried utilities are located before we dig.",
    ),
    (
        "Does septic work in BC need a health authority filing?",
        "A new system, a replacement, or a repair that changes how the system works is filed with the regional health authority under the Sewerage System Regulation. In the East Kootenay that is Interior Health. Projects farther north, including Prince George, go through Northern Health. The regulation requires an Authorized Person to design and file the system. We scope the lot, build to the filed design, and keep photos and as-built notes of what was installed.",
    ),
    (
        "Can I install my own septic system?",
        "Not as a fully owner-built system. Under BC’s Sewerage System Regulation, design and filing are done by an Authorized Person. A homeowner can do some of the physical work on certain systems only under that person’s supervision. If you want the excavation and install handled, call us. If you already have an approved design, tell us and we can price the build.",
    ),
    (
        "How often should a septic tank be pumped?",
        "A common interval for an average house is every three to five years. Tank size, how many people live there, and a garbage disposal all move that number. If the lids are buried, the tank does not get pumped. Bringing risers to grade is often the first useful repair.",
    ),
    (
        "What do I get after an installation?",
        "On a dosed system we check that the dose, the alarm, and the pump cycle match what the system was built to do. Every job leaves you with photos and as-built notes of the tanks, the piping, and the field. Health-authority paperwork follows the filing for that project.",
    ),
    (
        "Where are you based, and where do you work?",
        "We are based in Wasa, in the East Kootenay. Day to day that means Cranbrook, Kimberley, Gold Creek, Ta Ta Creek, Skookumchuck, Fort Steele, Wardner, Jaffray, Baynes Lake, Fernie, Sparwood, Invermere, Radium, and Golden. We also travel all across British Columbia for septic installation, repairs, and utility excavation. A sand mound in Prince George is one of those jobs.",
    ),
    (
        "Are you insured?",
        "Yes. Clearflow Septic is WorkSafeBC covered and fully liability insured. Ask and we will send the certificate. We do not advertise other trade certifications on this site.",
    ),
]


def faq_page():
    hero = page_hero(
        [("Home", "/"), ("FAQ", "")],
        "FAQ",
        "Straight answers on septic systems and utility work",
        "Cost, mounds, distribution boxes, municipal tie-ins, filings, and insurance. If your question is really about your lot, call.",
    )
    details = "\n".join(
        f'<details class="faq-item"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQS
    )
    return f'''{hero}
<section class="section"><div class="wrap faq">{details}</div>
<div class="wrap" style="margin-top:28px">{cross([
    ("/services/utilities", "Utilities", "Water, sewer, and storm trenches."),
    ("/services/repairs", "Repairs", "D-box locate, roots, risers, and tanks."),
    ("/services/real-estate-assessments", "Real estate", "Notes and a quote before subjects come off."),
])}</div>
</section>'''


def faq_schema():
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in FAQS
        ],
    }


def not_found():
    main = f'''<div class="page-hero"><div class="wrap">
    <p>404</p>
    <h1>That page is not on this site.</h1>
    <p class="lede">The link may be old. The work is still the same — septic systems and utility excavation out of Wasa.</p>
    <div class="cta-row"><a class="btn btn-primary" href="/">Back to the homepage</a><a class="btn btn-ghost" href="tel:{TEL}">Call {PHONE}</a></div>
  </div></div>'''
    return shell(
        "/404",
        "Page not found | Clearflow Septic",
        "That page is not on the Clearflow Septic site. Call 778-392-6313 or go back to the homepage.",
        main,
        [],
        robots="noindex, follow",
    )


PAGES = []


def add(path, filename, title, description, body, extra_schema=None, preload=False):
    schemas = [business()]
    if extra_schema:
        schemas.extend(extra_schema)
    html_out = shell(path, title, description, body, schemas, preload=preload)
    PAGES.append((path, filename, title, html_out))


def main():
    add(
        "/",
        "index.html",
        "Septic Installation & Repair in the East Kootenay | Clearflow Septic",
        "Based in Wasa, East Kootenay. Septic installation, D-box repair, sand mounds, and utility excavation. We travel all across British Columbia. 778-392-6313.",
        home(),
        preload=True,
    )
    add(
        "/services/utilities",
        "services/utilities.html",
        "Water & Sewer Tie-Ins in Cranbrook & Kimberley | Clearflow Septic",
        "Municipal utility excavation for water lines, sanitary sewers, and storm tie-ins in Cranbrook, Kimberley, Fernie, Sparwood, Invermere, and Golden. Call 778-392-6313.",
        utilities_page(),
        [service_schema("City and municipal utility excavation", "Water lines, sanitary and storm sewer tie-ins, municipal trenching, and residential or commercial service connections.", "/services/utilities"),
         crumbs_schema([("Home", "/"), ("Utility excavation", "/services/utilities")])],
    )
    add(
        "/services/installation",
        "services/installation.html",
        "Septic Installation & Sand Mounds in the East Kootenay | Clearflow Septic",
        "Septic installation in Wasa, Cranbrook, Kimberley, Fernie, and the Columbia Valley. Conventional fields, pressure distribution, and sand mounds. Call 778-392-6313.",
        installation_page(),
        [service_schema("Septic system installation", "Conventional fields, pressure distribution timed dosing, and sand mound installation.", "/services/installation"),
         crumbs_schema([("Home", "/"), ("Septic installation", "/services/installation")])],
    )
    add(
        "/services/repairs",
        "services/repairs.html",
        "Septic Repair & D-Box Locate in the East Kootenay | Clearflow Septic",
        "Septic repair and Wasa Lake D-box locate in Cranbrook, Kimberley, Fernie, Invermere, and Golden. A backup is often a clogged D-box, not a new field. Call 778-392-6313.",
        repairs_page(),
        [service_schema("Septic repairs and Wasa Lake D-box locate", "Wasa Lake D-box repair plus distribution box locate, root clearing, cracked 4-inch pipe replacement, and riser upgrades across the East Kootenay.", "/services/repairs"),
         crumbs_schema([("Home", "/"), ("Septic repairs", "/services/repairs")])],
    )
    add(
        "/services/site-evaluation-design",
        "services/site-evaluation-design.html",
        "Septic Site Evaluation in Cranbrook & the East Kootenay | Clearflow Septic",
        "Septic site evaluation for conventional fields, pressure distribution, and sand mounds around Wasa, Cranbrook, Kimberley, Fernie, and Invermere. Call 778-392-6313.",
        design_page(),
        [service_schema("Septic site evaluation and system design", "Site evaluation, setback review, and system-type selection for East Kootenay properties.", "/services/site-evaluation-design"),
         crumbs_schema([("Home", "/"), ("Site evaluation and design", "/services/site-evaluation-design")])],
    )
    add(
        "/services/inspections",
        "services/inspections.html",
        "Sewer & Septic Camera Inspections in the East Kootenay | Clearflow Septic",
        "Sewer and septic camera inspections and pipe locating in Wasa, Cranbrook, Kimberley, and across British Columbia. Call 778-392-6313.",
        inspections_page(),
        [service_schema("Sewer and septic camera inspections", "Camera inspections and pipe locating for sewer and septic lines across the East Kootenay and British Columbia.", "/services/inspections"),
         crumbs_schema([("Home", "/"), ("Sewer and septic inspections", "/services/inspections")])],
    )
    add(
        "/services/real-estate-assessments",
        "services/real-estate-assessments.html",
        "Real Estate Septic Assessments in the East Kootenay | Clearflow Septic",
        "Real estate septic assessments for rural sales in Cranbrook, Kimberley, Fernie, Invermere, Radium, and Golden. Repair-or-replace notes. Call 778-392-6313.",
        realestate_page(),
        [service_schema("Real estate septic assessments", "On-site septic assessments with photos and a written repair-or-replace quote for rural property sales.", "/services/real-estate-assessments"),
         crumbs_schema([("Home", "/"), ("Real estate septic assessments", "/services/real-estate-assessments")])],
    )
    add(
        "/projects",
        "projects.html",
        "Septic Job Photos | Clearflow Septic, Wasa BC",
        "Photos of pressure distribution systems, Gold Creek and Prince George sand mounds, and D-box repairs by Clearflow Septic in the East Kootenay.",
        projects_page(),
        [crumbs_schema([("Home", "/"), ("Projects", "/projects")])],
    )
    add(
        "/locations/cranbrook-septic",
        "locations/cranbrook-septic.html",
        "Septic & Utility Excavation in Cranbrook, Kimberley & Wasa | Clearflow Septic",
        "Septic installation, repairs, and municipal utility excavation for Cranbrook, Kimberley, Wasa, Gold Creek, Ta Ta Creek, Skookumchuck, Fort Steele, and Wardner. Call 778-392-6313.",
        cranbrook_page(),
        [crumbs_schema([("Home", "/"), ("Cranbrook, Kimberley and Wasa", "/locations/cranbrook-septic")])],
    )
    add(
        "/locations/fernie-sparwood-septic",
        "locations/fernie-sparwood-septic.html",
        "Septic & Utility Excavation in Fernie, Sparwood & Jaffray | Clearflow Septic",
        "Septic systems and water, sewer, and storm trenching for Fernie, Sparwood, Jaffray, and Baynes Lake. Based in Wasa. Call 778-392-6313.",
        fernie_page(),
        [crumbs_schema([("Home", "/"), ("Fernie and Sparwood", "/locations/fernie-sparwood-septic")])],
    )
    add(
        "/locations/golden-radium-invermere-septic",
        "locations/golden-radium-invermere-septic.html",
        "Septic & Utility Excavation in Invermere, Radium & Golden | Clearflow Septic",
        "Septic installation, repairs, assessments, and utility excavation for Invermere, Radium Hot Springs, Golden, and the Columbia Valley. Call 778-392-6313.",
        columbia_page(),
        [crumbs_schema([("Home", "/"), ("Invermere, Radium and Golden", "/locations/golden-radium-invermere-septic")])],
    )
    add(
        "/faq",
        "faq.html",
        "Septic Repair, Installation & Tie-In FAQ | Clearflow Septic",
        "FAQ on septic repair, D-box locates, sand mounds, pressure distribution, and water and sewer tie-ins in the East Kootenay. Clearflow Septic, Wasa. 778-392-6313.",
        faq_page(),
        [faq_schema(), crumbs_schema([("Home", "/"), ("FAQ", "/faq")])],
    )

    for path, filename, title, html_out in PAGES:
        dest = ROOT / filename
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html_out, encoding="utf-8")
        print("wrote", filename)

    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    print("wrote 404.html")

    urls = ["/", "/services/utilities", "/services/installation", "/services/repairs", "/services/inspections",
            "/services/site-evaluation-design", "/services/real-estate-assessments",
            "/projects", "/locations/cranbrook-septic", "/locations/fernie-sparwood-septic",
            "/locations/golden-radium-invermere-septic", "/faq"]
    body = ['<?xml version="1.0" encoding="UTF-8"?>',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url in urls:
        loc = SITE + ("/" if url == "/" else url)
        priority = "1.0" if url == "/" else "0.7" if url == "/faq" else "0.8"
        body.append(f"  <url><loc>{loc}</loc><lastmod>2026-12-21</lastmod><changefreq>monthly</changefreq><priority>{priority}</priority></url>")
    body.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(body), encoding="utf-8")
    print("wrote sitemap.xml")

    obsolete = [
        "installation.html", "repairs.html", "real-estate-assessments.html",
        "site-evaluation-design.html", "cranbrook-septic.html",
        "fernie-sparwood-septic.html", "golden-radium-invermere-septic.html",
    ]
    for name in obsolete:
        path = ROOT / name
        if path.exists():
            path.unlink()
            print("removed", name)


if __name__ == "__main__":
    main()
