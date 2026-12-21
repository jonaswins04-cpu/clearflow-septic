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


def figure(stem, alt, caption):
    return f'<figure class="shot">{pic(stem, alt)}<figcaption>{esc(caption)}</figcaption></figure>'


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
        "description": "Septic installation, repairs, sand mounds, pressure distribution systems, and municipal utility excavation based in Wasa, British Columbia.",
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
            {"@type": kind, "name": name, "address": {"@type": "PostalAddress", "addressRegion": "BC", "addressCountry": "CA"}}
            for name, kind in PLACES
        ],
        "knowsAbout": [
            "Septic system installation",
            "Pressure distribution timed dosing",
            "Sand mound septic systems",
            "Septic repair and distribution box locate",
            "Municipal water and sewer connections",
            "Utility excavation",
        ],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Septic and utility services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "City and municipal utility excavation", "url": f"{SITE}/services/utilities"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Septic installation", "url": f"{SITE}/services/installation"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Septic repairs, diagnostics, and distribution box locate", "url": f"{SITE}/services/repairs"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Site evaluation and system design", "url": f"{SITE}/services/site-evaluation-design"}},
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Real estate septic assessments", "url": f"{SITE}/services/real-estate-assessments"}},
            ],
        },
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": "+1-778-392-6313",
            "email": EMAIL,
            "contactType": "customer service",
            "areaServed": "CA",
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
        "areaServed": {"@type": "AdministrativeArea", "name": "East Kootenay, British Columbia"},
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


NAV_SERVICES = [
    ("/services/utilities", "City & municipal utilities", "Water, sewer, and storm tie-ins"),
    ("/services/installation", "Septic installation", "Conventional, pressure, sand mounds"),
    ("/services/repairs", "Repairs & D-box locate", "Backups are often not a new field"),
    ("/services/site-evaluation-design", "Site evaluation & design", "Soils, setbacks, and system type"),
    ("/services/real-estate-assessments", "Real estate assessments", "Written notes before subject removal"),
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

    services = "\n".join(link(href, label, desc) for href, label, desc in NAV_SERVICES)
    areas = "\n".join(link(href, label, desc) for href, label, desc in NAV_AREAS)
    projects_attr = ' aria-current="page"' if current == "/projects" else ""
    faq_attr = ' aria-current="page"' if current == "/faq" else ""
    return f'''<header>
  <a class="skip" href="#main">Skip to content</a>
  <nav class="nav wrap" aria-label="Main">
    <a class="brand" href="/"><img src="/brand/clearflow-logo.svg" alt="Clearflow Septic" width="158" height="45"></a>
    <div id="nav-menu" class="nav-menu">
      <a class="menu-call" href="tel:{TEL}">Call {PHONE}</a>
      <div class="nav-drop">
        <button class="nav-drop-btn" type="button" aria-expanded="false">Services</button>
        <div class="nav-drop-menu">{services}</div>
      </div>
      <a href="/projects"{projects_attr}>Projects</a>
      <div class="nav-drop">
        <button class="nav-drop-btn" type="button" aria-expanded="false">Service area</button>
        <div class="nav-drop-menu">{areas}</div>
      </div>
      <a href="/faq"{faq_attr}>FAQ</a>
      <a class="btn btn-primary nav-quote" href="#contact">Request a quote</a>
    </div>
    <div class="nav-tools">
      <a class="nav-phone" href="tel:{TEL}">{PHONE_SVG}<span>{PHONE}</span></a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-menu" aria-label="Open menu"><span></span><span></span><span></span></button>
    </div>
  </nav>
</header>'''


def footer():
    services = "\n".join(f'<li><a href="{href}">{esc(label)}</a></li>' for href, label, _ in NAV_SERVICES)
    areas = "\n".join(f'<li><a href="{href}">{esc(label)}</a></li>' for href, label, _ in NAV_AREAS)
    return f'''<footer>
  <div class="wrap foot">
    <div>
      <h2>Clearflow Septic</h2>
      <p>Based in Wasa, BC. Septic systems and municipal utility excavation across the East Kootenay and Columbia Valley, with regional BC projects when the job calls for it.</p>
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
      <p class="kicker">Quote or site visit</p>
      <h2>Tell us about the property</h2>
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
<link rel="stylesheet" href="/css/site.css">
</head>
<body>
{nav(path)}
<main id="main">
{main}
{contact_block()}
</main>
{footer()}
<script src="/js/site.js" defer></script>
</body>
</html>
'''


def page_hero(crumbs, kicker, title, lede, quote_label="Request a quote"):
    crumb_html = ' / '.join(
        f'<a href="{href}">{esc(label)}</a>' if href else esc(label) for label, href in crumbs
    )
    return f'''<div class="page-hero"><div class="wrap">
    <p class="crumbs">{crumb_html}</p>
    <p class="kicker">{esc(kicker)}</p>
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
    "gc-geotextile-1200": "Geotextile fabric and inspection ports covering a raised sand mound in Gold Creek, Bobcat excavator beside the bed",
    "gc-lids-1200": "Three concrete septic tank access lids installed beside a home in Gold Creek",
    "gc-gravel-1200": "Gravel bed on the Gold Creek sand mound with a rotary laser, grade rod, rake, and Bobcat excavator",
    "gc-fence-1200": "Long gravel mound along a fence line in Gold Creek, Bobcat excavator at the far end",
    "repair-riser-dig-1200": "Mini excavator beside a green septic riser lid and access cover in a residential yard",
    "repair-roots-1200": "Tree roots packed through a concrete septic chamber found while locating a distribution box",
    "repair-wood-box-1200": "Exposed septic access chamber with a wooden riser frame and concrete lid",
    "repair-cracked-pipe-1200": "Cracked four-inch PVC sanitary pipe with tree roots growing through the break",
    "repair-grade-1200": "Residential yard backfilled and graded after a septic repair, equipment still on site",
    "repair-riser-upgrade-1200": "Rotted wooden septic access box beside a new green poly riser ready to replace it",
    "repair-new-tank-1200": "New ribbed poly septic tank in a clean excavation, fitted with green risers and PVC inlet and outlet piping",
}


def gallery(stems_caps):
    items = "\n".join(figure(stem, ALT[stem], cap) for stem, cap in stems_caps)
    return f'<div class="gallery">{items}</div>'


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
    <p class="kicker">Wasa, British Columbia</p>
    <h1>Septic systems and utility excavation, built to last.</h1>
    <p class="lede">Clearflow Septic installs and repairs septic systems — conventional fields, pressure distribution with timed dosing, and sand mounds — and digs municipal water, sewer, and storm connections across the East Kootenay.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a>
      <a class="btn btn-ghost" href="#contact">Request a quote</a>
    </div>
    <ul class="trust">
      <li>WorkSafeBC covered</li>
      <li>Fully liability insured</li>
      <li>Owner on every job</li>
    </ul>
    <p class="hero-note"><a href="/services/repairs">Sewage backup? It may be the D-box, not a new system.</a></p>
  </div>
</section>
<section class="backup-band" aria-label="Septic backup diagnostic">
  <div class="wrap backup-grid">
    <div>
      <p class="kicker">Before you price a new field</p>
      <h2>A backup does not automatically mean a new septic system.</h2>
      <p class="lede">Slow drains and sewage backing into the house are often a buried, clogged, root-choked, or shifted distribution box. We locate the D-box and repair the part that failed — often saving the existing field, and tens of thousands of dollars compared with a full replacement.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a>
        <a class="btn btn-line" href="/services/repairs">See the D-box repair</a>
      </div>
    </div>
    <a class="backup-photo" href="/services/repairs">
      {pic("repair-riser-upgrade-1200", ALT["repair-riser-upgrade-1200"])}
      <span class="cap">Rotted wooden access box beside the green riser that replaces it.</span>
    </a>
  </div>
</section>
<div class="creds">
  <div class="cred"><strong>WorkSafeBC covered</strong><span>Crews and equipment are covered for the work we do on your property.</span></div>
  <div class="cred"><strong>Fully liability insured</strong><span>Ask and we’ll send the certificate before we start.</span></div>
</div>
<section class="section" id="services">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Services</p>
      <h2>Septic and city utilities, one crew</h2>
      <p class="lede">Rural lots need a septic system. In-town lots need a water line or a sewer tie-in. We do both, and you talk to the owner either way.</p>
    </div>
    <div class="svc-grid">
      <a class="svc svc-feature" href="/services/utilities">
        <div class="svc-copy">
          <p class="kicker">Core service</p>
          <h3>City &amp; municipal utilities</h3>
          <p>Water lines, sanitary and storm sewer tie-ins, municipal trenching, and residential or commercial service connections. Buried lines are located before we dig, and the trench is graded to the detail the municipality or your designer specifies.</p>
          <span class="more">Utility excavation →</span>
        </div>
        <ul class="check">
          <li>Water service lines</li>
          <li>Sanitary sewer tie-ins</li>
          <li>Storm sewer connections</li>
          <li>Residential and commercial trenching</li>
        </ul>
      </a>
      <a class="svc" href="/services/installation">
        <div class="media">{pic("pd-laterals-1200", ALT["pd-laterals-1200"])}</div>
        <div class="svc-body">
          <h3>Septic installation</h3>
          <p>Conventional fields, pressure distribution with timed dosing, and engineered sand mounds for high water tables and tight well or waterbody setbacks.</p>
          <span class="more">How we build →</span>
        </div>
      </a>
      <a class="svc" href="/services/repairs">
        <div class="media">{pic("repair-roots-1200", ALT["repair-roots-1200"])}</div>
        <div class="svc-body">
          <h3>Repairs, diagnostics &amp; D-box locate</h3>
          <p>A backup is often a buried, clogged, or root-choked distribution box — not a dead field. We locate it before anyone prices a new system.</p>
          <span class="more">D-box locate, before a replacement →</span>
        </div>
      </a>
      <a class="svc" href="/services/site-evaluation-design">
        <div class="media">{pic("pd-sand-grade-1200", ALT["pd-sand-grade-1200"])}</div>
        <div class="svc-body">
          <h3>Site evaluation &amp; system design</h3>
          <p>Test pits, grades, and setbacks to wells and water, then a system type that actually fits the lot — and a firm quote before anyone commits.</p>
          <span class="more">Site evaluation →</span>
        </div>
      </a>
      <a class="svc" href="/services/real-estate-assessments">
        <div class="media">{pic("pg-log-home-1200", ALT["pg-log-home-1200"])}</div>
        <div class="svc-body">
          <h3>Real estate septic assessments</h3>
          <p>Written notes, photos, and a repair-or-replace quote for rural sales before subject removal.</p>
          <span class="more">What’s in the notes →</span>
        </div>
      </a>
    </div>
  </div>
</section>
<section class="section" id="projects" style="background:#fff">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Projects</p>
      <h2>Recent systems, photographed on site</h2>
      <p class="lede">Pressure distribution, sand mounds, and the repair work that keeps an older system in service. <a href="/projects">All project photos</a>.</p>
    </div>
    <div class="projects">
      <article class="project">
        <div class="media" style="aspect-ratio:4/3">{pic("pd-finished-1200", ALT["pd-finished-1200"])}</div>
        <div class="project-copy">
          <p class="kicker">Installation</p>
          <h3>Pressure distribution, timed dosing</h3>
          <p>Laterals laid on washed drain rock, laser-graded sand, and a finished bed bordered with boulders and inspection ports. Timed dosing meters effluent across the field instead of dumping it in one spot.</p>
          <div class="cta-row"><a class="btn btn-line" href="/projects#pressure-distribution">View the build</a></div>
        </div>
      </article>
      <article class="project reverse">
        <div class="media" style="aspect-ratio:4/3">{pic("pg-mound-done-1200", ALT["pg-mound-done-1200"])}</div>
        <div class="project-copy">
          <p class="kicker">Prince George</p>
          <h3>Sand mound for a high water table</h3>
          <p>A raised mound where a conventional trench would sit in the water, with twin tanks, four risers to grade, and a pressurized manifold on the sand. Regional BC work, same standard as the Kootenays.</p>
          <div class="cta-row"><a class="btn btn-line" href="/projects#prince-george">View the mound</a></div>
        </div>
      </article>
      <article class="project">
        <div class="media" style="aspect-ratio:4/3">{pic("gc-geotextile-1200", ALT["gc-geotextile-1200"])}</div>
        <div class="project-copy">
          <p class="kicker">Gold Creek</p>
          <h3>Raised sand mound beside the house</h3>
          <p>Geotextile and inspection ports over the mound, tank lids brought up beside the home, and a gravel bed shot in with a laser along the fence line.</p>
          <div class="cta-row"><a class="btn btn-line" href="/projects#gold-creek">View Gold Creek</a></div>
        </div>
      </article>
    </div>
  </div>
</section>
<section class="section" id="coverage">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Service area</p>
      <h2>Based in Wasa. Working the East Kootenay.</h2>
      <p class="lede">Home base is Wasa. The regular run is the towns below. We also take regional BC projects — including a sand mound in Prince George — when the system and the schedule line up.</p>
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
  <div class="wrap about-grid">
    <div>
      <p class="kicker">Who you’re hiring</p>
      <h2>The owner is on the job</h2>
      <p class="lede">When you call Clearflow Septic you get the owner, not a call centre. When the machine is running, the owner is on site. The name is the standard: a system that is graded, piped, and backfilled so the effluent stays clear and the yard can be used again.</p>
      <p class="lede">We are WorkSafeBC covered and fully liability insured. You leave with photos and as-built notes of what went in the ground, and health-authority filing follows BC’s Sewerage System Regulation for that project.</p>
    </div>
    <div class="about-panel">
      <h3>Before we dig</h3>
      <ul>
        <li>A straight read on repair versus replacement</li>
        <li>A firm quote before the bucket goes in the ground</li>
        <li>Locates on buried utilities</li>
        <li>Grades shot, not guessed</li>
      </ul>
    </div>
  </div>
</section>'''
    return body


def utilities_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Utilities", "")],
        "City & municipal utilities",
        "Utility excavation for water, sewer, and storm",
        "Service connections and municipal trenching for homes and commercial sites across the East Kootenay. The same crews who build septic fields dig the trenches that tie a lot into city services.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>What we dig</h2>
  <ul>
    <li>Water lines, from the main or the property line to the building</li>
    <li>Sanitary sewer tie-ins</li>
    <li>Storm sewer connections and drainage piping</li>
    <li>Municipal utility trenching and service crossings</li>
    <li>Residential and commercial utility excavation</li>
    <li>Backfill and grade when the pipe is in</li>
  </ul>
  <p>In Cranbrook, Kimberley, Fernie, Sparwood, Invermere, and the other serviced towns in our area, a lot of new builds and renovations are waiting on a trench, not a septic field. Rural properties stay on septic. We do both, so a property that is half in town and half acreage does not need two contractors who have never met.</p>
  <h2>How the work runs</h2>
  <p>Buried utilities are located before excavation. The trench follows the grades and materials the municipality, the engineer, or your plumber has specified — depth, bedding, and the location of the tie-in. We are not a substitute for the city’s own crew or for a plumbing permit that the project still needs. We are the excavation contractor who opens the ground, lays the pipe to that detail, and closes it so the yard or the boulevard can be finished.</p>
  <p class="callout">WorkSafeBC covered and fully liability insured. Ask for the certificate when the job is on a street, a commercial site, or anywhere another trade is working beside us.</p>
  <h2>Where this meets septic work</h2>
  <p>Some properties are on the edge of a service area: sewer at the road, a failing field out back, or a shop that needs water while the house stays on septic. We can quote the utility trench and the septic repair on the same visit. If the lot is fully rural, start with <a href="/services/installation">septic installation</a> or <a href="/services/repairs">repairs</a> instead.</p>
  <div style="margin-top:22px">{figure("pd-sand-grade-1200", ALT["pd-sand-grade-1200"], "Case mini excavator and a rotary laser on a graded bed. Utility trenches get the same locate-and-grade treatment.")}</div>
  <h2>Related</h2>
</div><div class="wrap" style="margin-top:18px">{cross([
    ("/services/installation", "Septic installation", "Fields, mounds, and pressure systems when the lot is not on city sewer."),
    ("/services/repairs", "Repairs & diagnostics", "Roots, broken pipe, and tanks — on the private side of the service."),
    ("/locations/cranbrook-septic", "Cranbrook & Kimberley", "Home base, including the towns with municipal services."),
])}</div></section>'''


def installation_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Installation", "")],
        "Septic installation",
        "Conventional fields, pressure dosing, and sand mounds",
        "From the first bucket to final grade. Tanks, pumps, distribution piping, and a field that matches the ground you actually have.",
    )
    gallery_html = gallery([
        ("pd-finished-1200", "Finished pressure distribution bed, boulder border, inspection ports"),
        ("pd-laterals-1200", "Pressurized laterals and ball valves on washed drain rock"),
        ("pd-drain-rock-1200", "Disposal bed filled with washed drain rock"),
        ("pd-sand-grade-1200", "Laser-graded sand bed before the distribution piping"),
        ("gc-geotextile-1200", "Gold Creek sand mound under geotextile, inspection ports in place"),
        ("pg-manifold-1200", "Prince George mound manifold and dual laterals"),
    ])
    return f'''{hero}
<section class="section"><div class="wrap">
  <div class="prose">
    <h2>Three ways a field gets built</h2>
    <h3>Conventional</h3>
    <p>Where the soil accepts water and the setbacks to wells, property lines, and water leave enough room, a gravity trench field is still the right system. Less equipment to maintain, and a straightforward tank and field.</p>
    <h3>Pressure distribution, timed dosing</h3>
    <p>When the field needs effluent metered evenly instead of dumped at the near end, we build a pressure distribution system. PVC laterals with control valves sit on washed drain rock over a laser-graded bed. A pump and panel dose the field on a timer so the whole bed shares the load. Inspection ports stay accessible after the boulders and final grade go in.</p>
    <h3>Sand mounds</h3>
    <p>High groundwater, shallow restrictive soil, or a well and a creek that squeeze the usable area call for a raised sand mound. We have built them in Gold Creek and, on a regional project, in Prince George: twin tanks, risers to grade, a sand bed shot in flat, then pressurized laterals on gravel. The mound is a design response to the water, not a workaround.</p>
    <h2>What the install includes</h2>
    <ul>
      <li>Excavation and access, including tight yards and sloped ground</li>
      <li>Tanks set level, septic and pump tanks where the system needs both</li>
      <li>Force mains and distribution piping</li>
      <li>Pumps, floats, and control panels on dosed systems</li>
      <li>Drain rock, sand, geotextile, and inspection ports to the layout</li>
      <li>Backfill and final grade</li>
      <li>A startup check on dose, alarm, and pump cycle where the system has them</li>
      <li>Photos and as-built notes of what was installed</li>
    </ul>
    <p>You get a realistic window at the site visit. Frozen ground and spring runoff move that window. We would rather say so up front than promise a date the weather will miss.</p>
  </div>
  <div style="margin-top:28px">{gallery_html}</div>
  <div style="margin-top:28px">{cross([
    ("/projects#pressure-distribution", "Pressure distribution photos", "The bed, the laterals, and the laser grade."),
    ("/projects#gold-creek", "Gold Creek sand mound", "A local mound for setbacks and water."),
    ("/services/site-evaluation-design", "Site evaluation", "The ground decides the system before we price it."),
])}</div>
</div></section>'''


def repairs_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Repairs", "")],
        "Septic repairs & D-box locate",
        "A septic backup does not automatically mean a new system",
        "Very often, a sudden or recurring backup is a buried, clogged, root-choked, or shifted distribution box restricting flow out to the field. Locate that box before you pay for a replacement.",
        quote_label="Request a diagnostic locate",
    )
    story = gallery([
        ("repair-roots-1200", "Roots packed into the chamber — the flow never reached the field"),
        ("repair-cracked-pipe-1200", "Cracked 4-inch PVC with roots through the break"),
        ("repair-wood-box-1200", "Buried wooden access box and concrete lid, uncovered"),
        ("repair-riser-upgrade-1200", "Rotted wood box beside a new watertight green poly riser"),
        ("repair-riser-dig-1200", "The locate: excavator opened beside the existing riser"),
        ("repair-grade-1200", "Yard graded back after the targeted repair"),
    ])
    return f'''{hero}
<section class="section"><div class="wrap">
  <div class="prose" style="max-width:760px">
    <p>The tank fills. The lowest drain gurgles. Then sewage shows up in the tub or on the floor, and the first quote you hear is for a brand-new field. Stop there. Between the tank and the disposal field sits a distribution box. If that box is buried, shifted, or packed solid, effluent cannot leave it. The field downstream can still be perfectly able to take water. You are backing up because of a restriction, not because the whole system is dead.</p>
    <p>That repair — clearing or replacing the D-box, fixing a cracked 4-inch line, and leaving a riser you can actually find — often saves the existing field. Compared with a full system replacement, it often saves the homeowner tens of thousands of dollars. We only price a new field when the locate shows the field itself will not take water.</p>
  </div>
  <div class="cta-panel">
    <h2>Book a diagnostic locate before a replacement.</h2>
    <p class="lede">Call or send the property address. If sewage is in the house right now, call.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a>
      <a class="btn btn-line" href="#contact">Request a diagnostic locate</a>
    </div>
  </div>

  <h2 style="margin-top:48px">How we find the restriction</h2>
  <p class="lede">The job is to name the part that failed. Three places account for most of these backups.</p>
  <ol class="steps">
    <li><b>1</b><div><strong>Locate the buried D-box.</strong><p>Older boxes have no marker. They sit under lawn, a driveway edge, or a rotten wooden crib. We trace from the tank outlet, probe, and open the ground until the box is in daylight.</p></div></li>
    <li><b>2</b><div><strong>See where the flow actually stops.</strong><p>At the D-box itself — clogged, shifted, or with outlets that no longer take water. At the tank’s inlet or outlet baffle, if that is what is holding sewage in the house. Or in the 4-inch line between them, cracked and full of roots.</p></div></li>
    <li><b>3</b><div><strong>Repair that part, and leave it serviceable.</strong><p>Clear the roots and debris, replace the box if it is finished, replace the cracked PVC, and set a watertight green poly riser to grade. The next pump-out or inspection should not start with a treasure hunt.</p></div></li>
  </ol>

  <h2 id="signs" style="margin-top:48px">Signs it might be a clogged D-box or pipe, not a dead field</h2>
  <p class="lede">None of these prove the field is fine. Together they are a reason to locate the box before you demolish the system.</p>
  <div class="sign-grid">
    <article class="sign"><h3>It comes and goes</h3><p>The house backs up, then drains again after the tank is pumped or after a few quiet days. A dead field usually stays wet. A clogged box refills and overflows on a cycle.</p></article>
    <article class="sign"><h3>The lowest fixture goes first</h3><p>A tub, shower, or basement drain gurgles or holds sewage while the rest of the house is only slow. The restriction is downstream of the fixtures and upstream of the field.</p></article>
    <article class="sign"><h3>Pumping “fixed” it, briefly</h3><p>The truck left, the drains worked, and the backup returned in weeks or months. The tank had room again. The outlet path did not.</p></article>
    <article class="sign"><h3>The whole field is not soaked</h3><p>A wet spot near the tank, the old wooden box, or the first few feet of pipe — and ordinary grass over the rest of the bed. Water is not reaching the field.</p></article>
    <article class="sign"><h3>Trees, or a lid nobody can find</h3><p>Poplars and other thirsty roots follow the joints. A buried lid or a rotten wooden access box means the D-box has not been opened in years.</p></article>
    <article class="sign"><h3>Guests, laundry day, or a big rain</h3><p>The system handles a normal day and fails when the dose spikes. A partial blockage at the box or in a cracked line shows up exactly then.</p></article>
  </div>
  <p class="callout" style="max-width:760px">The other answer is still possible. Sewage standing across the whole field, a bed that has been soggy for years, or soil that will not take water even with the box wide open means the field is the problem. We will say that. We will not sell a pipe repair that cannot hold.</p>

  <h2 style="margin-top:48px">What the locate looks like</h2>
  <p class="lede">Roots in the chamber, a split 4-inch line, the old wooden box, the green riser that replaces it, and the yard put back.</p>
  <div style="margin-top:16px">{story}</div>
  <aside class="diag-note">
    <h2>What a clogged D-box is actually doing</h2>
    <p>Effluent is supposed to leave the tank, enter the distribution box, and split to the field. When the box is packed with roots, wipes, or sludge — or the box has shifted so the outlets no longer sit on grade — sewage stops there and comes back into the house. The field past that point can still be sound. We open it, photograph the restriction, and show you the picture before we recommend a repair or a replacement. The worst interiors stay in the job file. The root mat, the cracked pipe, and the riser upgrade are the parts that explain the fix.</p>
  </aside>

  <div class="prose" style="max-width:760px">
    <h2>When the tank is the part that failed</h2>
    <p>Some locates end at the tank: a cracked shell, a baffle that has dropped, or a buried lid so the tank was never pumped. That is still not automatically a new field. A new tank, new inlet and outlet piping, and risers to grade put the house back in service while the field stays. If both the tank and the field are finished, that is a replacement, and we price it as one.</p>
  </div>
  <div style="margin-top:16px">{figure("repair-new-tank-1200", ALT["repair-new-tank-1200"], "New poly tank in a clean excavation, with green risers and PVC inlet and outlet — the repair when the tank, not the field, is finished.")}</div>

  <div class="cta-panel">
    <h2>Call before you pay for a full replacement.</h2>
    <p class="lede">778-392-6313. Tell us the town, whether sewage is in the house, and whether anyone has already pumped the tank. We will book a diagnostic locate.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a>
      <a class="btn btn-line" href="#contact">Request a diagnostic locate</a>
    </div>
  </div>
  <div style="margin-top:28px">{cross([
    ("/services/installation", "When it really is a new field", "Pressure systems and sand mounds if the locate says the field is done."),
    ("/projects#repairs", "More repair photos", "The same jobs, in the project gallery."),
    ("/services/real-estate-assessments", "Selling with a known backup", "Written notes while subjects are still open."),
])}</div>
</div></section>'''


def design_page():
    hero = page_hero(
        [("Home", "/"), ("Services", "/#services"), ("Site evaluation", "")],
        "Site evaluation & design",
        "The ground decides the system",
        "Test pits, setbacks, and grades first. The quote follows the lot, not a package we already wanted to sell.",
    )
    return f'''{hero}
<section class="section"><div class="wrap prose">
  <h2>What we look at</h2>
  <ul>
    <li>Soil in test pits — depth, texture, and where the water sits</li>
    <li>Setbacks to wells, water, buildings, and property lines</li>
    <li>Slope and a place the machine can actually work</li>
    <li>The house, the shop, and how many people the system has to serve</li>
    <li>What is already in the ground, if this is a replacement</li>
  </ul>
  <p>From that we recommend a system type: a conventional trench where it fits, pressure distribution with timed dosing where the field needs an even dose, or a raised sand mound where the water table is high or the setbacks are tight. Gold Creek and the Prince George mound are the second and third cases, built because a flat trench was the wrong answer.</p>
  <h2>What you leave the visit with</h2>
  <p>A clear recommendation, a layout you can look at, and a firm quote. In British Columbia a new system or a repair that changes the system is filed with the regional health authority under the Sewerage System Regulation — Interior Health in the East Kootenay, Northern Health on projects farther north. We scope the site and build to the filed design, and we keep photos and as-built notes of the work.</p>
  <p>If you already have an approved design and you need the installation, say so. We can price the build on its own. If you only need someone to look at a failing system, start with <a href="/services/repairs">repairs and diagnostics</a>.</p>
  <div style="margin-top:22px">{figure("pg-sand-grade-1200", ALT["pg-sand-grade-1200"], "String line, grade rod, and a six-foot level on the flat top of a sand bed.")}</div>
  <div style="margin-top:18px">{figure("pd-drain-rock-1200", ALT["pd-drain-rock-1200"], "Rotary laser over a drain-rock bed while the excavator waits on the grade.")}</div>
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
        "A septic answer before subject removal",
        "Rural deals stall when nobody can say whether the system needs a repair, a new tank, or a new field. We go look, and we write it down.",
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
  <p class="callout">Call with the subject removal date in the first sentence. If we cannot attend in time, we will tell you immediately.</p>
  <div style="margin-top:22px">{figure("pg-log-home-1200", ALT["pg-log-home-1200"], "Risers brought flush to grade beside a rural home — the lids a buyer should be able to find.")}</div>
  <div style="margin-top:18px">{figure("repair-riser-upgrade-1200", ALT["repair-riser-upgrade-1200"], "A rotten wooden access box next to the riser that should replace it. This is the sort of finding an assessment is for.")}</div>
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
        "Jobsite photos from recent systems",
        "Pressure distribution, two sand mounds, and the repair work — roots, pipe, risers, and a tank set. No stock photos.",
    )
    return f'''{hero}
<section class="section"><div class="wrap">
  <article id="pressure-distribution" class="prose">
    <h2>Pressure distribution, timed dosing</h2>
    <p>A dosed field: sand graded with a rotary laser, washed drain rock, three pressurized laterals with ball valves, then a finished bed bordered in boulders with inspection ports left accessible. The Rockies in the background are the jobsite, not a backdrop we added later.</p>
  </article>
  <div style="margin-top:16px">{gallery([
      ("pd-finished-1200", "Finished bed, boulder edge, inspection ports, sunrise on the Rockies"),
      ("pd-laterals-1200", "Three laterals and valves on drain rock"),
      ("pd-drain-rock-1200", "Drain rock in the excavated bed, laser on the grade"),
      ("pd-sand-grade-1200", "Sand bed, Case CX37C, and the Bosch laser"),
  ])}</div>

  <article id="prince-george" class="prose">
    <h2>Prince George sand mound</h2>
    <p>A regional project built for a high water table and tight setbacks to a well and water. Twin precast tanks with four green risers, a string-lined sand bed, a pressurized manifold and dual laterals on gravel, and a finished mound in a corridor of forest. The log home’s risers were brought flush so the lids sit at grade.</p>
  </article>
  <div style="margin-top:16px">{gallery([
      ("pg-mound-done-1200", "Finished mound in the trees"),
      ("pg-log-home-1200", "Log home, tanks backfilled, four risers at grade"),
      ("pg-twin-tanks-1200", "Twin tanks and four green risers in the excavation"),
      ("pg-manifold-1200", "Manifold, valves, and laterals on the mound"),
      ("pg-laterals-1200", "Looking down the mound laterals"),
      ("pg-sand-grade-1200", "Laser-graded sand, strings, rod, and level"),
  ])}</div>

  <article id="gold-creek" class="prose">
    <h2>Gold Creek sand mound</h2>
    <p>A raised mound on a Gold Creek property: gravel bed and laser, geotextile and inspection ports, tank lids beside the house, and the long mound running the fence line. This is the system we build when the local water and the setbacks will not carry a conventional trench.</p>
  </article>
  <div style="margin-top:16px">{gallery([
      ("gc-geotextile-1200", "Geotextile cover and inspection ports"),
      ("gc-lids-1200", "Three concrete tank lids beside the home"),
      ("gc-gravel-1200", "Gravel bed, laser, rod, and rake"),
      ("gc-fence-1200", "Gravel mound along the fence line"),
  ])}</div>

  <article id="repairs" class="prose">
    <h2>Repairs, d-box locate, risers, and a tank</h2>
    <p>The unglamorous half of the work. Roots in a chamber, a cracked four-inch line, a wooden box that had become the only access, a new poly riser ready to replace it, and a ribbed tank set in a clean hole with the plumbing started. The yard in the last frames is what the homeowner gets back.</p>
  </article>
  <div style="margin-top:16px">{gallery([
      ("repair-roots-1200", "Root mass in a concrete chamber"),
      ("repair-cracked-pipe-1200", "Cracked PVC and roots"),
      ("repair-wood-box-1200", "Wooden riser and concrete lid"),
      ("repair-riser-upgrade-1200", "Old wood box, new green riser"),
      ("repair-new-tank-1200", "New poly tank, risers, and PVC"),
      ("repair-riser-dig-1200", "Machine in the yard beside a riser"),
      ("repair-grade-1200", "Backfilled and graded when the repair was done"),
  ])}</div>
  <div style="margin-top:28px">{cross([
      ("/services/installation", "Installation", "New fields, pressure systems, and mounds."),
      ("/services/repairs", "Repairs", "What we look for before we quote a replacement."),
      ("/services/utilities", "Utilities", "Water, sewer, and storm trenches."),
  ])}</div>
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
  <p>Clearflow Septic is based in Wasa. Cranbrook and Kimberley are the two cities on either side of us, and a lot of the work is on the acreages and small communities in between: Gold Creek, Ta Ta Creek, Skookumchuck, Fort Steele, and Wardner. Lots near Wasa Lake, the St. Mary, and the Kootenay River often come with a high water table or a well that does not leave room for a long conventional trench. That is where a pressure distribution field or a raised sand mound earns its keep.</p>
  <p>The Gold Creek sand mound on the <a href="/projects#gold-creek">projects page</a> is one of those: geotextile and inspection ports, tank lids beside the house, and a gravel mound along the fence. It is local work, not a photo from somewhere else.</p>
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
  <p>WorkSafeBC covered. Fully liability insured. Call <a href="tel:{TEL}">{PHONE}</a>.</p>
  <div style="margin-top:22px">{figure("gc-fence-1200", ALT["gc-fence-1200"], "Gold Creek sand mound running the fence line.")}</div>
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
  <p>Fernie and Sparwood properties range from in-town lots with water and sewer at the street to acreages with a long driveway and a field that has to work on a slope. Jaffray and Baynes Lake sit in between: rural systems, wells, and enough winter that access has to be planned before the machine is booked. We would rather walk the driveway in the quote than discover the problem on delivery day.</p>
  <p>In Fernie and Sparwood themselves, <a href="/services/utilities">utility excavation</a> covers water lines, sanitary and storm tie-ins, and other service trenching. Outside the serviced streets, the work is septic: <a href="/services/installation">installation</a>, <a href="/services/repairs">repair and d-box locate</a>, and <a href="/services/real-estate-assessments">assessments</a> when a chalet or an acreage is changing hands.</p>
  <h2>What changes the design here</h2>
  <ul>
    <li>Slope and where the field can sit without concentrating water at the low end</li>
    <li>Setbacks to creeks, the Elk River, and wells</li>
    <li>Shallow soils and seasonal water that push a system into pressure distribution or a mound</li>
    <li>Winter access for tanks, sand, and rock</li>
  </ul>
  <p>We are based in Wasa, close enough that Fernie and Sparwood are a scheduled run rather than a favour. WorkSafeBC covered and fully liability insured.</p>
  <div style="margin-top:22px">{figure("pd-finished-1200", ALT["pd-finished-1200"], "A finished pressure distribution bed from a mountain job. Elk Valley lots often need the same even dosing.")}</div>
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
  <h2>Water on both sides of the problem</h2>
  <p>Invermere, Windermere, Fairmont, Canal Flats, Radium, and Golden share a pattern: a well, a lake or a river, and a building envelope that does not leave a casual trench field. Setbacks decide the system. Where the soil and the distances allow it, we install a conventional field. Where they do not, the honest options are pressure distribution with timed dosing or a raised sand mound. We have built both.</p>
  <p>Golden and the Columbia reach add highway distance. We still take the work. Say where the property is in the first call and we will tell you if the travel fits the job.</p>
  <h2>Sales, shops, and town services</h2>
  <p>A lot of Columbia Valley calls start as a sale. <a href="/services/real-estate-assessments">Real estate assessments</a> are written notes, photos, and a repair-or-replace quote while subjects are still open. If the town has water or sewer at the lot — Invermere, Radium, Golden — <a href="/services/utilities">utility excavation</a> covers the service trench. Rural repairs, including distribution box locates and tank replacement, are on the <a href="/services/repairs">repairs page</a>.</p>
  <p>WorkSafeBC covered. Fully liability insured. Based in Wasa. Call <a href="tel:{TEL}">{PHONE}</a>.</p>
  <div style="margin-top:22px">{figure("pg-mound-done-1200", ALT["pg-mound-done-1200"], "Finished raised mound from a Prince George project. Tight lake and river setbacks in the Columbia Valley often call for the same approach.")}</div>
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
        "Slow drains in more than one fixture, sewage odour near the tank or the field, standing water or unusually green grass over the field, gurgling, or an alarm on a pump system. Sewage backing into the house means call now. A single slow sink is often just a drain, not a field.",
    ),
    (
        "Do you locate distribution boxes and clear roots?",
        "Yes. A backup is often a buried, clogged, root-choked, or shifted distribution box, not a dead field. We locate the box and check whether the restriction is there, at a tank baffle, or in a cracked four-inch line. The repair can be a cleaning, a new box, new pipe, and a watertight riser so it can be serviced later. That often saves the existing field and is tens of thousands of dollars less than a full replacement. If the field itself is finished, we say so.",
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
        "Wasa, British Columbia. The regular area is Cranbrook, Kimberley, Gold Creek, Ta Ta Creek, Skookumchuck, Fort Steele, Wardner, Jaffray, Baynes Lake, Fernie, Sparwood, Invermere, Radium, and Golden. We also take regional BC projects when the system warrants it. A sand mound in Prince George is an example, not a claim that we are a Prince George company.",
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
    <p class="kicker">404</p>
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
        "Septic Installation & Utility Excavation in the East Kootenay | Clearflow Septic",
        "Wasa-based septic installation, repairs, sand mounds, and municipal water and sewer excavation for Cranbrook, Kimberley, Fernie, Invermere, and Golden. Call 778-392-6313.",
        home(),
        preload=True,
    )
    add(
        "/services/utilities",
        "services/utilities.html",
        "Utility Excavation & Municipal Service Connections | Clearflow Septic",
        "Water lines, sanitary and storm sewer tie-ins, and municipal utility trenching in Cranbrook, Kimberley, Fernie, Invermere, and the East Kootenay. WorkSafeBC covered. Call 778-392-6313.",
        utilities_page(),
        [service_schema("City and municipal utility excavation", "Water lines, sanitary and storm sewer tie-ins, municipal trenching, and residential or commercial service connections.", "/services/utilities"),
         crumbs_schema([("Home", "/"), ("Utility excavation", "/services/utilities")])],
    )
    add(
        "/services/installation",
        "services/installation.html",
        "Septic Installation, Pressure Distribution & Sand Mounds | Clearflow Septic",
        "Conventional septic fields, pressure distribution with timed dosing, and sand mounds for high water tables and tight setbacks. Based in Wasa. Call 778-392-6313.",
        installation_page(),
        [service_schema("Septic system installation", "Conventional fields, pressure distribution timed dosing, and sand mound installation.", "/services/installation"),
         crumbs_schema([("Home", "/"), ("Septic installation", "/services/installation")])],
    )
    add(
        "/services/repairs",
        "services/repairs.html",
        "Septic Backup? It May Be the D-Box, Not a New System | Clearflow Septic",
        "Slow drains and sewage backups are often a buried, clogged, or root-choked distribution box. Clearflow locates the D-box and repairs the pipe or riser before a full replacement. Call 778-392-6313.",
        repairs_page(),
        [service_schema("Septic repairs and distribution box locate", "Diagnostic locate of buried distribution boxes. Targeted repair of clogged, root-choked, or shifted D-boxes, tank baffles, and cracked 4-inch lines, often instead of a full system replacement.", "/services/repairs"),
         crumbs_schema([("Home", "/"), ("Septic repairs", "/services/repairs")])],
    )
    add(
        "/services/site-evaluation-design",
        "services/site-evaluation-design.html",
        "Septic Site Evaluation & System Design | Clearflow Septic",
        "Test pits, setbacks, and grades for conventional fields, pressure distribution, and sand mounds. Firm quotes from Wasa. Call 778-392-6313.",
        design_page(),
        [service_schema("Septic site evaluation and system design", "Site evaluation, setback review, and system-type selection for East Kootenay properties.", "/services/site-evaluation-design"),
         crumbs_schema([("Home", "/"), ("Site evaluation and design", "/services/site-evaluation-design")])],
    )
    add(
        "/services/real-estate-assessments",
        "services/real-estate-assessments.html",
        "Real Estate Septic Assessments in the East Kootenay | Clearflow Septic",
        "Written septic assessments with photos and a repair-or-replace quote for rural sales in Cranbrook, Invermere, Fernie, and Golden. Call 778-392-6313.",
        realestate_page(),
        [service_schema("Real estate septic assessments", "On-site septic assessments with photos and a written repair-or-replace quote for rural property sales.", "/services/real-estate-assessments"),
         crumbs_schema([("Home", "/"), ("Real estate septic assessments", "/services/real-estate-assessments")])],
    )
    add(
        "/projects",
        "projects.html",
        "Septic Project Photos | Clearflow Septic",
        "Photos from pressure distribution systems, Gold Creek and Prince George sand mounds, and septic repairs including d-box locate, roots, risers, and tank replacement.",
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
        "Septic & Utility FAQ | Clearflow Septic",
        "Answers on septic cost, sand mounds, distribution box repairs, municipal tie-ins, BC filings, and insurance from Clearflow Septic in Wasa.",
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

    urls = ["/", "/services/utilities", "/services/installation", "/services/repairs",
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
