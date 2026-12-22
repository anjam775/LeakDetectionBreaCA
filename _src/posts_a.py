"""Build 4B: blog posts 1–5."""

EPA = ("U.S. EPA WaterSense – Fix a Leak Week", "https://www.epa.gov/watersense/fix-leak-week")
BREA = ("City of Brea – Water FAQs", "https://cityofbrea.gov/m/faq?cat=19")
BREA_WQ = ("City of Brea – Water Quality Report", "https://ca-brea.civicplus.com/DocumentCenter/View/14517/Brea-2023-WQ-Report")
CDI_HO = ("California Department of Insurance – Residential Insurance: Homeowners and Renters", "https://www.insurance.ca.gov/01-consumers/105-type/95-guides/03-res/Res-Ins-Guide.cfm")
CDI_CLAIM = ("California Department of Insurance – Residential Property Claims Guide", "https://www.insurance.ca.gov/01-consumers/105-type/95-guides/03-res/res-prop-claim.cfm")
CSLB = ("Contractors State License Board – C-36 Plumbing Contractor", "https://www.cslb.ca.gov/about_us/library/licensing_classifications/Licensing_Classifications_Detail.aspx?Class=C-36")
TOH_COST = ("This Old House – Slab Leak Repair Cost", "https://www.thisoldhouse.com/foundations/slab-leak-repair-cost")
ALLSTATE = ("Allstate – Does homeowners insurance cover slab leaks?", "https://www.allstate.com/resources/home-insurance/slab-leaks")
EPA_MOLD = ("U.S. EPA – Mold Cleanup in Your Home", "https://www.epa.gov/mold/mold-cleanup-your-home")

SLAB = ("Concrete slab", "https://en.wikipedia.org/wiki/Concrete_slab")
LEAKD = ("Leak detection", "https://en.wikipedia.org/wiki/Leak_detection")
PLUMB = ("Plumbing", "https://en.wikipedia.org/wiki/Plumbing")
BREA_W = ("Brea, California", "https://en.wikipedia.org/wiki/Brea,_California")
HOI = ("Home insurance", "https://en.wikipedia.org/wiki/Home_insurance")
PEX = ("Cross-linked polyethylene", "https://en.wikipedia.org/wiki/Cross-linked_polyethylene")
WH = ("Water heating", "https://en.wikipedia.org/wiki/Water_heating")
THERMO = ("Thermography", "https://en.wikipedia.org/wiki/Thermography")

CHK = lambda items: '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

POSTS_A = [
# ===================================================================== 1. WHAT IS A SLAB LEAK
dict(
 slug="what-is-a-slab-leak", category="Slab leaks", crumb="What Is a Slab Leak?",
 title="What Is a Slab Leak? Signs, Causes and What to Do",
 desc="What is a slab leak? Learn the signs, causes and first steps when a water line leaks under your concrete floor, with tips for Brea homes.",
 h1="What Is a Slab Leak? Signs, Causes and What to Do Next",
 alt="What is a slab leak guide graphic for Brea homeowners",
 short=("A slab leak is a leak in a water line that runs under or inside a home's concrete slab foundation. "
        "The most common signs are a warm or damp spot on the floor, a water meter that moves when nothing is running, the sound of running water and a higher water bill. "
        "It will not fix itself, so the next step is to confirm it with a meter test and professional leak detection."),
 opening=("<p>Finding out you might have a leak under the floor is unsettling, because you cannot see it and you do not know how big it is. "
          "The good news is that most slab leaks can be confirmed and pinpointed without tearing up the house. "
          f'If you live in Brea or nearby, Brea Leak Pros can connect you with a local provider for <a href="/services/slab-leak-detection/">slab leak detection in Brea</a>. '
          "This guide explains what a slab leak is, how to recognize one, what causes it and what to do first.</p>"),
 sections=[
  ("What is a slab leak?", "<p>A slab leak is any leak in a pipe that sits below or inside a concrete slab. Many Southern California homes are built slab-on-grade, which means the house sits directly on concrete poured on the ground, with no basement or crawl space. Water supply lines often run under or through that slab to reach kitchens, bathrooms and laundry rooms.</p>"
   "<p>When one of those pipes develops a hole or a failed joint, water escapes into the soil or gravel under the floor. Because the slab hides it, the leak can run for weeks before anyone notices. The term usually refers to pressurized supply lines, but drain lines under the slab can leak too.</p>"),
  ("Slab leak signs: how do I know if I have a slab leak?", "<p>You usually know you have a slab leak from a combination of clues rather than one sign. Watch for these:</p>"
   + CHK(["<strong>A water meter that keeps moving</strong> when every faucet, toilet, appliance and sprinkler is off",
          "<strong>A warm spot on the floor</strong>, often from a leaking hot water line",
          "<strong>The sound of running water</strong> under the floor or inside walls when nothing is on",
          "<strong>A higher water bill</strong> with no change in how your household uses water",
          "<strong>Damp carpet, cupped wood flooring or loose tile</strong>",
          "<strong>New cracks</strong> in tile, flooring or along baseboards",
          "<strong>A musty or mildew smell</strong> near floors and baseboards",
          "<strong>Low water pressure</strong> at several fixtures at once",
          "<strong>A water heater that runs constantly</strong> even when nobody is using hot water"])
   + '<p>One sign alone can have other causes. Several together, especially a moving meter, point strongly to a leak. For hot water leaks in particular, see <a href="/blog/hot-water-slab-leak-signs/">hot water slab leak warning signs</a>.</p>'),
  ("What does a slab leak look like?", "<p>Often a slab leak does not look like anything at first. When it does show, it usually looks like a damp patch on carpet, a dark stain on wood flooring, swollen baseboards or water seeping where the floor meets a wall. Tile may sound hollow or crack. Outside, you may see a wet area along the foundation or a puddle that never dries.</p>"
   "<p>Water can travel along the pipe or through gravel before it surfaces, so the visible spot is not always above the leak. That is why testing comes before any cutting.</p>"),
  ("What causes a slab leak?", "<p>Most slab leaks come from wear on the pipe over time, sometimes combined with stress from the ground or the water itself.</p>"
   '<div class="tablewrap"><table><thead><tr><th scope="col">Cause</th><th scope="col">What happens</th><th scope="col">More likely in</th></tr></thead><tbody>'
   "<tr><td>Abrasion</td><td>Copper rubs against concrete, gravel or other pipes as it expands and contracts with hot water</td><td>Hot water lines</td></tr>"
   "<tr><td>Corrosion</td><td>Water chemistry and age wear the pipe wall thin from inside, causing pinhole leaks</td><td>Older copper and galvanized pipe</td></tr>"
   "<tr><td>High water pressure</td><td>Pressure above what the plumbing is designed for strains pipe walls and joints</td><td>Homes without a working pressure regulator</td></tr>"
   "<tr><td>Soil movement</td><td>Settling, expanding soil or ground shaking stresses pipes under the slab</td><td>Hillside lots and some clay soils</td></tr>"
   "<tr><td>Installation issues</td><td>Kinked, dented or poorly joined pipe fails years later</td><td>Any age of home</td></tr></tbody></table></div>"
   '<p>In Brea, many homes from the 1950s through the 1970s still have original copper under the slab, and the city\'s blended water supply is classified as hard. Hard water is only one factor among several, but age plus wear is the most common story. Read <a href="/blog/copper-pinhole-leaks-orange-county/">why copper pipes get pinhole leaks in Orange County</a> for more.</p>'),
  ("Slab leak vs. other hidden leaks", '<div class="tablewrap"><table><thead><tr><th scope="col">Leak type</th><th scope="col">Shows on the meter?</th><th scope="col">Typical clue</th></tr></thead><tbody>'
   "<tr><td>Slab leak (supply line)</td><td>Yes, all the time</td><td>Warm or damp floor, running sound, high bill</td></tr>"
   "<tr><td>Drain line under the slab</td><td>No</td><td>Damp floor or smell only after fixtures drain</td></tr>"
   "<tr><td>Leak inside a wall</td><td>Yes if it is a supply line</td><td>Stains, bubbling paint, soft drywall</td></tr>"
   "<tr><td>Service line in the yard</td><td>Yes, even with the house valve closed</td><td>Soggy or sunken spot outside</td></tr>"
   "<tr><td>Toilet or fixture leak</td><td>Yes</td><td>Tank refills by itself, drips</td></tr></tbody></table></div>"
   '<p>Telling these apart saves time and money. A meter that stops when you close the house valve points inside the home. A meter that keeps going points to the yard. For yard leaks, see <a href="/services/water-line-leak-repair/">water line leak repair</a>.</p>'),
  ("How to find a slab leak", "<p>You can confirm that a leak exists yourself, but finding its exact spot under concrete takes professional tools.</p>"
   "<ol class=\"steps\"><li><strong>Turn everything off.</strong> Shut off all faucets, toilets, the dishwasher, washer, ice maker and irrigation controller.</li>"
   "<li><strong>Check the meter.</strong> Look at the leak indicator, a small triangle or dial. If it moves, water is flowing somewhere.</li>"
   "<li><strong>Take two readings.</strong> Write down the meter reading, wait 15 to 30 minutes without using water and read it again.</li>"
   "<li><strong>Split the house from the yard.</strong> Close the main house shutoff. If the meter stops, the leak is inside the house, which includes the slab.</li>"
   "<li><strong>Test the hot side.</strong> Close the cold supply valve on top of the water heater. If the meter stops, the leak is likely on the hot side.</li></ol>"
   '<p>From there, a provider uses pressure and isolation tests, line locators, ground microphones, thermal imaging and sometimes tracer gas to mark the spot. See <a href="/blog/how-leak-detection-works/">how professional leak detection works</a> and the step-by-step <a href="/blog/how-to-check-water-meter-for-leak/">water meter leak check</a>.</p>'),
  ("How long does slab leak detection take?", "<p>Many homes take a few hours. The provider shuts off the water, runs pressure and isolation tests, traces the line and listens or scans to mark the spot. Larger homes, thick tile or stone, more than one leak, or the need for tracer gas can stretch that out. Plan to be without water for part of the visit, and clear furniture from the rooms along the likely pipe path so the floor can be reached.</p>"),
  ("Can you live in a house with a slab leak?", "<p>Usually yes, for a short time, as long as water is not spreading and there is no electrical risk. Some people close the main valve between uses, or close the water heater's cold supply if the leak is on the hot side. Living with a slab leak for weeks is a bad idea: it wastes water, keeps materials wet and can make the eventual repair bigger. If you see standing water near outlets or appliances, turn off power to that area at the breaker if you can do it safely, then call.</p>"),
  ("Is a slab leak an emergency?", "<p>A slab leak is urgent, but it is not always an emergency. If water is spreading across the floor or the meter is spinning fast, shut off the main valve and call right away. A slow leak still needs attention within days, not months. The longer water runs under the slab, the more it can wet flooring and walls and feed mold.</p>"
   "<p>The U.S. EPA notes that nine percent of homes have leaks wasting 50 gallons or more a day. A slab leak can easily be one of them.</p>"),
  ("What happens if you ignore a slab leak?", "<p>Ignoring a slab leak lets the damage grow. Over time, water under the floor can:</p>"
   + CHK(["Soak into carpet pads, wood subfloors and the bottom of drywall",
          "Feed mold in walls, cabinets and flooring",
          "Wash soil out from under the slab",
          "Raise water bills month after month, and gas or electric bills for hot water leaks",
          "Make an insurance claim harder, since many policies exclude long-running leaks"])
   + "<p>California's Department of Insurance advises homeowners to find and stop leaks at the source right away. Early detection usually means a smaller repair.</p>"),
  ("Slab leaks in Brea homes", "<p>Brea's housing ranges from 1920s cottages near Birch Street to homes built after 2000 in Olinda Ranch and Blackstone. Most slab leaks show up in the large middle group: tract homes from the 1950s through the 1980s with original copper under the floor. Hillside lots in the north and east of the city add soil movement to the list of causes.</p>"
   "<p>Two local facts help. First, the City of Brea says homeowners are responsible for leaks after the water meter and inside the house. Second, the City's FAQ says that if you cannot find a leak, you can call its Water Division to schedule free leak detection. That City check is a useful first step before calling a private provider.</p>"),
  ("Who should you call for a slab leak?", "<p>Call a leak detection provider or a plumbing contractor that does leak detection. Detection and repair are separate skills, and some companies do both. In California, repairs of $1,000 or more in labor and materials require a contractor licensed by the Contractors State License Board, and plumbing contractors hold the C-36 classification. If water has damaged floors or walls, a water damage company may also be needed for drying.</p>"),
  ("How is a slab leak fixed?", '<p>Once the leak is marked, the main options are a direct-access spot repair through a small opening in the floor, a reroute that runs new pipe through walls or the attic, epoxy lining inside the old pipe, or a partial or whole-house repipe. Each has trade-offs in cost, mess and how long it lasts. See <a href="/blog/slab-leak-repair-options/">slab leak repair options</a> and <a href="/services/slab-leak-repair/">slab leak repair in Brea</a>.</p>'),
 ],
 cta_after=1, cta_mid=("Meter moving with everything off?", "Call to reach a local slab leak detection provider in Brea."),
 prevention_title="How to prevent slab leaks",
 prevention=CHK(["Check house water pressure with a hose-bib gauge, and have a pressure regulating valve installed or replaced if it runs high",
                 "Do a meter test every few months with all water off",
                 "If you have one slab leak, ask about the condition of the rest of the copper",
                 "Fix dripping fixtures promptly so a running meter always means something",
                 "Consider a leak monitor that alerts you to constant flow"]),
 local=('Older slab homes in <a href="/locations/downtown-west-brea/">Downtown and West Brea</a> and 1970s–80s tracts in '
        '<a href="/locations/brea-hills-eagle-hills-country-hills/">Brea Hills, Eagle Hills and Country Hills</a> see many copper slab leaks. '
        'Homes of the same age in <a href="/locations/yorba-linda/">Yorba Linda</a> and <a href="/locations/placentia/">Placentia</a> do too.'),
 related=('Learn whether <a href="/blog/slab-leak-insurance-california/">homeowners insurance covers slab leaks in California</a> '
          'before you schedule a repair.'),
 call_when=CHK(["The meter moves with all water off and you cannot find a visible leak",
                "A floor area feels warm or the water heater runs constantly",
                "Flooring is damp, cupped or cracking",
                "You smell mildew along baseboards",
                "You need written findings for an insurance claim"]),
 final_cta="Think you have a slab leak in Brea?",
 faq_title="Slab leak questions",
 faqs=[("How long can a slab leak go undetected?", "Weeks or even months, especially on cold water lines that do not warm the floor. A monthly meter check is the easiest way to catch one early."),
       ("Can a slab leak damage my foundation?", "A long-running leak can wash out soil and wet the slab. Finding and fixing it early limits that risk. Major cracks or settling should be checked by a structural professional."),
       ("Are slab leaks common in older homes?", "They are more common in homes with decades-old copper under the slab. Many Brea homes built from the 1950s through the 1970s fall into that group."),
       ("Can I fix a slab leak myself?", "You can confirm a likely leak with a meter test. Locating and repairing a leak under concrete is licensed plumbing work for jobs of $1,000 or more in California."),
       ("Does a slab leak always mean breaking the floor?", "No. A reroute or epoxy lining avoids opening the slab. A direct-access repair needs a small opening over the leak.")],
 sources=[EPA, BREA, BREA_WQ, CSLB, ("This Old House – Signs of a Slab Leak", "https://www.thisoldhouse.com/foundations/signs-of-a-slab-leak")],
 about=SLAB, mentions=[LEAKD, PLUMB, BREA_W],
 related_cards=["hot-water-slab-leak-signs", "slab-leak-repair-options"],
),
# ===================================================================== 2. HOT WATER SLAB LEAK
dict(
 slug="hot-water-slab-leak-signs", category="Slab leaks", crumb="Hot Water Slab Leak Signs",
 title="Hot Water Slab Leak: 7 Signs and a 5-Minute Home Test",
 desc="Hot water slab leak signs: warm floors, a busy water heater and a running meter. Use a simple home test, then see what to do next.",
 h1="Hot Water Slab Leak: Warning Signs and a Simple Home Test",
 alt="Hot water slab leak warning signs guide graphic",
 short=("A hot water slab leak is a leak on the hot water line under your concrete floor. "
        "The telltale signs are a warm spot on the floor, a water heater that runs or refills when no one is using hot water, and higher water and gas or electric bills. "
        "Closing the cold supply valve on the water heater and watching the meter is a quick way to check."),
 opening=("<p>A warm patch of tile under bare feet is easy to brush off, but it is one of the clearest clues of a hidden hot water leak under the house. "
          f'Brea Leak Pros can connect you with a local provider for <a href="/services/slab-leak-detection/">slab leak detection in Brea</a> who can confirm it with thermal imaging and pressure tests. '
          "Here is how to recognize a hot water leak under the slab and test for one yourself.</p>"),
 sections=[
  ("Why hot water lines leak under the slab more often", "<p>Hot water lines are more likely to leak than cold ones. Every time hot water runs, copper pipe expands, then shrinks as it cools. Under the slab, that movement can rub the pipe against concrete, gravel or rebar until a small hole wears through. Hot water also speeds up some kinds of corrosion inside the pipe.</p>"
   "<p>Homes with a hot water recirculation pump keep hot water moving through the lines much of the day, which adds wear.</p>"),
  ("7 signs of a hot water leak under the slab", CHK([
     "<strong>A warm or hot spot on the floor</strong>, often in a hallway, kitchen or bathroom between the water heater and fixtures",
     "<strong>Your water heater runs or refills</strong> when nobody is using hot water",
     "<strong>Higher gas or electric bills</strong> because the heater keeps reheating water that leaks away",
     "<strong>A water meter that moves</strong> with every fixture off",
     "<strong>Hot water runs out sooner</strong> than it used to",
     "<strong>The sound of running water</strong> under the floor near hot water fixtures",
     "<strong>Damp or warm carpet, cupped wood or cracked tile</strong> over the hot line path"])
   + "<p>Pets sometimes find warm spots first and start lying on the same patch of floor.</p>"),
  ("How to check for a hot water slab leak at home", "<p>This test takes about five minutes and needs no tools, only working valves.</p>"
   "<ol class=\"steps\"><li><strong>Turn off all hot water use.</strong> Make sure no faucets, showers, the dishwasher or the washer are running.</li>"
   "<li><strong>Unplug any recirculation pump</strong> so it does not move water during the test.</li>"
   "<li><strong>Check the meter.</strong> Note whether the leak indicator is moving.</li>"
   "<li><strong>Close the cold water supply valve</strong> on the pipe entering the top of the water heater.</li>"
   "<li><strong>Watch the meter again.</strong> If it stops moving once the heater's supply is closed, the leak is likely on the hot side. If it keeps moving, the leak is on the cold side or elsewhere.</li></ol>"
   "<p>Some people also listen at the heater: with the cold supply closed for a couple of minutes, then reopened, a rush of water into the tank suggests hot water was leaking away. Feel the floor along the likely path from the heater to the bathrooms and kitchen.</p>"
   "<p>Gas water heaters have a flame and hot surfaces. If you are not comfortable working near the heater, leave the valve test to a professional.</p>"),
  ("How a hot water slab leak is pinpointed", '<p>Thermal imaging is especially useful for hot water leaks, because escaping hot water warms the slab above it. A provider scans the floor with an infrared camera, confirms the hot side with a pressure test, traces the line with a locator and listens with ground microphones to mark the spot. Tracer gas is used when the leak is small or hard to hear. See <a href="/blog/how-leak-detection-works/">how leak detection works</a>.</p>'),
  ("Repair options for hot water slab leaks", '<p>Hot water lines are often rerouted rather than repaired in place. The leaking line under the slab is capped and abandoned, and new pipe, often PEX, runs through walls or the attic to the same fixtures. That avoids breaking the floor and removes the hot line from the slab for good. A direct-access spot repair can make sense for a single leak in otherwise sound pipe. Compare the choices in <a href="/blog/slab-leak-repair-options/">slab leak repair options</a>.</p>'),
  ("Hot water slab leaks in Brea homes", "<p>Many Brea homes built from the 1960s through the 1980s are single-story slab homes with the water heater in the garage and hot water lines running under the floor to the kitchen and bathrooms. That layout makes the hallway between the garage and the bathrooms a common place to feel a warm spot. Those same homes often have attic space, which makes rerouting the hot side practical.</p>"
   "<p>If you are not sure whether you have a leak at all, the City of Brea says its Water Division offers free leak detection when you cannot find a leak, and homeowners are responsible for leaks after the meter.</p>"),
 ],
 cta_after=1, cta_mid=("Warm spot on the floor?", "Call to reach a local provider who can scan for a hot water slab leak."),
 prevention_title="How to lower the risk of hot water slab leaks",
 prevention=CHK(["Keep water heater temperature at a sensible setting rather than very hot",
                 "Check house water pressure and fix a failing pressure regulator",
                 "Ask whether a recirculation pump needs to run all day or can use a timer",
                 "After one hot water slab leak, consider rerouting the whole hot side",
                 "Watch the gas or electric bill for unexplained jumps"]),
 local=('Single-story slab homes in <a href="/locations/brea-hills-eagle-hills-country-hills/">Brea Hills and Eagle Hills</a> often suit attic reroutes of the hot side. '
        'Older homes in <a href="/locations/downtown-west-brea/">Downtown Brea</a> and <a href="/locations/fullerton/">Fullerton</a> see hot water slab leaks in original copper.'),
 related=('Start with <a href="/blog/what-is-a-slab-leak/">what a slab leak is and its common signs</a>, then check '
          '<a href="/blog/slab-leak-insurance-california/">whether insurance may help</a>.'),
 call_when=CHK(["The meter stops when you close the water heater's cold supply",
                "A warm spot on the floor does not go away",
                "Your water heater runs constantly",
                "Flooring near the hot line path is damp or cracking"]),
 final_cta="Hot water slab leak in Brea?",
 faq_title="Hot water slab leak questions",
 faqs=[("Is a warm spot on the floor always a slab leak?", "Not always. Radiant heat, sun through a window or ducts can warm floors. A warm spot plus a moving meter or a constantly running water heater is a strong sign of a leak."),
       ("Can I keep using hot water with a slab leak?", "You can for a short time, but it wastes water and energy and can spread damage. Some people close the heater's cold supply until a provider checks it."),
       ("Why is my gas bill higher?", "If hot water leaks away, the water heater keeps refilling and reheating. That uses more gas or electricity."),
       ("Is rerouting better for hot water leaks?", "Often, because hot lines leak more and a reroute takes the line out of the slab. The provider can compare it with a spot repair.")],
 sources=[EPA, BREA, CSLB, ("Legacy Plumbing – How to check for a hot water slab leak", "https://legacyplumbing.net/blog/how-to-check-for-a-hot-water-slab-leak-without-any-tools/")],
 about=SLAB, mentions=[WH, THERMO, LEAKD],
 related_cards=["what-is-a-slab-leak", "slab-leak-repair-options"],
),
# ===================================================================== 3. INSURANCE
dict(
 slug="slab-leak-insurance-california", category="Slab leaks", crumb="Slab Leak Insurance in California",
 title="Is a Slab Leak Covered by Insurance in California?",
 desc="Is a slab leak covered by insurance? See what California homeowners policies usually cover, what they exclude and what to document for a claim.",
 h1="Is a Slab Leak Covered by Insurance in California?",
 alt="Slab leak insurance in California guide graphic",
 short=("Sometimes. A slab leak is covered by insurance in California mainly when the damage is sudden and accidental, but most policies do not pay to fix the pipe itself, and many exclude damage from slow, ongoing leaks. "
        "The California Department of Insurance lists sudden and accidental water damage as generally covered, and seepage or leaks, wear and tear, and mold as generally not covered. Your policy wording decides."),
 opening=("<p>A slab leak raises two worries at once: the repair and the bill. Insurance can help in some cases, but the rules are narrower than many homeowners expect. "
          f'Before or alongside an insurance call, Brea Leak Pros can connect you with a local provider for <a href="/services/slab-leak-repair/">slab leak repair in Brea</a> who can give you the written findings an adjuster will ask for. '
          "Here is how California homeowners coverage usually treats slab leaks.</p>"),
 sections=[
  ("Is a slab leak covered by insurance?", "<p>Does homeowners insurance cover slab leaks? It depends on three things: what caused the leak, how long it ran and what your policy says. California's Department of Insurance explains that homeowners policies typically cover sudden and accidental water damage. The same guide lists water damage caused by seepage or leaks, wear and tear or maintenance, neglect and mold among the perils generally not covered.</p>"
   "<p>A slab leak can fall on either side of that line. A pipe that suddenly breaks and floods a room is treated differently from a pinhole that seeped under the floor for months.</p>"),
  ("What is usually covered and what is not", '<div class="tablewrap"><table><thead><tr><th scope="col">Part of the loss</th><th scope="col">Often covered?</th><th scope="col">Why</th></tr></thead><tbody>'
   "<tr><td>Sudden water damage to floors, walls and belongings</td><td>Often, if the policy covers sudden and accidental water damage</td><td>This is the core of most water coverage</td></tr>"
   "<tr><td>Tear-out and access to reach the pipe</td><td>Sometimes</td><td>Some policies help pay to open and restore the slab or floor when the loss is covered</td></tr>"
   "<tr><td>Repairing or replacing the pipe itself</td><td>Usually not</td><td>The failed pipe is often treated as wear and tear or maintenance</td></tr>"
   "<tr><td>Damage from a slow leak over weeks or months</td><td>Often not</td><td>Seepage and long-term leaks are a common exclusion</td></tr>"
   "<tr><td>Mold</td><td>Often limited or excluded</td><td>Mold is listed as generally not covered</td></tr>"
   "<tr><td>Foundation movement</td><td>Usually not</td><td>Earth movement is a common exclusion</td></tr></tbody></table></div>"
   "<p>Insurer explainers say the same thing in plain terms. Allstate, for example, notes that dwelling coverage probably won't pay to fix the plumbing itself, while it may help with resulting damage from a covered peril.</p>"),
  ("Is the pipe repair covered?", "<p>Usually not. Most policies pay for damage that a broken pipe causes, not for the broken pipe. Some insurers sell optional endorsements, such as service line coverage, that can change this. Check your declarations page for any water backup, service line or similar endorsement.</p>"),
  ("Does home warranty cover slab leaks?", "<p>Some home warranty plans cover slab leak repair up to a set limit, and many exclude it or cap it low. A home warranty is a service contract, not insurance, so its terms are separate from your homeowners policy. Read the plumbing section and the limits before you call.</p>"),
  ("What to do when you find a slab leak", "<ol class=\"steps\"><li><strong>Stop the water.</strong> Close the main shutoff if water is spreading. The Department of Insurance says homeowners should try to find and stop leaks at the source right away.</li>"
   "<li><strong>Document everything.</strong> Take photos and video of damage, meter readings and the marked leak spot.</li>"
   "<li><strong>Get written findings.</strong> Ask the leak detection provider for a written report of the location, cause and repair options.</li>"
   "<li><strong>Report the claim promptly.</strong> The Department of Insurance advises reporting any water damage claim to your agent or insurer right away.</li>"
   "<li><strong>Keep damaged items</strong> until the adjuster says you can discard them, and keep receipts for repairs and any extra living expenses.</li>"
   "<li><strong>Get line-by-line bids</strong> from licensed contractors for structural repairs.</li></ol>"),
  ("California rules that help you", '<p>California\'s Department of Insurance publishes a Residential Property Claims Guide and a homeowners insurance guide, and it takes consumer complaints if a claim stalls. Keep a log of every call and email with your insurer. If you hire a contractor, check the license on the Contractors State License Board website; plumbing contractors hold the C-36 classification. For costs, see <a href="/blog/slab-leak-repair-cost/">slab leak repair cost</a>.</p>'),
  ("A Brea angle on slab leak claims", "<p>Brea has many homes from the 1950s through the 1980s with original copper under the slab, which is the kind of aging pipe insurers often treat as wear and tear. That makes the documentation step more important. The City of Brea's Water Division offers free leak detection if you cannot find a leak, and a written private leak report adds the cause and location an adjuster wants. Keep both.</p>"),
 ],
 cta_after=1, cta_mid=("Need written findings for a claim?", "Call to reach a local slab leak provider who can document the leak."),
 prevention_title="How to protect your coverage before a leak happens",
 prevention=CHK(["Read your policy's water damage exclusions and endorsements now, not after a leak",
                 "Ask your agent about service line or water backup endorsements",
                 "Do a meter test every few months, since long-running leaks are often excluded",
                 "Fix small leaks promptly and keep repair receipts",
                 "Keep a home inventory with photos or video stored away from home"]),
 local=('Older copper in <a href="/locations/downtown-west-brea/">Downtown and West Brea</a> and <a href="/locations/la-habra/">La Habra</a> makes slab leaks more likely, so a policy review is worth doing. '
        'Owners in <a href="/locations/olinda-ranch-blackstone-la-floresta/">Olinda Ranch and Blackstone</a> should also check any builder warranty terms.'),
 related=('Read <a href="/blog/what-is-a-slab-leak/">what a slab leak is</a>, compare <a href="/blog/slab-leak-repair-options/">repair options</a> '
          'and learn how to <a href="/blog/how-to-check-water-meter-for-leak/">check your water meter for a leak</a>.'),
 call_when=CHK(["You need a written leak report for your insurer",
                "Water is spreading across floors",
                "The meter moves with everything off",
                "Your adjuster asks for the leak's location and cause"]),
 final_cta="Slab leak and an insurance claim in Brea?",
 faq_title="Slab leak insurance questions",
 faqs=[("Does insurance cover a slab leak if I did not know about it?", "Not always. Many policies exclude damage from leaks that ran for a long time, even if you did not see them. Report the leak as soon as you find it."),
       ("Will my premium go up after a slab leak claim?", "It can. Ask your agent how a claim may affect your rates before filing for small losses."),
       ("Who decides if a leak was sudden or gradual?", "Your insurer's adjuster, based on the evidence. Photos, meter readings and a written leak report help show what happened."),
       ("Can I get help if my claim is denied?", "You can ask for the denial in writing, talk to the claims manager, contact the California Department of Insurance, or consult an attorney."),
       ("Is mold from a slab leak covered?", "Mold is often limited or excluded. Report the leak and any mold to your adjuster right away.")],
 sources=[CDI_HO, CDI_CLAIM, ALLSTATE, BREA, CSLB],
 about=HOI, mentions=[SLAB, PLUMB],
 related_cards=["slab-leak-repair-cost", "what-is-a-slab-leak"],
),
# ===================================================================== 4. COST
dict(
 slug="slab-leak-repair-cost", category="Slab leaks", crumb="Slab Leak Repair Cost",
 title="Slab Leak Repair Cost: What Drives the Price in 2026",
 desc="Slab leak repair cost depends on the repair method, leak location and floor finishes. See the factors, a national average and how to compare bids.",
 h1="Slab Leak Repair Cost: What Drives the Price and How to Compare Bids",
 alt="Slab leak repair cost factors guide graphic",
 short=("Slab leak repair cost depends mostly on the repair method, where the leak is and what flooring sits on top. "
        "This Old House, citing HomeAdvisor estimates, puts the national average around $2,300, with many jobs between $630 and $4,400. "
        "Local prices in Brea vary, so a written estimate from a provider who has located the leak is the only reliable number."),
 opening=("<p>When you learn you have a leak under the floor, the next question is almost always what it will cost. The honest answer is that it depends, but the factors are predictable. "
          f'Brea Leak Pros can connect you with a local provider for <a href="/services/slab-leak-repair/">slab leak repair in Brea</a> who can locate the leak and give you a written estimate. '
          "This guide explains what drives the price, a credited national figure and how to compare bids fairly.</p>"),
 sections=[
  ("How much does slab leak repair cost?", "<p>No single price fits every slab leak. National cost guides give a starting point: This Old House reports an average of about $2,300, with a common range of $630 to $4,400 or more, based on HomeAdvisor pricing. Those are national figures, not Brea prices, and they do not tell you what any one job will cost.</p>"
   "<p>The cost of detection, the repair and floor restoration are often separate items. Comparing quotes means comparing all three.</p>"),
  ("What affects slab leak repair cost", '<div class="tablewrap"><table><thead><tr><th scope="col">Factor</th><th scope="col">Why it changes the price</th></tr></thead><tbody>'
   "<tr><td>Repair method</td><td>A spot repair, reroute, epoxy lining and repipe are very different jobs</td></tr>"
   "<tr><td>Leak location</td><td>Under a kitchen island, tub or stone floor takes more work to reach</td></tr>"
   "<tr><td>Floor finish</td><td>Matching tile, stone or hardwood can cost more than the plumbing</td></tr>"
   "<tr><td>Pipe material and age</td><td>Old copper or galvanized pipe may not hold a spot repair well</td></tr>"
   "<tr><td>Number of leaks</td><td>Some systems have more than one failure</td></tr>"
   "<tr><td>Reroute length</td><td>Longer runs mean more pipe and more wall or ceiling openings</td></tr>"
   "<tr><td>Permits and inspection</td><td>Some repairs, especially repipes, need a building permit</td></tr>"
   "<tr><td>Water damage</td><td>Drying and replacing wet materials is usually a separate cost</td></tr></tbody></table></div>"),
  ("Cost of each repair method, compared", '<p>The method is the biggest driver. In general terms:</p>'
   + CHK(["<strong>Direct-access spot repair</strong> is often the lowest plumbing cost for one leak in sound pipe, but adds concrete and flooring repair.",
          "<strong>Reroute</strong> avoids the slab but adds pipe, labor and drywall patching; it is often chosen for hot water lines.",
          "<strong>Epoxy pipe lining</strong> avoids most openings but needs pipe that is in fair shape and the right equipment.",
          "<strong>Repipe</strong> costs the most up front but replaces the whole system and stops repeat leaks."])
   + '<p>For a side-by-side look at each method, see <a href="/blog/slab-leak-repair-options/">slab leak repair options</a>.</p>'),
  ("How much does slab leak detection cost?", "<p>Detection is usually priced separately from the repair. The price depends on home size, flooring and whether tracer gas is needed. Ask whether the detection visit includes a written report, which you may need for insurance, and whether the fee is credited toward a repair.</p>"),
  ("How much does slab leak repair cost after detection?", "<p>Once the leak is marked, the repair price depends on the method chosen and the floor above it. A provider who has located the leak can usually give a firm written estimate, because the biggest unknown, where the leak is, has been settled. If the estimate is a range, ask what would push it to the high end, such as finding a second leak, extra concrete work or flooring that cannot be matched.</p>"),
  ("How long does slab leak repair take?", "<p>A spot repair or simple reroute is often done in a day. A repipe can take one to a few days, plus time for drywall and flooring. Concrete patches need time to cure before flooring goes back down.</p>"),
  ("How to compare slab leak repair bids", "<ol class=\"steps\"><li><strong>Confirm the leak location</strong> is the same on every bid.</li>"
   "<li><strong>Compare the method,</strong> not just the price. A cheap spot repair on worn pipe may lead to the next leak.</li>"
   "<li><strong>Check what is included:</strong> concrete, drywall, flooring, permits and cleanup.</li>"
   "<li><strong>Ask about the warranty</strong> on parts and labor.</li>"
   "<li><strong>Verify the license.</strong> California requires a CSLB-licensed contractor for jobs of $1,000 or more in labor and materials; plumbers hold the C-36 classification.</li></ol>"),
  ("Can insurance help with the cost?", '<p>Sometimes, for resulting water damage and access, but rarely for the pipe itself. See <a href="/blog/slab-leak-insurance-california/">is a slab leak covered by insurance in California</a>.</p>'),
  ("Costs people forget to budget for", CHK(["<strong>Floor restoration:</strong> tile, stone and hardwood often cost more than the plumbing",
          "<strong>Drywall and paint</strong> after a reroute or repipe",
          "<strong>Water damage drying</strong> and removal of wet materials",
          "<strong>Mold cleanup</strong> if water ran for a long time",
          "<strong>Permit and inspection fees</strong> for larger jobs",
          "<strong>Temporary housing or meals</strong> if the home is not usable for a few days",
          "<strong>Higher water and energy bills</strong> while the leak was running"])
   + "<p>Ask each provider which of these are included, which are excluded and who handles them.</p>"),
  ("Slab leak repair cost in Brea homes", "<p>Local factors shape the price. Many Brea homes from the 1950s through the 1980s have original copper, which can tip the decision toward a reroute or repipe instead of a spot repair. Single-story layouts with attic space make reroutes easier. Homes with large tile or stone floors in the hills often avoid opening the slab. Newer homes in Olinda Ranch and Blackstone may have PEX, where leaks are more often at fittings and can be cheaper to reach.</p>"
   '<p>Before paying for detection, try the free City of Brea Water Division leak check if you cannot find a leak, and do the <a href="/blog/how-to-check-water-meter-for-leak/">water meter leak check</a> yourself.</p>'),
  ("Is a slab leak worth fixing right away?", "<p>Yes. Waiting rarely saves money. A leak that runs longer wets more material, can spread mold and may fall outside insurance coverage for long-term leaks. The EPA notes that the average household's leaks can waste more than 9,300 gallons of water a year, and a slab leak can waste far more.</p>"),
 ],
 cta_after=1, cta_mid=("Want a written estimate?", "Call to reach a local slab leak repair provider in Brea."),
 prevention_title="How to keep slab leak costs down",
 prevention=CHK(["Find leaks early with regular meter checks; small leaks cost less to fix",
                 "Shut off water quickly to limit damage",
                 "Ask about a reroute when the leak sits under expensive flooring",
                 "If you have had more than one leak, price a repipe before paying for another spot repair",
                 "Save spare tiles or flooring from past installs for patching"]),
 local=('Homes with stone and tile floors in <a href="/locations/brea-hills-eagle-hills-country-hills/">Brea Hills and Eagle Hills</a> often choose reroutes to avoid flooring costs. '
        'Older homes in <a href="/locations/placentia/">Placentia</a> and <a href="/locations/downtown-west-brea/">Downtown Brea</a> may find a repipe costs less over time.'),
 related=('See <a href="/blog/what-is-a-slab-leak/">what a slab leak is and its signs</a> and '
          '<a href="/blog/how-leak-detection-works/">how professional leak detection works</a>.'),
 call_when=CHK(["You need a written estimate for a confirmed leak",
                "You want to compare spot repair, reroute and repipe",
                "Your insurer needs a repair scope",
                "You have had more than one slab leak"]),
 final_cta="Need a slab leak repair estimate in Brea?",
 faq_title="Slab leak cost questions",
 faqs=[("Is it cheaper to reroute or repair a slab leak?", "It depends on the floor and the pipe. A spot repair can cost less in plumbing but more in flooring. A reroute avoids the slab but adds pipe and wall patches."),
       ("Why do slab leak quotes vary so much?", "Providers may propose different methods, include different restoration, or have found the leak in different places. Compare like with like."),
       ("Does the price include fixing the floor?", "Not always. Ask whether concrete, flooring and drywall patching are included or separate."),
       ("Is repiping worth the cost?", "If you have had repeat leaks or the pipe is badly worn, repiping can cost less over time than several spot repairs.")],
 sources=[TOH_COST, CSLB, CDI_HO, EPA],
 about=SLAB, mentions=[PLUMB, PEX],
 related_cards=["slab-leak-repair-options", "slab-leak-insurance-california"],
),
# ===================================================================== 5. REPAIR OPTIONS
dict(
 slug="slab-leak-repair-options", category="Slab leaks", crumb="Slab Leak Repair Options",
 title="Slab Leak Repair Options: Reroute, Epoxy or Repipe?",
 desc="Compare slab leak repair options: direct-access spot repair, reroute, epoxy pipe lining and repipe, with pros, cons and when each makes sense.",
 h1="Slab Leak Repair Options: Spot Repair, Reroute, Epoxy Pipe Lining or Repipe",
 alt="Slab leak repair options comparison guide graphic",
 short=("There are four main slab leak repair options: a direct-access spot repair through the floor, a reroute that runs new pipe overhead, epoxy pipe lining inside the old pipe, and a partial or whole-house repipe. "
        "One leak in sound pipe often suits a spot repair or reroute. Repeat leaks or worn copper usually point to repiping."),
 opening=("<p>Once a slab leak is found, you face a real choice, and the cheapest option today is not always the best one over the next ten years. "
          f'If your pipes are aging, Brea Leak Pros can connect you with a local provider for <a href="/services/repiping/">repiping and pinhole leak repair in Brea</a> or any of the other repairs below. '
          "Here is how the four slab leak repair options compare.</p>"),
 sections=[
  ("The four slab leak repair options at a glance", '<div class="tablewrap"><table><thead><tr><th scope="col">Option</th><th scope="col">How it works</th><th scope="col">Best for</th><th scope="col">Trade-offs</th></tr></thead><tbody>'
   "<tr><td>Direct-access spot repair</td><td>Cut a small opening over the leak, replace the bad section, patch the slab</td><td>One leak in otherwise sound pipe</td><td>Concrete and flooring repair; does not fix other weak spots</td></tr>"
   "<tr><td>Reroute</td><td>Cap the leaking line and run new pipe through walls, ceiling or attic</td><td>Hot water lines, leaks under good flooring</td><td>Wall and ceiling patches; longer pipe runs</td></tr>"
   "<tr><td>Epoxy pipe lining</td><td>Dry and clean the pipe inside, then coat it with epoxy</td><td>Small leaks or pinholes in pipe in fair shape</td><td>Not for badly corroded or broken pipe; specialized equipment</td></tr>"
   "<tr><td>Repipe</td><td>Replace supply lines, usually with PEX or Type L copper, routed overhead</td><td>Repeat leaks, worn copper, old galvanized pipe</td><td>Largest project and upfront cost</td></tr></tbody></table></div>"),
  ("Slab leak reroute: when it makes sense", '<p>A reroute abandons the leaking pipe in the slab. Both ends are capped, and a new line runs to the same fixtures through the attic, walls or ceiling. It avoids breaking the floor, so it is popular when the leak sits under tile, stone or hardwood, or when it is a hot water line that is likely to leak again. PEX is common for reroutes because it is flexible and needs few fittings. In single-story homes, the attic is often the shortest route. See <a href="/blog/hot-water-slab-leak-signs/">hot water slab leak signs</a>.</p>'),
  ("What is epoxy pipe lining, and does it work?", "<p>Epoxy pipe lining repairs a pipe from the inside. The line is drained and dried with air, cleaned of scale with an abrasive, then coated with epoxy that cures into a barrier over the old pipe wall. It can seal small pinholes without opening floors or walls.</p>"
   "<p>It works best on pipe that is still structurally sound. Heavily corroded, cracked or broken pipe may not take a lining well. Ask the provider how the lined pipe will be pressure-tested and what the warranty covers.</p>"),
  ("How long does epoxy pipe lining last?", "<p>Lifespan claims vary by product and installer, and the condition of the original pipe matters. Ask for the manufacturer's stated lifespan and the installer's written warranty, and compare them with the warranty on a reroute or repipe.</p>"),
  ("How much does epoxy pipe lining cost?", '<p>Costs depend on the length and number of lines lined, access and the product used. It can avoid restoration costs that a spot repair or reroute adds. Get a written quote and compare it line by line with other methods; see <a href="/blog/slab-leak-repair-cost/">slab leak repair cost</a>.</p>'),
  ("Direct-access spot repair: pros and cons", "<p>A spot repair is the most targeted fix. The provider opens a small section of slab, often around two feet square, replaces the bad section and pressure-tests the line. It is a good fit when the leak is one pinhole or a failed joint in healthy pipe and the floor is easy to patch. It does nothing for the rest of the pipe, so if the copper is worn, another leak may follow.</p>"),
  ("When to choose a repipe instead", '<p>If you have had two or more slab leaks, or the removed pipe shows pitting and thin walls, the system is telling you something. A repipe replaces the supply lines and usually routes them overhead, ending the cycle of slab leaks. Read <a href="/blog/copper-pinhole-leaks-orange-county/">why copper gets pinhole leaks</a>.</p>'),
  ("Which option fits your home?", '<div class="tablewrap"><table><thead><tr><th scope="col">Your situation</th><th scope="col">Often the best fit</th></tr></thead><tbody>'
   "<tr><td>First leak, newer pipe, easy-to-patch floor</td><td>Direct-access spot repair</td></tr>"
   "<tr><td>Hot water line leak, single-story home with attic</td><td>Reroute</td></tr>"
   "<tr><td>Leak under tile, stone or hardwood</td><td>Reroute or epoxy lining</td></tr>"
   "<tr><td>Small pinholes in pipe that is otherwise sound</td><td>Epoxy lining or spot repair</td></tr>"
   "<tr><td>Second or third slab leak</td><td>Repipe</td></tr>"
   "<tr><td>Old galvanized pipe</td><td>Repipe</td></tr></tbody></table></div>"
   "<p>These are general patterns. The provider's findings on your pipe's condition should decide.</p>"),
  ("Permits, inspections and licensing", "<p>Larger reroutes and repipes commonly need a building permit and an inspection before walls are closed. Ask whether your job needs one and who will pull it. In California, plumbing work of $1,000 or more in labor and materials requires a contractor licensed by the Contractors State License Board, usually under the C-36 Plumbing classification. You can confirm a license on the CSLB website in a minute.</p>"),
  ("Questions to ask before you choose", CHK(["Where exactly is the leak, and how was it confirmed?",
                                               "What is the condition of the rest of the pipe?",
                                               "Which options do you recommend, and why not the others?",
                                               "What openings, patching and permits does each option need?",
                                               "What warranty comes with each option?",
                                               "What is your CSLB license number?"])),
 ],
 cta_after=0, cta_mid=("Weighing a reroute or repipe?", "Call to reach a local provider who can compare options for your home."),
 prevention_title="How to avoid repeat slab leaks after a repair",
 prevention=CHK(["Keep house pressure in a healthy range with a working pressure regulator",
                 "Reroute the whole hot side if one hot water line has already failed",
                 "Ask for the condition of any pipe removed during a repair",
                 "Do a meter test a month after the repair, then every few months",
                 "Budget for a repipe if the copper is clearly worn"]),
 local=('Many 1960s–80s homes in <a href="/locations/brea-hills-eagle-hills-country-hills/">Brea Hills and Eagle Hills</a> and <a href="/locations/yorba-linda/">Yorba Linda</a> suit attic reroutes. '
        'Older homes in <a href="/locations/downtown-west-brea/">Downtown Brea</a> and <a href="/locations/la-habra/">La Habra</a> are often repipe candidates.'),
 related=('Check <a href="/blog/slab-leak-repair-cost/">what drives slab leak repair cost</a> and '
          '<a href="/blog/slab-leak-insurance-california/">whether insurance may cover part of it</a>.'),
 call_when=CHK(["You need to choose between a spot repair, reroute, lining and repipe",
                "You have had more than one slab leak",
                "The leak is under tile, stone or hardwood",
                "You want written options to compare"]),
 final_cta="Choosing a slab leak repair in Brea?",
 faq_title="Slab leak repair option questions",
 faqs=[("Is epoxy pipe lining safe for drinking water?", "Products made for potable water are designed for that use. Ask the provider which product is used and whether it meets drinking water standards such as NSF/ANSI 61."),
       ("Which slab leak repair lasts longest?", "A repipe replaces the system, so it usually lasts longest. A reroute removes one line from the slab for good. A spot repair fixes only one spot."),
       ("Can a slab leak be fixed without breaking the floor?", "Yes. A reroute or epoxy lining avoids opening the slab."),
       ("Do I need a permit for a reroute or repipe?", "Larger reroutes and repipes commonly need a permit and inspection. The contractor should pull it.")],
 sources=[CSLB, EPA, BREA, TOH_COST, ("Horizon Services – Slab leak repair options", "https://horizonservice.net/slab-leak-repair-options-which-one-is-right-for-you/")],
 about=PLUMB, mentions=[SLAB, PEX],
 related_cards=["slab-leak-repair-cost", "hot-water-slab-leak-signs"],
),
]
