"""Shared site data, layout and helpers for Brea Leak Pros.

Run `python3 _src/build.py` from the repo root. Output goes to /public.
"""
import json
import html

BRAND = "Brea Leak Pros"
DOMAIN = "https://leakdetectionbreaca.us"
PHONE_DISPLAY = "(800) 555-0199"      # swap for the real number before launch
PHONE_TEL = "+18005550199"
CITY = "Brea"
STATE = "CA"
STATE_FULL = "California"
COUNTY = "Orange County"
LAST_REVIEWED = "December 21, 2026"
LAST_REVIEWED_ISO = "2026-12-21"

SERVICES = [
    ("slab-leak-detection", "Slab Leak Detection",
     "Find a leak under the concrete slab with acoustic, thermal and pressure tests."),
    ("slab-leak-repair", "Slab Leak Repair",
     "Spot repair, reroute or epoxy lining once the slab leak is located."),
    ("hidden-water-leak-detection", "Hidden Water Leak Detection",
     "Pinpoint leaks behind walls, under floors and above ceilings."),
    ("water-bill-leak-detection", "High Water Bill Leak Detection",
     "Trace the cause when the bill jumps and no leak is visible."),
    ("water-line-leak-repair", "Water Line Leak Repair",
     "Locate and fix leaks on the main line from the meter to the house."),
    ("repiping", "Repiping & Pinhole Leak Repair",
     "Replace failing copper or galvanized pipe with new PEX or copper."),
    ("pool-leak-detection", "Pool & Spa Leak Detection",
     "Test pool shells, fittings and plumbing lines for water loss."),
    ("irrigation-leak-detection", "Irrigation Leak Detection",
     "Find broken sprinkler lines, valves and drip leaks in the yard."),
    ("sewer-line-leak-detection", "Sewer Line Leak Detection",
     "Camera inspection for cracked, offset or root-damaged sewer lines."),
]

LOCATIONS = [
    ("downtown-west-brea", "Downtown & West Brea", "92821"),
    ("brea-hills-eagle-hills-country-hills", "Brea Hills, Eagle Hills & Country Hills", "92821"),
    ("olinda-ranch-blackstone-la-floresta", "Olinda Ranch, Blackstone & La Floresta", "92821, 92823"),
    ("carbon-canyon-olinda-village", "Carbon Canyon & Olinda Village", "92823"),
    ("fullerton", "Fullerton", "92831–92835"),
    ("yorba-linda", "Yorba Linda", "92886, 92887"),
    ("la-habra", "La Habra", "90631"),
    ("placentia", "Placentia", "92870"),
    ("diamond-bar", "Diamond Bar", "91765, 91789"),
]

DISCLOSURE = (
    f"Referral disclosure: {BRAND} is a referral service and does not perform leak "
    "detection, plumbing or repair work. Calls may be connected to independent, participating "
    "local service providers and may be recorded for quality and training. Providers are "
    f"responsible for their own licenses, insurance, pricing and work. {BRAND} may be "
    "compensated when calls are connected."
)

ORG_ID = f"{DOMAIN}/#organization"
SITE_ID = f"{DOMAIN}/#website"
BIZ_ID = f"{DOMAIN}/#business"


def esc(s):
    return html.escape(s, quote=True)


def tel_link(label=None, cls="btn"):
    label = label or f"Call {PHONE_DISPLAY}"
    return f'<a class="{cls}" href="tel:{PHONE_TEL}">{ICON_PHONE}<span>{esc(label)}</span></a>'


ICON_PHONE = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor">'
              '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20'
              'c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>')

LOGO_SVG = ('<svg aria-hidden="true" width="34" height="34" viewBox="0 0 64 64">'
            '<rect width="64" height="64" rx="14" fill="#0b4f5c"/>'
            '<path d="M32 12c-7 10-14 17.5-14 25a14 14 0 0 0 28 0c0-7.5-7-15-14-25z" fill="#e8f4f2"/>'
            '<path d="M12 50h40" stroke="#c8743a" stroke-width="5" stroke-linecap="round"/>'
            '<circle cx="32" cy="50" r="4.5" fill="#c8743a"/></svg>')

CRITICAL_CSS = """
:root{--ink:#14232b;--muted:#46565e;--teal:#0b4f5c;--teal-d:#083a44;--copper:#a85a24;--copper-l:#c8743a;
--bg:#ffffff;--soft:#f1f6f5;--line:#d6e2e0;--max:1120px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--teal)}a:hover{color:var(--copper)}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;z-index:99;background:#fff;padding:8px 12px}
header.site{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:50}
.hbar{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:66px}
.logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:1.15rem;color:var(--ink);text-decoration:none}
nav.main ul{list-style:none;margin:0;padding:0;display:flex;gap:4px;align-items:center}
nav.main a{display:block;padding:10px 12px;text-decoration:none;color:var(--ink);font-weight:600;border-radius:8px}
nav.main a:hover,nav.main a:focus{background:var(--soft);color:var(--teal-d)}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--copper);color:#fff;text-decoration:none;font-weight:700;
padding:12px 20px;border-radius:10px;border:0;line-height:1.2}
.btn:hover,.btn:focus{background:#8a4a1d;color:#fff}
.btn.alt{background:#fff;color:var(--teal-d);border:2px solid var(--teal)}
.hero{background:linear-gradient(160deg,#e8f4f2,#fff 70%);padding:48px 0 40px}
.hero .grid{display:grid;grid-template-columns:1.25fr .75fr;gap:32px;align-items:center}
h1{font-size:clamp(1.9rem,4vw,2.7rem);line-height:1.15;margin:0 0 14px;color:var(--teal-d)}
h2{font-size:clamp(1.45rem,2.6vw,1.85rem);line-height:1.25;margin:44px 0 14px;color:var(--teal-d)}
h3{font-size:1.2rem;margin:26px 0 8px}
.lead{font-size:1.15rem;color:var(--muted);margin:0 0 20px}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:20px 0 0}
.chips li{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 12px;font-size:.92rem;font-weight:600;color:var(--teal-d)}
.menu-toggle{display:none}
@media (max-width:960px){
 nav.main{display:none}nav.main.open{display:block;position:absolute;left:0;right:0;top:66px;background:#fff;border-bottom:1px solid var(--line);padding:8px 20px 16px}
 nav.main.open ul{flex-direction:column;align-items:stretch}
 .menu-toggle{display:inline-flex;background:#fff;border:2px solid var(--teal);color:var(--teal-d);border-radius:8px;padding:8px 12px;font-weight:700}
 .hcall{display:none}.hero .grid{grid-template-columns:1fr}.hero-art{display:none}
 body{padding-bottom:64px}
}
"""


def breadcrumb_html(trail):
    if not trail:
        return ""
    items = ['<a href="/">Home</a>']
    for name, url in trail[:-1]:
        items.append(f'<a href="{url}">{esc(name)}</a>')
    items.append(f'<span aria-current="page">{esc(trail[-1][0])}</span>')
    return '<nav class="crumbs wrap" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(items) + '</nav>'


def breadcrumb_schema(trail, url):
    if not trail:
        return None
    els = [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}]
    for i, (name, u) in enumerate(trail, start=2):
        els.append({"@type": "ListItem", "position": i, "name": name, "item": DOMAIN + u})
    return {"@type": "BreadcrumbList", "@id": DOMAIN + url + "#breadcrumb", "itemListElement": els}


def header_html():
    svc = "".join(f'<li><a href="/services/{s}/">{esc(n)}</a></li>' for s, n, _ in SERVICES)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap hbar">
<a class="logo" href="/" aria-label="{BRAND} home">{LOGO_SVG}<span>{BRAND}</span></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="mainnav">Menu</button>
<nav class="main" id="mainnav" aria-label="Main"><ul>
<li class="dd"><a href="/services/">Services</a><ul class="sub">{svc}</ul></li>
<li><a href="/locations/">Locations</a></li>
<li><a href="/blog/">Blog</a></li>
<li><a href="/about/">About</a></li>
<li><a href="/contact/">Contact</a></li>
</ul></nav>
<div class="hcall">{tel_link(PHONE_DISPLAY)}</div>
</div></header>"""


def footer_html():
    svc = "".join(f'<li><a href="/services/{s}/">{esc(n)}</a></li>' for s, n, _ in SERVICES)
    loc = "".join(f'<li><a href="/locations/{s}/">{esc(n)}</a></li>' for s, n, _ in LOCATIONS)
    return f"""<section class="callband"><div class="wrap">
<h2>Need a leak found in Brea?</h2>
<p>Call to be connected with an independent local leak detection provider serving Brea and North Orange County.</p>
{tel_link()}
</div></section>
<footer class="site"><div class="wrap fgrid">
<div><a class="logo light" href="/">{LOGO_SVG}<span>{BRAND}</span></a>
<p>A referral service connecting Brea, CA property owners with independent local leak detection and plumbing providers.</p>
<p><a class="ftel" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p></div>
<div><h3>Services</h3><ul>{svc}</ul></div>
<div><h3>Areas</h3><ul>{loc}</ul></div>
<div><h3>Company</h3><ul>
<li><a href="/about/">About</a></li><li><a href="/contact/">Contact</a></li><li><a href="/blog/">Blog</a></li>
<li><a href="/glossary/">Glossary</a></li><li><a href="/disclaimer/">Disclaimer</a></li>
<li><a href="/editorial-policy/">Editorial policy</a></li><li><a href="/privacy-policy/">Privacy policy</a></li>
<li><a href="/terms/">Terms</a></li><li><a href="/accessibility/">Accessibility</a></li></ul></div>
</div>
<div class="wrap disclosure"><p>{esc(DISCLOSURE)} <a href="/disclaimer/">Read the full disclaimer</a>.</p>
<p>&copy; 2026 {BRAND}. Serving Brea, {COUNTY}, {STATE_FULL}.</p></div>
</footer>
<div class="mcall">{tel_link(f"Call {PHONE_DISPLAY}", "btn block")}</div>"""


def page(*, url, title, description, h_body, schema_nodes, trail=None, robots="index,follow",
         og_type="website", og_image=None, extra_head=""):
    """Return a complete HTML document."""
    canonical = DOMAIN + url
    graph = [n for n in schema_nodes if n]
    bc = breadcrumb_schema(trail, url) if trail else None
    if bc:
        graph.append(bc)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    assert len(title) <= 60, (url, len(title), title)
    assert len(description) <= 155, (url, len(description), description)
    return f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image or DOMAIN + '/assets/og-image.png'}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{og_image or DOMAIN + '/assets/og-image.png'}">
{extra_head}
<meta name="theme-color" content="#0b4f5c">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<style>{CRITICAL_CSS.strip()}</style>
<link rel="stylesheet" href="/assets/site.css" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="/assets/site.css"></noscript>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header_html()}
{breadcrumb_html(trail)}
<main id="main">
{h_body}
</main>
{footer_html()}
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


# ---------- schema helpers ----------

def org_node():
    return {
        "@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/",
        "logo": {"@type": "ImageObject", "url": DOMAIN + "/icon-512.png", "width": 512, "height": 512},
        "telephone": PHONE_TEL,
        "publishingPrinciples": DOMAIN + "/editorial-policy/",
        "description": f"{BRAND} is a referral service that connects property owners in Brea, CA with "
                       "independent local leak detection and plumbing providers.",
    }


def website_node():
    return {"@type": "WebSite", "@id": SITE_ID, "url": DOMAIN + "/", "name": BRAND,
            "publisher": {"@id": ORG_ID}, "inLanguage": "en-US"}


def area_nodes():
    return [
        {"@type": "City", "name": "Brea", "sameAs": "https://en.wikipedia.org/wiki/Brea,_California",
         "containedInPlace": {"@type": "AdministrativeArea", "name": "Orange County, California",
                              "sameAs": "https://en.wikipedia.org/wiki/Orange_County,_California"}},
    ] + [
        {"@type": "City", "name": n, "containedInPlace": {"@type": "AdministrativeArea",
                                                            "name": "Orange County, California" if s != "diamond-bar" else "Los Angeles County, California"}}
        for s, n, _ in LOCATIONS[4:]
    ]


def business_node():
    return {
        "@type": "HomeAndConstructionBusiness", "@id": BIZ_ID, "name": BRAND, "url": DOMAIN + "/",
        "telephone": PHONE_TEL, "image": DOMAIN + "/assets/og-image.png",
        "parentOrganization": {"@id": ORG_ID},
        "description": f"{BRAND} is a referral service. Calls are connected to independent local leak "
                       "detection and plumbing providers serving Brea and North Orange County, CA.",
        "areaServed": area_nodes(),
        "hasOfferCatalog": {
            "@type": "OfferCatalog", "name": "Leak detection services in Brea, CA",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n,
                                                   "url": f"{DOMAIN}/services/{s}/"}}
                for s, n, _ in SERVICES
            ],
        },
    }


def webpage_node(url, name, description, about=None, mentions=None, citation=None, page_type="WebPage"):
    node = {"@type": page_type, "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": name,
            "description": description, "isPartOf": {"@id": SITE_ID}, "inLanguage": "en-US",
            "dateModified": LAST_REVIEWED_ISO}
    if about:
        node["about"] = about
    if mentions:
        node["mentions"] = mentions
    if citation:
        node["citation"] = citation
    return node


def thing(name, wiki):
    return {"@type": "Thing", "name": name, "sameAs": wiki}


def faq_node(url, faqs):
    return {"@type": "FAQPage", "@id": DOMAIN + url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs]}


def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


def faq_html(faqs, heading):
    items = "".join(f"<details><summary>{esc(q)}</summary><div>{a}</div></details>" for q, a in faqs)
    return f'<section class="faq"><h2>{esc(heading)}</h2>{items}</section>'


def cta_box(text, sub=""):
    sub_html = f"<p>{sub}</p>" if sub else ""
    return f'<aside class="cta"><p class="cta-h">{text}</p>{sub_html}{tel_link()}</aside>'

BLOG = {
    "what-is-a-slab-leak": "What is a slab leak? Signs Brea homeowners notice first",
    "slab-leak-insurance-california": "Is a slab leak covered by homeowners insurance in California?",
    "slab-leak-repair-cost": "Slab leak repair cost: what drives the price",
    "how-to-check-water-meter-for-leak": "How to check your water meter for a leak",
    "slab-leak-repair-options": "Slab leak repair options: reroute, epoxy lining or repipe",
    "copper-pinhole-leaks-orange-county": "Why copper pipes get pinhole leaks in Orange County",
    "how-leak-detection-works": "How professional leak detection works: acoustic, thermal and tracer gas",
    "hot-water-slab-leak-signs": "Hot water slab leak warning signs",
    "pool-losing-water-evaporation-or-leak": "Pool losing water: evaporation or a leak?",
    "find-sprinkler-line-leak": "How to find a sprinkler line leak",
}
SVC_NAME = {s: n for s, n, _ in SERVICES}
LOC_NAME = {s: n for s, n, _ in LOCATIONS}
