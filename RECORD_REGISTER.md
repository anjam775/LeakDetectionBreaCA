# Brea Leak Pros: Record Register

A running, dated log of every step taken on this site, oldest first. A new entry is added after each step or build, and the repo is pushed every time.

**Site:** Brea Leak Pros, leakdetectionbreaca.us
**Repo:** github.com/anjam775/LeakDetectionBreaCA
**Rules followed:** "Local Service Site SEO Criteria & AI Prompt" and "Blog Post Criteria & SEO Writing Prompt" (Claude docs)

| # | Date | Step | What was done | Files | Commit | Data used |
|---|---|---|---|---|---|---|
| 1 | 2026-12-21 | Nano-niche shortlist | Pulled the approved Emergency Plumbing nano-niche keywords (offer key `plumbing`) from the nano-niche tool | – | – | Nano-niche tool |
| 2 | 2026-12-21 | City and niche selection | Pulled plumbing top payouts by ZIP from the coverage tool. Shortlisted 30K–60K-population cities (Brea $118.13 at ZIP 92821, Fountain Valley $115.50). Checked populations in Census QuickFacts. Compared niche demand in Semrush. **Picked leak detection + slab leaks in Brea, CA** ("leak detection brea" 720/mo, KD 8) | – | – | Coverage tool; Census; Semrush 300 units |
| 3 | 2026-12-21 | Intake | Owner confirmed: LeadSmart routing (referral voice), brand Brea Leak Pros, domain leakdetectionbreaca.us, placeholder phone, no years in business, no 24/7, service-area business, repo anjam775/LeakDetectionBreaCA | – | – | Owner |
| 4 | 2026-12-21 | Research | Semrush keyword research (money, location, sub-service, question keywords); SERP top 10 for "leak detection brea" and "slab leak brea"; 5 competitor pages reviewed; Brea neighborhoods, zips, housing ages and water supply researched | – | – | Semrush 1,540 units; web sources |
| 5 | 2026-12-21 | Site plan | Wrote the plan: 9 services, 9 locations, blog map, keyword map, competitor gaps, word-count targets | PLAN.md, STATUS.md | e2a1796 | – |
| 6 | 2026-12-21 | Plan approval | Owner approved the sitemap and a home-page length of 2,000–2,400 words. Defaults applied for unconfirmed items: no social icons, no form, no email, brand-only legal pages | – | – | Owner |
| 7 | 2026-12-21 | Legal research | Verified CA Penal Code § 632 / § 632.7 (all-party recording consent), Civil Code § 1798.82 (30-day breach notice from Jan 1, 2026; AG notice within 15 days if more than 500 residents), CCPA thresholds, CSLB C-36 and the $1,000 license rule, EPA WaterSense leak figures, City of Brea meter responsibility | – | – | Web sources |
| 8 | 2026-12-21 | Build 1 | Home (2,388 words), services hub, About, Contact, Disclaimer, Editorial policy, Privacy, Terms, Accessibility, 404; schema; robots, sitemap, _headers, _redirects, manifest, icons, social image; build and audit scripts | _src/*, public/* | 30a0a54 | – |
| 9 | 2026-12-21 | Build 1 audit | 0 issues: banned wording, first person, "licensed" rule, H1/headings, JSON-LD, title/meta length and uniqueness, contrast (lowest 4.82:1), no overflow at 360/768/1280 px, no console errors | – | 30a0a54 | – |
| 10 | 2026-12-21 | Build 2A research | Semrush top 10 for "slab leak detection brea" and "slab leak repair brea". No data for "water line repair brea" or "water leak detection brea", so those pages were benchmarked against the "leak detection brea" SERP. Reviewed scalplumbing.com (about 2,000–2,300 words) and pacrooter.com (about 550 words). 2 pages skipped (needed fetch approval) | – | – | Semrush 780 units (by balance) |
| 11 | 2026-12-21 | Build 2A | Service pages: Slab Leak Detection (2,082 words), Slab Leak Repair (2,093), Hidden Water Leak Detection (2,004), High Water Bill Leak Detection (2,026), Water Line Leak Repair (1,953) | _src/services_*.py, public/services/* | 8968449 | – |
| 12 | 2026-12-21 | Build 2A audit | Added a site-wide duplicate-paragraph check (14+ words). Fixed a repeated licensing paragraph and estimate line by writing unique text per page. FAQs capped at 7, with extras moved into the body. Result: 0 issues | _src/audit.py | 8968449 | – |
| 13 | 2026-12-21 | Records | Created this Record Register and restructured STATUS.md (previous / current / coming). Both are now updated and pushed after every step | RECORD_REGISTER.md, STATUS.md | 4813e9d + follow-up | – |
| 14 | 2026-12-21 | Build 2B research | Semrush top 10 requested for "repipe brea", "pool leak detection brea", "irrigation leak detection brea" and "sewer line repair brea". Semrush had no data for all four, so all four pages were benchmarked against the "leak detection brea" SERP (strongest page scalplumbing.com, about 2,000–2,300 words) | – | – | Semrush 4 no-data calls (no usage reported) |
| 15 | 2026-12-21 | Build 2B | Service pages: Repiping & Pinhole Leak Repair (2,001 words), Pool & Spa Leak Detection (1,995), Irrigation Leak Detection (1,905), Sewer Line Leak Detection (1,924). Each page: quick answer (51–55 words), included list, table, process, 9–10 gap sections, cost factors, DIY vs pro, CA/Brea rules (C-36, C-53, C-27, permits, backflow testing, sewer lateral ownership), local note, 7 FAQs, sources, related services, area pills, guides | _src/services_b.py, _src/services_b_extra.py, public/services/* | 27c93c7 | – |
| 16 | 2026-12-21 | Build 2B audit | 0 issues: banned wording, first person, licensing rule, headings, JSON-LD, titles/metas, duplicate paragraphs; no overflow at 360/768/1280 px; no console errors. All 9 service pages now built (1,905–2,085 words) | – | 27c93c7 | – |
| 17 | 2026-12-21 | Build 3A research | Verified local facts for the 4 Brea neighborhood groups: Brea historic resources register (1920s buildings), Union Oil worker homes (NPS nomination), late-1990s Birch Street redevelopment and Ash Street Cottages (EPA case study), Country Hills location and housing age, Eagle Hills holiday lights, Olinda Oil Museum (well drilled 1898), Olinda Ranch / Blackstone / La Floresta, Carbon Canyon Regional Park, Olinda village history, 92823 housing ages, 2008 Freeway Complex Fire and 2020 Blue Ridge Fire evacuations | – | – | Web sources |
| 18 | 2026-12-21 | Build 3A | Locations hub (all 9 areas) + 4 neighborhood pages written from scratch: Downtown & West Brea, Brea Hills / Eagle Hills / Country Hills, Olinda Ranch / Blackstone / La Floresta, Carbon Canyon & Olinda Village. Each: H1, lead with real places, zip and county, quick answer, "why different" section, local problems table linking matching services, local tips, topic section, CTA, 4–5 FAQs incl. "Do you cover all of…", all-services cards, 3 nearby areas + home + hub, sources. Schema: WebPage (about/mentions/citation), Service (areaServed Place in Orange County), FAQPage, BreadcrumbList; hub CollectionPage + ItemList | _src/locations.py, _src/locations_a.py, public/locations/* | 4eec4a8 | – |
| 19 | 2026-12-21 | Build 3A audit | Added a 5-word-shingle uniqueness check for location pages to the audit. Results: 95.5–97.1% unique (rule: 60%+). Fixed 4 titles over 60 characters and added the county name to 3 pages. 0 issues; no overflow at 360/768/1280 px; no console errors | _src/audit.py | 4eec4a8 | – |

## Semrush API usage
| Step | Units |
|---|---|
| City and niche selection | 300 |
| Research and plan | 1,540 |
| Build 2A benchmark | 780 (balance fell 48,160 → 47,380; includes the two no-data calls) |
| Build 2B benchmark | 0 reported (4 no-data responses) |
| **Total** | **2,620** (47,380 left after Build 2A; no new usage reported in Build 2B) |
