# Brea Leak Pros: Status

**Last updated:** 2026-12-21 (after Build 4B)
**Full step-by-step history:** [RECORD_REGISTER.md](RECORD_REGISTER.md)

## Previous step
**Build 4B: blog posts 1–5** (commit BUILD4B)
- What Is a Slab Leak? (2,205 words), Hot Water Slab Leak (1,290), Slab Leak Insurance in California (1,279), Slab Leak Repair Cost (1,445), Slab Leak Repair Options (1,332)
- Source-driven corrections applied site-wide (EPA figure, Brea's two water suppliers, City's free leak detection)
- Audit: 0 issues

## Current step
Waiting for the go-ahead on **Build 4C**.

## Coming steps
| Order | Step | Scope |
|---|---|---|
| 1 | **Build 4C** (next) | Blog posts 6–10: How leak detection works; How to check your water meter for a leak; Copper pinhole leaks in Orange County; Pool losing water: evaporation or a leak?; How to find a sprinkler line leak |
| 2 | Final audit | 0 broken links, 0 orphans, click depth ≤ 2, in-text inbound links, all checks clean |
| 3 | Launch | Real phone swapped in, Cloudflare Pages (output dir `public`), Search Console, Bing, analytics |

## Overall progress
| Area | Done | Total |
|---|---|---|
| Home + trust/legal + hubs | 12 | 12 |
| Service pages | 9 | 9 |
| Location pages | 9 | 9 |
| Glossary | 1 | 1 |
| Blog posts | 5 | 10 |

## Build summaries
**Build 1** (30a0a54): home (2,388 words), services hub, About, Contact, Disclaimer, Editorial policy, Privacy, Terms, Accessibility, 404; Organization / WebSite / HomeAndConstructionBusiness / WebPage / FAQPage / BreadcrumbList schema; robots, sitemap (built pages only), _headers (security headers, CSP, noindex on *.pages.dev), _redirects, manifest, icons, social image.

**Build 2A** (8968449): benchmarked against the Semrush top 10 for "slab leak detection brea" and "slab leak repair brea"; the no-data keywords were benchmarked against "leak detection brea". Gaps covered: named tools, direct access vs reroute vs epoxy vs repipe, PEX vs copper, hot vs cold slab leaks, supply vs drain leaks, pressure regulators, trenchless, 811, City of Brea meter responsibility, CSLB C-36 and the $1,000 rule, HOA leaks, insurance documentation. Each page: quick answer, included list, table, process, gap sections, cost factors (no prices), DIY vs pro, CA/Brea rules, local note, 7 FAQs, sources, related services, area pills, guides.

**Build 2B** (27c93c7): repiping (PEX vs Type L copper, Type M copper, galvanized, whole vs partial, permits, water heater and recirculation), pool and spa (bucket test, suction vs return lines, autofill, dye and pressure tests, C-53), irrigation (mainline vs lateral, valves, backflow testing, drip, slopes, WaterSense controllers, C-27), sewer (camera and sonde, cast iron/clay/ABS/PVC, CIPP lining, pipe bursting, hydrostatic test, lateral ownership, hydro jetting, backups).

**Build 3A** (4eec4a8): locations hub + 4 Brea neighborhood pages, each written from scratch with verified local facts (historic register homes and Union Oil worker housing downtown; Country Hills ridge roads and Eagle Hills; Olinda Oil Museum, Blackstone and La Floresta; Carbon Canyon Regional Park, Olinda village history and canyon wildfire evacuations). Pages run 1,013–1,074 words and are 95.5–97.1% unique.

**Build 3B** (78cd047): Fullerton, Yorba Linda, La Habra, Placentia and Diamond Bar, each with its own water provider (City of Fullerton; YLWD / Golden State Water; City of La Habra; Golden State Water / YLWD; Walnut Valley WD), history and housing age, plus city-specific leak risks.

**Build 4A** (a7d39fe): glossary (61 terms, auto-links) and blog hub (3 categories, 10 guides planned).

**Build 4B** (BUILD4B): 5 slab-leak posts per the Blog Post Criteria doc, each with a SERP brief, branded featured image, short answer, money-page link, Brea section, FAQs, sources and full article schema.

## Open items (owner)
- Real phone number. Swap `PHONE_DISPLAY` and `PHONE_TEL` in `_src/common.py`; the placeholder is (800) 555-0199.
- Owner name for the legal pages (they name the brand only until provided).
- Confirm that the LeadSmart call flow announces call recording. The privacy policy and disclaimer say callers are told (CA Penal Code § 632 / § 632.7).
- Social icons, contact form and business email: left off per criteria until confirmed.
- Photos: illustrations only for now. Real job photos are parked until they exist.

## Known, expected gaps until later builds
- Links to the 5 remaining blog posts return 404 until Build 4C ships. Deploying a preview is fine now; **hold public launch until Build 4 and the final audit.**

## How to build and deploy
- Build: `python3 _src/build.py` writes the site to `/public`. Audit: `python3 _src/audit.py`.
- Cloudflare Pages: connect the repo, leave the build command empty, set the build output directory to `public`.
