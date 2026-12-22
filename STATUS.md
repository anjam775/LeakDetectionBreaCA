# Brea Leak Pros: Status

**Last updated:** 2026-12-21 (after Build 4C)
**Full step-by-step history:** [RECORD_REGISTER.md](RECORD_REGISTER.md)

## Previous step
**Build 4C: blog posts 6–10** (commit BUILD4C)
- How Does Leak Detection Work? (2,177 words), How to Check Your Water Meter for a Leak (1,364), What Causes Pinhole Leaks in Copper Pipes? (1,242), Pool Losing Water? (1,170), Sprinkler Line Leak (1,185)
- Audit: 0 issues. **Every page in the plan is built and every internal link resolves.**

## Current step
Waiting for the go-ahead on the **final audit**.

## Coming steps
| Order | Step | Scope |
|---|---|---|
| 1 | **Final audit** (next) | Full-site crawl: 0 broken links, 0 orphans, click depth ≤ 2, ≥ 3 in-text inbound links per service / location / post, varied anchors, schema validation, performance budget (HTML < 100 KB, images < 200 KB, JS ≤ 10 KB), Lighthouse-style checks |
| 2 | Launch prep | Real phone swapped in, owner name on legal pages, LeadSmart recording notice confirmed |
| 3 | Launch | Cloudflare Pages (output dir `public`), domain connect, Search Console, Bing, analytics |

## Overall progress
| Area | Done | Total |
|---|---|---|
| Home + trust/legal + hubs | 12 | 12 |
| Service pages | 9 | 9 |
| Location pages | 9 | 9 |
| Glossary | 1 | 1 |
| Blog posts | 10 | 10 |

## Build summaries
**Build 1** (30a0a54): home (2,388 words), services hub, About, Contact, Disclaimer, Editorial policy, Privacy, Terms, Accessibility, 404; Organization / WebSite / HomeAndConstructionBusiness / WebPage / FAQPage / BreadcrumbList schema; robots, sitemap (built pages only), _headers (security headers, CSP, noindex on *.pages.dev), _redirects, manifest, icons, social image.

**Build 2A** (8968449): benchmarked against the Semrush top 10 for "slab leak detection brea" and "slab leak repair brea"; the no-data keywords were benchmarked against "leak detection brea". Gaps covered: named tools, direct access vs reroute vs epoxy vs repipe, PEX vs copper, hot vs cold slab leaks, supply vs drain leaks, pressure regulators, trenchless, 811, City of Brea meter responsibility, CSLB C-36 and the $1,000 rule, HOA leaks, insurance documentation. Each page: quick answer, included list, table, process, gap sections, cost factors (no prices), DIY vs pro, CA/Brea rules, local note, 7 FAQs, sources, related services, area pills, guides.

**Build 2B** (27c93c7): repiping (PEX vs Type L copper, Type M copper, galvanized, whole vs partial, permits, water heater and recirculation), pool and spa (bucket test, suction vs return lines, autofill, dye and pressure tests, C-53), irrigation (mainline vs lateral, valves, backflow testing, drip, slopes, WaterSense controllers, C-27), sewer (camera and sonde, cast iron/clay/ABS/PVC, CIPP lining, pipe bursting, hydrostatic test, lateral ownership, hydro jetting, backups).

**Build 3A** (4eec4a8): locations hub + 4 Brea neighborhood pages, each written from scratch with verified local facts (historic register homes and Union Oil worker housing downtown; Country Hills ridge roads and Eagle Hills; Olinda Oil Museum, Blackstone and La Floresta; Carbon Canyon Regional Park, Olinda village history and canyon wildfire evacuations). Pages run 1,013–1,074 words and are 95.5–97.1% unique.

**Build 3B** (78cd047): Fullerton, Yorba Linda, La Habra, Placentia and Diamond Bar, each with its own water provider (City of Fullerton; YLWD / Golden State Water; City of La Habra; Golden State Water / YLWD; Walnut Valley WD), history and housing age, plus city-specific leak risks.

**Build 4A** (a7d39fe): glossary (61 terms, auto-links) and blog hub (3 categories, 10 guides planned).

**Build 4B** (5b82d71): 5 slab-leak posts per the Blog Post Criteria doc, each with a SERP brief, branded featured image, short answer, money-page link, Brea section, FAQs, sources and full article schema.

**Build 4C** (BUILD4C): 5 posts on finding leaks, copper pinholes, pools and sprinklers, completing the 10-post blog map.

## Open items (owner)
- Real phone number. Swap `PHONE_DISPLAY` and `PHONE_TEL` in `_src/common.py`; the placeholder is (800) 555-0199.
- Owner name for the legal pages (they name the brand only until provided).
- Confirm that the LeadSmart call flow announces call recording. The privacy policy and disclaimer say callers are told (CA Penal Code § 632 / § 632.7).
- Social icons, contact form and business email: left off per criteria until confirmed.
- Photos: illustrations only for now. Real job photos are parked until they exist.

## Known, expected gaps until later builds
- None. All planned pages are built; preview deploys are safe. Hold public launch until the final audit and the real phone number. Deploying a preview is fine now; **hold public launch until Build 4 and the final audit.**

## How to build and deploy
- Build: `python3 _src/build.py` writes the site to `/public`. Audit: `python3 _src/audit.py`.
- Cloudflare Pages: connect the repo, leave the build command empty, set the build output directory to `public`.
