"""Build the static site into /public. Run from anywhere: python3 _src/build.py"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "public")

from common import page, DOMAIN, BRAND, LAST_REVIEWED_ISO  # noqa: E402
import pages_home  # noqa: E402
import pages_support  # noqa: E402
import assets  # noqa: E402
import services_render  # noqa: E402
import locations  # noqa: E402
import glossary  # noqa: E402
import extlinks  # noqa: E402
import blog_hub  # noqa: E402
import blog_render  # noqa: E402
from posts_a import POSTS_A  # noqa: E402
from posts_b import POSTS_B  # noqa: E402
from locations_a import LOCATIONS_A  # noqa: E402
from locations_b import LOCATIONS_B  # noqa: E402
from services_a import SERVICES_A  # noqa: E402
from services_a_extra import EXTRA  # noqa: E402
from services_b import SERVICES_B  # noqa: E402
from services_b_extra import EXTRA_B  # noqa: E402
for _s in SERVICES_B:
    _s['gaps'] = _s['gaps'] + EXTRA_B.get(_s['slug'], [])
for _s in SERVICES_A:
    _e = EXTRA.get(_s['slug'], {})
    _s['gaps'] = _s['gaps'] + _e.get('gaps', [])
    _s['faqs'] = _s['faqs'] + _e.get('faqs', [])


def write(rel, content, mode="w"):
    path = os.path.join(OUT, rel.lstrip("/"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, mode, **({} if "b" in mode else {"encoding": "utf-8"})) as f:
        f.write(content)


def out_path(url):
    if url.endswith(".html"):
        return url
    return url.rstrip("/") + "/index.html" if url != "/" else "/index.html"


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    built = []

    home = dict(url=pages_home.URL, title=pages_home.TITLE, description=pages_home.DESC,
                h_body=pages_home.body(), schema_nodes=pages_home.schema(), trail=None)
    linkable = [services_render.render(x) for x in SERVICES_A + SERVICES_B] + [locations.render(x) for x in LOCATIONS_A + LOCATIONS_B]
    total_links = 0
    for d in linkable:
        d["h_body"], n = glossary.autolink(d["h_body"])
        total_links += n
    posts = []
    for p in POSTS_A + POSTS_B:
        d, wc = blog_render.render(p)
        d["h_body"], n = glossary.autolink(d["h_body"])
        total_links += n
        posts.append(d)
        for ext, data in blog_render.feature_images(p).items():
            write(f"assets/blog/{p['slug']}.{ext}", data, "wb")
        print(f"post {p['slug']}: {wc} words")
    ext_total = 0
    for d in posts + linkable + [home]:
        d["h_body"], n = extlinks.extlink(d["h_body"])
        ext_total += n
    print(f"external in-text links: {ext_total}")
    for d in posts + [home] + [fn() for fn in pages_support.ALL] + linkable + [locations.hub(), glossary.page(), blog_hub.page()]:
        write(out_path(d["url"]), page(**d))
        if d.get("robots", "index,follow").startswith("index"):
            built.append(d["url"])

    # sitemap: only pages that exist
    prio = {"/": "1.0", "/services/": "0.8"}
    prio.update({u: "0.9" for u in []})
    urls = "".join(
        f"<url><loc>{DOMAIN}{u}</loc><lastmod>{LAST_REVIEWED_ISO}</lastmod><priority>{prio.get(u, '0.9' if u.startswith('/services/') and u != '/services/' else ('0.8' if u.startswith('/locations/') else ('0.6' if u == '/glossary/' else ('0.7' if u.startswith('/blog/') else '0.3'))))}</priority></url>"
        for u in built)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    assets.write_all(write)
    print(f"Built {len(built)} indexable pages + 404 into {OUT}; glossary auto-links: {total_links}")


if __name__ == "__main__":
    main()
