"""Final site audit (Local Service Site criteria Parts 8, 11, 12; Blog criteria Parts 7, 11, 12).
Run: python3 _src/final_audit.py   (after python3 _src/build.py and python3 _src/audit.py)
"""
import json
import os
import re
import sys
from collections import defaultdict, deque

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")
DOMAIN = "https://leakdetectionbreaca.us"
GENERIC = {"click here", "read more", "here", "learn more", "more", "this page", "link"}


def rel_of(path):
    r = "/" + os.path.relpath(path, ROOT).replace(os.sep, "/")
    return r[:-10] if r.endswith("index.html") else r


def main_html(h):
    m = re.search(r"<main[^>]*>(.*)</main>", h, re.S)
    return m.group(1) if m else ""


def strip_auto(m):
    """Remove auto sections (cards, pills, breadcrumbs) to isolate in-text links."""
    m = re.sub(r'<a class="card".*?</a>', "", m, flags=re.S)
    m = re.sub(r'<ul class="(pills|areas)".*?</ul>', "", m, flags=re.S)
    m = re.sub(r'<a class="btn[^"]*".*?</a>', "", m, flags=re.S)
    m = re.sub(r'<dl class="gloss">.*?</dl>', "", m, flags=re.S)
    return m


def main():
    pages = {}
    for dp, _, fs in os.walk(ROOT):
        for f in fs:
            if f.endswith(".html"):
                p = os.path.join(dp, f)
                pages[rel_of(p)] = open(p, encoding="utf-8").read()
    issues, notes = [], []
    ids = {u: set(re.findall(r'\sid="([^"]+)"', h)) for u, h in pages.items()}

    # ---- links: broken, anchors, graph
    graph = defaultdict(set)
    inbound_text = defaultdict(set)
    anchors_to = defaultdict(set)
    for u, h in pages.items():
        for href, txt in re.findall(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', h, re.S):
            if href.startswith(("tel:", "mailto:", "http://", "https://", "#")):
                if href.startswith("#") and href[1:] and href[1:] not in ids[u]:
                    issues.append(f"{u}: in-page anchor {href} missing")
                continue
            path, _, frag = href.partition("#")
            target = path or u
            if target not in pages and not os.path.exists(os.path.join(ROOT, target.lstrip("/"))):
                issues.append(f"{u}: broken link {href}")
                continue
            if frag and target in ids and frag not in ids[target]:
                issues.append(f"{u}: broken anchor {href}")
            graph[u].add(target)
            t = re.sub(r"<[^>]+>", "", txt).strip().lower()
            if t in GENERIC:
                issues.append(f"{u}: generic anchor '{t}' -> {href}")
        # in-text links only
        for href, txt in re.findall(r'<a\b[^>]*href="([^"#]+)/?(?:#[^"]*)?"[^>]*>(.*?)</a>', strip_auto(main_html(h)), re.S):
            t = href if href.endswith("/") else href + "/"
            if t != u:
                inbound_text[t].add(u)
                anchors_to[t].add(re.sub(r"<[^>]+>", "", txt).strip().lower())

    # ---- external link hygiene
    for u, h in pages.items():
        for tag in re.findall(r'<a\b[^>]*href="https?://[^"]+"[^>]*>', main_html(h)):
            if 'rel="noopener"' not in tag:
                issues.append(f"{u}: external link without rel=noopener")
    # ---- click depth (BFS from home), orphans
    depth = {"/": 0}
    q = deque(["/"])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v in pages and v not in depth:
                depth[v] = depth[u] + 1
                q.append(v)
    indexable = [u for u, h in pages.items() if 'content="index,follow"' in h]
    for u in indexable:
        if u not in depth:
            issues.append(f"{u}: orphan (not reachable from home)")
        elif depth[u] > 2:
            issues.append(f"{u}: click depth {depth[u]} (> 2)")
        linked_from = [x for x in pages if u in graph[x] and x != u]
        if u != "/" and not linked_from:
            issues.append(f"{u}: no inbound links")

    # ---- in-text inbound minimum (services, locations, posts) + anchor variety
    money = [u for u in indexable if re.match(r"^/(services|locations|blog)/[^/]+/$", u)]
    low = []
    for u in money:
        n = len(inbound_text[u])
        if n < 3:
            issues.append(f"{u}: only {n} in-text inbound links (min 3)")
        low.append((n, u))
        if u.startswith("/blog/") and len(anchors_to[u]) < 2:
            issues.append(f"{u}: reached with only {len(anchors_to[u])} anchor phrase(s) (min 2)")

    # ---- schema, meta, images, sizes
    for u, h in pages.items():
        lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
        for blob in lds:
            try:
                data = json.loads(blob)
            except Exception as e:  # noqa: BLE001
                issues.append(f"{u}: invalid JSON-LD {e}")
                continue
            graph_nodes = data.get("@graph", [data])
            defined = {n.get("@id") for n in graph_nodes if isinstance(n, dict) and n.get("@id") and len(n) > 1}
            text = json.dumps(data)
            for ref in set(re.findall(r'\{"@id": "([^"]+)"\}', text)):
                if ref not in defined and not ref.startswith(DOMAIN + "/blog/#blog"):
                    issues.append(f"{u}: schema @id reference not defined on page: {ref}")
            for bad in ("AggregateRating", '"Review"', "openingHours", '"geo"', '"address"'):
                if bad in text:
                    issues.append(f"{u}: forbidden schema item {bad}")
            for n in graph_nodes:
                if n.get("@type") == "FAQPage":
                    for qn in n["mainEntity"]:
                        if qn["name"] not in h.replace("&#x27;", "'").replace("&amp;", "&").replace("&quot;", '"'):
                            issues.append(f"{u}: FAQ question not visible: {qn['name'][:50]}")
        if u == "/404.html":
            if 'content="noindex' not in h:
                issues.append("404 should be noindex")
            continue
        for tag in ('rel="canonical"', 'property="og:title"', 'property="og:image"', 'name="twitter:card"', 'lang="en-US"'):
            if tag not in h:
                issues.append(f"{u}: missing {tag}")
        canon = re.search(r'rel="canonical" href="([^"]+)"', h)
        if canon and canon.group(1) != DOMAIN + u:
            issues.append(f"{u}: canonical {canon.group(1)} != {DOMAIN + u}")
        for img in re.findall(r"<img\b[^>]*>", h):
            if 'alt="' not in img or 'width="' not in img or 'height="' not in img:
                issues.append(f"{u}: image missing alt/width/height")
        kb = len(h.encode()) / 1024
        if kb > 100:
            issues.append(f"{u}: HTML {kb:.0f} KB (> 100 KB)")
        if u.startswith("/blog/") and u != "/blog/" and 'property="og:type" content="article"' not in h:
            issues.append(f"{u}: post missing og:type article")

    # ---- assets
    for dp, _, fs in os.walk(ROOT):
        for f in fs:
            p = os.path.join(dp, f)
            kb = os.path.getsize(p) / 1024
            if f.endswith((".png", ".jpg", ".webp")) and kb > 200:
                issues.append(f"{rel_of(p)}: image {kb:.0f} KB (> 200 KB)")
    js = os.path.getsize(os.path.join(ROOT, "assets/site.js")) / 1024
    css = os.path.getsize(os.path.join(ROOT, "assets/site.css")) / 1024
    if js > 10:
        issues.append(f"site.js {js:.1f} KB (> 10 KB)")

    # ---- sitemap vs pages
    sm = open(os.path.join(ROOT, "sitemap.xml")).read()
    locs = {l.replace(DOMAIN, "") for l in re.findall(r"<loc>([^<]+)</loc>", sm)}
    for u in indexable:
        if u not in locs:
            issues.append(f"sitemap missing {u}")
    for l in locs:
        if l not in pages:
            issues.append(f"sitemap lists non-page {l}")
    if "Sitemap:" not in open(os.path.join(ROOT, "robots.txt")).read():
        issues.append("robots.txt missing Sitemap line")

    # ---- report
    maxd = max(depth[u] for u in indexable if u in depth)
    print(f"Pages: {len(pages)} HTML ({len(indexable)} indexable) | max click depth {maxd} | JS {js:.1f} KB | CSS {css:.1f} KB")
    print(f"Largest HTML: {max((len(h.encode())//1024, u) for u, h in pages.items())}")
    print("Fewest in-text inbound links (services/locations/posts):")
    for n, u in sorted(low)[:6]:
        print(f"   {n:2}  {u}")
    print(f"\nFINAL AUDIT ISSUES ({len(issues)}):")
    for i in issues:
        print("  -", i)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
