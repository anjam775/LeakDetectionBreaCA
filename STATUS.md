# Brea Leak Pros: Status

**Last updated:** 2026-12-21 (after Build 3A)
**Full step-by-step history:** [RECORD_REGISTER.md](RECORD_REGISTER.md)

## Previous step
**Build 3A: locations hub + 4 Brea neighborhood pages** (commit 4eec4a8)
- Downtown & West Brea (1,014 words, 97.1% unique), Brea Hills / Eagle Hills / Country Hills (1,069, 95.8%), Olinda Ranch / Blackstone / La Floresta (1,006, 95.5%), Carbon Canyon & Olinda Village (1,042, 96.4%)
- Audit: 0 issues, including the new location-uniqueness check (rule: 60%+)

## Current step
Waiting for the go-ahead on **Build 3B**.

## Coming steps
| Order | Step | Scope |
|---|---|---|
| 1 | **Build 3B** (next) | 5 nearby-city pages: Fullerton, Yorba Linda, La Habra, Placentia, Diamond Bar. Real zips, landmarks, housing ages, local water utility and leak risks for each |
| 2 | Build 4A | Glossary (50+ terms, auto-links) + blog hub |
| 3 | Build 4B+ | 10 blog posts in batches, per the Blog Post Criteria doc |
| 4 | Final audit | 0 broken links, 0 orphans, click depth ≤ 2, all checks clean |
| 5 | Launch | Real phone swapped in, Cloudflare Pages (output dir `public`), Search Console, Bing, analytics |

## Overall progress
| Area | Done | Total |
|---|---|---|
| Home + trust/legal + hubs | 11 | 12 (blog hub still to come) |
| Service pages | 9 | 9 |
| Location pages | 4 | 9 |
| Glossary | 0 | 1 |
| Blog posts | 0 | 10 |

## Build summaries
**Build 1** (30a0a54): home (2,388 words), services hub, About, Contact, Disclaimer, Editorial policy, Privacy, Terms, Accessibility, 404; Organization / WebSite / HomeAndConstructionBusiness / WebPage / FAQPage / BreadcrumbList schema; robots, sitemap (built pages only), _headers (security headers, CSP, noindex on *.pages.dev), _redirects, manifest, icons, social image.

**Build 2A** (8968449): benchmarked against the Semrush top 10 for "slab leak detection brea" and "slab leak repair brea"; the no-data keywords were benchmarked against "leak detection brea". Gaps covered: named tools, direct access vs reroute vs epoxy vs repipe, PEX vs copper, hot vs cold slab leaks, supply vs drain leaks, pressure regulators, trenchless, 811, City of Brea meter responsibility, CSLB C-36 and the $1,000 rule, HOA leaks, insurance documentation. Each page: quick answer, included list, table, process, gap sections, cost factors (no prices), DIY vs pro, CA/Brea rules, local note, 7 FAQs, sources, related services, area pills, guides.

**Build 2B** (27c93c7): repiping (PEX vs Type L copper, Type M copper, galvanized, whole vs partial, permits, water heater and recirculation), pool and spa (bucket test, suction vs return lines, autofill, dye and pressure tests, C-53), irrigation (mainline vs lateral, valves, backflow testing, drip, slopes, WaterSense controllers, C-27), sewer (camera and sonde, cast iron/clay/ABS/PVC, CIPP lining, pipe bursting, hydrostatic test, lateral ownership, hydro jetting, backups).

**Build 3A** (4eec4a8): locations hub + 4 Brea neighborhood pages, each written from scratch with verified local facts (historic register homes and Union Oil worker housing downtown; Country Hills ridge roads and Eagle Hills; Olinda Oil Museum, Blackstone and La Floresta; Carbon Canyon Regional Park, Olinda village history and canyon wildfire evacuations). Pages run 1,006–1,069 words and are 95.5–97.1% unique.

## Open items (owner)
- Real phone number. Swap `PHONE_DISPLAY` and `PHONE_TEL` in `_src/common.py`; the placeholder is (800) 555-0199.
- Owner name for the legal pages (they name the brand only until provided).
- Confirm that the LeadSmart call flow announces call recording. The privacy policy and disclaimer say callers are told (CA Penal Code § 632 / § 632.7).
- Social icons, contact form and business email: left off per criteria until confirmed.
- Photos: illustrations only for now. Real job photos are parked until they exist.

## Known, expected gaps until later builds
- Links to the location pages, the blog and the glossary return 404 until those builds ship. **Do not deploy publicly before Build 3B.**

## How to build and deploy
- Build: `python3 _src/build.py` writes the site to `/public`. Audit: `python3 _src/audit.py`.
- Cloudflare Pages: connect the repo, leave the build command empty, set the build output directory to `public`.
