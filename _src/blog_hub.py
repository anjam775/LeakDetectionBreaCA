"""Blog hub (criteria Part 6)."""
from common import *  # noqa: F401,F403

CATEGORIES = [
    ("Slab leaks", "Signs, insurance, costs and repair choices for leaks under the floor.",
     [("what-is-a-slab-leak", "What a slab leak is, why it happens and the first signs Brea homeowners notice."),
      ("hot-water-slab-leak-signs", "Warm floors, a busy water heater and other clues of a hot water slab leak."),
      ("slab-leak-insurance-california", "How California homeowners policies usually treat slab leaks and what to document."),
      ("slab-leak-repair-cost", "What drives slab leak repair cost, a credited national average and how to compare bids."),
      ("slab-leak-repair-options", "How to choose between a reroute, epoxy lining, a spot repair and a repipe.")]),
    ("Finding hidden leaks", "How professionals find leaks, and the checks you can do first.",
     [("how-leak-detection-works", "Acoustic listening, thermal imaging, tracer gas and pressure tests explained."),
      ("how-to-check-water-meter-for-leak", "A step-by-step meter test for Brea homes with a high water bill."),
      ("copper-pinhole-leaks-orange-county", "Why copper pipes develop pinhole leaks and when repiping makes sense.")]),
    ("Yard and pool leaks", "Outdoor leaks that hide underground or in the pool.",
     [("pool-losing-water-evaporation-or-leak", "The bucket test and other ways to tell evaporation from a pool leak."),
      ("find-sprinkler-line-leak", "How to track down a broken sprinkler line, leaking valve or drip leak.")]),
]


def page():
    url = "/blog/"
    title = "Leak Detection Guides for Brea, CA | Brea Leak Pros Blog"
    desc = "Plain-English guides on slab leaks, hidden leaks, water meters, pool and sprinkler leaks for Brea and North Orange County homeowners."
    secs = ""
    for name, intro, posts in CATEGORIES:
        cards = "".join(f'<a class="card" href="/blog/{s}/"><h3>{esc(BLOG[s])}</h3><p>{esc(d)}</p><span class="more">Read the guide</span></a>' for s, d in posts)
        secs += f"<h2>{esc(name)}</h2><p>{esc(intro)}</p><div class=\"cards\">{cards}</div>"
    inner = f"""<p class="lead">Guides that explain how leaks happen in Brea-area homes, how they are found and what your repair choices are.</p>
<p>Each guide supports one of the <a href="/services/">leak detection services</a> and links to the <a href="/glossary/">leak detection glossary</a> for technical terms. Start with <a href="/">leak detection in Brea, CA</a> for the overview.</p>
{secs}
{cta_box("Need a leak found now?", "Call to be connected with a local leak detection provider in Brea.")}"""
    posts = [{"@type": "BlogPosting", "headline": BLOG[s], "url": f"{DOMAIN}/blog/{s}/"} for _, _, ps in CATEGORIES for s, _ in ps]
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type="CollectionPage"),
             {"@type": "Blog", "@id": DOMAIN + url + "#blog", "name": f"{BRAND} Blog", "url": DOMAIN + url,
              "publisher": {"@id": ORG_ID}, "blogPost": posts}]
    return dict(url=url, title=title, description=desc, trail=[("Blog", url)], schema_nodes=nodes,
                h_body=f'<div class="wrap content"><h1>Leak Detection Guides</h1>{inner}</div>')
