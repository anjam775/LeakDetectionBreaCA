"""Build 3B: five nearby-city pages, each written from scratch."""

LOCATIONS_B = [
# ------------------------------------------------------------ FULLERTON
dict(
 slug="fullerton", short="Fullerton", zips="92831–92835",
 title="Leak Detection in Fullerton, CA | Brea Leak Pros",
 desc="Leak detection in Fullerton, CA (92831–92835): slab, pinhole, sewer and water line leaks in post-war and 1960s homes. Call (800) 555-0199.",
 lead="From the hills of West Coyote Hills to the tracts around Cal State Fullerton, Fullerton is Brea's large neighbor to the southwest. Brea Leak Pros connects Fullerton owners in Orange County with independent local leak detection providers.",
 chips=["Post-war &amp; 1960s homes", "City of Fullerton water"],
 quick=("Leak detection in Fullerton deals with a big, mostly mid-century housing stock; the median home was built around 1969. "
        "The usual problems are copper slab leaks, repeat pinhole leaks, aging sewer laterals under mature trees and service line leaks, plus irrigation leaks on larger hillside lots."),
 why="""<p>Fullerton was founded in 1887 and incorporated in 1904, but most of its homes came later. The population soared after World War II, as veterans bought homes in new tracts that replaced farms and groves, and growth continued after Interstate 5 was built. Today the city has about 140,000 residents, and its median home was built around 1969, with a small share of homes from before the 1940s near the historic downtown.</p>
<p>The City of Fullerton Water Utility, established in 1906, runs 424 miles of distribution pipe and eight active wells. Most of the water is groundwater from the Orange County Basin, managed by the Orange County Water District, blended with imported water from the Metropolitan Water District. That mix of decades-old homes and a long-established city system makes slab, wall and sewer leaks the most common calls.</p>""",
 problems=[["Copper slab leaks", "1950s–70s slab homes across the city", '<a href="/services/slab-leak-detection/">Slab leak detection</a>'],
           ["Repeat pinhole leaks", "Original copper supply lines", '<a href="/services/repiping/">Repiping</a>'],
           ["Root and crack damage in sewers", "Older laterals under street trees", '<a href="/services/sewer-line-leak-detection/">Sewer camera inspection</a>'],
           ["Service line leaks", "Lines from the meter to older homes", '<a href="/services/water-line-leak-repair/">Water line repair</a>'],
           ["Irrigation and pool leaks", "Larger lots in the north and east hills", '<a href="/services/irrigation-leak-detection/">Irrigation leak detection</a>'],
           ["Leaks in rentals and student housing", "Duplexes and apartments near the colleges", '<a href="/services/hidden-water-leak-detection/">Hidden leak detection</a>']],
 tips_title="Tips for Fullerton homeowners and landlords",
 tips="""<ul class="checks"><li>Use the City of Fullerton's meter flow-indicator steps: watch the indicator with all water off, then close the house valve to see if the leak is between the meter and the house.</li>
<li>Check sprinkler run times in summer; the City notes overwatering accounts for many high summer bills.</li>
<li>If your home was built in the 1950s or 1960s and has had one slab leak, ask about the rest of the copper.</li>
<li>Landlords near Cal State Fullerton and Fullerton College: ask tenants to report drips and stains early, in writing.</li>
<li>Have older sewer lines camera-inspected before replacing flooring or landscaping above them.</li></ul>""",
 topic_title="Fullerton's water system and your side of the meter",
 topic="""<p>The City's step-by-step leak check is a useful first test. If the flow indicator keeps moving after you close the house valve, the leak is likely on the service line between the meter and the house. If it stops, the leak is inside the home or in the yard. Leaks on the City's side of the meter should be reported to Fullerton Public Works. For private-side leaks, see <a href="/services/water-bill-leak-detection/">high water bill leak detection</a> and <a href="/services/water-line-leak-repair/">water line leak repair</a>.</p>""",
 cta=("Leak in a Fullerton home?", "Call to reach a local leak detection provider serving 92831–92835."),
 faqs=[("Do you cover all of Fullerton?", "Calls are connected with providers serving Fullerton zip codes 92831, 92832, 92833, 92834 and 92835, including the areas around Cal State Fullerton, downtown and the north Fullerton hills."),
       ("Why do Fullerton homes get slab leaks?", "Many were built in the 1950s through the 1970s on slabs with copper lines. After decades, abrasion and wear cause pinholes."),
       ("Where does Fullerton's water come from?", "The City says most of it is groundwater from the Orange County Basin, blended with water imported by the Metropolitan Water District."),
       ("How do I check for a leak at my Fullerton meter?", "Turn off all water, watch the meter's flow indicator, then close the house valve. If it still moves, the leak is likely between the meter and the house."),
       ("Do rentals need leak detection too?", "Yes. In California, landlords are generally responsible for keeping plumbing in good working order, so early detection protects both owner and tenant.")],
 sources=[("City of Fullerton – Water System at a Glance", "https://cityoffullerton.com/government/departments/public-works/water-system/water-system-at-a-glance"),
          ("City of Fullerton – Water system overview", "https://www.cityoffullerton.com/government/departments/public-works/water-system/about-our-water-system"),
          ("City of Fullerton – Leak Detection", "https://cityoffullerton.com/government/departments/public-works/water-system/conservation/leak-detection"),
          ("Wikipedia – Fullerton, California", "https://en.wikipedia.org/wiki/Fullerton,_California"),
          ("Point2 – Fullerton housing age", "https://www.point2homes.com/US/Neighborhood/CA/Fullerton-Demographics.html"),
          ("U.S. Census Bureau – QuickFacts, Fullerton", "https://www.census.gov/quickfacts/fact/table/fullertoncitycalifornia/PST045224")],
 mentions=[("Fullerton, California", "https://en.wikipedia.org/wiki/Fullerton,_California"), ("Orange County Water District", "https://en.wikipedia.org/wiki/Orange_County_Water_District"), ("California State University, Fullerton", "https://en.wikipedia.org/wiki/California_State_University,_Fullerton")],
 nearby=["la-habra", "placentia", "downtown-west-brea"], place_type="City",
),
# ------------------------------------------------------------ YORBA LINDA
dict(
 slug="yorba-linda", short="Yorba Linda", zips="92886, 92887",
 title="Leak Detection in Yorba Linda, CA | Brea Leak Pros",
 desc="Leak detection in Yorba Linda, CA (92886, 92887): slab leaks, pools, irrigation and hillside water lines in 1970s–80s homes. Call (800) 555-0199.",
 lead="Yorba Linda borders Brea to the southeast, with large homes, pools and hillside lots. Brea Leak Pros connects Yorba Linda owners in Orange County with independent local leak detection providers.",
 chips=["1970s–80s growth", "Pools &amp; large yards"],
 quick=("Leak detection in Yorba Linda deals with large homes built mostly during the city's growth in the 1970s and 1980s, many with pools, big irrigation systems and long water lines. "
        "Common issues are hot water slab leaks in aging copper, pool and spa line leaks, irrigation mainline leaks and service line leaks on hillside lots."),
 why="""<p>Yorba Linda began as a small farming town of orange and lemon groves and is best known as the birthplace of Richard Nixon, whose presidential library and museum opened in the city in 1990. The town had only about 1,200 residents in 1960. After incorporating in 1967, it grew quickly through the 1970s and 1980s, when many housing developments, including East Lake Village, were built. The 2020 census counted 68,336 residents.</p>
<p>That growth wave is why so many Yorba Linda homes are now 40 to 50 years old, with original copper plumbing that is reaching the age when slab and pinhole leaks become common. Large lots, pools and landscaped slopes add outdoor leak sources that smaller homes do not have.</p>""",
 problems=[["Hot water slab leaks", "1970s–80s slab homes", '<a href="/services/slab-leak-detection/">Slab leak detection</a>'],
           ["Pool and spa leaks", "Backyard pools and spillover spas", '<a href="/services/pool-leak-detection/">Pool leak detection</a>'],
           ["Irrigation mainline leaks", "Large front yards and landscaped slopes", '<a href="/services/irrigation-leak-detection/">Irrigation leak detection</a>'],
           ["Long service line leaks", "Hillside and estate lots", '<a href="/services/water-line-leak-repair/">Water line repair</a>'],
           ["Repeat pinhole leaks", "Original copper", '<a href="/services/repiping/">Repiping</a>'],
           ["High water bills", "Autofill, sprinklers or hidden leaks", '<a href="/services/water-bill-leak-detection/">High bill leak detection</a>']],
 tips_title="Tips for Yorba Linda homes",
 tips="""<ul class="checks"><li>Find out whether your water comes from the Yorba Linda Water District or Golden State Water; both serve parts of the city.</li>
<li>Turn off the pool autofill for a few days each season and watch the level.</li>
<li>Walk landscaped slopes after irrigation runs and look for seepage at the bottom.</li>
<li>On large lots, check long yard lines, hose bibs and any float valves for leaks.</li>
<li>If your home dates from the 1970s or 1980s and has had a slab leak, budget for possible repiping.</li></ul>""",
 topic_title="Water and sewer service in Yorba Linda",
 topic="""<p>Most of Yorba Linda is served by the Yorba Linda Water District, with some areas served by Golden State Water. The District pumps much of its supply from the Orange County groundwater basin and buys the rest through the Metropolitan Water District, and it also maintains the city's sewer system. If you have a leak on the street side of your meter or a sewer main problem, contact the agency that serves your address. Private-side leaks after the meter are the owner's to fix. Eastern Yorba Linda was hit hard by the November 2008 Freeway Complex Fire, so ages of homes and plumbing vary by neighborhood. See <a href="/services/sewer-line-leak-detection/">sewer line leak detection</a> for lateral problems.</p>""",
 cta=("Slab leak or pool losing water in Yorba Linda?", "Call to reach a local provider serving 92886 and 92887."),
 faqs=[("Do you cover all of Yorba Linda?", "Calls are connected with providers serving Yorba Linda zip codes 92886 and 92887, from the western neighborhoods near Brea and Placentia to the eastern hills."),
       ("Who provides water in Yorba Linda?", "Most of the city is served by the Yorba Linda Water District, and some areas by Golden State Water."),
       ("Why are slab leaks common in Yorba Linda?", "Many homes were built in the 1970s and 1980s with copper under or in the slab. At 40+ years, wear and abrasion cause leaks."),
       ("Can a pool leak raise my water bill?", "Yes, especially with an autofill, which can hide the leak. A bucket test shows whether loss is more than evaporation."),
       ("Who handles sewer problems in Yorba Linda?", "The Yorba Linda Water District maintains the city's sewer system. Problems in your private lateral are usually the owner's responsibility.")],
 sources=[("Yorba Linda Public Library – Yorba Linda History", "https://ylpl.org/?p=874"),
          ("Wikipedia – Yorba Linda, California", "https://en.wikipedia.org/wiki/Yorba_Linda,_California"),
          ("Wikipedia – Yorba Linda Water District", "https://en.wikipedia.org/wiki/Yorba_Linda_Water_District"),
          ("City of Yorba Linda – Public Services and Utilities Element", "https://bof.fire.ca.gov/media/2tgelrs0/rpc-2-b-ii-dp-not-print-yorba-linda-public-services-and-utilities-element_adamfk.pdf"),
          ("Wikipedia – Freeway Complex Fire", "https://en.wikipedia.org/wiki/Freeway_Complex_Fire")],
 mentions=[("Yorba Linda, California", "https://en.wikipedia.org/wiki/Yorba_Linda,_California"), ("Yorba Linda Water District", "https://en.wikipedia.org/wiki/Yorba_Linda_Water_District"), ("Richard Nixon Presidential Library and Museum", "https://en.wikipedia.org/wiki/Richard_Nixon_Presidential_Library_and_Museum")],
 nearby=["placentia", "brea-hills-eagle-hills-country-hills", "olinda-ranch-blackstone-la-floresta"], place_type="City",
),
# ------------------------------------------------------------ LA HABRA
dict(
 slug="la-habra", short="La Habra", zips="90631",
 title="Leak Detection in La Habra, CA | Brea Leak Pros",
 desc="Leak detection in La Habra, CA (90631): slab, pinhole, galvanized and sewer leaks in older homes at Orange County's north edge. Call (800) 555-0199.",
 lead="La Habra sits at the northern corner of Orange County, right next to West Brea. Brea Leak Pros connects La Habra owners with independent local leak detection providers.",
 chips=["Older, dense neighborhoods", "City of La Habra water"],
 quick=("Leak detection in La Habra focuses on older, closely built homes, many from the decades after 1950, plus apartments and mobile homes. "
        "Common issues are slab leaks in mid-century copper, rusty galvanized lines, sewer laterals damaged by roots or age, and leaks inside the walls of multi-unit buildings."),
 why="""<p>La Habra takes its name from the "pass through the hills" used by the Portola expedition in 1769. By 1928 it was the largest avocado center in Southern California, and by 1950 its population was still only about 5,000. Most of today's homes were built after that, as groves became housing tracts. The city now covers 7.3 square miles and had 63,097 residents in 2020, making it one of the more densely built cities in the area.</p>
<p>The City of La Habra's water division serves about 63,000 people. Because the housing stock is older and dense, slab leaks, galvanized pipe and sewer laterals are common concerns, and leaks in apartments and attached homes can affect neighbors too. Zip code 90631 also covers La Habra Heights, a separate city in Los Angeles County with its own water district.</p>""",
 problems=[["Slab leaks", "Mid-century slab homes", '<a href="/services/slab-leak-detection/">Slab leak detection</a>'],
           ["Rusty water, low pressure", "Homes with galvanized supply pipe", '<a href="/services/repiping/">Repiping</a>'],
           ["Root-damaged sewer laterals", "Older streets with mature trees", '<a href="/services/sewer-line-leak-detection/">Sewer camera inspection</a>'],
           ["Leaks between units", "Apartments, condos and townhomes", '<a href="/services/hidden-water-leak-detection/">Hidden leak detection</a>'],
           ["Mobile home supply leaks", "Lines under the home", '<a href="/services/hidden-water-leak-detection/">Hidden leak detection</a>'],
           ["High water bills", "Toilets, irrigation or hidden leaks", '<a href="/services/water-bill-leak-detection/">High bill leak detection</a>']],
 tips_title="Tips for La Habra homes and rentals",
 tips="""<ul class="checks"><li>Check whether your water bill comes from the City of La Habra or, if you are in La Habra Heights, from the La Habra Heights County Water District.</li>
<li>Look under sinks and at the water heater for green stains on copper or rust on galvanized pipe.</li>
<li>In apartments and condos, report ceiling stains to the manager or HOA in writing right away.</li>
<li>Find your sewer cleanout and keep it accessible for camera inspections.</li>
<li>Follow the City's permanent water-use rules for irrigation to avoid waste and penalties.</li></ul>""",
 topic_title="Old La Habra and multi-unit leaks",
 topic="""<p>La Habra's history shows in places like the 1923 Union Pacific depot, now part of the Children's Museum at La Habra, and the 1909 Pacific Electric depot that became the La Habra Depot Theatre in Portola Park. Around those older blocks, homes and small apartment buildings sit close together. A leak in one unit's wall or ceiling often shows up next door or below, so finding the true source matters for repairs and for who pays. A provider's written findings help sort that out. See <a href="/services/hidden-water-leak-detection/">hidden water leak detection</a>.</p>""",
 cta=("Leak in a La Habra home or rental?", "Call to reach a local leak detection provider serving 90631."),
 faqs=[("Do you cover all of La Habra?", "Calls are connected with providers serving La Habra in zip code 90631, including the neighborhoods near Portola Park, La Habra Boulevard and the city's west side next to Brea."),
       ("Is La Habra Heights covered too?", "La Habra Heights is a separate city in Los Angeles County that shares the 90631 zip code. Call with your address and you will be connected where providers serve it."),
       ("Who provides water in La Habra?", "The City of La Habra's water division serves the city. La Habra Heights has its own county water district."),
       ("Why are galvanized pipes a problem?", "They rust from the inside, which lowers pressure, discolors water and leads to leaks. Replacement is usually the fix."),
       ("Who pays for a leak between apartments?", "It depends on the source and the lease or HOA rules. Written findings that show the source help settle it.")],
 sources=[("City of La Habra – History", "https://lahabraca.gov/531/History"),
          ("City of La Habra – Local Points of Interest", "https://lahabraca.gov/533/Local-Points-of-Interest"),
          ("Wikipedia – La Habra, California", "https://en.wikipedia.org/wiki/La_Habra,_California"),
          ("City of La Habra – Permanent Water Restrictions", "https://lahabraca.gov/1397/Permanent-Water-Restrictions"),
          ("TapWaterData – City of La Habra water system", "https://www.tapwaterdata.com/utilities/ca/city-of-la-habra")],
 mentions=[("La Habra, California", "https://en.wikipedia.org/wiki/La_Habra,_California"), ("La Habra Heights, California", "https://en.wikipedia.org/wiki/La_Habra_Heights,_California")],
 nearby=["downtown-west-brea", "fullerton", "diamond-bar"], place_type="City",
),
# ------------------------------------------------------------ PLACENTIA
dict(
 slug="placentia", short="Placentia", zips="92870",
 title="Leak Detection in Placentia, CA | Brea Leak Pros",
 desc="Leak detection in Placentia, CA (92870): slab and pinhole leaks in 1950s–70s tracts, plus water line and sewer leaks. Call (800) 555-0199.",
 lead="Placentia borders Brea to the south, between Fullerton and Yorba Linda. Brea Leak Pros connects Placentia owners in Orange County with independent local leak detection providers.",
 chips=["1950s–70s tracts", "Two water providers"],
 quick=("Leak detection in Placentia deals mostly with single-family tract homes built as citrus groves gave way to housing in the 1950s and 1960s, plus a historic core in Old Town. "
        "Common issues are copper slab leaks, repeat pinholes, aging sewer lines and service line leaks, with water from either Golden State Water or the Yorba Linda Water District."),
 why="""<p>Placentia grew up around citrus. A.S. Bradford, often called the father of Placentia, helped bring the Santa Fe railroad, packing houses and a town site, and his 1902 home is listed on the National Register of Historic Places. The town incorporated in 1926 with about 500 residents and was for years the smallest city in Orange County. Oil was found in 1919, and the town of Richfield, later Atwood, was built to house oil workers.</p>
<p>Urban development in the 1950s and 1960s replaced much of the farmland, the same wave that shrank the old Tuffree Reservoir that is now Tri-City Regional Park. That means many Placentia homes are now 55 to 70 years old, the age when copper slab leaks, pinhole leaks and worn sewer laterals become common.</p>""",
 problems=[["Copper slab leaks", "1950s–70s slab tracts", '<a href="/services/slab-leak-detection/">Slab leak detection</a>'],
           ["Repeat pinhole leaks", "Original copper", '<a href="/services/repiping/">Repiping</a>'],
           ["Sewer lateral damage", "Older streets and mature trees", '<a href="/services/sewer-line-leak-detection/">Sewer camera inspection</a>'],
           ["Service line leaks", "Older lines from meter to house", '<a href="/services/water-line-leak-repair/">Water line repair</a>'],
           ["Old pipe in historic homes", "Old Town Placentia and early houses", '<a href="/services/hidden-water-leak-detection/">Hidden leak detection</a>'],
           ["Irrigation leaks", "Front and back yards", '<a href="/services/irrigation-leak-detection/">Irrigation leak detection</a>']],
 tips_title="Tips for Placentia homes",
 tips="""<ul class="checks"><li>Check your bill to see whether Golden State Water or the Yorba Linda Water District serves your address; report street-side leaks to that provider.</li>
<li>If your home is from the 1950s or 1960s, ask whether the supply pipe is original.</li>
<li>Do a meter test twice a year with irrigation off.</li>
<li>Have older sewer lines camera-inspected before big landscape or hardscape projects.</li>
<li>In Old Town or other early homes, check crawl spaces and exposed pipe for leaks and corrosion.</li></ul>""",
 topic_title="Two water providers in one city",
 topic="""<p>Placentia is served by two water providers. Golden State Water has served the Placentia area since 1929 and has about 16,200 customers in Placentia and parts of nearby cities, delivering a blend of Orange County groundwater and imported water. The Yorba Linda Water District serves roughly a third of Placentia. Your bill shows which one you have. That matters when a leak is on the street side of the meter, because the provider handles it. Leaks after the meter are the owner's. See <a href="/services/water-bill-leak-detection/">high water bill leak detection</a> for help tracing a hidden leak.</p>""",
 cta=("Slab leak in a Placentia home?", "Call to reach a local leak detection provider serving 92870."),
 faqs=[("Do you cover all of Placentia?", "Calls are connected with providers serving Placentia in zip code 92870, from Old Town Placentia and the Bradford Avenue area to the neighborhoods near Tri-City Regional Park and the Brea border."),
       ("Who provides water in Placentia?", "Golden State Water serves much of the city, and the Yorba Linda Water District serves about a third of it. Your bill shows which."),
       ("Why do Placentia homes get slab leaks?", "Many tract homes from the 1950s and 1960s have copper lines under the slab that are now decades old."),
       ("Should I repipe a 1960s Placentia home?", "If you have had repeat leaks or the pipe shows corrosion, repiping is often the long-term fix. A provider can check first."),
       ("Who fixes a leak before the meter?", "The water provider that serves your address. The homeowner handles leaks after the meter.")],
 sources=[("City of Placentia – History of Placentia", "https://placentia.org/1181/History-of-Placentia"),
          ("Wikipedia – A. S. Bradford House", "https://en.wikipedia.org/wiki/A._S._Bradford_House"),
          ("OC Parks – Tri-City Regional Park history", "https://www.ocparks.com/parks/tri_city_park/tri_cityhistory"),
          ("Golden State Water – Placentia", "https://www.gswater.com/orange"),
          ("Wikipedia – Yorba Linda Water District", "https://en.wikipedia.org/wiki/Yorba_Linda_Water_District"),
          ("Wikipedia – Placentia, California", "https://en.wikipedia.org/wiki/Placentia,_California")],
 mentions=[("Placentia, California", "https://en.wikipedia.org/wiki/Placentia,_California"), ("A. S. Bradford House", "https://en.wikipedia.org/wiki/A._S._Bradford_House")],
 nearby=["fullerton", "yorba-linda", "downtown-west-brea"], place_type="City",
),
# ------------------------------------------------------------ DIAMOND BAR
dict(
 slug="diamond-bar", short="Diamond Bar", zips="91765, 91789",
 county="Los Angeles County, California",
 title="Leak Detection in Diamond Bar, CA | Brea Leak Pros",
 desc="Leak detection in Diamond Bar, CA (91765, 91789): slab, pool, irrigation and hillside water line leaks in 1960s–80s homes. Call (800) 555-0199.",
 lead="Just north of Brea through Brea Canyon, Diamond Bar's homes climb the hills on both sides of Diamond Bar Boulevard. Brea Leak Pros connects Diamond Bar owners in Los Angeles County with independent local leak detection providers.",
 chips=["Hillside homes", "Walnut Valley Water District"],
 quick=("Leak detection in Diamond Bar deals with hillside homes built from 1959 onward on the former Diamond Bar Ranch, many with pools and terraced yards. "
        "Common issues are copper slab leaks, service lines on steep lots, irrigation leaks on slopes and pool leaks, with water from the Walnut Valley Water District."),
 why="""<p>Diamond Bar takes its name from the "diamond over a bar" cattle brand of the Diamond Bar Ranch, which still looked much like open range in 1956. The first homes were built in 1959 near the future Pomona Freeway, and a building boom followed through the 1960s and beyond. Diamond Bar Boulevard runs along the valley floor that becomes Brea Canyon, with housing developments overlooking it from the hills on both sides. The 2020 census counted 55,072 residents.</p>
<p>The Walnut Valley Water District serves all of Diamond Bar and imports 100% of its drinking water through Three Valleys Municipal Water District and the Metropolitan Water District. With homes now 40 to 65 years old on sloped lots, the common calls are slab leaks, long service lines, irrigation on terraced slopes and pools.</p>""",
 problems=[["Copper slab leaks", "1960s–80s slab homes", '<a href="/services/slab-leak-detection/">Slab leak detection</a>'],
           ["Service line leaks on slopes", "Steep driveways and hillside lots", '<a href="/services/water-line-leak-repair/">Water line repair</a>'],
           ["Irrigation leaks on terraces", "Terraced and sloped yards", '<a href="/services/irrigation-leak-detection/">Irrigation leak detection</a>'],
           ["Pool and spa leaks", "Backyard pools on graded pads", '<a href="/services/pool-leak-detection/">Pool leak detection</a>'],
           ["Repeat pinhole leaks", "Original copper", '<a href="/services/repiping/">Repiping</a>'],
           ["Ceiling leaks", "Two-story homes", '<a href="/services/hidden-water-leak-detection/">Hidden leak detection</a>']],
 tips_title="Tips for Diamond Bar hillside homes",
 tips="""<ul class="checks"><li>Know where your meter and main shutoff are; on steep lots they can be far apart.</li>
<li>Check drains at the base of retaining walls for flow on dry days, which can signal a leak uphill.</li>
<li>Walk terraced slopes after irrigation and look for seepage or erosion.</li>
<li>Turn off the pool autofill periodically and watch the level.</li>
<li>If your home dates from the 1960s or 1970s and has had a slab leak, ask about the rest of the copper.</li></ul>""",
 topic_title="Across the county line",
 topic="""<p>Diamond Bar is in Los Angeles County, while Brea is in Orange County, so permits, water service and some rules differ. Leaks on the street side of the meter go to the Walnut Valley Water District. Zip code 91789 is shared with neighboring Walnut, so confirm your city when you call. Contractor licensing is the same statewide: check any contractor's CSLB license before work begins. For steep lots, see <a href="/services/water-line-leak-repair/">water line leak repair</a> and <a href="/services/irrigation-leak-detection/">irrigation leak detection</a>.</p>""",
 cta=("Leak in a Diamond Bar hillside home?", "Call to reach a local leak detection provider serving 91765 and 91789."),
 faqs=[("Do you cover all of Diamond Bar?", "Calls are connected with providers serving Diamond Bar zip codes 91765 and 91789, on both sides of Diamond Bar Boulevard and up into the hills toward Brea Canyon."),
       ("Who provides water in Diamond Bar?", "The Walnut Valley Water District serves all of Diamond Bar and imports its drinking water through Three Valleys MWD and the Metropolitan Water District."),
       ("Why are leaks common on Diamond Bar slopes?", "Long service lines, terraced irrigation and soil movement on hillsides all raise the chance of leaks."),
       ("Is Diamond Bar in Orange County?", "No. Diamond Bar is in Los Angeles County, just north of Brea."),
       ("Do Diamond Bar homes get slab leaks?", "Yes. Many homes from the 1960s through the 1980s have copper lines under the slab that are now decades old.")],
 sources=[("Wikipedia – Diamond Bar, California", "https://en.wikipedia.org/wiki/Diamond_Bar,_California"),
          ("California State Senate District 30 – About Diamond Bar", "https://sd30.senate.ca.gov/node/608"),
          ("Walnut Valley Water District – District overview", "https://walnutvalleywater.gov/?p=938"),
          ("Walnut Valley Water District – History", "https://walnutvalleywater.gov/about-us/district-overview/history-of-the-district")],
 mentions=[("Diamond Bar, California", "https://en.wikipedia.org/wiki/Diamond_Bar,_California")],
 nearby=["brea-hills-eagle-hills-country-hills", "carbon-canyon-olinda-village", "la-habra"], place_type="City",
),
]
