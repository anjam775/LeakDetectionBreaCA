"""Build 3A: four Brea neighborhood pages, each written from scratch."""
from locations import CENSUS, BREA_FAQ

BREA_HIST_REG = ("Brea Historical Society – Historic Resources Register", "https://breamuseum.org/wp-content/uploads/2022/02/FINAL_Historic-Resources-Register-LAST-UPDATED-2.16.22.pdf")
EPA_DOWNTOWN = ("U.S. EPA – Downtown Brea smart growth case study", "https://www.epa.gov/node/64793")
BREA_PARKS = ("City of Brea – Parks", "https://cityofbrea.gov/268/Parks")
OLINDA_MUSEUM = ("City of Brea – Olinda Oil Museum & Trail", "https://www.cityofbrea.gov/438/Olinda-Oil-Museum-Trail")
OC_PARKS = ("OC Parks – Carbon Canyon Regional Park history", "https://www.ocparks.com/parks/carbon/history")
FREEWAY_FIRE = ("CAL FIRE – Freeway Complex incident (2008)", "https://www.fire.ca.gov/incidents/2008/11/15/freeway-complex")
BREA_CDP = ("City of Brea – Community profile (Blackstone and La Floresta)", "https://www.cityofbrea.gov/DocumentCenter/View/3939")

LOCATIONS_A = [
# ------------------------------------------------------------ DOWNTOWN & WEST BREA
dict(
 slug="downtown-west-brea", short="Downtown & West Brea", zips="92821",
 title="Leak Detection Downtown & West Brea, CA | Brea Leak Pros",
 desc="Leak detection in Downtown and West Brea (92821): slab, wall and sewer leaks in 1920s–1960s homes near Birch Street. Call (800) 555-0199.",
 lead="Around Birch Street, Brea Boulevard and City Hall Park, some homes date back to the 1920s and many to the 1950s. Brea Leak Pros connects owners in zip code 92821, Orange County, with local providers who find leaks in older pipe.",
 chips=["1920s–1960s homes", "Near Birch Street"],
 quick=("Leak detection in Downtown and West Brea focuses on older homes, where original copper, galvanized supply pipe and cast iron or clay sewer lines are common. "
        "The biggest risks are slab leaks in mid-century tracts, pinhole leaks, rusty galvanized lines and root-damaged sewer laterals under mature trees."),
 why="""<p>Downtown Brea is the city's oldest residential area. Brea's historic resources register lists homes and buildings from the 1920s, including Laurel Elementary School (1922), the Brea Plunge (1929) and houses on South Walnut and South Madrona Avenues. West of City Hall Park, some homes were built by the Union Oil Company in the early 1920s for oil field workers. Most of the surrounding blocks were filled in with tract homes from the 1950s and 1960s, when orchards gave way to housing.</p>
<p>That age shows in the plumbing. Homes this old may still have galvanized steel supply lines, early copper, and cast iron or clay sewer pipe. Many sit on slabs, and some of the oldest may have raised floors with crawl spaces. In the late 1990s, about 50 acres around Birch Street and Brea Boulevard were redeveloped, adding lofts, townhomes and the 96-home Ash Street Cottages, so newer construction sits right next to century-old houses.</p>""",
 problems=[["Rusty water and low pressure", "Homes with original galvanized pipe", '<a href="/services/repiping/">Repiping</a>'],
           ["Pinhole leaks in copper", "Walls and slabs of 1950s–60s tracts", '<a href="/services/repiping/">Pinhole leak repair</a>'],
           ["Slab leaks", "Kitchens and baths in slab-on-grade homes", '<a href="/services/slab-leak-detection/">Slab leak detection</a>'],
           ["Root-damaged sewer laterals", "Streets with mature trees", '<a href="/services/sewer-line-leak-detection/">Sewer camera inspection</a>'],
           ["Leaks under raised floors", "Crawl spaces in the oldest homes", '<a href="/services/hidden-water-leak-detection/">Hidden leak detection</a>'],
           ["Service line leaks", "Older lines from the meter to the house", '<a href="/services/water-line-leak-repair/">Water line repair</a>']],
 tips_title="Tips for older homes near Birch Street",
 tips="""<ul class="checks"><li>Find out what your supply pipe is made of. Galvanized pipe looks dull gray and threads at the joints; copper is orange-brown.</li>
<li>If a past repair removed a section of pipe, look at it: heavy rust or thin walls mean more leaks are likely.</li>
<li>Know where the sewer cleanout is. Many older lots have it near the front of the house.</li>
<li>Have the sewer line camera-inspected if you have big trees between the house and the street.</li>
<li>In homes with crawl spaces, check under the floor once a year for damp soil or drips.</li>
<li>If you own a historic-register home, ask the City of Brea about any rules before opening original walls or floors.</li></ul>""",
 topic_title="Old and new side by side downtown",
 topic="""<p>The Birch Street redevelopment brought lofts above shops and new townhomes close to original houses. Leaks look different in each. In stacked or attached units, a stain on a ceiling may come from the unit above, and HOA rules may decide who repairs shared pipes. In century-old houses, the question is often whether to keep patching old pipe or replace it. A provider can show the pipe's condition and explain both paths. See <a href="/services/hidden-water-leak-detection/">hidden water leak detection</a> for attached homes.</p>""",
 cta=("Leak in an older Downtown Brea home?", "Call to reach a local leak detection provider in 92821."),
 faqs=[("Do you cover all of Downtown and West Brea?", "Yes. Calls are connected with providers serving zip code 92821, including the blocks around Birch Street, Brea Boulevard, City Hall Park, Walnut and Madrona Avenues, and West Brea."),
       ("Are older Downtown Brea homes more likely to leak?", "Generally yes. Homes from the 1920s through the 1960s often have galvanized or early copper pipe and older sewer lines, which wear with age."),
       ("Should I repipe an older Brea home?", "If you have had repeated leaks, rusty water or low pressure, repiping is often the long-term fix. A provider can check the pipe first."),
       ("Can roots really break a sewer line?", "Yes. Roots enter older clay and cast iron lines at joints and cracks. A camera inspection shows the damage.")],
 sources=[BREA_HIST_REG, EPA_DOWNTOWN, ("National Park Service – Brea historic district nomination (Union Oil worker homes)", "https://npgallery.nps.gov/GetAsset/18d3803f-5be7-4e6a-aee0-62de6903abf0"), CENSUS, BREA_FAQ],
 mentions=[("Brea, California", "https://en.wikipedia.org/wiki/Brea,_California"), ("Galvanization", "https://en.wikipedia.org/wiki/Galvanization")],
 nearby=["brea-hills-eagle-hills-country-hills", "fullerton", "la-habra"],
 place_type="Place",
),
# ------------------------------------------------------------ BREA HILLS, EAGLE HILLS & COUNTRY HILLS
dict(
 slug="brea-hills-eagle-hills-country-hills", short="Brea Hills, Eagle Hills & Country Hills", zips="92821, 92823",
 title="Leak Detection Brea Hills & Eagle Hills, CA | Brea Leak Pros",
 desc="Leak detection in Brea Hills, Eagle Hills and Country Hills: slab, pool and water line leaks in 1970s–80s hillside homes. Call (800) 555-0199.",
 lead="Winding ridge roads, canyon views and large 1970s and 1980s homes define the hills between Downtown Brea and Carbon Canyon. Brea Leak Pros connects owners in this part of Orange County with local leak detection providers.",
 chips=["Hillside lots", "1970s–80s slab homes"],
 quick=("Leak detection in Brea Hills, Eagle Hills and Country Hills deals with large hillside homes, many built between the 1970s and 1990s on concrete slabs. "
        "Common issues are copper slab leaks, long water service lines on sloped lots, pool and irrigation leaks, and soil movement that stresses pipes at the foundation."),
 why="""<p>These neighborhoods climb the hills north and east of Downtown Brea toward Carbon Canyon. Country Hills sits between Carbon Canyon Regional Park and Downtown Brea, with winding ridge roads and broad canyon views. Eagle Hills is known across Orange County for its holiday light displays and for large, high-value homes. Much of the housing in this part of Brea was built between 1970 and 1999, with some older homes from the 1940s through the 1960s mixed in.</p>
<p>Homes from that era are often single-story or two-story slab homes plumbed with copper. After 40 to 50 years, copper can develop pinholes, and lines under the slab rub against concrete as they expand and contract with hot water. Sloped lots add another layer: longer service lines, retaining walls, and soil that can shift over time.</p>""",
 problems=[["Hot water slab leaks", "Kitchens, master baths, hallways", '<a href="/services/slab-leak-detection/">Slab leak detection</a>'],
           ["Repeat pinhole leaks", "Original copper in 1970s–80s homes", '<a href="/services/repiping/">Repiping</a>'],
           ["Service line leaks on slopes", "Long lines from the street uphill to the house", '<a href="/services/water-line-leak-repair/">Water line repair</a>'],
           ["Pool and spa water loss", "Backyard pools on hillside pads", '<a href="/services/pool-leak-detection/">Pool leak detection</a>'],
           ["Irrigation leaks on banks", "Sprinklers and drip on slopes", '<a href="/services/irrigation-leak-detection/">Irrigation leak detection</a>'],
           ["Leaks after soil movement", "Where pipes enter the slab or cross the yard", '<a href="/services/hidden-water-leak-detection/">Hidden leak detection</a>']],
 tips_title="Tips for hillside homes",
 tips="""<ul class="checks"><li>Walk the slope below irrigation lines after watering and look for water seeping from the bank.</li>
<li>Check drains at the base of retaining walls; constant flow on dry days can mean a leak uphill.</li>
<li>Do a meter test twice a year with the pool autofill and sprinklers off.</li>
<li>If your home is 40+ years old and has had one slab leak, ask about the rest of the copper.</li>
<li>Know where your main shutoff is; on sloped lots it may be at the top of a long driveway.</li>
<li>Keep the pool equipment pad clear so drips are easy to spot.</li></ul>""",
 topic_title="Hillside soil, pools and long water lines",
 topic="""<p>Hillside lots in this part of Brea often have pools and spas set on graded pads, with long water service lines running uphill from the meter. A leak in the service line or a pool line can soak the soil, and on a slope that water travels downhill toward walls, patios and neighbors. The same slopes carry wildfire risk; in 2020 the Blue Ridge Fire brought evacuation warnings to Brea Hills. After any major event that shakes or disturbs the ground, a meter test is a quick way to check for new leaks. See <a href="/services/water-line-leak-repair/">water line leak repair</a>, <a href="/services/pool-leak-detection/">pool leak detection</a>, and the bucket test in <a href="/blog/pool-losing-water/">is your pool losing water to a leak?</a></p>""",
 cta=("Slab leak in a hillside Brea home?", "Call to reach a local provider serving Brea Hills, Eagle Hills and Country Hills."),
 faqs=[("Do you cover all of Brea Hills, Eagle Hills and Country Hills?", "Yes. Calls are connected with providers serving these neighborhoods in zip codes 92821 and 92823, from Downtown Brea up toward Carbon Canyon Road."),
       ("Why do 1970s and 1980s Brea homes get slab leaks?", "Many have copper lines under or in the slab. After decades, abrasion, pressure and wear can cause pinholes, especially on hot water lines."),
       ("Is a soggy slope a leak?", "It can be. Irrigation, a pool line or the water service line are common sources. A meter test with irrigation off helps narrow it down."),
       ("Should I reroute or repipe after a slab leak?", "One leak in sound pipe often gets a reroute. Repeat leaks in older copper usually point to a repipe."),
       ("Do hillside homes need special leak testing?", "The tools are the same, but long lines and slopes mean more tracing. Providers often follow the line from the meter uphill.")],
 sources=[("Redfin – Country Hills neighborhood description", "https://redfin.com/CA/Brea/1752-Cloverdale-Dr-92821/home/4156162"),
          ("Homes.com – Brea local guide (Eagle Hills)", "https://homes.com/local-guide/brea-ca"),
          ("NeighborhoodScout – Country Hills / Glenbrook housing age", "https://www.neighborhoodscout.com/ca/brea/brea-chem"),
          ("ABC7 – Blue Ridge Fire evacuations (Brea Hills)", "https://abc7.com/evacuation-orders-remain-as-massive-fire-threatens-yorba-linda-homes/7386165/"),
          CENSUS],
 mentions=[("Brea, California", "https://en.wikipedia.org/wiki/Brea,_California"), ("Concrete slab", "https://en.wikipedia.org/wiki/Concrete_slab")],
 nearby=["downtown-west-brea", "olinda-ranch-blackstone-la-floresta", "yorba-linda"],
),
# ------------------------------------------------------------ OLINDA RANCH, BLACKSTONE & LA FLORESTA
dict(
 slug="olinda-ranch-blackstone-la-floresta", short="Olinda Ranch, Blackstone & La Floresta", zips="92821, 92823",
 title="Leak Detection Olinda Ranch & Blackstone CA | Brea Leak Pros",
 desc="Leak detection in Olinda Ranch, Blackstone and La Floresta: PEX, irrigation, pool and ceiling leaks in newer Brea homes. Call (800) 555-0199.",
 lead="Brea's newest master-planned neighborhoods stretch along Valencia Avenue, Santa Fe Road and Carbon Canyon Road. Brea Leak Pros connects owners in Olinda Ranch, Blackstone and La Floresta, at the northeast edge of Orange County, with local leak detection providers.",
 chips=["Homes built mostly after 2000", "Master-planned &amp; HOA"],
 quick=("Leak detection in Olinda Ranch, Blackstone and La Floresta deals with newer homes, mostly built after 2000, often with PEX supply lines, large irrigation systems and pools. "
        "Common issues are ceiling leaks under upstairs bathrooms, fitting and fixture leaks, irrigation and pool leaks, and HOA questions about shared lines."),
 why="""<p>This side of Brea grew on former oil and ranch land. Olinda Ranch, first planned as Olinda Heights, sits near Carbon Canyon Road and Santa Fe Road, next to the Olinda Oil Museum and Trail, where the original Olinda Oil Well Number One was drilled in 1898. Blackstone and La Floresta followed as master-planned communities, with a mix of apartments, townhomes, small-lot homes and large single-family houses. Many homes here are newer, built in 2000 or later, and many are large four- and five-bedroom homes.</p>
<p>Newer does not mean leak-free. Instead of corroded copper, the usual problems are fittings, fixtures and installation details: a crimp ring that was never fully seated, a nail through a line behind drywall, a shower valve, or a supply line to an upstairs bathroom. Big yards and pools add outdoor leak sources too.</p>""",
 problems=[["Ceiling stains below bathrooms", "Two-story homes and townhomes", '<a href="/services/hidden-water-leak-detection/">Hidden leak detection</a>'],
           ["PEX fitting leaks", "At manifolds, fixtures and crimp or expansion fittings", '<a href="/services/hidden-water-leak-detection/">Wall and ceiling leaks</a>'],
           ["Irrigation mainline leaks", "Large front and side yards, slopes", '<a href="/services/irrigation-leak-detection/">Irrigation leak detection</a>'],
           ["Pool and spa leaks", "Backyard pools and spillover spas", '<a href="/services/pool-leak-detection/">Pool leak detection</a>'],
           ["High water bills", "Autofill, sprinklers or a hidden leak", '<a href="/services/water-bill-leak-detection/">High bill leak detection</a>'],
           ["Slab leaks", "Fewer than older areas, but still possible", '<a href="/services/slab-leak-detection/">Slab leak detection</a>']],
 tips_title="Tips for newer and HOA homes",
 tips="""<ul class="checks"><li>Find your builder's plumbing manifold or main shutoff and label it.</li>
<li>Check the warranty paperwork: some builder or plumbing warranties may still apply to newer homes.</li>
<li>Read your HOA documents on who handles leaks in shared walls, roofs and common irrigation.</li>
<li>Run each irrigation zone each season and walk it while it runs.</li>
<li>Watch the pool level when the autofill is off for a few days.</li>
<li>Photograph any ceiling stain with a date before calling, for HOA and insurance records.</li></ul>""",
 topic_title="Wildfire history on the canyon edge",
 topic="""<p>Olinda Ranch sits at the edge of the hills along Carbon Canyon Road. In November 2008, the Freeway Complex Fire burned homes in Olinda Ranch along Carbon Canyon Road before moving into Chino Hills. Many homes in this area were rebuilt or built new afterward with modern materials. For leak detection, that means plumbing ages vary from house to house, even on the same street. Ask the provider to confirm your pipe material before recommending a repair. See <a href="/services/slab-leak-repair/">slab leak repair options</a> if a leak is found under the floor.</p>""",
 cta=("Ceiling stain or pool losing water?", "Call to reach a local provider serving Olinda Ranch, Blackstone and La Floresta."),
 faqs=[("Do you cover all of Olinda Ranch, Blackstone and La Floresta?", "Yes. Calls are connected with providers serving these communities in zip codes 92821 and 92823, along Valencia Avenue, Santa Fe Road and Carbon Canyon Road."),
       ("Do newer homes get leaks?", "Yes. They are less likely to have corroded pipe, but fittings, fixtures, irrigation and pools can all leak."),
       ("Is PEX more likely to leak than copper?", "PEX itself resists corrosion. Most PEX leaks happen at fittings or where a line was damaged. Detection finds the exact spot."),
       ("Who fixes a leak in a shared wall?", "It depends on your HOA's documents. Written findings from the provider help show which unit and which line is the source."),
       ("Can my builder warranty cover a leak?", "Possibly, for newer homes. Check your warranty terms and dates before repairs.")],
 sources=[OLINDA_MUSEUM, BREA_CDP, ("NeighborhoodScout – Blackstone / Olinda Ranch housing age", "https://locationinc.neighborhoodscout.com/ca/brea/blackstone"),
          ("Wikipedia – Freeway Complex Fire", "https://en.wikipedia.org/wiki/Freeway_Complex_Fire"), FREEWAY_FIRE],
 mentions=[("Brea-Olinda Oil Field", "https://en.wikipedia.org/wiki/Brea-Olinda_Oil_Field"), ("Cross-linked polyethylene", "https://en.wikipedia.org/wiki/Cross-linked_polyethylene"), ("Freeway Complex Fire", "https://en.wikipedia.org/wiki/Freeway_Complex_Fire")],
 nearby=["carbon-canyon-olinda-village", "brea-hills-eagle-hills-country-hills", "yorba-linda"],
),
# ------------------------------------------------------------ CARBON CANYON & OLINDA VILLAGE
dict(
 slug="carbon-canyon-olinda-village", short="Carbon Canyon & Olinda Village", zips="92823",
 title="Leak Detection Carbon Canyon & Olinda Village, CA",
 desc="Leak detection in Carbon Canyon and Olinda Village (92823): service line, slab and yard leaks in canyon homes on Carbon Canyon Road.",
 lead="East of the rest of Brea, Carbon Canyon Road (State Route 142) winds past Carbon Canyon Regional Park toward Chino Hills State Park. Brea Leak Pros connects canyon residents in zip code 92823, on the Orange County side of the canyon, with local leak detection providers.",
 chips=["Canyon &amp; hillside homes", "Carbon Canyon Road"],
 quick=("Leak detection in Carbon Canyon and Olinda Village deals with canyon homes along Carbon Canyon Road, many built in the 1960s and 1970s, plus mobile homes. "
        "Common issues are long or exposed water service lines, slab and under-floor leaks in older homes, irrigation on slopes and leaks after ground movement."),
 why="""<p>Olinda is the oldest settled part of Brea. The original village grew in the 1890s when oil was discovered at the Brea-Olinda Oil Field, and the area of Carbon Canyon known as Olinda was settled by farmers and ranchers even earlier. Today Olinda Village sits on Carbon Canyon Road east of the rest of the city, surrounded by chaparral-covered hills, near Carbon Canyon Regional Park and Chino Hills State Park. Carbon Canyon Regional Park itself was created after Carbon Canyon Creek was dammed.</p>
<p>Housing here is a mix. In zip code 92823, hundreds of homes were built in the 1960s, alongside much newer construction to the west. Canyon lots can be steep, with long driveways and long water service lines. Some older homes may have raised floors, and nearby mobile home communities have plumbing that runs under the home and is exposed to the elements.</p>""",
 problems=[["Long service line leaks", "From the meter down or up long driveways", '<a href="/services/water-line-leak-repair/">Water line repair</a>'],
           ["Slab or under-floor leaks", "1960s–70s canyon homes", '<a href="/services/slab-leak-detection/">Slab leak detection</a>'],
           ["Irrigation leaks on slopes", "Terraced yards and banks", '<a href="/services/irrigation-leak-detection/">Irrigation leak detection</a>'],
           ["Mobile home supply leaks", "Lines under the home", '<a href="/services/hidden-water-leak-detection/">Hidden leak detection</a>'],
           ["Aging copper or galvanized", "Original plumbing", '<a href="/services/repiping/">Repiping</a>'],
           ["Unexplained high bills", "Any of the above", '<a href="/services/water-bill-leak-detection/">High bill leak detection</a>']],
 tips_title="Tips for canyon homes",
 tips="""<ul class="checks"><li>Know where your meter and main shutoff are; on canyon lots they may be far apart.</li>
<li>Protect any exposed pipe from sun and damage, and check it after hot spells.</li>
<li>In mobile homes, look under the skirting for drips and damp ground once a season.</li>
<li>Keep brush trimmed away from hose bibs, irrigation valves and backflow preventers so leaks are easy to see.</li>
<li>After a wildfire, evacuation or ground shaking, do a meter test once you are home.</li>
<li>Sign up for City of Brea alerts so you hear about road and water closures on Carbon Canyon Road.</li></ul>""",
 topic_title="Living with canyon wildfire risk",
 topic="""<p>Carbon Canyon has a long wildfire history. In November 2008, the Freeway Complex Fire, which began in part as the Landfill Fire near Valencia Avenue, forced evacuations in Olinda Village and the Hollydale mobile home park. In 2020, the Blue Ridge Fire brought mandatory evacuation orders for Hollydale and Olinda Village again. Firefighting, heat and ash can damage exposed pipes, irrigation and backflow preventers. After any fire or evacuation, check outdoor plumbing and run a meter test. See <a href="/services/irrigation-leak-detection/">irrigation leak detection</a> and <a href="/services/water-line-leak-repair/">water line leak repair</a>.</p>""",
 cta=("Leak at a Carbon Canyon home?", "Call to reach a local provider serving Olinda Village and Carbon Canyon."),
 faqs=[("Do you cover all of Carbon Canyon and Olinda Village?", "Calls are connected with providers serving the Brea side of Carbon Canyon in zip code 92823, including Olinda Village, homes along Carbon Canyon Road and the area near Carbon Canyon Regional Park."),
       ("Why are service line leaks common in the canyon?", "Canyon lots can have long, sloped service lines from the meter to the house. Long lines and moving soil raise the chance of a leak."),
       ("Can a wildfire damage plumbing?", "Heat can damage exposed pipe, valves and irrigation parts. After a fire or evacuation, check outdoor plumbing and the water meter."),
       ("Do mobile homes need different leak detection?", "The tools are similar, but lines often run under the home, so providers check under the skirting and test supply lines."),
       ("Who is responsible for a leak before my meter?", "Leaks on the City side of the meter should be reported to the City of Brea. The homeowner is responsible after the meter.")],
 sources=[OC_PARKS, ("Wikipedia – Olinda, Brea, California", "https://en.wikipedia.org/wiki/Olinda,_Brea,_California"),
          ("Wikipedia – Carbon Canyon Regional Park", "https://en.wikipedia.org/wiki/Carbon_Canyon_Regional_Park"),
          ("NBC Los Angeles – Freeway Complex Fire evacuations", "https://www.nbclosangeles.com/news/brush-fire-shuts-down-freeway-in-corona/2096266/?amp=1"),
          ("ABC7 – Blue Ridge Fire evacuations (Olinda Village, Hollydale)", "https://abc7.com/evacuation-orders-remain-as-massive-fire-threatens-yorba-linda-homes/7386165/"),
          ("ZIP Code 92823 housing characteristics (Census data)", "https://zipcodes-us.com/zip5/92823"), BREA_FAQ],
 mentions=[("Carbon Canyon Regional Park", "https://en.wikipedia.org/wiki/Carbon_Canyon_Regional_Park"), ("Chino Hills State Park", "https://en.wikipedia.org/wiki/Chino_Hills_State_Park"), ("Brea-Olinda Oil Field", "https://en.wikipedia.org/wiki/Brea-Olinda_Oil_Field")],
 nearby=["olinda-ranch-blackstone-la-floresta", "brea-hills-eagle-hills-country-hills", "diamond-bar"],
),
]
