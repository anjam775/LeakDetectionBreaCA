"""Build 4C: blog posts 6–10."""
from posts_a import EPA, BREA, CSLB, CHK, LEAKD, PLUMB, BREA_W, THERMO, PEX

BREA_TIPS = ("City of Brea – Water Conservation Tips for Your Home", "https://cityofbrea.gov/328/Water-Conservation-Tips-For-Your-Home")
FULL = ("City of Fullerton – Leak Detection", "https://cityoffullerton.com/government/departments/public-works/water-system/conservation/leak-detection")
SAWS = ("San Antonio Water System – Reading your water meter to identify leaks", "https://www.saws.org/connecth2o/reading-water-meter-to-help-identify-leaks/")
OATEY = ("Oatey – How do plumbers find leaks?", "https://www.oatey.com/faqs-blog-videos-case-studies/blog/how-do-plumbers-find-leaks-professional-guide")
SCINEWS = ("Science News – Holey copper pipes (Virginia Tech research)", "https://www.sciencenews.org/blog/science-the-public/holey-copper-pipes")
VT = ("Virginia Tech – Influences of water chemistry and flow on copper corrosion (thesis)", "https://vtechworks.lib.vt.edu/bitstream/handle/10919/34388/Custalow_Thesis_2.pdf")
LATHAM = ("Latham Pool – Is it evaporation or a leak?", "https://www.lathampool.com/blog/maintain/help-my-pool-is-leaking-or-is-it/")
AHS = ("American Home Shield – How to detect leaks in your in-ground sprinkler system", "https://www.ahs.com/home-matters/repair-maintenance/how-to-detect-leaks-in-your-in-ground-sprinkler-system/")
WS_CTRL = ("U.S. EPA WaterSense – Irrigation Controllers", "https://www.epa.gov/watersense/irrigation-controllers")
DIG = ("DigAlert – Call 811 Before You Dig", "https://www.digalert.org/")

METER = ("Water metering", "https://en.wikipedia.org/wiki/Water_metering")
COPPER = ("Copper tubing", "https://en.wikipedia.org/wiki/Copper_tubing")
PITTING = ("Pitting corrosion", "https://en.wikipedia.org/wiki/Pitting_corrosion")
POOL = ("Swimming pool", "https://en.wikipedia.org/wiki/Swimming_pool")
EVAP = ("Evaporation", "https://en.wikipedia.org/wiki/Evaporation")
SPRINK = ("Irrigation sprinkler", "https://en.wikipedia.org/wiki/Irrigation_sprinkler")
DRIP = ("Drip irrigation", "https://en.wikipedia.org/wiki/Drip_irrigation")

POSTS_B = [
# ===================================================================== 6. HOW DOES LEAK DETECTION WORK
dict(
 slug="how-does-leak-detection-work", category="Finding hidden leaks", crumb="How Leak Detection Works",
 title="How Does Leak Detection Work? Tools and Steps Explained",
 desc="How does leak detection work? See how pros use pressure tests, acoustic listening, thermal imaging and tracer gas to find hidden leaks.",
 h1="How Does Leak Detection Work? The Tools and Steps Pros Use",
 alt="How does leak detection work tools guide graphic",
 short=("How does leak detection work? It proves a leak exists, narrows it to one line, then pinpoints the spot. "
        "Pros start with the water meter and a pressure test, isolate hot, cold and branch lines, trace the pipe path, and then use acoustic listening, thermal imaging, moisture meters or tracer gas to mark the leak before anything is opened."),
 opening=("<p>When a leak is hidden under a floor or inside a wall, the worst thing anyone can do is start cutting and hope. Professional leak detection exists to avoid exactly that. "
          f'If you are in Brea or nearby, Brea Leak Pros can connect you with a local provider for <a href="/services/hidden-water-leak-detection/">hidden water leak detection in Brea</a>. '
          "Here is how the process works, step by step, and what each tool can and cannot do.</p>"),
 sections=[
  ("How does leak detection work, step by step?", "<ol class=\"steps\">"
   "<li><strong>Confirm the leak.</strong> With every fixture off, the provider checks the water meter. A moving leak indicator means water is escaping somewhere on the supply side.</li>"
   "<li><strong>Split the system.</strong> Closing the main house valve shows whether the leak is in the house or on the service line in the yard.</li>"
   "<li><strong>Pressure-test and isolate.</strong> Lines are closed off and pressurized one at a time to see which one loses pressure: hot, cold, a branch or the irrigation side.</li>"
   "<li><strong>Trace the pipe.</strong> An electronic line locator maps where the failing line runs under the slab or through the yard.</li>"
   "<li><strong>Pinpoint.</strong> Acoustic equipment, thermal imaging, moisture meters or tracer gas narrow the leak down to a small area.</li>"
   "<li><strong>Mark and report.</strong> The spot is marked, and you get findings and repair options.</li></ol>"
   "<p>Drain leaks follow a different path, because drains are not under pressure. They are found with water tests and cameras instead of the meter.</p>"),
  ("Acoustic leak detection", "<p>Acoustic leak detection listens for the sound water makes as it escapes a pressurized pipe. A provider moves a ground microphone or listening rod along the pipe path and listens through headphones, often with a display that shows sound levels. The loudest point is usually closest to the leak.</p>"
   "<p>It works well on slab leaks and buried water lines. It is harder with thick flooring, background noise from appliances or traffic, and very small leaks. Some systems use two sensors and compare when the sound reaches each one to estimate the position along a pipe.</p>"),
  ("Thermal imaging leak detection", "<p>Thermal imaging uses an infrared camera to show surface temperatures. A camera does not see water, but it sees temperature patterns water creates. Hot water leaking under a slab warms the floor above it. Wet drywall usually reads cooler than dry areas as water evaporates.</p>"
   "<p>Thermal imaging is fast and does not touch anything, which makes it a good first scan. It works best on hot water leaks and on walls and ceilings. Cold water leaks under thick concrete can be hard to see, so results are confirmed with other tools.</p>"),
  ("Tracer gas leak detection", "<p>Tracer gas detection is used when a leak is too small or too quiet to hear. The line is drained, then filled with a safe mix, usually about 95 percent nitrogen and 5 percent hydrogen. Hydrogen molecules are tiny and move up through soil, concrete and flooring. A sensitive detector swept over the pipe path finds where the gas comes out.</p>"
   "<p>It takes more setup than acoustic listening, but it can find pinholes under tile or stone that other tools miss.</p>"),
  ("Pressure and isolation testing", "<p>Pressure testing is the backbone of leak detection. A gauge on a closed line shows whether it holds pressure. If pressure drops, the line leaks. By testing hot and cold sides, branches and the irrigation side separately, the provider can say which line is failing before looking for the exact spot.</p>"
   "<p>Testing is also how a repair is checked afterward. A good provider pressure-tests the repaired line before closing up.</p>"),
  ("Moisture meters and line locators", '<p>Moisture meters measure how wet drywall, wood and concrete are. Pin meters use two probes; pinless meters scan the surface. They map how far water has spread, which guides both the search and drying afterward.</p>'
   '<p>Electronic line locators trace the path of metal pipe, or plastic pipe with a tracer wire or a small transmitter. Knowing exactly where a pipe runs keeps the search and any opening small. For buried lines, see <a href="/services/water-line-leak-repair/">water line leak repair</a>.</p>'),
  ("Cameras and borescopes", "<p>Two kinds of cameras help. A borescope is a small camera on a flexible tube that goes through a tiny hole in drywall to look inside a wall or ceiling. A sewer camera on a push cable goes through a cleanout to inspect drain and sewer lines from the inside, with a transmitter that shows its location above ground.</p>"),
  ("How do plumbers find leaks in walls?", '<p>For walls and ceilings, providers start with the timing of the leak. If the meter moves with everything off, it is a supply leak, and moisture meters and thermal imaging narrow it down. If the leak shows only when a fixture runs, it is a drain, shower or fixture leak, and fixtures are tested one at a time. A small borescope hole can confirm the source before a larger opening. Read more in <a href="/services/hidden-water-leak-detection/">hidden water leak detection</a>.</p>'),
  ("Which tool works best for each leak?", '<div class="tablewrap"><table><thead><tr><th scope="col">Leak</th><th scope="col">Main tools</th></tr></thead><tbody>'
   "<tr><td>Hot water slab leak</td><td>Pressure test, thermal imaging, acoustic</td></tr>"
   "<tr><td>Cold water slab leak</td><td>Pressure test, acoustic, tracer gas</td></tr>"
   "<tr><td>Leak inside a wall</td><td>Moisture meter, thermal imaging, borescope</td></tr>"
   "<tr><td>Buried service line</td><td>Line locator, acoustic</td></tr>"
   "<tr><td>Irrigation mainline</td><td>Meter test, pressure test, acoustic</td></tr>"
   "<tr><td>Pool line</td><td>Pressure test, dye, acoustic</td></tr>"
   "<tr><td>Drain or sewer line</td><td>Water test, sewer camera</td></tr></tbody></table></div>"),
  ("How are drain and sewer leaks found?", "<p>Drains are not under pressure, so a drain leak does not move the water meter. Instead, providers use water tests and cameras. For a drain line under the slab, a hydrostatic test plugs the line and fills it with water; if the level falls, the drain is leaking. A sewer camera then shows the crack, offset joint or root intrusion. On some systems, smoke testing pushes harmless smoke into the drain-waste-vent lines to show where it escapes, which is also how utilities look for inflow into sanitary sewers.</p>"
   '<p>Because drain leaks only happen when fixtures drain, the clue is timing: damp spots or smells that show up after showers, laundry or dishwashing. See <a href="/services/sewer-line-leak-detection/">sewer line leak detection</a>.</p>'),
  ("How long does leak detection take?", "<p>A straightforward search in a typical home often takes a few hours. Time goes up with home size, the number of lines to isolate, thick tile or stone, background noise, more than one leak, or the need to drain a line for tracer gas. Plan to have water off for part of the visit, and clear furniture from rooms along the likely pipe path so the floor can be reached.</p>"),
  ("What should a leak detection report include?", CHK(["The meter and pressure test results, including which lines passed and failed",
            "The tools used to pinpoint the leak and what each showed",
            "The marked location, with photos and a sketch or measurements",
            "The suspected cause, such as a pinhole, a failed fitting or a damaged line",
            "Moisture readings showing how far water has spread",
            "Repair options, such as a spot repair, reroute, lining or repipe"])
   + '<p>A clear report helps you compare repair estimates and gives an insurer the facts it will ask for. Read <a href="/blog/slab-leak-insurance-california/">slab leak insurance in California</a>.</p>'),
  ("DIY leak detectors vs. professional equipment", "<p>Battery-powered water alarms placed under sinks, behind toilets and near the water heater sound when they get wet. Smart leak monitors watch flow at the main line and can alert your phone or shut off water automatically. These are useful for catching new leaks early. They cannot locate a leak under a slab or inside a wall. Professional detection adds pressure isolation, ground microphones, thermal cameras and tracer gas, plus the experience to read the results.</p>"),
  ("What affects the cost of leak detection?", '<p>Detection is usually priced separately from the repair. The main factors are home size and layout, the number of lines to test, floor finishes, whether tracer gas or camera work is needed, and whether you want a written report. Ask what the visit includes before it starts. For repair pricing, see <a href="/blog/slab-leak-repair-cost/">slab leak repair cost</a>.</p>'),
  ("How to prepare for a leak detection visit", CHK(["Do the meter test first and note the results, including whether the meter stops with the house valve closed",
            "Note when the problem shows up: all the time, only after showers, only when sprinklers run",
            "Clear access to the water heater, the main shutoff, the meter box and any cleanouts",
            "Move rugs and furniture off floors along the likely pipe path",
            "Turn off the irrigation controller and pool autofill",
            "Gather recent water bills and photos of any stains or damage"])
   + "<p>Good notes shorten the search, because the provider can skip tests that your observations already rule out.</p>"),
  ("Leak detection in condos and townhomes", "<p>Attached homes add a twist: the water you see may come from a neighbor's unit or a shared line. Providers test your own fixtures and lines first, then work with the HOA if the source looks like a common pipe or another unit. Thermal imaging and moisture mapping across a ceiling help show which direction water is coming from. Written findings matter here, because they decide which unit, which owner or the HOA handles the repair.</p>"),
  ("Leak detection in Brea homes", '<p>Brea\'s housing mix shapes which tools come out first. In 1950s through 1980s slab homes with copper, hot water slab leaks are common, so thermal imaging and acoustic listening lead. In newer homes with PEX in Olinda Ranch and Blackstone, leaks are more often at fittings or in irrigation, so moisture mapping and zone tests matter more. On hillside lots, long service lines call for line tracing. And before any private visit, the City of Brea says its Water Division offers free leak detection if you cannot find a leak.</p>'),
 ],
 cta_after=0, cta_mid=("Want the leak found without guesswork?", "Call to reach a local leak detection provider in Brea."),
 prevention_title="How to catch leaks early",
 prevention=CHK(["Read your water meter monthly with everything off",
                 "Install a leak monitor that alerts you to constant flow",
                 "Check under sinks, behind toilets and around the water heater every few months",
                 "Replace braided supply lines and washing machine hoses on a schedule",
                 "Keep house water pressure in a healthy range"]),
 local=('Older slab homes in <a href="/locations/downtown-west-brea/">Downtown and West Brea</a>, newer homes in <a href="/locations/olinda-ranch-blackstone-la-floresta/">Olinda Ranch and Blackstone</a> '
        'and hillside lots in <a href="/locations/carbon-canyon-olinda-village/">Carbon Canyon</a> each need a different mix of tools.'),
 related=('Start with <a href="/blog/what-is-a-slab-leak/">what a slab leak is</a>, run the '
          '<a href="/blog/how-to-check-water-meter-for-leak/">water meter leak check</a> and learn <a href="/blog/hot-water-slab-leak-signs/">the signs of a hot water slab leak</a>.'),
 call_when=CHK(["The meter moves with all water off",
                "A stain, soft wall or warm floor keeps growing",
                "You cannot tell whether a leak is in a supply or drain line",
                "You need written findings for an insurance claim"]),
 final_cta="Hidden leak in Brea?",
 faq_title="Leak detection questions",
 faqs=[("Is leak detection accurate?", "With several tools combined and cross-checked, providers can usually mark a leak closely enough for a small, targeted opening. Accuracy drops with thick flooring, noise or multiple leaks."),
       ("Does leak detection damage my home?", "No. Testing uses gauges, sensors and cameras. Openings are made only for the repair, after the leak is marked."),
       ("Is tracer gas safe?", "The usual mix is mostly nitrogen with a small amount of hydrogen, used at low concentration inside a drained line. Ask the provider about the gas and the process."),
       ("Can thermal imaging find cold water leaks?", "Sometimes, through cooling from evaporation, but it is most reliable on hot water lines. Cold leaks are usually confirmed with acoustic or tracer gas tests."),
       ("Can a leak be found without breaking walls or floors?", "Usually the leak can be narrowed to a small area first with meters, pressure tests, acoustic listening, thermal imaging or tracer gas. A small opening is often still needed to repair it, but exploratory demolition should not be. If a provider wants to open a large area before testing, ask how they confirmed the location.")],
 sources=[BREA, EPA, OATEY, CSLB, ("City of Fullerton – Leak Detection", "https://cityoffullerton.com/government/departments/public-works/water-system/conservation/leak-detection")],
 about=LEAKD, mentions=[THERMO, PLUMB, BREA_W],
 related_cards=["how-to-check-water-meter-for-leak", "what-is-a-slab-leak"],
),
# ===================================================================== 7. WATER METER CHECK
dict(
 slug="how-to-check-water-meter-for-leak", category="Finding hidden leaks", crumb="Check Your Water Meter for a Leak",
 title="How to Check Your Water Meter for a Leak in 15 Minutes",
 desc="How to check your water meter for a leak: find the meter, read the leak indicator, take two readings and split the house from the yard.",
 h1="How to Check Your Water Meter for a Leak, Step by Step",
 alt="How to check water meter for leak step-by-step guide graphic",
 short=("To check your water meter for a leak, turn off every faucet, toilet, appliance and sprinkler, then watch the meter's leak indicator. "
        "If it moves, or if the reading changes after 15 to 30 minutes with no water use, you likely have a leak. "
        "Closing the main house valve then shows whether the leak is inside the house or in the yard."),
 opening=("<p>A water meter is the simplest leak detector most homes already have. A few minutes with it can tell you whether you have a leak, and roughly where. "
          f'If the test points to a hidden leak, Brea Leak Pros can connect you with a local provider for <a href="/services/water-bill-leak-detection/">high water bill leak detection in Brea</a>. '
          "Here is how to run the check yourself.</p>"),
 sections=[
  ("How to check your water meter for a leak", "<ol class=\"steps\">"
   "<li><strong>Turn off all water.</strong> Inside and outside: faucets, showers, toilets, dishwasher, washer, ice maker, water softener, pool autofill and the irrigation controller.</li>"
   "<li><strong>Find the meter.</strong> In Brea, it is usually in a box in the parkway near the curb in front of the property. Lift the lid with a tool and gloves.</li>"
   "<li><strong>Look at the leak indicator.</strong> Most meters have a small triangle, star or dial that spins when any water flows. Digital meters may show a flow rate or a leak icon.</li>"
   "<li><strong>Take a reading.</strong> Write down the full number on the register or take a photo.</li>"
   "<li><strong>Wait.</strong> Use no water for 15 to 30 minutes, or longer for small leaks, then read it again.</li>"
   "<li><strong>Compare.</strong> Any change, or any movement of the indicator, means water is going somewhere.</li></ol>"
   "<p>For a slow leak, an overnight test is more sensitive. The City of Brea suggests reading the meter at night after water use ends and again the next morning before anyone uses water. A difference means a leak inside or outside the home.</p>"),
  ("What is a water meter leak indicator?", "<p>The leak indicator is a small part of the meter face that moves with even a tiny flow, well before the main number changes. On many mechanical meters it is a red or black triangle or star. On electronic meters, it may be a flow-rate screen. San Antonio Water System, for example, tells customers to check that the flow-rate screen reads all zeros with no water in use. If the indicator moves with everything off, water is leaking on your side of the meter.</p>"),
  ("Is the leak in the house or the yard?", "<p>Once you know there is a leak, split the system:</p>"
   + CHK(["<strong>Close the main house shutoff</strong>, usually where the water line enters the house or near the front hose bib.",
          "<strong>Watch the meter again.</strong> If it stops, the leak is inside the house: a fixture, the water heater, a wall or the slab.",
          "<strong>If it keeps moving,</strong> the leak is between the meter and the house, or in irrigation that branches off before the house valve."])
   + '<p>The City of Fullerton gives the same advice for its customers: if the flow indicator still moves with the house valve closed, the leak is likely in the line between the meter and the home. See <a href="/services/water-line-leak-repair/">water line leak repair</a>.</p>'),
  ("Check the usual suspects inside", CHK(["<strong>Toilets.</strong> The City of Brea calls toilets the most common source of leaks in the home. Put food coloring in the tank; if color shows in the bowl without flushing, the flapper is leaking.",
                                           "<strong>Faucets and showerheads.</strong> Look for drips; the EPA says a faucet dripping once a second can waste more than 3,000 gallons a year.",
                                           "<strong>Water heater.</strong> Check the base, the relief valve discharge pipe and the fittings.",
                                           "<strong>Water softener.</strong> Make sure it is not cycling constantly.",
                                           "<strong>Ice maker and washer lines.</strong> Look behind the refrigerator and washer."])
   + '<p>If none of these explains the movement, the leak may be under the slab. See <a href="/blog/what-is-a-slab-leak/">what a slab leak is</a>.</p>'),
  ("Check the yard and irrigation", '<p>Irrigation is a common hidden leak. Turn the controller back on and run each zone, looking for geysers, pooling or soggy strips. Watch for water trickling from low heads after a zone stops. The EPA says an irrigation leak about as thick as a dime can waste about 6,300 gallons a month. See <a href="/blog/sprinkler-line-leak/">how to find a sprinkler line leak</a>.</p>'),
  ("How much water use is normal?", "<p>The EPA offers a quick benchmark: if a family of four uses more than 12,000 gallons a month in winter, there could be serious leaks. Compare your bill for January or February with that figure and with the same months in past years. Summer bills are naturally higher in Brea because of irrigation.</p>"),
  ("Safety tips at the meter box", CHK(["Use a meter key or screwdriver to lift the lid, not your fingers",
                                       "Wear gloves; spiders and insects often live in meter boxes",
                                       "Do not turn the City's meter valve; it belongs to the water utility",
                                       "If the box or meter is damaged, report it to the City of Brea"])),
  ("A Brea note on who fixes what", "<p>The City of Brea says homeowners are responsible for all leaks after the water meter and inside the house. Public Works can help shut off water at the meter for repairs, and the City says to call its Water Division to schedule free leak detection if you cannot find the leak. Leaks on the street side of the meter belong to the City.</p>"),
 ],
 cta_after=2, cta_mid=("Meter still moving after the checks?", "Call to reach a local provider who can trace the leak."),
 prevention_title="Make the meter check a habit",
 prevention=CHK(["Read the meter on the first of each month with all water off",
                 "Dye-test toilets twice a year",
                 "Check the irrigation controller after power outages",
                 "Note your winter usage each year as a baseline",
                 "Fix small drips quickly so a moving meter always means something"]),
 local=('Large irrigated yards in <a href="/locations/olinda-ranch-blackstone-la-floresta/">Olinda Ranch and La Floresta</a> often trace a moving meter to sprinklers. '
        'Older homes in <a href="/locations/downtown-west-brea/">Downtown Brea</a> and <a href="/locations/fullerton/">Fullerton</a> more often trace it to slab or service line leaks.'),
 related=('Learn <a href="/blog/how-does-leak-detection-work/">how professional leak detection works</a> and whether '
          '<a href="/blog/slab-leak-insurance-california/">insurance may cover a slab leak</a>.'),
 call_when=CHK(["The meter moves with everything off and you cannot find the cause",
                "The meter keeps moving with the house valve closed",
                "You suspect a slab or underground leak",
                "Your bill keeps rising after you fixed toilets and faucets"]),
 final_cta="Meter test points to a hidden leak in Brea?",
 faq_title="Water meter leak check questions",
 faqs=[("How long should I watch the meter?", "Watch the leak indicator for a few minutes, then compare readings after 15 to 30 minutes. For small leaks, an overnight test works best."),
       ("Can every leak be found with the meter?", "Supply leaks show on the meter. Drain leaks do not, because drains are not under pressure."),
       ("Why does my meter move a little and then stop?", "An appliance such as an ice maker, softener or toilet refilling may be drawing water. Check that everything is truly off and test again."),
       ("Where is my water meter in Brea?", "Usually in a box in the parkway near the curb in front of the property."),
       ("What if I cannot open the meter box?", "Contact the City of Brea Water Division. You can also call a leak detection provider.")],
 sources=[BREA, BREA_TIPS, EPA, FULL, SAWS],
 about=METER, mentions=[LEAKD, BREA_W],
 related_cards=["how-does-leak-detection-work", "sprinkler-line-leak"],
),
# ===================================================================== 8. COPPER PINHOLE LEAKS
dict(
 slug="copper-pipe-pinhole-leaks", category="Finding hidden leaks", crumb="Copper Pipe Pinhole Leaks",
 title="What Causes Pinhole Leaks in Copper Pipes? Fixes and Tips",
 desc="What causes pinhole leaks in copper pipes? Water chemistry, flow and age. Learn the signs, repair choices and when repiping makes sense.",
 h1="What Causes Pinhole Leaks in Copper Pipes, and What to Do About Them",
 alt="What causes pinhole leaks in copper pipes guide graphic",
 short=("Pinhole leaks in copper pipes are caused mainly by pitting corrosion, a localized attack that eats through the pipe wall from the inside. "
        "Research from Virginia Tech links it to water chemistry, such as high pH combined with high chlorine, and to flow conditions like high velocity. "
        "Age, pipe wall thickness and pressure also play a part. One pinhole often means more are coming."),
 opening=("<p>A pinhole leak is tiny, but it can soak a wall or a slab for weeks before anyone notices. And when one appears, homeowners rightly wonder whether more are on the way. "
          f'If your home keeps springing small leaks, Brea Leak Pros can connect you with a local provider for <a href="/services/repiping/">repiping and pinhole leak repair in Brea</a>. '
          "Here is what causes pinhole leaks in copper pipes, how to fix them and how to tell when repiping is the better choice.</p>"),
 sections=[
  ("What causes pinhole leaks in copper plumbing?", "<p>Most pinhole leaks come from pitting corrosion, sometimes called localized corrosion. Instead of wearing the whole pipe evenly, corrosion concentrates in small spots and drills through the wall. Researchers still describe the process as complex, but several factors are well documented:</p>"
   + CHK(["<strong>Water chemistry.</strong> Virginia Tech engineers showed that raising pH to around 8.5 to 9 while increasing chlorine was a particularly damaging combination for copper.",
          "<strong>Disinfectant changes.</strong> Shifts in how a utility disinfects water, and the pH adjustments that often come with them, can change how corrosive water is to copper.",
          "<strong>Flow and velocity.</strong> Research on copper tube found that water velocity, along with chemistry, can drive pitting, and that very high flow can cause erosion damage.",
          "<strong>Pipe age and wall thickness.</strong> Thinner Type M copper, common in many older tract homes, has less wall to lose.",
          "<strong>High water pressure and water hammer</strong> add stress to weakened spots.",
          "<strong>Hot water recirculation</strong> keeps water moving through pipes much of the day."])),
  ("Is hard water to blame?", "<p>Not by itself. Hard water contains more calcium and magnesium, and scale can build up, but pitting depends on the full mix of water chemistry and flow. Brea's blended supply is classified as hard, and many local homes also have decades-old copper, so age and wear are usually the bigger story. A provider can look at the removed pipe to see what kind of damage it shows.</p>"),
  ("Signs of pinhole leaks", CHK(["Small damp spots or stains on drywall or ceilings that grow slowly",
                                  "Blue-green stains on exposed copper fittings",
                                  "A water meter that moves with everything off",
                                  "Warm spots on the floor from a hot water line",
                                  "A spray or drip from a pipe under a sink or at the water heater",
                                  "Mildew smells in a closet or cabinet"])),
  ("How to fix a pinhole leak in a copper pipe", '<p>A single pinhole can be fixed by cutting out the damaged section and installing a new piece of pipe with soldered or press fittings. Repair clamps and epoxy putty can stop a drip temporarily, but they are not long-term fixes for pressurized lines. Leaks under the slab may be repaired through a small opening, rerouted or lined with epoxy. Compare the choices in <a href="/blog/slab-leak-repair-options/">slab leak repair options</a>.</p>'
   "<p>In California, a contractor licensed by the Contractors State License Board is required for plumbing jobs of $1,000 or more in labor and materials.</p>"),
  ("When is repiping the better choice?", '<div class="tablewrap"><table><thead><tr><th scope="col">Situation</th><th scope="col">Usual recommendation</th></tr></thead><tbody>'
   "<tr><td>First pinhole, pipe otherwise looks good</td><td>Spot repair, then monitor</td></tr>"
   "<tr><td>Two or more pinholes within a few years</td><td>Price a repipe</td></tr>"
   "<tr><td>Removed pipe shows pitting along its length</td><td>Repipe</td></tr>"
   "<tr><td>Thin Type M copper and repeat leaks</td><td>Repipe with PEX or Type L copper</td></tr>"
   "<tr><td>Leaks on both hot and cold sides</td><td>Whole-house repipe</td></tr></tbody></table></div>"
   "<p>Because the causes are system-wide, one pinhole is often the first of several. Repiping replaces the pipe the water has been attacking.</p>"),
  ("How to prevent pinhole leaks in copper pipes", "<p>You cannot change your utility's water chemistry, but you can reduce other stresses:</p>"
   + CHK(["Keep house pressure in a healthy range with a working pressure regulating valve",
          "Add an expansion tank on the water heater if your setup needs one",
          "Put a recirculation pump on a timer rather than running it all day",
          "Fix water hammer, the banging when valves close quickly",
          "Ask a provider about the condition of any pipe removed during a repair"])),
  ("Pinhole leaks in Brea and North Orange County", '<p>Many Brea homes, along with large parts of Fullerton, Placentia and La Habra, were built from the 1950s through the 1980s and still have original copper. That age group is exactly where repeat pinholes show up. If your home is in that range and has had more than one leak, getting a repipe estimate before the next one is a sensible step. See <a href="/blog/slab-leak-repair-cost/">slab leak repair cost</a> to compare.</p>'),
 ],
 cta_after=2, cta_mid=("Second pinhole leak this year?", "Call to reach a local repiping provider in Brea."),
 prevention_title="What to do after your first pinhole leak",
 prevention=CHK(["Have the leak repaired by a licensed plumber, not just clamped",
                 "Ask the plumber to show you the removed section",
                 "Start a log of each leak, its location and date",
                 "Check the meter monthly for new leaks",
                 "Budget for a repipe if a second leak appears"]),
 local=('Original copper in <a href="/locations/downtown-west-brea/">Downtown and West Brea</a>, <a href="/locations/placentia/">Placentia</a>, '
        '<a href="/locations/la-habra/">La Habra</a> and <a href="/locations/fullerton/">Fullerton</a> makes pinhole leaks a frequent call.'),
 related=('See <a href="/blog/how-does-leak-detection-work/">how hidden leaks are found</a> and '
          '<a href="/blog/what-is-a-slab-leak/">what happens when a pinhole forms under the slab</a>.'),
 call_when=CHK(["You have a pinhole leak that is spraying or dripping",
                "You have had more than one pinhole leak",
                "Stains are growing on walls or ceilings",
                "The meter moves with everything off"]),
 final_cta="Pinhole leaks in a Brea home?",
 faq_title="Copper pinhole leak questions",
 faqs=[("Can you fix a pinhole leak in a copper pipe yourself?", "A clamp or epoxy putty can stop a drip temporarily. A lasting repair means cutting out the damaged section, which is plumbing work best done by a licensed plumber."),
       ("Are pinhole leaks covered by insurance?", "Resulting sudden water damage may be covered, but the pipe repair and slow leaks often are not. Check your policy."),
       ("Do PEX pipes get pinhole leaks?", "PEX does not corrode like copper, so it does not get corrosion pinholes. Leaks in PEX systems usually happen at fittings or from damage."),
       ("How long does copper pipe last?", "It often lasts decades, but water chemistry, flow, pressure and wall thickness all affect lifespan. Repeat leaks are the clearest sign it is wearing out.")],
 sources=[SCINEWS, VT, ("U.S. EPA – Copper pitting corrosion and pinhole leaks: a case study (Lytle)", "https://corpora.tika.apache.org/base/docs/govdocs1/506/506450.pdf"), BREA, CSLB],
 about=PITTING, mentions=[COPPER, PEX, PLUMB],
 related_cards=["slab-leak-repair-options", "how-does-leak-detection-work"],
),
# ===================================================================== 9. POOL LOSING WATER
dict(
 slug="pool-losing-water", category="Yard and pool leaks", crumb="Pool Losing Water",
 title="Pool Losing Water? Evaporation or a Leak (Bucket Test)",
 desc="Pool losing water? Use the bucket test to tell evaporation from a leak, see common leak spots, and learn when to call for pool leak detection.",
 h1="Pool Losing Water? How to Tell Evaporation From a Leak",
 alt="Pool losing water evaporation or leak guide graphic",
 short=("A pool losing water is not always leaking. Pools lose some water to evaporation every day, often around a quarter inch, and more in hot, dry, windy weather. "
        "A bucket test tells the difference: if the pool drops more than a bucket of pool water on the step over the same time, you likely have a leak."),
 opening=("<p>Topping off the pool more often than usual is a common Southern California worry, especially in a dry summer. Sometimes it is just the weather. Sometimes it is a leak quietly soaking the ground. "
          f'If the test below points to a leak, Brea Leak Pros can connect you with a local provider for <a href="/services/pool-leak-detection/">pool and spa leak detection in Brea</a>. '
          "Here is how to tell evaporation from a leak and where pools usually leak.</p>"),
 sections=[
  ("Why is my pool losing water?", "<p>The two main reasons are evaporation and leaks. Splash-out from swimmers, backwashing the filter and water features can also lower the level. Evaporation depends on sun, air temperature, humidity and wind. Latham Pool notes that pools lose roughly a quarter inch of water a day on average, and that a 400-square-foot pool might lose as much as 10,000 gallons a year to evaporation. In some conditions the level can drop 1 to 3 inches overnight.</p>"
   "<p>A leak adds water loss on top of that. The only reliable way to separate the two is to measure them side by side.</p>"),
  ("How to do a pool bucket test", "<ol class=\"steps\">"
   "<li><strong>Turn off the autofill</strong> so the pool is not refilling during the test.</li>"
   "<li><strong>Set a bucket on the first or second step</strong> and weigh it down so it does not float.</li>"
   "<li><strong>Fill the bucket with pool water</strong> to the same level as the pool.</li>"
   "<li><strong>Mark both levels:</strong> the water inside the bucket and the pool level on the outside of the bucket.</li>"
   "<li><strong>Wait 24 hours</strong> with the pump running on its normal schedule.</li>"
   "<li><strong>Compare.</strong> If the pool dropped more than the bucket, there is likely a leak. If both dropped the same, it is evaporation.</li>"
   "<li><strong>Repeat with the pump off.</strong> A difference between pump-on and pump-off results helps locate the leak.</li></ol>"
   "<p>Skip testing on rainy, very windy or heavy-swim days, which can skew the result.</p>"),
  ("How much water does a pool lose to evaporation?", "<p>It varies with weather and pool size. Hot, dry, windy days and heated pools lose more. A solar or pool cover reduces evaporation a lot. Instead of comparing with a rule of thumb, compare with a bucket in the same conditions, which is exactly what the bucket test does.</p>"),
  ("Pump on or pump off: what the results mean", '<div class="tablewrap"><table><thead><tr><th scope="col">Result</th><th scope="col">What it may mean</th></tr></thead><tbody>'
   "<tr><td>Loss is worse with the pump on</td><td>Leak on the return (pressure) side of the plumbing</td></tr>"
   "<tr><td>Loss is worse with the pump off</td><td>Leak on the suction side, or in the shell or fittings</td></tr>"
   "<tr><td>Same either way</td><td>Leak in the shell, a fitting or a light niche</td></tr>"
   "<tr><td>Level stops dropping at a certain height</td><td>Leak at or near that point: skimmer, light or return</td></tr></tbody></table></div>"),
  ("Where pools usually leak", CHK(["<strong>Skimmer.</strong> Cracks where the skimmer meets the pool shell are common.",
                                    "<strong>Light niche and conduit.</strong> Water can escape through the light housing.",
                                    "<strong>Return fittings and main drain.</strong> Seals wear out over time.",
                                    "<strong>Plaster or shell cracks.</strong> Dye released near a crack is pulled in if it leaks.",
                                    "<strong>Buried suction and return lines</strong> under the deck.",
                                    "<strong>Equipment pad.</strong> Pump seals, filter, heater, valves and unions.",
                                    "<strong>Spa spillover and spa lines</strong> on attached spas."])),
  ("Why autofill can hide a leak", '<p>An automatic fill valve keeps the pool looking normal while a leak runs, so the first clue may be a higher water bill. If your bill rose, shut off the autofill for a few days and watch the level. See <a href="/blog/how-to-check-water-meter-for-leak/">how to check your water meter for a leak</a>.</p>'),
  ("How pool leaks are found and fixed", "<p>A provider checks the equipment pad, dye-tests the shell and fittings, pressure-tests each suction and return line, and listens along buried lines. Many shell and fitting leaks are sealed underwater without draining. Line leaks may need a small deck cut or a new line. Draining a pool is a decision for a pool professional, because an empty in-ground shell can crack or lift.</p>"),
  ("Pools in Brea and nearby hills", "<p>Many pools in Brea's hill neighborhoods and in Yorba Linda and Diamond Bar sit on graded pads above slopes. A leak there can saturate soil and travel downhill toward walls and patios. On those lots, finding a leak early matters for the yard as well as the water bill.</p>"),
 ],
 cta_after=1, cta_mid=("Pool dropping faster than the bucket?", "Call to reach a local pool leak detection provider in Brea."),
 prevention_title="How to reduce pool water loss",
 prevention=CHK(["Use a pool cover to cut evaporation",
                 "Check the equipment pad monthly for drips",
                 "Keep an eye on cracks in plaster and tile",
                 "Do a bucket test each season with the autofill off",
                 "Fix splash-out sources like overfilled water features"]),
 local=('Pools in <a href="/locations/brea-hills-eagle-hills-country-hills/">Brea Hills and Eagle Hills</a>, <a href="/locations/olinda-ranch-blackstone-la-floresta/">Olinda Ranch</a>, '
        '<a href="/locations/yorba-linda/">Yorba Linda</a> and <a href="/locations/diamond-bar/">Diamond Bar</a> are common pool leak calls.'),
 related=('Check <a href="/blog/sprinkler-line-leak/">sprinkler line leaks</a> too, since both raise summer bills, and see '
          '<a href="/blog/how-does-leak-detection-work/">how leak detection tools work</a>.'),
 call_when=CHK(["The pool drops more than the bucket",
                "The level keeps dropping below the skimmer or light",
                "Wet or sinking spots appear around the deck",
                "The pump loses prime or pulls air"]),
 final_cta="Pool losing water in Brea?",
 faq_title="Pool water loss questions",
 faqs=[("How much water loss is normal for a pool?", "Often around a quarter inch a day, more in hot, dry or windy weather. The bucket test is the best way to judge your pool."),
       ("Why is my pool losing water so fast?", "Heat, wind and low humidity raise evaporation. If the bucket test shows more loss than evaporation, a leak is likely."),
       ("Why is my pool losing water in the winter?", "Evaporation is usually lower in cooler months, so noticeable winter loss points more strongly to a leak."),
       ("Can a pool leak raise my water bill?", "Yes, especially with an autofill that keeps topping it off.")],
 sources=[LATHAM, EPA, CSLB, ("Contractors State License Board – C-53 Swimming Pool Contractor", "https://www.cslb.ca.gov/about_us/library/licensing_classifications/Licensing_Classifications_Detail.aspx?Class=C-53")],
 about=POOL, mentions=[EVAP, LEAKD],
 related_cards=["sprinkler-line-leak", "how-to-check-water-meter-for-leak"],
),
# ===================================================================== 10. SPRINKLER LINE LEAK
dict(
 slug="sprinkler-line-leak", category="Yard and pool leaks", crumb="Sprinkler Line Leak",
 title="Sprinkler Line Leak: How to Find It and Fix It",
 desc="Sprinkler line leak? Learn the signs, how to find a sprinkler leak zone by zone, why a sprinkler valve leaks, and when to call a pro.",
 h1="Sprinkler Line Leak: How to Find It, Fix It and Stop the Waste",
 alt="Sprinkler line leak how to find and fix guide graphic",
 short=("A sprinkler line leak usually shows up as a soggy spot, a zone with weak spray or a meter that moves with the controller off. "
        "To find it, run each zone and walk it, check valve boxes and watch the meter. "
        "The EPA says a leak about the thickness of a dime can waste about 6,300 gallons a month."),
 opening=("<p>Sprinkler systems run underground and often at night, so leaks can waste water for weeks before anyone notices. "
          f'If you cannot track it down, Brea Leak Pros can connect you with a local provider for <a href="/services/irrigation-leak-detection/">irrigation leak detection in Brea</a>. '
          "Here is how to find a sprinkler line leak yourself, what usually causes it and how it gets fixed.</p>"),
 sections=[
  ("Signs of a sprinkler line leak", CHK(["Soggy or muddy patches that never dry",
                                          "Unusually green strips of lawn",
                                          "Water bubbling up or sunken soil while a zone runs",
                                          "A zone with weak or uneven spray",
                                          "Water trickling from low heads after a zone shuts off",
                                          "A valve box full of water",
                                          "A higher water bill, especially in summer",
                                          "The water meter moving with all water off"])),
  ("How to find a sprinkler leak, zone by zone", "<ol class=\"steps\">"
   "<li><strong>Run the meter test.</strong> Turn off the controller and all indoor water, then watch the meter. If it moves, the mainline or a valve may be leaking.</li>"
   "<li><strong>Run one zone at a time.</strong> Walk each zone while it runs and look for geysers, pooling and heads that barely spray.</li>"
   "<li><strong>Look between good heads and weak heads.</strong> A break in the lateral is often between the last head that works well and the first one that does not, where the ground stays wet.</li>"
   "<li><strong>Open the valve boxes.</strong> Standing water or hissing points to a valve problem.</li>"
   "<li><strong>Walk drip zones</strong> while they run; look for spray, puddles or missing emitters.</li>"
   "<li><strong>Call 811 before digging</strong> so underground utilities can be marked.</li></ol>"),
  ("Mainline vs. lateral leaks", "<p>This is the key distinction. The mainline runs from the backflow preventer to the valves and stays pressurized all the time, so a mainline leak wastes water every hour. Laterals run from each valve to the heads and only hold water while that zone runs. A meter that moves with the controller off points to the mainline or a valve. A leak you only see while one zone runs is a lateral.</p>"),
  ("Why is my sprinkler valve leaking?", "<p>Sprinkler valves leak for a few common reasons:</p>"
   + CHK(["<strong>A torn or worn diaphragm</strong>, the rubber seal that closes the valve",
          "<strong>Debris</strong> such as sand or small stones holding the valve partly open",
          "<strong>A loose bonnet or bleed screw</strong> on top of the valve",
          "<strong>A cracked valve body</strong> from age, sun or a hard hit",
          "<strong>A failing solenoid</strong> that does not shut the valve fully"])
   + "<p>The clue is usually water seeping from the lowest heads in that zone long after it should be off. Cleaning or replacing the diaphragm fixes many valve leaks.</p>"),
  ("How sprinkler line leaks are fixed", "<p>Broken heads and nozzles are quick swaps. A cracked lateral is cut out and replaced with a new section and couplings. Mainline leaks need the same repair, but the water to the irrigation system must be shut off first because the line is always pressurized. Drip tubing is spliced and emitters replaced. Larger irrigation repairs and mainline replacement over $1,000 in labor and materials need a CSLB-licensed contractor.</p>"),
  ("Backflow preventers and leaks", "<p>Most irrigation systems have a backflow preventer above ground near the house or meter, which keeps yard water from flowing back into drinking water. Drips at its valves or test cocks are common and easy to see. Some water agencies require annual testing of these assemblies, so check with the City of Brea for local rules.</p>"),
  ("Smart controllers and flow alerts", '<p>Weather-based controllers adjust watering to conditions, and the EPA WaterSense program labels controllers that meet its efficiency criteria. Paired with a flow sensor, some controllers can flag unusual flow that may signal a leak. See <a href="/blog/how-to-check-water-meter-for-leak/">how to check your water meter for a leak</a> to confirm any alert.</p>'),
  ("Sprinkler leaks on Brea slopes", "<p>Many Brea yards in the hills and canyon areas are sloped or terraced. A leak there can saturate soil and run downhill toward walls, patios or a neighbor's yard. The City of Brea's conservation tips also recommend watering early or late, skipping windy days and keeping water on lawns and gardens rather than sidewalks and driveways.</p>"),
 ],
 cta_after=1, cta_mid=("Meter moving with the sprinklers off?", "Call to reach a local irrigation leak detection provider in Brea."),
 prevention_title="How to prevent sprinkler leaks",
 prevention=CHK(["Walk each zone while it runs at the start of every season",
                 "Mark sprinkler heads near driveways and paths to avoid mower and car damage",
                 "Check the controller schedule after power outages",
                 "Keep valve boxes clear and look inside them a few times a year",
                 "Watch summer bills against the same months last year"]),
 local=('Large irrigated lots in <a href="/locations/olinda-ranch-blackstone-la-floresta/">Olinda Ranch, Blackstone and La Floresta</a> and sloped yards in '
        '<a href="/locations/carbon-canyon-olinda-village/">Carbon Canyon</a> and <a href="/locations/yorba-linda/">Yorba Linda</a> see frequent sprinkler leaks.'),
 related=('If your pool is also dropping, read <a href="/blog/pool-losing-water/">pool losing water: evaporation or a leak?</a>, '
          'and see <a href="/blog/how-does-leak-detection-work/">how leak detection finds buried leaks</a>.'),
 call_when=CHK(["The meter moves with the controller off",
                "A wet spot never dries",
                "Water keeps trickling after a zone stops",
                "The leak is on a slope or near the house"]),
 final_cta="Sprinkler line leak in Brea?",
 faq_title="Sprinkler leak questions",
 faqs=[("How do I know if my sprinkler line is leaking?", "Look for soggy spots, weak zones and water trickling after watering. A meter that moves with the controller off points to the mainline or a valve."),
       ("Can a sprinkler leak raise my water bill?", "Yes. The EPA says a leak about the thickness of a dime can waste about 6,300 gallons a month."),
       ("Is it normal for sprinklers to drip after they turn off?", "A brief drain from low heads is normal. Steady trickling usually means a valve is not closing fully."),
       ("Do I need to call 811 before digging up a sprinkler line?", "Yes. California requires contacting 811 before digging so utilities can be marked.")],
 sources=[EPA, WS_CTRL, BREA_TIPS, AHS, DIG],
 about=SPRINK, mentions=[DRIP, LEAKD],
 related_cards=["pool-losing-water", "how-to-check-water-meter-for-leak"],
),
]
