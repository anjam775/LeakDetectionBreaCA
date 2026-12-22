"""Location pages (criteria Part 5) and the locations hub."""
from common import *  # noqa: F401,F403

CENSUS = ("U.S. Census Bureau – QuickFacts, Brea city", "https://www.census.gov/quickfacts/fact/table/breacitycalifornia/PST045224")
BREA_FAQ = ("City of Brea – Water FAQs", "https://cityofbrea.gov/m/faq?cat=19")


def render(L):
    slug = L["slug"]
    url = f"/locations/{slug}/"
    area = LOC_NAME[slug]
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in L["problems"])
    svc_cards = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="more">{esc(n)} in {esc(L["short"])}</span></a>'
        for s, n, d in SERVICES)
    near = "".join(f'<li><a href="/locations/{n}/">Leak detection in {esc(LOC_NAME[n])}</a></li>' for n in L["nearby"])
    sources = "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in L["sources"])
    body = f"""
<section class="hero sm"><div class="wrap">
<h1>Leak Detection in {esc(area)}, CA</h1>
<p class="lead">{L['lead']}</p>
<p>{tel_link()}</p>
<ul class="chips"><li>Zip {esc(L['zips'])}</li>{''.join(f'<li>{c}</li>' for c in L['chips'])}</ul>
</div></section>
<div class="wrap content">
<p class="answer"><strong>Quick answer:</strong> {L['quick']}</p>

<h2>Why leaks in {esc(L['short'])} are different</h2>
{L['why']}

<h2>Common leak problems in {esc(L['short'])}</h2>
<div class="tablewrap"><table><thead><tr><th scope="col">Problem</th><th scope="col">Where it shows up</th><th scope="col">What helps</th></tr></thead><tbody>{rows}</tbody></table></div>

<h2>{L['tips_title']}</h2>
{L['tips']}

<h2>{L['topic_title']}</h2>
{L['topic']}
{cta_box(*L['cta'])}

{faq_html(L['faqs'], 'Leak detection questions in ' + L['short'])}

<h2>Leak detection services in {esc(area)}</h2>
<div class="cards">{svc_cards}</div>

<h2>Nearby areas covered</h2>
<ul class="pills">{near}<li><a href="/">Leak detection in Brea, CA</a></li><li><a href="/locations/">All areas served</a></li></ul>

<section class="sources"><h2>Sources</h2><ul>{sources}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. Local details are checked against public sources. Read the <a href="/editorial-policy/">editorial policy</a>.</p></section>
</div>
"""
    county = L.get("county", "Orange County, California")
    place = {"@type": L.get("place_type", "Place"), "name": area,
             "containedInPlace": {"@type": "AdministrativeArea", "name": county}}
    service = {"@type": "Service", "@id": DOMAIN + url + "#service", "name": f"Leak detection in {area}, CA",
               "serviceType": "Leak detection", "provider": {"@id": BIZ_ID}, "areaServed": place, "url": DOMAIN + url,
               "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": PHONE_TEL, "contactType": "customer service"}}}
    about = [{"@id": BIZ_ID}, thing("Leak detection", "https://en.wikipedia.org/wiki/Leak_detection")]
    mentions = [thing(*m) for m in L["mentions"]]
    nodes = [org_node(), website_node(),
             {"@id": BIZ_ID, "@type": "HomeAndConstructionBusiness", "name": BRAND, "url": DOMAIN + "/"},
             webpage_node(url, L["title"], L["desc"], about=about, mentions=mentions, citation=[u for _, u in L["sources"]]),
             service, faq_node(url, L["faqs"])]
    return dict(url=url, title=L["title"], description=L["desc"], h_body=body, schema_nodes=nodes,
                trail=[("Locations", "/locations/"), (area, url)])


def hub():
    url = "/locations/"
    title = "Leak Detection Near Brea, CA | Areas Served | Brea Leak Pros"
    desc = ("Areas served for leak detection around Brea, CA: Brea neighborhoods in 92821 and 92823, plus Fullerton, "
            "Yorba Linda, La Habra, Placentia and Diamond Bar.")
    brea = "".join(f'<a class="card" href="/locations/{s}/"><h3>{esc(n)}</h3><p>Zip {esc(z)}</p><span class="more">Leak detection in {esc(n)}</span></a>'
                   for s, n, z in LOCATIONS[:4])
    near = "".join(f'<a class="card" href="/locations/{s}/"><h3>{esc(n)}</h3><p>Zip {esc(z)}</p><span class="more">Leak detection in {esc(n)}</span></a>'
                   for s, n, z in LOCATIONS[4:])
    inner = f"""<p class="lead">Calls are connected with independent local leak detection providers across Brea and the North Orange County cities around it.</p>
<p>Brea's neighborhoods are grouped by how they were built, because a 1950s cottage near Birch Street and a 2010s home in Blackstone leak in different ways. Pick your area for local leak risks, zip codes and tips, or start with <a href="/services/">all leak detection services</a>.</p>
<h2>Brea neighborhoods</h2>
<div class="cards">{brea}</div>
<h2>Leak detection in cities near Brea</h2>
<p>Fullerton, Yorba Linda, La Habra and Placentia border Brea in Orange County, and Diamond Bar sits just across the county line in Los Angeles County.</p>
<div class="cards">{near}</div>
<h2>Not sure which area you are in?</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> with your cross streets. Brea uses zip codes 92821 and 92823, and the City of Brea's water service covers most of the city.</p>
{cta_box("Have a leak near Brea?", "Call to be connected with a provider who serves your area.")}"""
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/locations/{s}/", "name": n}
             for i, (s, n, _) in enumerate(LOCATIONS)]
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type="CollectionPage"),
             {"@type": "ItemList", "@id": DOMAIN + url + "#list", "itemListElement": items}]
    return dict(url=url, title=title, description=desc, trail=[("Locations", url)], schema_nodes=nodes,
                h_body=f'<div class="wrap content narrow"><h1>Leak Detection Near Brea, CA</h1>{inner}</div>')
