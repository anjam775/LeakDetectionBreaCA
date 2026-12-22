"""Services hub, about, contact, trust and legal pages, 404."""
from common import *  # noqa: F401,F403


def simple(url, title, desc, h1, inner, trail, page_type="WebPage", extra_nodes=None, robots="index,follow"):
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type=page_type)]
    nodes += extra_nodes or []
    return dict(url=url, title=title, description=desc, trail=trail, robots=robots,
                h_body=f'<div class="wrap content narrow"><h1>{esc(h1)}</h1>{inner}</div>',
                schema_nodes=nodes)


# ---------------- Services hub ----------------
def services_hub():
    url = "/services/"
    title = "Leak Detection Services in Brea, CA | Brea Leak Pros"
    desc = ("Leak detection services in Brea, CA: slab leaks, hidden wall leaks, water lines, repiping, "
            "pools, irrigation and sewer lines. Find the right service.")
    cards = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)} in Brea</h3><p>{esc(d)}</p><span class="more">{esc(n)} details</span></a>'
        for s, n, d in SERVICES)
    inner = f"""<p class="lead">Each service below covers one kind of leak in Brea and the cities nearby. Calls are connected with independent local leak detection and plumbing providers.</p>
<p>Not sure which one fits? Start with the symptom. A warm or damp floor points to <a href="/services/slab-leak-detection/">slab leak detection</a>. A bill that jumped with no visible water points to <a href="/services/water-bill-leak-detection/">high water bill leak detection</a>. A soggy yard points to the <a href="/services/water-line-leak-repair/">water line</a> or <a href="/services/irrigation-leak-detection/">irrigation system</a>.</p>
<h2>Leak detection and repair services in Brea, CA</h2>
<p>Leak detection companies around Brea usually separate <em>finding</em> a leak from <em>fixing</em> it. That is how these pages are organized too. Detection pages explain the tests used. Repair pages explain choices such as spot repairs, reroutes, epoxy lining and repiping.</p>
<div class="cards">{cards}</div>
<h2>Detection first, repair second</h2>
<p>A confirmed, marked leak location keeps repairs small. Ask the provider to show you the test results, such as pressure readings, acoustic sounds or thermal images. Then ask for the recommended repair and its scope in a written estimate. For repairs of $1,000 or more in labor and materials, California requires a contractor licensed by the Contractors State License Board. You can check a license number on the CSLB website.</p>
{cta_box("Not sure which service you need?", "Call and describe what you are seeing. Your call is connected with a local provider.")}"""
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/services/{s}/", "name": n}
             for i, (s, n, _) in enumerate(SERVICES)]
    return simple(url, title, desc, "Leak Detection Services in Brea, CA", inner,
                  [("Services", url)], page_type="CollectionPage",
                  extra_nodes=[{"@type": "ItemList", "@id": DOMAIN + url + "#list", "itemListElement": items}])


# ---------------- About ----------------
def about():
    url = "/about/"
    title = "About Brea Leak Pros | Leak Detection Referrals in Brea"
    desc = ("About Brea Leak Pros, a referral service that connects Brea, CA property owners with "
            "independent local leak detection and plumbing providers.")
    inner = f"""<p class="lead">{BRAND} helps people in Brea and North Orange County reach local leak detection help with one phone call.</p>
<h2>What {BRAND} is</h2>
<p>{BRAND} is a referral service. It does not employ plumbers or leak detection technicians and does not perform any work itself. When you call, the call may be connected to an independent, participating local provider who serves your area. That provider is responsible for its own license, insurance, pricing and work.</p>
<h2>Why this site exists</h2>
<p>Hidden leaks are stressful because you often cannot see where the water is going. Many search results for Brea are directories or companies that serve all of Southern California. This site focuses on one problem, leaks, in one place: Brea and the cities around it. It explains how leaks are found, what repair choices exist and what questions to ask, so you can talk with a provider with more confidence.</p>
<h2>How the content is written</h2>
<p>Pages are researched from primary sources such as the City of Brea, the U.S. EPA, the Contractors State License Board and California statutes, and each service page lists its sources. Prices are never invented, and the site does not publish reviews or ratings it cannot verify. Read the <a href="/editorial-policy/">editorial policy</a> for details.</p>
<h2>Areas covered</h2>
<p>Brea zip codes 92821 and 92823, including Downtown Brea, Brea Hills, Eagle Hills, Country Hills, Olinda Ranch, Blackstone, La Floresta and Carbon Canyon, plus nearby Fullerton, Yorba Linda, La Habra, Placentia and Diamond Bar. See <a href="/locations/">areas served</a>.</p>
<h2>How to reach {BRAND}</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>. Read the <a href="/disclaimer/">disclaimer</a> to see how referrals work.</p>"""
    node = {"@type": "AboutPage", "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": title,
            "description": desc, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en-US"}
    d = simple(url, title, desc, f"About {BRAND}", inner, [("About", url)])
    d["schema_nodes"] = [org_node(), website_node(), node]
    return d


# ---------------- Contact ----------------
def contact():
    url = "/contact/"
    title = "Contact Brea Leak Pros | Call for Leak Detection in Brea"
    desc = (f"Contact Brea Leak Pros. Call {PHONE_DISPLAY} to be connected with an independent local "
            "leak detection provider serving Brea, CA.")
    inner = f"""<p class="lead">The fastest way to get help is by phone.</p>
<p class="bigtel"><a href="tel:{PHONE_TEL}">{ICON_PHONE} {PHONE_DISPLAY}</a></p>
<h2>What to have ready when you call</h2>
<ul class="checks">
<li>Your address or nearest cross streets in Brea or the nearby city</li>
<li>What you are seeing: running meter, warm floor, wet wall, soggy yard, pool water loss or a high bill</li>
<li>When you first noticed it, and whether it is getting worse</li>
<li>Whether you can shut off the water at the main valve if it gets worse</li>
<li>Your recent water bills, if the problem is a high bill</li>
</ul>
<h2>If water is actively spreading</h2>
<p>Shut off the main water valve, usually where the water line enters the house or near the meter box, and turn off power to any wet electrical outlets or appliances if it is safe to do so. Then call. For leaks on the City side of the meter, contact the City of Brea water division.</p>
<h2>About referrals</h2>
<p>{BRAND} is a referral service. Calls may be connected to independent, participating local providers and may be recorded for quality and training. See the <a href="/disclaimer/">disclaimer</a> and <a href="/privacy-policy/">privacy policy</a>.</p>"""
    node = {"@type": "ContactPage", "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": title,
            "description": desc, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en-US"}
    d = simple(url, title, desc, f"Contact {BRAND}", inner, [("Contact", url)])
    d["schema_nodes"] = [org_node(), website_node(), node]
    return d


# ---------------- Disclaimer ----------------
def disclaimer():
    url = "/disclaimer/"
    title = "Disclaimer | Brea Leak Pros"
    desc = "How Brea Leak Pros works as a referral service, how calls are connected and recorded, and what the site's information is and is not."
    inner = f"""<p class="doc">Document: Referral and website disclaimer for {BRAND}, leakdetectionbreaca.us. Last updated {LAST_REVIEWED}.</p>
<h2>Referral service</h2>
<p>{BRAND} is a referral service and does not perform leak detection, plumbing, repair, restoration or any other construction work. {BRAND} does not employ technicians, plumbers or contractors.</p>
<h2>How calls are connected</h2>
<p>Calls placed through this website may be connected to independent, participating local service providers. {BRAND} does not guarantee that a provider will be available for every request, location or time, and does not guarantee any outcome.</p>
<h2>Call recording</h2>
<p>Calls may be recorded for quality and training. California law (Penal Code § 632, and § 632.7 for cellular and cordless calls) requires the consent of all parties before a confidential call is recorded, so callers are told at the start of the call when it may be recorded. If you do not want to be recorded, you may end the call.</p>
<h2>Providers are independent</h2>
<p>Each provider is solely responsible for its own licenses, insurance, permits, pricing, estimates, warranties, scheduling and work. {BRAND} does not supervise or control providers' work. Before hiring anyone, verify the contractor's license on the Contractors State License Board website (cslb.ca.gov) and get a written estimate.</p>
<h2>Compensation</h2>
<p>{BRAND} may be compensated when calls are connected to providers. This does not add a separate charge to the caller from {BRAND}.</p>
<h2>Information on this website</h2>
<p>Content on this website is general information about leaks, plumbing and related laws. It is not professional plumbing, engineering, legal, insurance or financial advice. Conditions in every property are different. Laws and local rules change, so check current requirements with the appropriate agency or a qualified professional.</p>
<h2>No endorsements</h2>
<p>Mention of an agency, standard, product or method does not imply endorsement. Links to third-party websites are provided for convenience, and {BRAND} is not responsible for their content.</p>
<h2>Questions</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>"""
    return simple(url, title, desc, "Disclaimer", inner, [("Disclaimer", url)])


# ---------------- Editorial policy ----------------
def editorial():
    url = "/editorial-policy/"
    title = "Editorial Policy | Brea Leak Pros"
    desc = "How Brea Leak Pros researches, writes, fact-checks and updates its leak detection guides for Brea, CA, and how to report an error."
    inner = f"""<p class="doc">Document: Editorial policy for {BRAND} content. Last updated {LAST_REVIEWED}.</p>
<h2>Who writes the content</h2>
<p>Content on this site is written and edited for {BRAND} to help Brea-area property owners understand leaks and the choices they face. It is written in plain language for homeowners, renters, landlords and small business owners.</p>
<h2>How content is researched</h2>
<ul>
<li>Primary sources first: the City of Brea, the U.S. Environmental Protection Agency, the Contractors State License Board, the California Department of Insurance and California statutes.</li>
<li>Local facts such as zip codes, neighborhoods, housing ages and water supply are checked against public records and government data before they are published.</li>
<li>Keyword and search data come from Semrush and are used only to decide which questions to answer.</li>
</ul>
<h2>Fact-checking</h2>
<p>Statistics, legal references and technical claims are checked against their sources, and service pages list those sources. When a claim cannot be verified, it is removed.</p>
<h2>What this site does not do</h2>
<ul>
<li>No invented prices, response times, ratings, reviews, testimonials, awards or credentials.</li>
<li>No claims that {BRAND} performs work, holds licenses or employs technicians. It is a referral service.</li>
<li>No health, legal or insurance advice. Pages point readers to the right agency or professional.</li>
</ul>
<h2>Review cycle</h2>
<p>Pages are reviewed at least once a year and whenever a cited law, rule or source changes. Each service page shows a "Last reviewed" date.</p>
<h2>Referral disclosure</h2>
<p>{BRAND} may be compensated when calls are connected to independent local providers. This does not change which facts are reported. See the <a href="/disclaimer/">disclaimer</a>.</p>
<h2>Reporting an error</h2>
<p>If you find a mistake or an outdated fact, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> and say you are reporting a website correction. Confirmed errors are fixed and the page's review date is updated.</p>"""
    return simple(url, title, desc, "Editorial Policy", inner, [("Editorial policy", url)])


# ---------------- Privacy ----------------
def privacy():
    url = "/privacy-policy/"
    title = "Privacy Policy | Brea Leak Pros"
    desc = "How Brea Leak Pros collects, uses and protects information from website visitors and callers, including California privacy rights."
    inner = f"""<p class="doc">Document: Privacy policy for leakdetectionbreaca.us, operated by {BRAND}. Effective {LAST_REVIEWED}.</p>
<h2>Information collected</h2>
<ul>
<li><strong>Calls:</strong> when you call, the phone number you call from, the time and length of the call, and what you say about your property and the problem. Calls may be recorded for quality and training.</li>
<li><strong>Website use:</strong> basic technical data such as browser type, pages viewed and approximate region, collected in aggregate to understand how the site is used. The site does not use advertising cookies.</li>
</ul>
<p>This website has no forms and does not ask you to create an account.</p>
<h2>How information is used</h2>
<ul>
<li>To connect your call with an independent local service provider who can help.</li>
<li>To check call quality, for training and to resolve complaints.</li>
<li>To keep the website working, secure and useful.</li>
</ul>
<h2>Sharing</h2>
<p>Call details are shared with the independent provider your call is connected to, and with call-handling and telephone service vendors that process calls for {BRAND}. Information may also be disclosed if the law requires it. {BRAND} does not sell personal information in exchange for money, though call referrals may be compensated as described in the <a href="/disclaimer/">disclaimer</a>.</p>
<h2>Call recording consent</h2>
<p>Under California Penal Code § 632 and § 632.7, recording a confidential call, or any cellular or cordless call, requires the consent of all parties. Callers are told when a call may be recorded. You may end the call if you do not consent.</p>
<h2>Your California privacy rights</h2>
<p>The California Consumer Privacy Act (CCPA), as amended by the CPRA, applies to businesses that meet thresholds set in Civil Code § 1798.140, such as annual gross revenue above an inflation-adjusted amount published by the California Privacy Protection Agency, or buying, selling or sharing the personal information of 100,000 or more California consumers or households. Whether or not those thresholds apply, you may ask {BRAND} what personal information it holds about you, ask for it to be deleted or corrected, and ask that it not be shared for referrals. Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> to make a request. You will not be treated differently for making one.</p>
<h2>Security and breach notice</h2>
<p>Reasonable safeguards are used to protect information. If a security breach involving personal information occurs, affected California residents will be notified as required by Civil Code § 1798.82, generally within 30 calendar days of discovering the breach. A sample notice goes to the California Attorney General when a breach affects more than 500 residents.</p>
<h2>Retention</h2>
<p>Call records and recordings are kept only as long as needed for the purposes above or as the law requires, then deleted.</p>
<h2>Children</h2>
<p>This site is meant for adults and does not knowingly collect information from children under 16.</p>
<h2>Changes</h2>
<p>This policy may be updated. The effective date above shows the latest version.</p>
<h2>Contact</h2>
<p>Questions about privacy: call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>"""
    return simple(url, title, desc, "Privacy Policy", inner, [("Privacy policy", url)])


# ---------------- Terms ----------------
def terms():
    url = "/terms/"
    title = "Terms of Use | Brea Leak Pros"
    desc = "Terms of use for the Brea Leak Pros website and referral service, including limits of liability and governing California law."
    inner = f"""<p class="doc">Document: Terms of use for leakdetectionbreaca.us and the {BRAND} referral service. Effective {LAST_REVIEWED}.</p>
<h2>Acceptance</h2>
<p>By using this website or calling the number on it, you agree to these terms. If you do not agree, please do not use the site or the service.</p>
<h2>The service</h2>
<p>{BRAND} is a free-to-use referral service that may connect callers with independent, participating local service providers. {BRAND} is not a party to any agreement between you and a provider and does not perform, supervise or guarantee any work.</p>
<h2>Your choices</h2>
<p>You are free to accept or decline any provider, estimate or recommendation. Verify the provider's California contractor license (cslb.ca.gov), insurance and written estimate before agreeing to work.</p>
<h2>Website content</h2>
<p>Content is general information and may not fit your situation. It is not professional, legal, insurance or engineering advice. Content may change without notice.</p>
<h2>Acceptable use</h2>
<p>Do not misuse the site: no attempts to disrupt it, scrape it at scale, or use it for unlawful purposes. Do not place calls that are fraudulent or harassing.</p>
<h2>Intellectual property</h2>
<p>Site text, graphics and design belong to {BRAND} unless noted. You may share links and short quotes with attribution.</p>
<h2>Disclaimer of warranties</h2>
<p>The site and the referral service are provided "as is" without warranties of any kind, to the extent the law allows.</p>
<h2>Limitation of liability</h2>
<p>To the fullest extent allowed by California law, {BRAND} is not liable for the acts, omissions, pricing or work of any provider, or for indirect or consequential damages arising from use of the site or the service.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of California. Disputes will be handled in the courts of Orange County, California, unless the law requires otherwise.</p>
<h2>Changes</h2>
<p>These terms may be updated. The effective date shows the latest version.</p>
<h2>Contact</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>"""
    return simple(url, title, desc, "Terms of Use", inner, [("Terms", url)])


# ---------------- Accessibility ----------------
def accessibility():
    url = "/accessibility/"
    title = "Accessibility Statement | Brea Leak Pros"
    desc = "Brea Leak Pros aims to meet WCAG 2.1 AA. Read what has been done to make the site accessible and how to report a barrier."
    inner = f"""<p class="doc">Document: Accessibility statement for leakdetectionbreaca.us. Last updated {LAST_REVIEWED}.</p>
<h2>Commitment</h2>
<p>{BRAND} wants everyone, including people who use screen readers, keyboards, magnification or voice control, to be able to use this website. The target is the Web Content Accessibility Guidelines (WCAG) 2.1, Level AA.</p>
<h2>What has been done</h2>
<ul>
<li>Text and buttons meet a color contrast ratio of at least 4.5:1.</li>
<li>Pages use headings in order, landmarks and a skip-to-content link.</li>
<li>Every image and illustration has a text alternative or is marked as decorative.</li>
<li>All features work with a keyboard, with a visible focus outline.</li>
<li>Pages reflow on small screens without horizontal scrolling.</li>
<li>Phone numbers are tap-to-call links.</li>
</ul>
<h2>Known limits</h2>
<p>Linked third-party websites, such as government sources, are outside {BRAND}'s control and may not meet the same standard.</p>
<h2>Report a barrier</h2>
<p>If something on the site is hard to use, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> and describe the page and the problem. Reported barriers are reviewed and fixed where possible, and the information you need can be given by phone in the meantime.</p>"""
    return simple(url, title, desc, "Accessibility Statement", inner, [("Accessibility", url)])


def not_found():
    url = "/404.html"
    title = "Page Not Found | Brea Leak Pros"
    desc = "The page you were looking for could not be found. Find leak detection services and areas served in Brea, CA."
    inner = f"""<p class="lead">That page could not be found. It may have moved.</p>
<ul><li><a href="/">Leak detection in Brea, CA (home)</a></li><li><a href="/services/">All leak detection services</a></li>
<li><a href="/locations/">Areas served</a></li><li><a href="/contact/">Contact</a></li></ul>
<p>Or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>"""
    return simple(url, title, desc, "Page not found", inner, None, robots="noindex,follow")


ALL = [services_hub, about, contact, disclaimer, editorial, privacy, terms, accessibility, not_found]
