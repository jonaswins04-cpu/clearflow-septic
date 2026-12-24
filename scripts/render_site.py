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
    services += '\n<li><a href="/faq">FAQ</a></li>'
    areas = "\n".join(f'<li><a href="{href}">{esc(label)}</a></li>' for href, label, _ in NAV_AREAS)
    return f'''<footer>
  <div class="wrap foot">
    <div>
      <h2>Clearflow Septic</h2>
      <p>Septic installation, repairs, inspections, and utility excavation. Based in Wasa, serving the East Kootenay and travelling throughout British Columbia.</p>
      <p>WorkSafeBC coverage and full liability insurance.</p>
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
      <p class="lede">Call or text for the fastest response. You can also send the form below, and we will reply within one business day.</p>
      <div class="contact-line"><strong>Phone / text</strong><a href="tel:{TEL}">{PHONE}</a></div>
      <div class="contact-line"><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div class="contact-line"><strong>Based in</strong><span>Wasa, BC — East Kootenay</span></div>
      <div class="contact-line"><strong>Coverage</strong><span>WorkSafeBC coverage and full liability insurance.</span></div>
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
        <textarea id="f-msg" name="message" placeholder="Lot size, timeline, nearby wells or water, and anything you know about the existing system."></textarea>
        <div class="hint"></div>
      </div>
      <button class="btn btn-primary" type="submit" style="width:100%">Request a quote</button>
      <p class="form-note">Or email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{TEL}">{PHONE}</a>. Your information is only used to reply to you.</p>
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
    <p class="lede">Clearflow Septic installs, repairs, and inspects septic systems, and excavates for water and sewer connections. Based in Wasa and available for projects across British Columbia.</p>
    <p class="trust-line">WorkSafeBC coverage and full liability insurance.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a>
      <a class="btn btn-ghost" href="#contact">Get a quote</a>
    </div>
    <p class="hero-note"><a href="/services/repairs">Sewage backing up? Start with a D-box locate.</a></p>
  </div>
</section>
<section class="section" id="services">
  <div class="wrap">
    <h2>What we do</h2>
    <div class="svc-grid home-cards">
      <a class="svc" href="/services/installation">
        <div class="media">{pic("pd-laterals-1200", ALT["pd-laterals-1200"])}</div>
        <div class="svc-body"><h3>Septic systems</h3><p>New installations, pressure distribution, and sand mounds.</p></div>
      </a>
      <a class="svc" href="/services/repairs">
        <div class="media">{pic("repair-riser-upgrade-1200", ALT["repair-riser-upgrade-1200"])}</div>
        <div class="svc-body"><h3>Septic repairs</h3><p>Backups, distribution box repairs, and riser upgrades.</p></div>
      </a>
      <a class="svc" href="/services/inspections">
        <div class="media">{pic("inspect-camera-1200", ALT["inspect-camera-1200"])}</div>
        <div class="svc-body"><h3>Septic inspections</h3><p>Camera inspections and pipe locating for sewer and septic lines.</p></div>
      </a>
      <a class="svc" href="/services/utilities">
        <div class="media">{pic("util-sewer-trench-1200", ALT["util-sewer-trench-1200"])}</div>
        <div class="svc-body"><h3>City utilities</h3><p>Sewer hookups, waterlines, and utility excavation.</p></div>
      </a>
    </div>
  </div>
</section>
<section class="section" id="coverage">
  <div class="wrap">
    <div class="section-head">
      <h2>Based in Wasa. Working across BC.</h2>
      <p class="lede">Most of our work is in the East Kootenay, including Cranbrook, Kimberley, the Elk Valley, and the Columbia Valley. We also travel for projects elsewhere in the province, including a sand mound we built in Prince George.</p>
    </div>
    <div class="towns">{town_html}<span>Prince George, by project</span></div>
    <div class="area-grid">
      <a class="area-card" href="/locations/cranbrook-septic"><h3>Cranbrook, Kimberley &amp; Wasa</h3><p>Including Gold Creek, Ta Ta Creek, Skookumchuck, Fort Steele, and Wardner.</p></a>
      <a class="area-card" href="/locations/fernie-sparwood-septic"><h3>Fernie &amp; Sparwood</h3><p>The Elk Valley, Jaffray, and Baynes Lake.</p></a>
      <a class="area-card" href="/locations/golden-radium-invermere-septic"><h3>Invermere, Radium &amp; Golden</h3><p>Lake, river, and rural properties in the Columbia Valley.</p></a>
    </div>
  </div>
</section>
<section class="section" id="about" style="background:#fff">
  <div class="wrap">
    <h2>Work directly with the owner</h2>
    <p class="lede">When you call Clearflow Septic, you talk to the owner, and the owner is on site for your project. You receive a price before any digging starts. We carry WorkSafeBC coverage and full liability insurance.</p>
  </div>
</section>'''
    return body


def utilities_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Utilities", "")],
        "City & municipal utilities",
        "Water, sewer, and storm tie-ins in the East Kootenay",
        "Excavation for water lines, sanitary sewer, and storm connections. Based in Wasa and available across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap">
  <p>We excavate for new and replacement service lines at homes and commercial sites. Buried utilities are located before we dig.</p>
  <ul>
    <li>Water lines</li>
    <li>Sanitary and storm sewer tie-ins</li>
    <li>Municipal utility trenching</li>
  </ul>
  <p>WorkSafeBC coverage and full liability insurance.</p>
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
        "We install conventional fields, pressure distribution systems, sand mounds, and engineered systems. Based in Wasa and available across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap">
  {cover_grid([
    ("pressure-distribution", "Pressure Distribution Timed Dosing", "Pumped in timed doses to spread effluent evenly across the field.", PD_SHOTS),
    ("prince-george", "Prince George Sand Mound", "Built for a site with a high water table and setbacks to a well and water body.", PG_SHOTS),
    ("gold-creek", "Gold Creek Pressurized Sand Mound", "", GC_SHOTS),
    ("engineered-septic", "Engineered Septic System", "", ESS_SHOTS),
  ])}
</div></section>'''


def repairs_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Repairs", "")],
        "Septic repairs & D-box locate",
        "Septic repair and D-box locate in the East Kootenay",
        "A backup does not always mean you need a new system. We find the cause first, then recommend the repair. Based in Wasa and available across British Columbia.",
        quote_label="Request a diagnostic locate",
    )
    return f'''{hero}
<section class="section" id="signs"><div class="wrap">
  <p>Many backups trace back to a distribution box (D-box) that is buried, clogged, or full of roots. When that is the cause, a targeted repair may avoid the cost of a full replacement.</p>
  <ul>
    <li>Locate the buried distribution box</li>
    <li>Clear roots or replace cracked 4-inch pipe</li>
    <li>Install a riser for easier access and maintenance</li>
  </ul>
  <div class="cta-row">
    <a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a>
    <a class="btn btn-line" href="#contact">Request a diagnostic locate</a>
  </div>
  {cover_grid([
    ("wasa-lake", "Wasa Lake D-Box Repair", "", WASA_LAKE_SHOTS),
    ("riser-upgrades", "Riser Upgrades", "", REPAIR_SHOTS),
  ])}
  <p class="note">If we need to see inside the line before digging, we can run a <a href="/services/inspections">sewer camera inspection</a>. If the field is no longer accepting effluent, we will tell you and go over your options.</p>
</div></section>'''


def inspections_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Inspections", "")],
        "Inspections",
        "Sewer and septic camera inspections in the East Kootenay",
        "Camera inspections and pipe locating to help find the problem before any digging starts. Based in Wasa and available across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap">
  <p>We inspect sewer and septic lines by camera and locate the pipe from the surface. This is useful before excavation, when a line is backing up, or when a property is being bought or sold.</p>
  <ul>
    <li>Sewer and septic camera inspections</li>
    <li>Pipe locating</li>
    <li>Backup diagnosis</li>
  </ul>
  {cover_grid([
    ("sewer-inspections", "Sewer & Septic Camera Inspections", "Camera and pipe locator on site.", INSPECT_SHOTS),
  ])}
  <p class="note">If the camera shows a restriction, see our <a href="/services/repairs">D-box repairs</a>.</p>
</div></section>'''


def design_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Site evaluation", "")],
        "Site evaluation & design",
        "Septic site evaluation in the East Kootenay",
        "We look at the soil, setbacks, and layout of your property to help determine which type of system suits the site. Based in Wasa and available across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>What we look at</h2>
  <ul>
    <li>Soil depth and texture in test pits, and signs of groundwater</li>
    <li>Setbacks to wells, water bodies, buildings, and property lines</li>
    <li>Slope and equipment access</li>
    <li>The buildings and number of people the system needs to serve</li>
    <li>The existing system, if this is a replacement</li>
  </ul>
  <p>Depending on the site, the system may be a conventional field, pressure distribution, or a sand mound. See our <a href="/services/installation">system photos</a> for examples. If you have an existing system that is backing up, start with a <a href="/services/repairs">D-box locate</a>.</p>
</div>
<div class="wrap" style="margin-top:28px">{cross([
    ("/services/installation", "Installation", "We can also build the system once the design is filed."),
    ("/services/utilities", "Utility excavation", "For lots connecting to city water or sewer."),
    ("/projects", "Project photos", "Pressure distribution systems and sand mounds we have built."),
])}</div>
</section>'''


def realestate_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Real estate", "")],
        "Real estate assessments",
        "Real estate septic assessments in the East Kootenay",
        "Written notes, photos, and a repair or replacement quote for rural property sales. Based in Wasa and available across British Columbia.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>Who this is for</h2>
  <p>Realtors, buyers, and sellers of rural properties from Cranbrook to Golden. A written assessment gives everyone involved the same information about the septic system before subjects are removed.</p>
  <h2>What you get</h2>
  <ul>
    <li>A site visit scheduled around your subject removal date when possible</li>
    <li>A check of the tank, lids, and risers, and for visible signs of backup or a wet field</li>
    <li>A distribution box locate when needed</li>
    <li>Photos</li>
    <li>Written notes on what we observed, repair and replacement options, and a quote with a timeline</li>
  </ul>
  <p>This is a contractor's assessment of the system's condition on the day of the visit. Lenders and other parties may have their own requirements, so please check with them before booking. If the field appears to need replacement, we will tell you and can provide a price.</p>
  <p>When you call, please have your subject removal date ready. We will let you know right away if we can meet it.</p>
  <div style="margin-top:22px">{figure("pg-log-home-1200", ALT["pg-log-home-1200"])}</div>
  <div style="margin-top:18px">{figure("repair-riser-upgrade-1200", ALT["repair-riser-upgrade-1200"])}</div>
</div>
<div class="wrap" style="margin-top:28px">{cross([
    ("/services/repairs", "Repairs", "Distribution box, pipe, and tank repairs."),
    ("/services/installation", "Replacement", "When the field needs to be rebuilt."),
    ("/faq", "Common questions", "Cost, pumping, and health authority filings in BC."),
])}</div>
</section>'''


def projects_page():
    hero = page_hero(
        [("Home", "/"), ("Projects", "")],
        "Our work",
        "Septic and utility projects",
        "Photos from our pressure distribution, sand mound, engineered system, repair, and utility projects in the East Kootenay and Prince George.",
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
        "We are based in Wasa and regularly serve Cranbrook, Kimberley, Gold Creek, Ta Ta Creek, Skookumchuck, Fort Steele, and Wardner.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>Rural properties</h2>
  <p>We install, repair, and assess septic systems on rural lots throughout the area. For a local example, see our <a href="/services/installation#gold-creek">Gold Creek Pressurized Sand Mound</a>.</p>
  <h2>In town: water, sewer, and storm</h2>
  <p>Lots on municipal services need a service connection instead of a septic field. We excavate for water lines, sanitary sewer tie-ins, and storm connections at homes and commercial sites, then backfill so the surface can be finished. See <a href="/services/utilities">city and municipal utilities</a>.</p>
  <h2>Services in this area</h2>
  <ul>
    <li><a href="/services/installation">Septic installation</a>: Conventional, pressure distribution, and sand mounds</li>
    <li><a href="/services/repairs">Repairs</a>: D-box locates, root clearing, pipe, risers, and tank replacement</li>
    <li><a href="/services/site-evaluation-design">Site evaluation</a>: Soil, setbacks, and system options for your lot</li>
    <li><a href="/services/real-estate-assessments">Real estate assessments</a>: Written notes and a quote for rural sales</li>
    <li><a href="/services/utilities">Utility excavation</a>: Water, sewer, and storm connections</li>
  </ul>
  <p>We carry WorkSafeBC coverage and full liability insurance. Call <a href="tel:{TEL}">{PHONE}</a> to talk about your project.</p>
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
        "The Elk Valley is part of our regular service area. We work on mountain lots, valley homes, and rural properties out to Jaffray and Baynes Lake.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>Rural and in-town properties</h2>
  <p>For acreages, we <a href="/services/installation">install septic systems</a> and handle repairs, including <a href="/services/repairs">D-box repair</a>. For in-town lots, we excavate <a href="/services/utilities">water and sewer trenches</a>.</p>
  <h2>What affects a system here</h2>
  <ul>
    <li>Slope, and where the field can be placed</li>
    <li>Setbacks to creeks, the Elk River, and wells</li>
    <li>Shallow soils and seasonal water, which may call for pressure distribution or a sand mound</li>
    <li>Winter access for tanks, sand, and rock</li>
  </ul>
  <p>We carry WorkSafeBC coverage and full liability insurance. Call <a href="tel:{TEL}">{PHONE}</a> to talk about your project.</p>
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
        "We serve lake, river, and rural properties throughout the Columbia Valley, including Canal Flats, Fairmont, Windermere, Invermere, Radium Hot Springs, and Golden.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>Wells, lakes, and setbacks</h2>
  <p>Many properties here are close to wells or water. Those setbacks, along with the soil, help determine whether a site suits a conventional field, pressure distribution, or a sand mound.</p>
  <h2>Property sales, repairs, and town services</h2>
  <p>Buying or selling? Our <a href="/services/real-estate-assessments">real estate assessments</a> include written notes, photos, and a repair or replacement quote. We also handle <a href="/services/repairs">rural repairs</a>, including distribution box locates and tank replacement. For lots on town water or sewer, we provide <a href="/services/utilities">utility excavation</a>.</p>
  <p>We carry WorkSafeBC coverage and full liability insurance. Call <a href="tel:{TEL}">{PHONE}</a> to talk about your project.</p>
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
        "Cost depends on the type of system, soil, setbacks, and site access. A gravity field on an easy lot generally costs less than a pressure distribution system or a sand mound, which can need imported sand, pumps, and a control panel. We provide a quote after a site visit and before any digging starts.",
    ),
    (
        "How long does a septic system last?",
        "A conventional system that suits the soil and is pumped regularly commonly lasts 20 to 30 years or more. Pumps, floats, and control panels usually need service or replacement sooner than the field. Roots, a neglected distribution box, and missed pumping can all shorten a system's life.",
    ),
    (
        "What are the signs a septic system is failing?",
        "Common signs include slow drains in more than one fixture, gurgling, sewage odour near the tank or field, standing water or unusually green grass over the field, or a pump alarm. If sewage is backing up into the house, call right away. One slow sink is often just a blocked drain.",
    ),
    (
        "Do you locate distribution boxes and clear roots?",
        "Yes. We locate the box and check whether the restriction is there, at the tank baffle, or in a damaged line. The repair may involve cleaning, a new box, new pipe, or a watertight riser for future access. This can cost far less than a full replacement when the field is still working. If it is not, we will tell you.",
    ),
    (
        "Do you camera inspect sewer and septic lines?",
        "Yes. We run a sewer camera and locate the pipe to help diagnose a problem before digging.",
    ),
    (
        "Do you install sand mounds and pressure distribution systems?",
        "Yes. Pressure distribution uses timed doses to spread effluent evenly across the field. Sand mounds are often used where the water table is high or the soil is shallow. You can see examples from Gold Creek and Prince George on our projects page.",
    ),
    (
        "Do you dig municipal water and sewer lines?",
        "Yes. We excavate for water services, sanitary sewer tie-ins, storm connections, and other residential and commercial utility work. We work in Cranbrook, Kimberley, Fernie, Sparwood, Invermere, Golden, and other serviced communities in the area. Buried utilities are located before we dig.",
    ),
    (
        "Does septic work in BC need a health authority filing?",
        "New systems, replacements, and repairs that change how a system works are generally filed with the regional health authority under BC's Sewerage System Regulation. In the East Kootenay, that is Interior Health. In Prince George, it is Northern Health. An Authorized Person completes the design and filing, and we build to the filed design.",
    ),
    (
        "Can I install my own septic system?",
        "Not entirely on your own. Under BC's Sewerage System Regulation, an Authorized Person must be responsible for the design and filing. A homeowner may be able to do some of the physical work under that person's supervision. If you already have a filed design, we can price the installation.",
    ),
    (
        "How often should a septic tank be pumped?",
        "Every three to five years is common for an average house. Tank size, the number of people in the home, and garbage disposal use all affect the schedule. If your lids are buried, adding risers makes future pumping and inspection easier.",
    ),
    (
        "What do I get after an installation?",
        "You receive photos and as-built notes covering the tanks, piping, and field. On pumped systems, we also check the dose, alarm, and pump cycle against the design. Health authority paperwork follows the filing for your project.",
    ),
    (
        "Where are you based, and where do you work?",
        "We are based in Wasa and regularly work throughout the East Kootenay, Elk Valley, and Columbia Valley. We also travel across British Columbia for installation, repair, and utility projects.",
    ),
    (
        "Are you insured?",
        "Yes. We carry WorkSafeBC coverage and full liability insurance. We can send you a certificate on request.",
    ),
]


def faq_answer_html(answer):
    text = esc(answer)
    return text.replace("projects page", '<a href="/projects">projects page</a>')


def faq_page():
    hero = page_hero(
        [("Home", "/"), ("FAQ", "")],
        "FAQ",
        "Septic and utility questions, answered",
        "General information on cost, system types, repairs, filings, and insurance. For questions about your own property, please call.",
    )
    details = "\n".join(
        f'<details class="faq-item"><summary>{esc(q)}</summary><p>{faq_answer_html(a)}</p></details>' for q, a in FAQS
    )
    return f'''{hero}
<section class="section"><div class="wrap faq">{details}</div>
<div class="wrap" style="margin-top:28px">{cross([
    ("/services/utilities", "Utilities", "Water, sewer, and storm connections."),
    ("/services/repairs", "Repairs", "D-box locates, root clearing, risers, and tanks."),
    ("/services/real-estate-assessments", "Real estate", "Written notes and a quote for property sales."),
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
