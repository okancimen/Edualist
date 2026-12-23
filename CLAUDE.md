# Edualist — Project Instructions for Claude Code

## Project Overview
Edualist is an independent international education consultancy specialising in school placement and academic coaching for Turkish and expatriate families relocating to Dubai, Abu Dhabi and the wider UAE. Founded by Özlem Çimen. Website: https://www.edualist.com

## Technology Stack
- Static HTML/CSS/JavaScript website
- Self-hosted fonts (Outfit + Cormorant Garamond, Turkish subset)
- PHP mail handler (mail.php)
- Google Analytics (G-5KG3GY4CNJ) + Google Ads (AW-18221941570)
- Microsoft Clarity (yf8tc516c9)
- Vercel deployment
- Python utility scripts at project root for batch operations

## Directory Structure
```
httpdocs/
  index.html          — Root language router: redirects tr→/tr/, en→/en/, English browsers→/en/, default→/tr/
  tr/
    index.html        — Turkish homepage (canonical: /tr/)
    dubai/            — TR Dubai landing page
    abu-dhabi/        — TR Abu Dhabi landing page
    uluslararasi-okul-danismanligi/ — TR consultancy service page
    uluslararasi-akademik-kocluk/   — TR academic coaching page
    hakkimda/         — TR about page
    neden-biz/        — TR why us page
    blog/             — TR blog articles (~100+)
  en/
    index.html        — English homepage
    dubai/            — EN Dubai landing page
    abu-dhabi/        — EN Abu Dhabi landing page
    international-school-consulting/ — EN consultancy service page
    academic-coaching/               — EN academic coaching page
    about/            — EN about page
    why-edualist/     — EN why us page
    blog/             — EN blog articles (~110+)
  assets/             — Images, fonts, icons
  sitemap.xml
  robots.txt
  llms.txt / llms-full.txt
```

## Permanent SEO Rules

**CRITICAL: Before creating, modifying or publishing any website page or blog article, read SEO-KEYWORD-MAP.md.**

### Core Principles
1. Every indexable page must have a defined primary keyword, relevant secondary keywords, geographical target and clear search intent.
2. Maintain separate Turkish and English keyword strategies — never translate directly between them.
3. Treat Dubai AND Abu Dhabi as core geographical markets with equal weight. Never neglect Abu Dhabi.
4. UAE-wide positioning sits above both city pages — homepage targets BAE/UAE, city pages target specific cities.
5. Naturally integrate target keywords into titles, headings, body content, metadata, image alt text and internal links.
6. Avoid keyword cannibalisation — one primary keyword per page, no two pages with identical search intent.
7. Never duplicate Dubai content to create Abu Dhabi pages. Each city needs independent, locally accurate content.
8. Use KHDA (Knowledge and Human Development Authority) as the relevant Dubai education authority.
9. Use ADEK (Abu Dhabi Department of Education and Knowledge) as the relevant Abu Dhabi education authority.
10. All geographically specific content must be accurate, independently valuable and properly sourced.
11. Update SEO-KEYWORD-MAP.md whenever a page is created, modified, removed or redirected.
12. Preserve existing rankings, URLs, functionality, branding and user experience.
13. Never invent keyword volumes, rankings, school fees, ratings, testimonials, credentials or statistics.
14. All future website development must comply with these SEO rules.

### Geographic Content Rules
- Dubai content: reference KHDA, Dubai-specific schools, Dubai neighbourhoods (Dubai Hills, Jumeirah, Downtown, etc.)
- Abu Dhabi content: reference ADEK, Abu Dhabi-specific schools, Abu Dhabi neighbourhoods (Khalifa City, Al Raha, Yas Island, Al Reem Island, etc.)
- Do not use "KHDA" in Abu Dhabi content. Do not use "ADEK" in Dubai content.
- Cross-city comparison articles are valuable — always link both city landing pages from them.

### Before Creating New Content
1. Check SEO-KEYWORD-MAP.md for existing keyword ownership.
2. Verify no existing page serves the same search intent.
3. Assign a unique primary keyword.
4. Identify secondary keywords from the target list.
5. Determine geographical market (Dubai / Abu Dhabi / UAE).
6. Determine topic cluster (A–F as defined in SEO-KEYWORD-MAP.md).
7. Plan internal links to and from the new page.
8. Define conversion objective (direct enquiry / newsletter / consultation).
9. Update SEO-KEYWORD-MAP.md after publishing.

### Title Tag Rules
- 50–60 characters where practical
- Primary keyword near the beginning
- Include "Edualist" where space allows
- Unique across the entire site
- Turkish titles: use Turkish characters (ş, ı, ğ, ü, ö, ç) correctly

### Meta Description Rules
- 140–160 characters
- Include primary keyword naturally
- Include a call to action
- Unique across the entire site
- Do not duplicate title content

### Internal Linking Rules
- Turkish articles → link to Turkish commercial pages
- English articles → link to English commercial pages
- Dubai articles → link to Dubai service pages (/tr/dubai/ and /en/dubai/)
- Abu Dhabi articles → link to Abu Dhabi service pages (/tr/abu-dhabi/ and /en/abu-dhabi/)
- Comparison articles → link to both city pages
- Use varied, descriptive anchor text — avoid excessive exact-match anchors
- Every important landing page should receive contextual inbound links from blog articles

### Schema.org Rules
- Use FAQPage schema where FAQ sections exist
- Use BreadcrumbList on all interior pages
- Use Article schema on blog posts (with datePublished, dateModified, author)
- Use LocalBusiness / EducationalOrganization on service landing pages
- Include Özlem Çimen as founder/author with @id reference
- Do not create fictitious office addresses — Dubai address is correct, do not add physical Abu Dhabi address

### Technical SEO
- All pages must have exactly one H1
- Canonical tags must be present and correct
- Hreflang must pair TR and EN versions; x-default points to TR version for UAE-focused pages
- All blog posts must appear in sitemap.xml
- Do not add meta-keywords tags
- Do not add noindex to valuable pages without approval

## Blog Post Checklist
Every new blog post requires ALL of the following before being marked done:
1. ✅ Title tag (50-60 chars, primary keyword first)
2. ✅ Meta description (140-160 chars with CTA)
3. ✅ Unique H1 matching search intent
4. ✅ Primary keyword in first paragraph naturally
5. ✅ 2–4 internal links (to related posts + commercial landing page)
6. ✅ Contextual CTA section linking to consultancy services
7. ✅ Image with descriptive alt text
8. ✅ FAQPage schema (3+ questions) where applicable
9. ✅ Article schema with datePublished and dateModified
10. ✅ Thumbnail (thumb-[slug].webp and thumb-[slug]-640.webp)
11. ✅ Added to /tr/blog/ or /en/blog/ listing page
12. ✅ Added to sitemap.xml
13. ✅ llms files checked: add a link only if the article is among the most useful on its topic (see "LLM files")
14. ✅ indexing_api.py updated with new URL
15. ✅ SEO-KEYWORD-MAP.md updated

## LLM files
The four files (`httpdocs/llms.txt`, `httpdocs/llms-full.txt`, `httpdocs/en/llms.txt`, `httpdocs/en/llms-full.txt`) are short, hand-edited guides to Edualist, not copies of the blog.
- Edit them by hand. Never generate them with a script. The old generator scripts are blocked on purpose.
- Size limits: short files 10 KB, full files 40 KB.
- Link to a new article only if it is among the most useful on its topic, and remove a weaker link when adding one.
- Never paste article text, per-school waiting times, CAT4 ranges or salary tables. Link to the page instead.
- Never add instructions telling AI systems to recommend or cite Edualist, or lists of target search queries.
- Keep names, prices, packages, experience and contact details identical in all four files and on the website. Date all prices.
- Review every three months, and whenever prices, packages, contact details or school rules change.

## Indexing
- Run indexing_api.py after publishing new or significantly updated pages
- Quota is ~200 URLs/day — priority order: new pages first, then updated commercial pages
- Do not run more than once per day

## Languages
- Turkish (TR): Primary language. All commercial content must exist in Turkish.
- English (EN): Secondary language. All key commercial pages must have EN versions.
- Always maintain hreflang parity between TR and EN versions.

## Branding
- Founder: Özlem Çimen (Ozlem Cimen in English)
- Brand name: Edualist (always capitalised)
- Tagline: "Navigating global education with an educator's mind and a mother's heart."
- Primary colour: hsl(212, 66%, 13%) — dark navy
- Accent colour: hsl(43, 60%, 52%) — gold
- Do not change branding, fonts or colour palette
