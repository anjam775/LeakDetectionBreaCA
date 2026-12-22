"""Glossary (criteria Parts 6 and 7) and glossary auto-linking."""
import re
from common import *  # noqa: F401,F403

S = "/services/"
# (term, definition, best page)
TERMS = [
 ("ABS pipe", "Black plastic pipe (acrylonitrile butadiene styrene) used for drain, waste and vent lines in many homes built from the 1970s on.", S + "sewer-line-leak-detection/"),
 ("Acoustic leak detection", "Finding a leak by listening for the sound of water escaping a pressurized pipe, using ground microphones and amplified sensors.", S + "slab-leak-detection/"),
 ("Angle stop", "The small shutoff valve under a sink or behind a toilet that controls water to that fixture.", S + "hidden-water-leak-detection/"),
 ("Anti-siphon valve", "An irrigation valve with a built-in device that keeps yard water from flowing back into the drinking water supply.", S + "irrigation-leak-detection/"),
 ("Backflow preventer", "An assembly that stops water from flowing backward from an irrigation or other system into the public water supply.", S + "irrigation-leak-detection/"),
 ("Belly", "A sagging section of sewer pipe where water and waste collect instead of flowing downhill.", S + "sewer-line-leak-detection/"),
 ("Borescope", "A small camera on a flexible tube that is pushed through a tiny hole to look inside a wall or ceiling.", S + "hidden-water-leak-detection/"),
 ("Bucket test", "A simple pool test that compares the pool's water loss with a bucket of pool water on the step to tell evaporation from a leak.", "/blog/pool-losing-water/"),
 ("Cast iron pipe", "Heavy metal drain and sewer pipe common in mid-century homes; it can corrode, scale and crack with age.", S + "sewer-line-leak-detection/"),
 ("Cleanout", "A capped opening in a drain or sewer line that gives access for clearing clogs and running a camera.", S + "sewer-line-leak-detection/"),
 ("Copper pipe", "Metal water supply pipe used in most homes from the 1950s to the 2000s; it lasts decades but can develop pinhole leaks.", S + "repiping/"),
 ("CPVC", "Chlorinated polyvinyl chloride, a rigid plastic pipe sometimes used for hot and cold water supply lines.", S + "repiping/"),
 ("CSLB", "The Contractors State License Board, the California agency that licenses contractors. Its website has a free license lookup.", "/services/"),
 ("C-36 license", "The California contractor license classification for plumbing contractors.", "/services/"),
 ("Cured-in-place pipe", "A trenchless repair (CIPP) that pulls a resin-soaked liner into an old pipe and cures it into a new pipe inside the old one.", S + "sewer-line-leak-detection/"),
 ("Diaphragm", "The rubber seal inside an irrigation valve that opens and closes the zone; a torn diaphragm causes slow leaks.", S + "irrigation-leak-detection/"),
 ("Direct-access repair", "A slab leak fix that opens a small section of the floor over the leak to replace the damaged pipe.", S + "slab-leak-repair/"),
 ("Drip irrigation", "A watering system that delivers water slowly through thin tubing and emitters at the base of plants.", S + "irrigation-leak-detection/"),
 ("Dye test", "Adding food coloring or leak-detection dye to a toilet tank or near a pool fitting to see where water is moving.", S + "pool-leak-detection/"),
 ("Electronic line locator", "A tool that traces the path of a buried or under-slab pipe so the leak search and any opening stay small.", S + "water-line-leak-repair/"),
 ("Epoxy pipe lining", "A repair that cleans the inside of a pipe and coats it with epoxy to seal small leaks without removing the pipe.", S + "slab-leak-repair/"),
 ("Expansion tank", "A small tank on the water heater that absorbs pressure as water heats, protecting pipes and valves.", S + "repiping/"),
 ("Flow indicator", "The small triangle, star or dial on a water meter that spins when any water is flowing.", "/blog/how-to-check-water-meter-for-leak/"),
 ("Galvanized pipe", "Steel pipe coated with zinc, common in older homes; it rusts from the inside, lowering pressure and causing leaks.", S + "repiping/"),
 ("Ground microphone", "A sensitive listening device placed on the floor or ground to detect the sound of a leak below.", S + "slab-leak-detection/"),
 ("Hot water slab leak", "A leak on a hot water line under the slab; it often makes part of the floor feel warm.", S + "slab-leak-detection/"),
 ("Hydro jetting", "Clearing a drain or sewer line with high-pressure water to scour away grease, scale and roots.", S + "sewer-line-leak-detection/"),
 ("Hydrostatic test", "Plugging a drain line and filling it with water to see whether the level drops, which shows a drain leak.", S + "sewer-line-leak-detection/"),
 ("Isolation test", "Testing hot, cold or branch lines one at a time to find which one is losing pressure.", S + "slab-leak-detection/"),
 ("Lateral (irrigation)", "The irrigation pipe between a valve and the sprinkler heads; it holds water only while that zone runs.", S + "irrigation-leak-detection/"),
 ("Leak detection", "Finding the exact location of a hidden water leak with testing tools before any repair or opening.", "/"),
 ("Mainline (irrigation)", "The irrigation pipe from the backflow preventer to the valves; it stays under pressure all the time.", S + "irrigation-leak-detection/"),
 ("Main shutoff valve", "The valve that turns off water to the whole house, usually where the line enters the home.", S + "water-line-leak-repair/"),
 ("Moisture meter", "A tool that measures how wet drywall, wood or concrete is, using pins or a pinless sensor.", S + "hidden-water-leak-detection/"),
 ("Offset joint", "A sewer pipe joint where two sections have shifted out of line, catching waste and letting roots in.", S + "sewer-line-leak-detection/"),
 ("P-trap", "The U-shaped drain pipe under a sink that holds water to block sewer gas.", S + "hidden-water-leak-detection/"),
 ("PEX", "Cross-linked polyethylene, a flexible plastic pipe widely used for repipes and reroutes.", S + "repiping/"),
 ("Pinhole leak", "A tiny hole that wears through a copper pipe wall, usually from the inside out.", S + "repiping/"),
 ("Pitting corrosion", "Localized corrosion that eats small, deep pits into a pipe wall instead of wearing it evenly; the usual cause of copper pinhole leaks.", "/blog/copper-pipe-pinhole-leaks/"),
 ("Pipe bursting", "A trenchless method that pulls a new pipe through an old one while breaking the old pipe outward.", S + "sewer-line-leak-detection/"),
 ("Pressure regulating valve", "A valve where the water line enters the house that lowers street pressure to a safe level for the plumbing.", S + "water-line-leak-repair/"),
 ("Pressure test", "Closing off a water line and pressurizing it to see whether it holds pressure or leaks.", S + "slab-leak-detection/"),
 ("Reroute", "Abandoning a leaking pipe under the slab and running a new line through walls, ceilings or the attic.", S + "slab-leak-repair/"),
 ("Repipe", "Replacing a home's water supply lines, usually with PEX or copper.", S + "repiping/"),
 ("Return line", "Pool plumbing that carries filtered water from the equipment back to the pool.", S + "pool-leak-detection/"),
 ("Root intrusion", "Tree roots growing into a sewer line through joints and cracks.", S + "sewer-line-leak-detection/"),
 ("Service line", "The private water pipe that runs from the water meter to the house.", S + "water-line-leak-repair/"),
 ("Sewer lateral", "The sewer pipe that runs from the house to the public sewer main.", S + "sewer-line-leak-detection/"),
 ("Skimmer", "The opening at the pool's waterline that pulls surface water toward the pump; a common pool leak spot.", S + "pool-leak-detection/"),
 ("Slab leak", "A leak in a water line under or inside a home's concrete slab foundation.", S + "slab-leak-detection/"),
 ("Slab-on-grade", "A house built directly on a concrete slab poured on the ground, with no crawl space or basement.", S + "slab-leak-detection/"),
 ("Sonde", "A small transmitter in a sewer camera head that lets the operator find the camera's location and depth from above.", S + "sewer-line-leak-detection/"),
 ("Suction line", "Pool plumbing that carries water from the skimmers and main drain to the pump.", S + "pool-leak-detection/"),
 ("Supply line", "Any pipe that carries pressurized drinking water to fixtures, as opposed to drain lines.", S + "hidden-water-leak-detection/"),
 ("Thermal imaging", "Using an infrared camera to see temperature differences, such as heat from a hot water leak or cool spots from wet drywall.", S + "hidden-water-leak-detection/"),
 ("Tracer gas", "A safe hydrogen and nitrogen mix pushed into a drained pipe; a sensor finds where it escapes to locate small leaks.", "/blog/how-does-leak-detection-work/"),
 ("Trenchless repair", "Fixing or replacing an underground pipe without digging a trench along its whole length.", S + "water-line-leak-repair/"),
 ("Type L copper", "Copper pipe with a thicker wall than Type M, often used for repipes.", S + "repiping/"),
 ("Type M copper", "Thinner-wall copper pipe common in many older tract homes.", S + "repiping/"),
 ("Water hammer", "A banging sound in pipes when water stops suddenly, which can stress joints over time.", S + "water-line-leak-repair/"),
 ("Water meter", "The device, usually near the curb, that measures how much water the property uses.", S + "water-bill-leak-detection/"),
 ("Wax ring", "The seal between a toilet and the floor drain; when it fails, water and sewer gas can leak.", S + "hidden-water-leak-detection/"),
]


def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def page():
    url = "/glossary/"
    title = "Leak Detection Glossary | Brea Leak Pros"
    desc = "Plain-English definitions of 60+ leak detection and plumbing terms, from acoustic leak detection to wax rings, with links to related pages."
    terms = sorted(TERMS, key=lambda x: x[0].lower())
    letters = sorted({t[0][0].upper() for t in terms})
    jump = " ".join(f'<a href="#letter-{l.lower()}">{l}</a>' for l in letters)
    body, cur = [], None
    for t, d, link in terms:
        L = t[0].upper()
        if L != cur:
            if cur:
                body.append("</dl>")
            body.append(f'<h2 id="letter-{L.lower()}">{L}</h2><dl class="gloss">')
            cur = L
        name = SVC_NAME.get(link.strip("/").split("/")[-1]) if link.startswith("/services/") and link != "/services/" else None
        label = f"{name} in Brea" if name else ("leak detection in Brea, CA" if link == "/" else (BLOG[link.strip('/').split('/')[-1]] if link.startswith('/blog/') else "leak detection services"))
        body.append(f'<dt id="{slugify(t)}">{esc(t)}</dt><dd>{esc(d)} <a href="{link}">Related: {esc(label)}</a></dd>')
    body.append("</dl>")
    inner = f"""<p class="lead">Plain-English definitions of the leak detection and plumbing terms used across this site. Each term links to the page where it matters most.</p>
<p>Start with <a href="/">leak detection in Brea, CA</a>, or browse the <a href="/blog/">leak detection guides</a>.</p>
<nav class="az" aria-label="Glossary letters">{jump}</nav>
{''.join(body)}"""
    terms_ld = [{"@type": "DefinedTerm", "@id": f"{DOMAIN}{url}#{slugify(t)}", "name": t, "description": d,
                 "url": f"{DOMAIN}{url}#{slugify(t)}", "inDefinedTermSet": {"@id": DOMAIN + url + "#set"}} for t, d, _ in terms]
    nodes = [org_node(), website_node(), webpage_node(url, title, desc),
             {"@type": "DefinedTermSet", "@id": DOMAIN + url + "#set", "name": "Leak detection glossary", "hasDefinedTerm": terms_ld}]
    return dict(url=url, title=title, description=desc, trail=[("Glossary", url)], schema_nodes=nodes,
                h_body=f'<div class="wrap content narrow"><h1>Leak Detection Glossary</h1>{inner}</div>')


# ---------------- auto-linking ----------------
# Variants: map lowercase phrases found in text to a term slug
VARIANTS = {}
for t, _, _ in TERMS:
    base = re.sub(r"\s*\(.*?\)", "", t).lower()
    VARIANTS[base] = slugify(t)
VARIANTS.update({"pinhole leaks": slugify("Pinhole leak"), "slab leaks": slugify("Slab leak"),
                 "tracer gas": slugify("Tracer gas"), "pressure regulator": slugify("Pressure regulating valve"),
                 "line locator": slugify("Electronic line locator"), "sewer laterals": slugify("Sewer lateral"),
                 "wax rings": slugify("Wax ring"), "angle stops": slugify("Angle stop"),
                 "galvanized steel": slugify("Galvanized pipe"), "cleanouts": slugify("Cleanout")})
SKIP = {"leak detection", "water meter", "supply line", "copper pipe"}  # too generic to auto-link
PHRASES = sorted((p for p in VARIANTS if p not in SKIP), key=len, reverse=True)


def autolink(html, max_links=4):
    """Link the first mention of up to max_links glossary terms, inside <p> text only."""
    done, count = set(), 0

    def link_para(m):
        nonlocal count
        open_tag, inner, close = m.group(1), m.group(2), m.group(3)
        if count >= max_links or re.search(r'class="(answer|byline|scope|reviewed|doc)"', open_tag):
            return m.group(0)
        # split into text and tags; skip text inside <a>
        parts = re.split(r"(<[^>]+>)", inner)
        in_a = 0
        for i, part in enumerate(parts):
            if part.startswith("<"):
                if re.match(r"<a\b", part):
                    in_a += 1
                elif part.startswith("</a"):
                    in_a -= 1
                continue
            if in_a or count >= max_links:
                continue
            for ph in PHRASES:
                slug = VARIANTS[ph]
                if slug in done:
                    continue
                mm = re.search(r"(?<![\w-])(" + re.escape(ph) + r")(?![\w-])", part, re.I)
                if mm:
                    part = part[:mm.start()] + f'<a class="gl" href="/glossary/#{slug}">{mm.group(1)}</a>' + part[mm.end():]
                    parts[i] = part
                    done.add(slug)
                    count += 1
                    break
        return open_tag + "".join(parts) + close

    return re.sub(r"(<p(?:\s[^>]*)?>)(.*?)(</p>)", link_para, html, flags=re.S), count
