# Brea Leak Pros: Status

## Record register

| Step | State | Notes |
|---|---|---|
| Niche and city selection | Done (2026-12-21) | Leak detection + slab leaks, Brea CA |
| Research and site plan (PLAN.md) | **Approved** (2026-12-21) | Sitemap and home-page override (2,000–2,400 words) approved |
| Build 1: home, services hub, about, contact, legal pages, technical files | **Done** (2026-12-21) | Self-audit: 0 issues (see below) |
| Build 2: 9 service pages | **Next** | Benchmarked page by page against the top 10 |
| Build 3: locations hub + 9 location pages | Coming | |
| Build 4: glossary, blog hub, blog posts | Coming | Follows the Blog Post Criteria doc |
| Final audit (0 broken links) and deployment | Coming | Cloudflare Pages |

## Build 1 summary
- Home page: 2,388 words, reading level about grade 6.5. Hero, answer-first intro, 9 service cards, how referrals work, detection methods table, Brea leak risks (housing age, slab homes, hard water, hillsides, irrigation and pools), warning signs, meter test, cost factors (no prices), CA licensing and insurance, areas, 8 FAQs, sources.
- Services hub, About, Contact, Disclaimer, Editorial policy, Privacy policy, Terms, Accessibility, 404.
- Schema: Organization (publishingPrinciples), WebSite, HomeAndConstructionBusiness (referral description, areaServed, hasOfferCatalog with all 9 services, no address/geo/hours), WebPage (about/mentions/citation), FAQPage, BreadcrumbList, CollectionPage + ItemList.
- Technical: robots.txt, sitemap.xml (built pages only), _headers (cache, security headers, CSP, noindex on *.pages.dev), _redirects, web manifest, favicon and app icons, 1200x630 social image (no banned wording).
- Self-audit (`python3 _src/audit.py`): banned-wording scan clean, no first-person "we/our", "licensed" rule followed, 1 H1 per page, no skipped headings, valid JSON-LD, unique titles (≤60) and metas (≤155), contrast ≥4.8:1 on every text pair, no horizontal scroll at 360/768/1280 px, no console errors.
- Internal links to the service, location, blog and glossary pages built in Builds 2–4 are expected to 404 until those builds ship. Do not deploy publicly before Build 3.

## Open items (owner)
- Real phone number. Swap `PHONE_DISPLAY` and `PHONE_TEL` in `_src/common.py`; the placeholder is (800) 555-0199.
- Owner name for the legal pages (they name the brand only until provided).
- Confirm that the LeadSmart call flow announces call recording. The privacy policy and disclaimer say callers are told when a call may be recorded (CA Penal Code § 632 / § 632.7).
- Social icons, contact form and business email: left off per criteria until confirmed.
- Photos: illustrations only for now. Real job photos are parked until they exist.

## How to build and deploy
- Build: `python3 _src/build.py` writes the site to `/public`. Audit: `python3 _src/audit.py`.
- Cloudflare Pages: connect the repo, leave the build command empty, set the build output directory to `public`.
