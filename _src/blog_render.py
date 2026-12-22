"""Blog post blueprint (Blog Post Criteria Part 5) and featured images."""
import io
import re
from common import *  # noqa: F401,F403

PUBLISHED = "December 21, 2026"
PUBLISHED_ISO = "2026-12-21"
EDITORIAL = f"{BRAND} Editorial"


def words(html):
    return len(re.findall(r"\b[\w'’-]+\b", re.sub(r"<[^>]+>", " ", html)))


def render(p):
    slug = p["slug"]
    url = f"/blog/{slug}/"
    sections = ""
    for i, (h, body) in enumerate(p["sections"]):
        sections += f"<h2>{h}</h2>{body}"
        if i == p.get("cta_after", 0):
            sections += cta_box(*p["cta_mid"])
    sources = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in p["sources"])
    related_cards = "".join(
        f'<a class="card" href="/blog/{r}/"><h3>{esc(BLOG[r])}</h3><span class="more">Read the guide</span></a>' for r in p["related_cards"])
    main_text = p["short"] + p["opening"] + "".join(b for _, b in p["sections"]) + p["prevention"] + p["local"] + p["related"] + p["call_when"] + "".join(q + a for q, a in p["faqs"])
    wc = words(main_text)
    mins = max(1, round(wc / 230))
    img = f"/assets/blog/{slug}"
    body = f"""
<article class="wrap content post">
<h1>{esc(p['h1'])}</h1>
<p class="byline">By {EDITORIAL} · Published {PUBLISHED} · Updated {PUBLISHED} · {mins} min read</p>
<picture><source srcset="{img}.webp" type="image/webp"><img class="feat" src="{img}.jpg" width="1200" height="630" alt="{esc(p['alt'])}" fetchpriority="high"></picture>
<p class="answer"><strong>Short answer:</strong> {p['short']}</p>
{p['opening']}
<p class="scope">This is general information, not plumbing, legal or insurance advice. Every home and every policy is different.</p>
{sections}
<h2>{p['prevention_title']}</h2>
{p['prevention']}
<p class="localnote"><strong>Local note:</strong> {p['local']}</p>
<p><strong>Related reading:</strong> {p['related']}</p>
<h2>When should you call a leak detection professional?</h2>
{p['call_when']}
<p class="finalcta"><strong>{p['final_cta']}</strong> Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> to reach a local leak detection provider.</p>
{faq_html(p['faqs'], p['faq_title'])}
<section class="sources"><h2>Sources</h2><ul>{sources}</ul></section>
<aside class="author"><p><strong>About this article.</strong> Written by {EDITORIAL} and checked against the sources listed above. Last updated {PUBLISHED}. General information, not legal, insurance or professional advice. Read the <a href="/editorial-policy/">editorial policy</a> and the <a href="/disclaimer/">disclaimer</a>.</p></aside>
<h2>Related guides</h2>
<div class="cards">{related_cards}</div>
</article>
"""
    about = [thing(*p["about"])]
    mentions = [thing(*m) for m in p["mentions"]]
    posting = {
        "@type": "BlogPosting", "@id": DOMAIN + url + "#article", "headline": p["h1"], "description": p["desc"],
        "image": {"@type": "ImageObject", "url": f"{DOMAIN}{img}.jpg", "width": 1200, "height": 630},
        "datePublished": PUBLISHED_ISO, "dateModified": PUBLISHED_ISO,
        "author": {"@type": "Organization", "name": EDITORIAL, "url": DOMAIN + "/editorial-policy/"},
        "publisher": {"@id": ORG_ID}, "inLanguage": "en-US", "wordCount": wc,
        "mainEntityOfPage": {"@id": DOMAIN + url + "#webpage"}, "isPartOf": {"@id": DOMAIN + "/blog/#blog"},
        "citation": [u for _, u in p["sources"]],
    }
    nodes = [org_node(), website_node(),
             webpage_node(url, p["title"], p["desc"], about=about, mentions=mentions),
             posting, faq_node(url, p["faqs"])]
    extra = (f'<meta property="article:published_time" content="{PUBLISHED_ISO}T08:00:00-08:00">\n'
             f'<meta property="article:modified_time" content="{PUBLISHED_ISO}T08:00:00-08:00">')
    return dict(url=url, title=p["title"], description=p["desc"], h_body=body, schema_nodes=nodes,
                trail=[("Blog", "/blog/"), (p["crumb"], url)], og_type="article",
                og_image=f"{DOMAIN}{img}.jpg", extra_head=extra), wc


def feature_images(p):
    """1200x630 branded image (WebP + JPG) with the H1 and category label."""
    from PIL import Image, ImageDraw, ImageFont
    from assets import _draw_logo
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (8, 58, 68))
    d = ImageDraw.Draw(im)
    for i in range(0, W, 60):  # subtle pipe pattern
        d.line([(i, H - 120), (i + 30, H - 120)], fill=(12, 70, 82), width=6)
    d.rectangle([0, H - 14, W, H], fill=(200, 116, 58))
    logo = _draw_logo(84)
    im.paste(logo, (70, 60), logo)
    f = lambda sz, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", sz)
    d.text((172, 80), BRAND, font=f(40), fill=(255, 255, 255))
    d.rounded_rectangle([70, 190, 70 + 24 * len(p["category"]) + 40, 236], radius=22, fill=(200, 116, 58))
    d.text((90, 198), p["category"].upper(), font=f(26), fill=(255, 255, 255))
    # wrap the H1
    words_ = p["h1"].split()
    lines, cur = [], ""
    for w in words_:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f(58)) > 1060:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    y = 270
    for ln in lines[:4]:
        d.text((70, y), ln, font=f(58), fill=(255, 255, 255))
        y += 72
    d.text((70, H - 80), "Guides for Brea & North Orange County homeowners", font=f(28, False), fill=(214, 236, 232))
    out = {}
    for fmt, kw in (("webp", dict(quality=80)), ("jpg", dict(quality=82, optimize=False))):
        b = io.BytesIO()
        im.save(b, "WEBP" if fmt == "webp" else "JPEG", **kw)
        out[fmt] = b.getvalue()
    return out
