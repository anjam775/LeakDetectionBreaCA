# Brea Leak Pros: Status

**Last updated:** 2026-12-22 (after adding contextual external links)
**Full step-by-step history:** [RECORD_REGISTER.md](RECORD_REGISTER.md)

## Previous step
**Final audit** (commit 9b1c5f2): **0 issues.** Fixed one under-linked post and a layout-shift problem (CSS now inlined; CLS 0 on every page).

| Check | Result |
|---|---|
| Pages | 41 HTML (40 indexable + 404) |
| Broken links / anchors / orphans | 0 / 0 / 0 |
| Max click depth from home | 2 |
| In-text inbound links (services, locations, posts) | 3+ on every page |
| Anchor variety (posts) | 2+ phrases on every post; 0 generic anchors |
| Schema | All valid; no dangling @ids; no ratings, address, geo or hours |
| Size budgets | Largest HTML 55 KB (limit 100); JS 0.2 KB; all images < 200 KB |
| Browser | 360 / 768 / 1280 px: no overflow, 0 console errors, CLS 0, LCP < 100 ms (local) |
| Sitemap / robots | Matches all 40 indexable pages; Sitemap line present |
| In-text links | 302 internal + 94 glossary + 60 external (added 2026-12-22) |

## Latest update
**Contextual external links** (commit f168bdf): 60 in-text links from cited organizations and sources to their exact source pages (max 5 per page, new tab, rel="noopener"); every content page has at least one. Internal contextual links: 302 in-text + 94 glossary. Both audits: 0 issues.

## Current step
**Ready for launch prep.** The site is complete; waiting on the owner items below.

## Coming steps
| Order | Step | Scope |
|---|---|---|
| 1 | **Launch prep** (next) | Swap in the real phone number; owner name on legal pages; confirm the LeadSmart call flow announces recording; rebuild and re-run both audits |
| 2 | Deploy | Cloudflare Pages: connect repo, no build command, output dir `public`; add leakdetectionbreaca.us as the custom domain (DNS at Spaceship) |
| 3 | Post-launch | Google Search Console + Bing Webmaster Tools (submit sitemap), analytics, run live Lighthouse, check the *.pages.dev noindex header, 60-day Semrush position check |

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

**Build 4C** (fa3bb41): 5 posts on finding leaks, copper pinholes, pools and sprinklers, completing the 10-post blog map.

## Open items (owner)
- Real phone number. Swap `PHONE_DISPLAY` and `PHONE_TEL` in `_src/common.py`; the placeholder is (800) 555-0199.
- Owner name for the legal pages (they name the brand only until provided).
- Confirm that the LeadSmart call flow announces call recording. The privacy policy and disclaimer say callers are told (CA Penal Code § 632 / § 632.7).
- Social icons, contact form and business email: left off per criteria until confirmed.
- Photos: illustrations only for now. Real job photos are parked until they exist.

## Known, expected gaps until later builds
- None. All pages are built and audited. Preview deploys are safe; hold public launch only for the real phone number. Deploying a preview is fine now; **hold public launch until Build 4 and the final audit.**

## How to build and deploy
- Build: `python3 _src/build.py` writes the site to `/public`. Audits: `python3 _src/audit.py` (page rules) and `python3 _src/final_audit.py` (site-wide).
- Cloudflare Pages: connect the repo, leave the build command empty, set the build output directory to `public`.
