"""Service page blueprint (criteria Part 4)."""
from common import *  # noqa: F401,F403


def render(s):
    s = dict(s)
    extra_q = s["faqs"][7:]
    s["faqs"] = s["faqs"][:7]
    url = f"/services/{s['slug']}/"
    name = SVC_NAME[s["slug"]]
    included = "".join(f"<li>{x}</li>" for x in s["included"])
    causes_rows = "".join(f"<tr>{''.join(f'<td>{c}</td>' for c in r)}</tr>" for r in s["causes"]["rows"])
    causes_head = "".join(f'<th scope="col">{h}</th>' for h in s["causes"]["head"])
    steps = "".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in s["process"])
    gaps = ""
    for i, (h, body) in enumerate(s["gaps"]):
        gaps += f"<h2>{h}</h2>{body}"
        if i == 0 and s.get("cta2"):
            gaps += cta_box(*s["cta2"])
    cost = "".join(f"<li><strong>{a}:</strong> {b}</li>" for a, b in s["cost"])
    diy = "".join(f"<li>{x}</li>" for x in s["diy"])
    pro = "".join(f"<li>{x}</li>" for x in s["pro"])
    sources = "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in s["sources"])
    related = "".join(
        f'<a class="card" href="/services/{r}/"><h3>{esc(SVC_NAME[r])} in Brea</h3>'
        f'<p>{esc(next(d for x, _, d in SERVICES if x == r))}</p><span class="more">{esc(SVC_NAME[r])} details</span></a>'
        for r in s["related"])
    pills = "".join(f'<li><a href="/locations/{l}/">{esc(n)}</a></li>' for l, n, _ in LOCATIONS)
    guides = "".join(
        f'<a class="card" href="/blog/{g}/"><h3>{esc(BLOG[g])}</h3><span class="more">Read the guide</span></a>'
        for g in s["guides"])

    body = f"""
<section class="hero sm"><div class="wrap">
<h1>{esc(name)} in Brea, CA</h1>
<p class="lead">{s['lead']}</p>
<p>{tel_link()}</p>
<ul class="chips">{''.join(f'<li>{c}</li>' for c in s['chips'])}</ul>
</div></section>
<div class="wrap content">
<p class="answer"><strong>Quick answer:</strong> {s['quick']}</p>

<h2>What {name.lower()} includes</h2>
<ul class="checks">{included}</ul>

<h2>{s['causes']['title']}</h2>
<div class="tablewrap"><table><thead><tr>{causes_head}</tr></thead><tbody>{causes_rows}</tbody></table></div>
{s['causes'].get('after', '')}

<h2>The {name.lower()} process, step by step</h2>
<ol class="steps">{steps}</ol>
{s.get('process_after', '')}
{cta_box(*s['cta1'])}

{gaps}

<h2>What affects the cost of {name.lower()}</h2>
<p>{s['cost_intro']}</p>
<ul>{cost}</ul>
<p>{s['estimate']} For more detail, read <a href="/blog/{s['cost_guide']}/">{esc(BLOG[s['cost_guide']].lower())}</a>.</p>

<h2>DIY checks vs. calling a pro</h2>
<div class="two"><div><h3>What you can safely check yourself</h3><ul class="checks">{diy}</ul></div>
<div><h3>Call a provider when</h3><ul class="checks">{pro}</ul></div></div>
{cta_box(*s['cta3'])}

<h2>California and Brea rules to know</h2>
{s['legal']}

{''.join(f"<h3>{esc(q)}</h3><p>{a}</p>" for q, a in extra_q) and f'<h2>More about {name.lower()}</h2>' + ''.join(f"<h3>{esc(q)}</h3><p>{a}</p>" for q, a in extra_q)}

<p class="localnote"><strong>Local note:</strong> {s['local']}</p>

{faq_html(s['faqs'], name + ' questions')}

<section class="sources"><h2>Sources</h2><ul>{sources}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. This page is general information, not professional plumbing, legal or insurance advice. Read the <a href="/editorial-policy/">editorial policy</a>.</p></section>

<h2>Related leak detection services</h2>
<div class="cards">{related}</div>
<h2>{esc(name)} near you</h2>
<ul class="pills">{pills}</ul>
<h2>Helpful guides</h2>
<div class="cards">{guides}</div>
</div>
"""
    about = [{"@id": BIZ_ID}, thing(*s["entity"])]
    mentions = [thing(*m) for m in s["mentions"]] + [thing("Brea, California", "https://en.wikipedia.org/wiki/Brea,_California")]
    service = {
        "@type": "Service", "@id": DOMAIN + url + "#service", "name": f"{name} in Brea, CA",
        "serviceType": name, "description": s["quick"], "provider": {"@id": BIZ_ID},
        "areaServed": area_nodes(), "url": DOMAIN + url,
        "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": PHONE_TEL, "contactType": "customer service"}},
    }
    nodes = [org_node(), website_node(), {"@id": BIZ_ID, "@type": "HomeAndConstructionBusiness", "name": BRAND, "url": DOMAIN + "/"},
             webpage_node(url, s["title"], s["desc"], about=about, mentions=mentions, citation=[u for _, u in s["sources"]]),
             service, faq_node(url, s["faqs"])]
    return dict(url=url, title=s["title"], description=s["desc"], h_body=body, schema_nodes=nodes,
                trail=[("Services", "/services/"), (name, url)])
