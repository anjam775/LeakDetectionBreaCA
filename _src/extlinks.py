"""Contextual external links: link the first in-text mention of a cited organization or
source to the page it came from. Rules:
- only inside <p>, <li> and <td> text in main content, never in headings, existing links,
  the short-answer box, byline, sources list or legal boilerplate
- first mention per entity per page; at most MAX_PER_PAGE external links per page
- prefer the exact URL already listed in that page's Sources; fall back to a verified default
- open in a new tab with rel="noopener"
"""
import re

MAX_PER_PAGE = 5

# (phrases, domain to match in the page's sources, verified default URL or None)
ENTITIES = [
    (["California Department of Insurance", "Department of Insurance"], "insurance.ca.gov",
     "https://www.insurance.ca.gov/01-consumers/105-type/95-guides/03-res/Res-Ins-Guide.cfm"),
    (["Contractors State License Board", "CSLB"], "cslb.ca.gov",
     "https://www.cslb.ca.gov/about_us/library/licensing_classifications/Licensing_Classifications_Detail.aspx?Class=C-36"),
    (["City of Brea"], "cityofbrea.gov", "https://cityofbrea.gov/m/faq?cat=19"),
    (["EPA WaterSense", "U.S. EPA", "EPA"], "epa.gov", "https://www.epa.gov/watersense/fix-leak-week"),
    (["This Old House"], "thisoldhouse.com", None),
    (["Allstate"], "allstate.com", None),
    (["Latham Pool"], "lathampool.com", None),
    (["Virginia Tech"], "sciencenews.org", None),
    (["San Antonio Water System"], "saws.org", None),
    (["City of Fullerton"], "cityoffullerton.com", None),
    (["Golden State Water"], "gswater.com", None),
    (["Walnut Valley Water District"], "walnutvalleywater.gov", None),
    (["Yorba Linda Water District"], "Yorba_Linda_Water_District", None),
    (["historic resources register"], "breamuseum.org", None),
    (["Olinda Oil Museum"], "cityofbrea.gov/438", None),
    (["Carbon Canyon Regional Park"], "ocparks.com", None),
    (["Freeway Complex Fire"], "Freeway_Complex_Fire", None),
    (["Children's Museum at La Habra"], "lahabraca.gov/533", None),
    (["Bradford House"], "Bradford_House", None),
    (["Tri-City Regional Park"], "ocparks.com/parks/tri_city", None),
    (["Nixon"], "ylpl.org", None),
    (["Blue Ridge Fire"], "abc7.com", None),
    (["calling 811", "call 811", "contacting 811"], "digalert.org", "https://www.digalert.org/"),
]

SKIP_P = re.compile(r'class="(answer|byline|scope|reviewed|doc|cta-h)"')


def _page_sources(html):
    m = re.search(r'<section class="sources">(.*?)</section>', html, re.S)
    return re.findall(r'href="(https?://[^"]+)"', m.group(1)) if m else []


def extlink(html):
    sources = _page_sources(html)
    done, count = set(), 0

    def url_for(domain, default):
        for u in sources:
            if domain in u:
                return u
        return default

    def link_block(m):
        nonlocal count
        open_tag, inner, close = m.group(1), m.group(2), m.group(3)
        if count >= MAX_PER_PAGE or SKIP_P.search(open_tag):
            return m.group(0)
        parts = re.split(r"(<[^>]+>)", inner)
        in_a = 0
        for i, part in enumerate(parts):
            if part.startswith("<"):
                if re.match(r"<a\b", part):
                    in_a += 1
                elif part.startswith("</a"):
                    in_a -= 1
                continue
            if in_a or count >= MAX_PER_PAGE:
                continue
            for idx, (phrases, domain, default) in enumerate(ENTITIES):
                if idx in done:
                    continue
                url = url_for(domain, default)
                if not url:
                    continue
                for ph in phrases:
                    mm = re.search(r"(?<![\w-])(" + re.escape(ph) + r")(?![\w-])", part)
                    if mm:
                        part = (part[:mm.start()] + f'<a class="ext" href="{url}" target="_blank" rel="noopener">'
                                + mm.group(1) + "</a>" + part[mm.end():])
                        parts[i] = part
                        done.add(idx)
                        count += 1
                        break
                if idx in done:
                    break
        return open_tag + "".join(parts) + close

    body = html
    # never touch the sources list itself
    head, sep, tail = body.partition('<section class="sources">')
    head = re.sub(r"(<(?:p|li|td)(?:\s[^>]*)?>)(.*?)(</(?:p|li|td)>)", link_block, head, flags=re.S)
    return head + sep + tail, count
