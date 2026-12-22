"""Self-audit for the built site (criteria Part 12). Run: python3 _src/audit.py"""
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")

BANNED = ["24/7", "24 hours a day", "24-hour", "around the clock", "day or night", "any time", "anytime",
          "any hour", "open now", "live person", "live agent", "real person", "talk to a person", "we answer",
          "answered", "pick up", "picks up", "our team", "our crew", "our technician", "dispatch",
          "arrival window", "certified", "iicrc-certified", "licensed technicians", "insured and bonded",
          "5-star", "award-winning", "minutes away", "60 minutes", "free estimate", "years in business",
          "10+ years", "based in", "home base", "placeholder", "lorem", "coming soon", "example.com"]
WE_PAT = re.compile(r"(?<![.\w])(we|our|us)\b", re.I)


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text, self.main, self.links, self.heads, self.ld, self._ld = [], [], [], [], [], False
        self._in_main = 0
        self._skip = 0
        self.title = ""
        self._t = False
        self.imgs_noalt = 0
        self.h1 = 0
        self.meta = {}

    def handle_starttag(self, t, a):
        a = dict(a)
        if t == "main":
            self._in_main += 1
        if t in ("script", "style"):
            self._skip += 1
            if a.get("type") == "application/ld+json":
                self._ld = True
        if t == "a" and a.get("href"):
            self.links.append(a["href"])
        if re.fullmatch(r"h[1-6]", t):
            self.heads.append(int(t[1]))
            if t == "h1":
                self.h1 += 1
        if t == "title" and not getattr(self, "_done_title", False):
            self._t = True
        if t == "img" and not a.get("alt"):
            self.imgs_noalt += 1
        if t == "meta" and a.get("name"):
            self.meta[a["name"]] = a.get("content", "")

    def handle_endtag(self, t):
        if t == "main":
            self._in_main -= 1
        if t in ("script", "style"):
            self._skip -= 1
            self._ld = False
        if t == "title":
            self._t = False
            self._done_title = True
        if t in ("p", "li", "h1", "h2", "h3", "h4", "td", "th", "summary", "a", "div", "span", "ul", "ol"):
            self.main.append(" . ") if self._in_main else None

    def handle_data(self, d):
        if self._ld:
            self.ld.append(d)
            return
        if self._t:
            self.title += d
        if self._skip:
            return
        self.text.append(d)
        if self._in_main:
            self.main.append(d)


def syllables(w):
    w = w.lower()
    v = re.findall(r"[aeiouy]+", w)
    n = len(v) - (1 if w.endswith("e") and len(v) > 1 else 0)
    return max(1, n)


def fk(text):
    sents = max(1, len([x for x in re.split(r"[.!?:](?:\s|$)", text) if re.search(r"[A-Za-z]", x)]))
    words = re.findall(r"[A-Za-z']+", text)
    if not words:
        return 0
    syl = sum(syllables(w) for w in words)
    return 0.39 * len(words) / sents + 11.8 * syl / len(words) - 15.59


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SERVICES  # noqa: E402
CARD_DESCS = {d for _, _, d in SERVICES}


def main():
    files = []
    for dp, _, fs in os.walk(ROOT):
        for f in fs:
            if f.endswith(".html"):
                files.append(os.path.join(dp, f))
    existing = set()
    for f in files:
        rel = "/" + os.path.relpath(f, ROOT).replace("index.html", "")
        existing.add(rel)
    issues, pending = [], set()
    titles, metas = {}, {}
    for f in sorted(files):
        rel = "/" + os.path.relpath(f, ROOT).replace("index.html", "")
        p = P()
        p.feed(open(f, encoding="utf-8").read())
        full = " ".join(p.text)
        main = re.sub(r"\s+", " ", " ".join(p.main))
        words = len(re.findall(r"\b[\w'’-]+\b", main.replace(" . ", " ")))
        low = full.lower()
        for b in BANNED:
            if b in low:
                issues.append(f"{rel}: banned wording '{b}'")
        for m in WE_PAT.finditer(full):
            ctx = full[max(0, m.start() - 30): m.end() + 30].replace("\n", " ")
            issues.append(f"{rel}: first-person '{m.group(0)}' … {ctx}")
        lic = [m.start() for m in re.finditer(r"\blicensed\b", low)]
        for i in lic:
            ctx = low[max(0, i - 60): i + 60]
            if not re.search(r"plumb|contractor|law|cslb|board|regulat|classification|licensing and insurance|holds licenses|license number|license status|their own|its own", ctx):
                issues.append(f"{rel}: 'licens' context check … {ctx.strip()}")
        if p.h1 != 1:
            issues.append(f"{rel}: {p.h1} H1 tags")
        prev = 0
        for h in p.heads:
            if prev and h > prev + 1:
                issues.append(f"{rel}: skipped heading level h{prev}->h{h}")
            prev = h
        if p.imgs_noalt:
            issues.append(f"{rel}: {p.imgs_noalt} images without alt")
        for blob in p.ld:
            try:
                json.loads(blob)
            except Exception as e:  # noqa: BLE001
                issues.append(f"{rel}: invalid JSON-LD {e}")
        for l in p.links:
            if l.startswith("/") and not l.startswith("//"):
                path = l.split("#")[0]
                if path and path not in existing and not os.path.exists(os.path.join(ROOT, path.lstrip("/"))):
                    pending.add(path)
        t, d = p.title.strip(), p.meta.get("description", "")
        titles.setdefault(t, []).append(rel)
        metas.setdefault(d, []).append(rel)
        print(f"{rel:28} words={words:5}  FK={fk(main):4.1f}  title={len(t):2}  meta={len(d):3}")
    # duplicate paragraphs (14+ words) across pages, main content only
    import glob
    seen = {}
    for f in sorted(files):
        rel = "/" + os.path.relpath(f, ROOT).replace("index.html", "")
        h = open(f, encoding="utf-8").read()
        m = re.search(r"<main[^>]*>(.*)</main>", h, re.S)
        for para in re.findall(r"<p(?:\s[^>]*)?>(.*?)</p>", m.group(1) if m else "", re.S):
            t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", para)).strip()
            if len(t.split()) >= 14 and not t.startswith(("Last reviewed", "By Brea Leak Pros Editorial", "This is general information", "About this article")) and t not in CARD_DESCS:
                seen.setdefault(t, set()).add(rel)
    for t, pages in seen.items():
        if len(pages) > 1:
            issues.append(f"duplicate paragraph on {sorted(pages)}: {t[:70]}…")
    # location uniqueness: 5-word shingles, main content minus shared auto sections
    def shingles(f):
        h = open(f, encoding="utf-8").read()
        m = re.search(r"<main[^>]*>(.*)</main>", h, re.S).group(1)
        m = m.split("<h2>Leak detection services in")[0]
        t = re.findall(r"[a-z0-9']+", re.sub(r"<[^>]+>", " ", m).lower())
        return {" ".join(t[i:i+5]) for i in range(len(t) - 4)}
    locs = [f for f in files if "/locations/" in f and not f.endswith("locations/index.html")]
    sh = {f: shingles(f) for f in locs}
    for a in locs:
        worst = 0
        for b in locs:
            if a != b and sh[a]:
                worst = max(worst, len(sh[a] & sh[b]) / len(sh[a]))
        uniq = 100 * (1 - worst)
        rel = "/" + os.path.relpath(a, ROOT).replace("index.html", "")
        print(f"UNIQUE {rel:52} {uniq:5.1f}%")
        if uniq < 60:
            issues.append(f"{rel}: only {uniq:.1f}% unique vs other location pages")
    for k, v in list(titles.items()) + list(metas.items()):
        if len(v) > 1:
            issues.append(f"duplicate title/meta on {v}")
    print("\nLinks to pages not built yet (expected until later builds):")
    for x in sorted(pending):
        print("  ", x)
    print(f"\nISSUES ({len(issues)}):")
    for i in issues:
        print("  -", i)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
