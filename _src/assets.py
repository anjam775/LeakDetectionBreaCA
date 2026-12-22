"""CSS, JS, icons, social image and Cloudflare config files."""
import io
import json

from common import BRAND, LOGO_SVG

SITE_CSS = """
.crumbs{font-size:.9rem;color:#46565e;padding-top:14px}.crumbs a{color:#0b4f5c}
nav.main .dd{position:relative}
nav.main .sub{display:none;position:absolute;left:0;top:100%;background:#fff;border:1px solid #d6e2e0;border-radius:10px;
padding:8px;min-width:290px;box-shadow:0 10px 30px rgba(8,58,68,.12);flex-direction:column;align-items:stretch}
nav.main .dd:hover .sub,nav.main .dd:focus-within .sub{display:flex}
nav.main .sub a{font-weight:500}
.content{padding-bottom:20px}.content.narrow{max-width:820px}
.content>p,.content li{max-width:78ch}
.answer{font-size:1.12rem;background:#f1f6f5;border-left:5px solid #0b4f5c;padding:16px 18px;border-radius:8px;margin-top:32px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;margin:18px 0}
.card{display:block;border:1px solid #d6e2e0;border-radius:12px;padding:18px;text-decoration:none;color:#14232b;background:#fff;transition:border-color .15s,box-shadow .15s}
.card:hover,.card:focus{border-color:#0b4f5c;box-shadow:0 6px 18px rgba(8,58,68,.1);color:#14232b}
.card h3{margin:0 0 6px;color:#083a44;font-size:1.08rem}.card p{margin:0 0 10px;color:#46565e;font-size:.97rem}
.card .more{font-weight:700;color:#a85a24;font-size:.92rem}
.steps{padding-left:22px}.steps li{margin:0 0 10px}
.checks{list-style:none;padding:0}.checks li{position:relative;padding-left:30px;margin:0 0 8px}
.checks li:before{content:"";position:absolute;left:4px;top:.45em;width:12px;height:7px;border-left:3px solid #0b4f5c;border-bottom:3px solid #0b4f5c;transform:rotate(-45deg)}
.cta{background:#083a44;color:#fff;border-radius:14px;padding:22px 24px;margin:32px 0}
.cta .cta-h{font-size:1.25rem;font-weight:800;margin:0 0 6px}.cta p{margin:0 0 14px;color:#e3efed}
.tablewrap{overflow-x:auto;margin:16px 0}
table{border-collapse:collapse;width:100%;min-width:560px;font-size:.97rem}
th,td{border:1px solid #d6e2e0;padding:10px 12px;text-align:left;vertical-align:top}
thead th{background:#0b4f5c;color:#fff}tbody tr:nth-child(even){background:#f7faf9}
.areas{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:8px}
.areas li{border:1px solid #d6e2e0;border-radius:10px;padding:10px 12px}.areas .zip{color:#46565e;font-size:.9rem}
.faq details{border:1px solid #d6e2e0;border-radius:10px;margin:0 0 10px;background:#fff}
.faq summary{cursor:pointer;font-weight:700;padding:14px 16px;color:#083a44}
.faq details>div{padding:0 16px 14px}
.sources ul{padding-left:20px}.reviewed{font-size:.92rem;color:#46565e}
.doc{font-size:.95rem;color:#46565e;background:#f1f6f5;padding:10px 14px;border-radius:8px}
.bigtel a{font-size:1.8rem;font-weight:800;text-decoration:none;display:inline-flex;gap:10px;align-items:center}
.callband{background:#0b4f5c;color:#fff;padding:36px 0;margin-top:40px;text-align:center}
.callband h2{color:#fff;margin:0 0 8px}.callband p{color:#e3efed;margin:0 0 16px}
footer.site{background:#0d2a31;color:#d6e6e3;padding:40px 0 10px;font-size:.95rem}
footer.site a{color:#f2f8f7}footer.site a:hover{color:#f0b07f}
footer.site h3{color:#fff;font-size:1rem;margin:0 0 10px}
footer.site ul{list-style:none;padding:0;margin:0}footer.site li{margin:0 0 6px}
.fgrid{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:28px}
.logo.light{color:#fff}.ftel{font-size:1.2rem;font-weight:800}
.disclosure{border-top:1px solid #2c4a51;margin-top:26px;padding-top:14px;font-size:.86rem;color:#c3d6d2}
.mcall{display:none}
.hero.sm{padding:32px 0 26px}
.az{display:flex;flex-wrap:wrap;gap:6px;margin:18px 0;position:sticky;top:66px;background:#fff;padding:8px 0;z-index:5}
.az a{display:inline-block;min-width:34px;text-align:center;padding:6px 8px;border:1px solid #d6e2e0;border-radius:8px;text-decoration:none;font-weight:700}
dl.gloss dt{font-weight:800;color:#083a44;margin-top:18px;scroll-margin-top:130px}
dl.gloss dd{margin:4px 0 0 0}
a.gl{text-decoration-style:dotted}
.post{max-width:820px}.post h1{margin-top:24px}
.byline{color:#46565e;font-size:.95rem;margin:0 0 16px}
.feat{width:100%;height:auto;border-radius:12px;display:block}
.scope{font-size:.93rem;color:#46565e;font-style:italic}
.author{background:#f1f6f5;border-radius:10px;padding:14px 16px;margin:24px 0;font-size:.95rem}
.finalcta{font-size:1.08rem}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.pills{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.pills a{display:inline-block;border:1px solid #d6e2e0;border-radius:999px;padding:7px 14px;text-decoration:none;font-weight:600}
.pills a:hover{border-color:#0b4f5c}
.localnote{background:#fbf3ec;border-left:5px solid #a85a24;padding:14px 16px;border-radius:8px}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid #a85a24;outline-offset:2px}
@media (max-width:960px){
 .fgrid{grid-template-columns:1fr 1fr}
 nav.main .sub{position:static;display:flex;box-shadow:none;border:0;padding:0 0 0 12px;min-width:0}
 .mcall{display:block;position:fixed;left:0;right:0;bottom:0;padding:8px 12px;background:#fff;border-top:1px solid #d6e2e0;z-index:60}
 .btn.block{display:flex;justify-content:center;width:100%}
}
@media (max-width:560px){.fgrid{grid-template-columns:1fr}}
@media (max-width:760px){.two{grid-template-columns:1fr}}
"""

SITE_JS = """(function(){var b=document.querySelector('.menu-toggle'),n=document.getElementById('mainnav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}})();
"""

HEADERS = """/assets/*
  Cache-Control: public, max-age=31536000, immutable
/*.png
  Cache-Control: public, max-age=2592000
/*
  Cache-Control: public, max-age=300, must-revalidate
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY
  Permissions-Policy: geolocation=(), camera=(), microphone=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'
https://:project.pages.dev/*
  X-Robots-Tag: noindex
"""

REDIRECTS = """/index.html / 301
/home / 301
/services /services/ 301
/locations /locations/ 301
/blog /blog/ 301
/about /about/ 301
/contact /contact/ 301
"""

FAVICON = LOGO_SVG.replace(' aria-hidden="true" width="34" height="34"', ' xmlns="http://www.w3.org/2000/svg"')


def _draw_logo(size):
    from PIL import Image, ImageDraw
    s = size / 64.0
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=int(14 * s), fill=(11, 79, 92, 255))
    # droplet: triangle top + circle bottom
    d.ellipse([18 * s, 23 * s, 46 * s, 51 * s], fill=(232, 244, 242, 255))
    d.polygon([(32 * s, 12 * s), (19.5 * s, 32 * s), (44.5 * s, 32 * s)], fill=(232, 244, 242, 255))
    d.line([(12 * s, 50 * s), (52 * s, 50 * s)], fill=(200, 116, 58, 255), width=max(2, int(5 * s)))
    d.ellipse([27.5 * s, 45.5 * s, 36.5 * s, 54.5 * s], fill=(200, 116, 58, 255))
    return im


def _png(im):
    b = io.BytesIO()
    im.save(b, "PNG")
    return b.getvalue()


def _og():
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (8, 58, 68))
    d = ImageDraw.Draw(im)
    d.rectangle([0, H - 18, W, H], fill=(200, 116, 58))
    logo = _draw_logo(150)
    im.paste(logo, (80, 80), logo)

    def font(sz, bold=True):
        for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
            try:
                return ImageFont.truetype(p, sz)
            except OSError:
                pass
        return ImageFont.load_default()
    d.text((260, 112), BRAND, font=font(64), fill=(255, 255, 255))
    d.text((80, 290), "Leak Detection in Brea, CA", font=font(72), fill=(255, 255, 255))
    d.text((80, 390), "Slab, wall, water line, pool & irrigation leaks", font=font(38, False), fill=(214, 236, 232))
    d.text((80, 460), "Independent local providers · North Orange County", font=font(34, False), fill=(240, 176, 127))
    b = io.BytesIO()
    im.save(b, "PNG")
    return b.getvalue()


def write_all(write):
    write("assets/site.css", " ".join(SITE_CSS.split()))
    write("assets/site.js", SITE_JS)
    write("_headers", HEADERS)
    write("_redirects", REDIRECTS)
    write("favicon.svg", FAVICON)
    write("favicon-32.png", _png(_draw_logo(32)), "wb")
    write("apple-touch-icon.png", _png(_draw_logo(180)), "wb")
    write("icon-192.png", _png(_draw_logo(192)), "wb")
    write("icon-512.png", _png(_draw_logo(512)), "wb")
    write("assets/og-image.png", _og(), "wb")
    write("site.webmanifest", json.dumps({
        "name": BRAND, "short_name": "Brea Leak Pros", "start_url": "/", "display": "standalone",
        "background_color": "#ffffff", "theme_color": "#0b4f5c",
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
