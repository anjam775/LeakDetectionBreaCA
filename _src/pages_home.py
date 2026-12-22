from common import *  # noqa: F401,F403

URL = "/"
TITLE = "Leak Detection in Brea, CA | Brea Leak Pros"
DESC = ("Leak detection in Brea, CA for slab, wall, water line, pool and irrigation leaks. "
        f"Call {PHONE_DISPLAY} to reach a local leak detection provider.")

HERO_ART = """<svg class="hero-art" viewBox="0 0 420 320" width="420" height="320" role="img" aria-labelledby="ha-t">
<title id="ha-t">Cross-section of a house slab with a leaking water pipe and an acoustic sensor</title>
<rect x="20" y="40" width="380" height="120" rx="10" fill="#ffffff" stroke="#9fbdb8" stroke-width="2"/>
<path d="M60 160 L60 70 L210 20 L360 70 L360 160" fill="#e8f4f2" stroke="#0b4f5c" stroke-width="4" stroke-linejoin="round"/>
<rect x="20" y="160" width="380" height="40" fill="#b9c6c4"/>
<rect x="20" y="200" width="380" height="100" fill="#d9c7ad"/>
<path d="M40 232 H380" stroke="#c8743a" stroke-width="10" stroke-linecap="round"/>
<circle cx="250" cy="232" r="9" fill="#0b4f5c"/>
<path d="M250 244 q-10 18 0 30 q10 -12 0 -30z" fill="#3aa0b5"/>
<path d="M232 252 q-14 12 -6 26" stroke="#3aa0b5" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M268 252 q14 12 6 26" stroke="#3aa0b5" stroke-width="4" fill="none" stroke-linecap="round"/>
<rect x="236" y="124" width="28" height="36" rx="6" fill="#0b4f5c"/>
<path d="M250 112 v12" stroke="#0b4f5c" stroke-width="4"/>
<path d="M226 104 q24 -24 48 0 M216 94 q34 -36 68 0" stroke="#c8743a" stroke-width="4" fill="none" stroke-linecap="round"/>
<text x="210" y="190" text-anchor="middle" font-size="14" font-family="system-ui,sans-serif" fill="#14232b">Concrete slab</text>
<text x="96" y="222" font-size="13" font-family="system-ui,sans-serif" fill="#14232b">Water line</text>
</svg>"""

FAQS = [
    ("How do I know if I have a slab leak in Brea?",
     "Watch for a warm or damp spot on the floor and the sound of running water when every fixture is off. "
     "Other signs are a water meter that keeps moving, new cracks in tile or flooring, and a bill that rises with no change in use. "
     "Hot water slab leaks often make one area of the floor feel warm. A leak detection provider can confirm the "
     "leak with pressure and acoustic tests before anything is opened. See "
     '<a href="/services/slab-leak-detection/">slab leak detection in Brea</a>.'),
    ("Will the floor or walls be torn open to find the leak?",
     "Professional leak detection is designed to avoid that. Providers use acoustic listening equipment, thermal "
     "imaging, tracer gas and pressure testing to narrow a leak down to a small spot first. Most repairs still need "
     "one access opening, but it is usually a small, targeted one rather than exploratory demolition."),
    ("How long does leak detection take?",
     "Many residential leak searches take a few hours. Larger homes, multiple leaks, leaks under a slab with heavy "
     "flooring, and long underground water lines can take longer. The provider can explain the plan before work starts."),
    ("Who is responsible for a leak between the meter and my house?",
     "In Brea, the City says the homeowner is responsible for water leaks after the water meter and inside the "
     "house. Leaks on the City side of the meter should be reported to the City of Brea water division. See "
     '<a href="/services/water-line-leak-repair/">water line leak repair</a> for leaks on the private side.'),
    ("Does homeowners insurance cover slab leaks?",
     "It depends on the policy. Many homeowners policies treat sudden water damage, and the cost of accessing the "
     "pipe, differently from the cost of fixing the pipe itself. Some exclude gradual leaks. Read your policy or call "
     "your agent before repairs start, and keep photos and written reports from the leak detection provider."),
    ("Should I repair one leak or repipe the house?",
     "One leak in otherwise sound pipe is often fixed with a spot repair or a reroute. Repeated pinhole leaks, "
     "corroded copper, or old galvanized pipe point toward repiping. A provider can show you the condition of the "
     'pipe and compare options. Read more about <a href="/services/repiping/">repiping and pinhole leak repair</a>.'),
    ("Do I need a licensed plumber for the repair?",
     "In California, a contractor's license from the Contractors State License Board (CSLB) is required for jobs "
     "of $1,000 or more in labor and materials. Plumbing work falls under the C-36 Plumbing classification. You can "
     "check any contractor's license number for free on the CSLB website before work begins."),
    ("Which areas near Brea are covered?",
     "Calls are connected with providers serving Brea zip codes 92821 and 92823. That includes Downtown Brea, Brea Hills, "
     "Eagle Hills, Olinda Ranch, Blackstone, La Floresta and Carbon Canyon. Fullerton, Yorba Linda, La Habra, "
     'Placentia and Diamond Bar are covered too. See <a href="/locations/">all areas served</a>.'),
]

SOURCES = [
    ("City of Brea – Water FAQs (homeowner responsibility after the meter)", "https://cityofbrea.gov/m/faq?cat=19"),
    ("City of Brea – Water Conservation Tips (checking for leaks)", "https://cityofbrea.gov/328/Water-Conservation-Tips-For-Your-Home"),
    ("City of Brea – Water Quality Report", "https://ca-brea.civicplus.com/DocumentCenter/View/14517/Brea-2023-WQ-Report"),
    ("U.S. EPA WaterSense – Fix a Leak Week", "https://www.epa.gov/watersense/fix-leak-week"),
    ("Contractors State License Board – C-36 Plumbing Contractor", "https://www.cslb.ca.gov/about_us/library/licensing_classifications/Licensing_Classifications_Detail.aspx?Class=C-36"),
    ("U.S. Census Bureau – QuickFacts, Brea city, California", "https://www.census.gov/quickfacts/fact/table/breacitycalifornia/PST045224"),
]


def body():
    svc_cards = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)} in Brea</h3><p>{esc(d)}</p><span class="more">{esc(n)} details</span></a>'
        for s, n, d in SERVICES)
    loc_cards = "".join(
        f'<li><a href="/locations/{s}/">Leak detection in {esc(n)}</a> <span class="zip">{esc(z)}</span></li>'
        for s, n, z in LOCATIONS)
    sources = "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in SOURCES)

    return f"""
<section class="hero"><div class="wrap grid">
<div>
<h1>Leak Detection in Brea, CA</h1>
<p class="lead">Find the leak first, then fix only what needs fixing. One call connects you with an independent local leak detection provider serving Brea and North Orange County.</p>
<p>{tel_link()} <a class="btn alt" href="/services/">See leak detection services</a></p>
<ul class="chips"><li>Brea &amp; North Orange County</li><li>Slab, wall, yard &amp; pool leaks</li><li>Homes, condos &amp; businesses</li><li>Independent local providers</li></ul>
</div>
<div>{HERO_ART}</div>
</div></section>

<div class="wrap content">
<p class="answer"><strong>Leak detection in Brea, CA</strong> locates hidden water leaks under slabs, inside walls, along underground water lines and in pools or irrigation systems without guesswork. {BRAND} is a referral service. Your call is connected with an independent local provider. The provider tests, pinpoints the leak and explains repair options before any opening is made.</p>

<h2>Leak detection services in Brea</h2>
<p>Each kind of leak calls for different tools and a different repair. Pick the one that matches what you are seeing, or call and describe the problem.</p>
<div class="cards">{svc_cards}</div>

<h2>One call for leak detection in Brea, CA</h2>
<p>{BRAND} does not send its own crews. It is a referral service that connects Brea property owners with independent leak detection and plumbing providers who work in the area. Here is how a call usually works:</p>
<ol class="steps">
<li><strong>You call and describe the problem.</strong> A running meter, a warm floor, a wet wall, a pool that keeps dropping or a bill that doubled are all good starting points.</li>
<li><strong>Your call is connected to a local provider.</strong> The provider serving your part of Brea or North Orange County takes it from there.</li>
<li><strong>The provider tests and pinpoints the leak.</strong> Equipment and methods are matched to the leak type, from acoustic listening to tracer gas.</li>
<li><strong>You get the findings and the options in writing.</strong> Ask for a written estimate before any repair, so you can compare spot repair, rerouting or repiping.</li>
</ol>
{cta_box("Hear water running with everything off?", "Call to reach a local leak detection provider for your Brea home.")}

<h2>How professional leak detection works</h2>
<p>Good leak detection narrows a leak down to a small area before anyone cuts drywall or breaks concrete. Providers combine several methods, because no single tool works for every pipe, depth and floor covering.</p>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Method</th><th scope="col">How it works</th><th scope="col">Best for</th></tr></thead>
<tbody>
<tr><td>Pressure and isolation testing</td><td>Lines are shut off and pressurized one at a time to see which one loses pressure.</td><td>Confirming a leak and separating hot, cold and irrigation lines</td></tr>
<tr><td>Acoustic listening</td><td>Ground microphones and amplified sensors detect the sound of water escaping a pipe.</td><td>Slab leaks and buried water lines</td></tr>
<tr><td>Thermal imaging</td><td>Infrared cameras show temperature differences on floors, walls and ceilings.</td><td>Hot water slab leaks and leaks behind drywall</td></tr>
<tr><td>Tracer gas</td><td>A safe gas mix is pushed into a drained line, and a sensor finds where it escapes.</td><td>Very small leaks and leaks under thick flooring</td></tr>
<tr><td>Moisture meters</td><td>Meters measure moisture in drywall, wood and concrete to map how far water has spread.</td><td>Wall and ceiling leaks, and checking damage</td></tr>
<tr><td>Line locating</td><td>Electronic locators trace the path of a pipe under a slab or yard.</td><td>Planning the smallest access point</td></tr>
<tr><td>Camera inspection</td><td>A waterproof camera on a cable is run through drain and sewer lines.</td><td>Cracked, offset or root-damaged sewer lines</td></tr>
</tbody></table></div>
<p>The result should be a marked location and a clear explanation of what failed. If the provider recommends a repair, ask what was found, how sure they are and what the access opening will look like. For the full step-by-step search, see <a href="/services/slab-leak-detection/">slab leak detection</a> and <a href="/services/hidden-water-leak-detection/">hidden water leak detection</a>.</p>

<h2>Why leaks are common in Brea homes</h2>
<p>Brea has about 47,800 residents and a wide mix of housing ages, and that mix shapes the leaks people find. Neighborhoods built in the 1950s through the 1970s around Downtown Brea and the hills have aging copper and some galvanized pipe. Large master-planned communities such as Olinda Ranch, Blackstone and La Floresta were built mostly after 2000, often with PEX supply lines and large irrigation systems.</p>
<h3>Slab-on-grade construction</h3>
<p>Many single-family homes in Brea, as across Southern California, sit on concrete slabs, with water lines running under or through the slab. When a pipe fails there, water may travel a long way before it shows up as a damp floor, a crack or a warm spot. Finding the exact spot matters. It decides whether the fix is one small opening, a reroute through the attic or walls, or a broader repipe. Learn more about <a href="/services/slab-leak-repair/">slab leak repair options</a>.</p>
<h3>Hard water and older copper</h3>
<p>Brea buys water from two suppliers: the Metropolitan Water District of Southern California, which imports Colorado River and State Water Project supplies, and Cal Domestic Water Company, which pumps from San Gabriel Valley wells. The blended water is classified as hard. Over decades, minerals, water chemistry, high pressure and age all wear on copper pipe. That wear can show up as tiny pinhole leaks. Homes that keep springing pinhole leaks are usually candidates for <a href="/services/repiping/">repiping</a>.</p>
<h3>Hillsides and soil movement</h3>
<p>Brea Hills, Eagle Hills, Carbon Canyon and the north side of town sit on hillsides and canyon edges. Soil settling and expansion can stress pipes where they enter the house or run under driveways and yards. Long water service lines on large or sloped lots are a common place for underground leaks; see <a href="/services/water-line-leak-repair/">water line leak repair</a>.</p>
<h3>Irrigation, pools and dry seasons</h3>
<p>Long, dry summers mean sprinklers and drip systems run often, and many Brea homes have pools or spas. A broken lateral, a stuck valve or a leaking pool return line can waste water for weeks without any sign inside the house. The U.S. EPA notes that an irrigation leak about as thick as a dime can waste roughly 6,300 gallons a month. See <a href="/services/irrigation-leak-detection/">irrigation leak detection</a> and <a href="/services/pool-leak-detection/">pool leak detection</a>.</p>
{cta_box("Water bill jumped with no change in use?", "Call to be connected with a provider who can trace hidden leaks in Brea.")}

<h2>Warning signs of a hidden leak</h2>
<ul class="checks">
<li>The water meter's leak indicator moves when every faucet, toilet and sprinkler is off</li>
<li>A water bill that rises with no change in how the household uses water</li>
<li>The sound of running water inside walls or under the floor</li>
<li>Warm spots on tile, wood or carpet, often from a hot water line under the slab</li>
<li>Damp carpet, cupped wood flooring or new cracks in tile or the slab</li>
<li>Stains, bubbling paint or soft drywall on walls and ceilings</li>
<li>Mildew smells or mold in cabinets, closets or along baseboards</li>
<li>Low water pressure at several fixtures at once</li>
<li>Soggy patches, sinkholes or unusually green strips in the yard</li>
<li>A pool or spa that loses more water than evaporation explains</li>
</ul>
<p>The U.S. EPA says the average household's leaks can waste more than 9,300 gallons of water a year. Many are small fixture leaks you can fix yourself, but leaks under a slab or underground usually need professional equipment to find.</p>

<h2>Check your meter before you call</h2>
<p>A simple meter test tells you a lot. Turn off every water fixture inside and outside, including the ice maker and the irrigation controller. Find your water meter, usually in a box near the curb. Look at the leak indicator, a small triangle or dial that spins when water flows. If it moves while everything is off, water is going somewhere. Write down the reading, wait 15 to 30 minutes without using water and check again. A change means a likely leak.</p>
<p>The City of Brea says homeowners are responsible for leaks after the water meter and inside the house. The City also offers free leak detection from its Water Division if you cannot find the leak. If the meter test shows a leak but you cannot find it, that is the point where <a href="/services/water-bill-leak-detection/">high water bill leak detection</a> helps.</p>

<h2>What affects the cost of leak detection and repair</h2>
<p>Every leak is different, so a fair price depends on what the provider finds. These are the factors that usually move the cost:</p>
<ul>
<li><strong>Type and location of the leak:</strong> a leak under a slab, inside a wall or along a buried line takes different tools and access.</li>
<li><strong>Number of leaks:</strong> some homes have more than one failure, especially with aging copper.</li>
<li><strong>Floor and wall finishes:</strong> tile, stone and hardwood take more care to open and restore than carpet or drywall.</li>
<li><strong>Repair method:</strong> a spot repair, a reroute, epoxy lining and a full repipe have very different scopes.</li>
<li><strong>Pipe material and age:</strong> old galvanized or thin copper may not hold a spot repair well.</li>
<li><strong>Permits and patching:</strong> some repairs need a City of Brea permit, plus drywall, flooring or concrete restoration.</li>
</ul>
<p>Ask for a written estimate. It should list the leak location, the repair method and what is and is not included, including any patching or restoration.</p>

<h2>Licensing and insurance in California</h2>
<p>California requires a contractor's license from the Contractors State License Board for construction jobs of $1,000 or more in labor and materials. Plumbing contractors hold the C-36 Plumbing classification. Before work starts, ask for the license number and check it on the CSLB website. The check is free and shows license status, classification and bond information.</p>
<p>For insurance, policies vary. Some homeowners policies cover sudden water damage and the cost of reaching a broken pipe, but not the pipe repair itself. Many exclude gradual leaks. Call your insurer or agent early, before major repairs, and keep the provider's written findings, photos and moisture readings.</p>

<h2>Areas served around Brea</h2>
<p>Calls are connected with providers across Brea's zip codes 92821 and 92823 and the cities around it.</p>
<ul class="areas">{loc_cards}</ul>

{faq_html(FAQS, "Leak detection questions")}

<section class="sources"><h2>Sources</h2><ul>{sources}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. This page is general information, not professional plumbing, legal or insurance advice. Read the <a href="/editorial-policy/">editorial policy</a>.</p></section>
</div>
"""


def schema():
    about = [{"@id": BIZ_ID}, thing("Leak detection", "https://en.wikipedia.org/wiki/Leak_detection")]
    mentions = [thing("Brea, California", "https://en.wikipedia.org/wiki/Brea,_California"),
                thing("Orange County, California", "https://en.wikipedia.org/wiki/Orange_County,_California"),
                thing("Plumbing", "https://en.wikipedia.org/wiki/Plumbing"),
                thing("Concrete slab", "https://en.wikipedia.org/wiki/Concrete_slab")]
    return [org_node(), website_node(), business_node(),
            webpage_node(URL, TITLE, DESC, about=about, mentions=mentions, citation=[u for _, u in SOURCES]),
            faq_node(URL, FAQS)]
