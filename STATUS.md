# Brea Leak Pros: Status

**Last updated:** 2026-12-21 (after Build 2B)
**Full step-by-step history:** [RECORD_REGISTER.md](RECORD_REGISTER.md)

## Previous step
**Build 2B: 4 service pages** (commit 27c93c7)
- Repiping & Pinhole Leak Repair (2,001 words), Pool & Spa Leak Detection (1,995), Irrigation Leak Detection (1,905), Sewer Line Leak Detection (1,924)
- Semrush had no data for any of the four Brea keywords, so they were benchmarked against the "leak detection brea" SERP (criteria rule)
- Audit: 0 issues. **All 9 service pages are now built.**

## Current step
Waiting for the go-ahead on **Build 3A**.

## Coming steps
| Order | Step | Scope |
|---|---|---|
| 1 | **Build 3A** (next) | Locations hub + 4 Brea neighborhood pages: Downtown & West Brea; Brea Hills, Eagle Hills & Country Hills; Olinda Ranch, Blackstone & La Floresta; Carbon Canyon & Olinda Village |
| 2 | Build 3B | 5 nearby-city pages: Fullerton, Yorba Linda, La Habra, Placentia, Diamond Bar |
| 3 | Build 4A | Glossary (50+ terms, auto-links) + blog hub |
| 4 | Build 4B+ | 10 blog posts in batches, per the Blog Post Criteria doc |
| 5 | Final audit | 0 broken links, 0 orphans, click depth ≤ 2, all checks clean |
| 6 | Launch | Real phone swapped in, Cloudflare Pages (output dir `public`), Search Console, Bing, analytics |

## Overall progress
| Area | Done | Total |
|---|---|---|
| Home + trust/legal + hubs | 10 | 12 (locations hub and blog hub still to come) |
| Service pages | 9 | 9 |
| Location pages | 0 | 9 |
| Glossary | 0 | 1 |
| Blog posts | 0 | 10 |

## Build summaries
**Build 1** (30a0a54): home (2,388 words), services hub, About, Contact, Disclaimer, Editorial policy, Privacy, Terms, Accessibility, 404; Organization / WebSite / HomeAndConstructionBusiness / WebPage / FAQPage / BreadcrumbList schema; robots, sitemap (built pages only), _headers (security headers, CSP, noindex on *.pages.dev), _redirects, manifest, icons, social image.

**Build 2A** (8968449): benchmarked against the Semrush top 10 for "slab leak detection brea" and "slab leak repair brea"; the no-data keywords were benchmarked against "leak detection brea". Gaps covered: named tools, direct access vs reroute vs epoxy vs repipe, PEX vs copper, hot vs cold slab leaks, supply vs drain leaks, pressure regulators, trenchless, 811, City of Brea meter responsibility, CSLB C-36 and the $1,000 rule, HOA leaks, insurance documentation. Each page: quick answer, included list, table, process, gap sections, cost factors (no prices), DIY vs pro, CA/Brea rules, local note, 7 FAQs, sources, related services, area pills, guides.

**Build 2B** (27c93c7): repiping (PEX vs Type L copper, Type M copper, galvanized, whole vs partial, permits, water heater and recirculation), pool and spa (bucket test, suction vs return lines, autofill, dye and pressure tests, C-53), irrigation (mainline vs lateral, valves, backflow testing, drip, slopes, WaterSense controllers, C-27), sewer (camera and sonde, cast iron/clay/ABS/PVC, CIPP lining, pipe bursting, hydrostatic test, lateral ownership, hydro jetting, backups).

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
