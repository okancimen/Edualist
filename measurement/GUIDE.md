# Edualist measurement guide

Written 23 December 2026. Baseline period: 25 November to 22 December 2026.

## 1. What was found and what changed

| Area | What was there | Problem | Now | Status |
|---|---|---|---|---|
| Abu Dhabi forms (TR, EN) | Form sends `abudhabi-consultation` / `abudhabi-en-consultation` | `mail.php` rejected both as "Unknown type". Every enquiry since the pages were added on 21 Dec failed | Both types accepted | Done |
| GA4 `G-5KG3GY4CNJ`, Ads `AW-18221941570`, Clarity `yf8tc516c9` | About a dozen inline versions on 335 pages | Hard to keep consistent. No double loading was found | Same accounts, one file: `httpdocs/assets/measure.js` | Done |
| Google Tag Manager | Not installed | None | Not added | No action |
| Search Console | Domain property, verified | None | Unchanged | No action |
| Consent | None. Tags started on the first scroll or tap; Clarity after 5 seconds | Policy mentioned only Google Analytics and called the data anonymous | Since 25 Dec 2026 there is no cookie bar: tags run for everyone who has not chosen "Reject" in Cookie settings. To bring the bar back, set `ASK_CONSENT = true` in `measure.js` and restore the policy wording | Owner's decision, legal check advised |
| Form events | A different event per form | Only `consultation_form_submit` was a key event, so other forms were missed | `generate_lead` for every enquiry form, after the server confirms | Done |
| Consulting page form | No message if sending failed | Family would think it had been sent | Error message shown | Done |
| WhatsApp | 220 links tracked by hand | 78 pages had no tracking; 4 links had broken text; 5 pages had an invisible button; 15 had a second, hidden button | One rule for every link; texts match the page topic | Done |
| Email, language, package, pricing, service events | None | Not measured | Added | Done |
| Edua | `chatbot_open` counted as a key event | Opening the window is not a conversation | `edubot_start` when the visitor clicks into the chat | Done, approximate |
| Personal data in web addresses | Full address sent to Google | An email in a link's query string would have been sent | Unknown query parameters are removed before Analytics and Ads see them | Done |
| Coaching pages (TR, EN) | No enquiry form; package buttons left the site | Enquiries could not be measured | Form added; package buttons lead to it with the package selected. EduEntry assessment buttons unchanged | Done |
| School transfer pages | A different WhatsApp number | Enquiries went to another phone | Now +971 50 270 9379 | Done |
| Floating WhatsApp button | Missing on 38 articles; hidden behind Edua on 4 | No quick way to write from those pages | On all 312 pages | Done |
| Top menu | See-through while scrolling on 18 articles; phone menu did not open on 14 pages; language button did nothing or led to the wrong page on about 30 | Hard to read and to move around | Solid on all 312 pages; every phone menu opens; language buttons lead to the matching page | Done |
| Edua button | No styling on 14 pages; click did nothing on 142 articles | Visitors could not open the chat | Floats and opens on 310 pages; the two school finder pages have the chat built in instead | Done |
| Phone layout | 36 of 312 pages were wider than a phone screen, including both homepages and coaching pages | The WhatsApp button was partly or fully off screen | All 312 pages fit a 390-pixel screen | Done |
| Booking tool, downloadable guides | None on the site | `consultation_booked` and `guide_download` have nothing to measure | Not added | Not applicable |

## 2. Events

Sent unless the visitor rejected cookies. One click produces one event.

| Event | When | Extra parameters | Key event? |
|---|---|---|---|
| `generate_lead` | Server confirmed an enquiry form | `form_id`, `lead_channel`, `cta_location`, `package_type` | **Yes** |
| `whatsapp_click` | Any WhatsApp link | `cta_location`, `lead_channel` | Yes, but report it separately: it is not an enquiry |
| `webinar_form_submit` | Server confirmed a webinar sign-up | `form_id` | Optional |
| `form_submit` | Same moment as the two form events above | `form_id` | **No** (would double count) |
| `form_start` | GA4's own automatic event | `form_id` | No |
| `select_package` | Button inside a package table | `package_type`, `cta_location` | No |
| `consultation_click` | Button or link to an enquiry form | `cta_location` | No |
| `email_click` | Email address | `cta_location` | No |
| `view_pricing` | Package table seen, once per page per visit | none | No |
| `view_service` | Service page seen, once per page per visit | none | No |
| `cta_click` | Other sales buttons (city pages, coaching, EduEntry) | `link_target`, `cta_location` | No |
| `language_switch` | TR/EN button | `to_language` | No |
| `chatbot_open`, `edubot_start` | Edua opened / visitor clicked into it | `cta_location` | No |

Older events kept: `eduentry_cta_click`, `coaching_cta_click`, `blog_eduentry_click`, `blog_eduentry_sample_report`, `blog_scroll_depth`, `blog_read_complete`, `pricing_tab_click`, `webinar_dialog_open`.
Retired: `consultation_form_submit`, `consult_form_submit`, `dubai_form_submit`, `abudhabi_form_submit`, `abudhabi_en_form_submit` (now `generate_lead`), `blog_cta_click`, `blog_dubai_cta_click`.

Every event also carries `page_language`, `page_path`, `page_type`, `service_type`, `landing_page`, `lead_source`, `lead_medium` and, where the address shows it, `emirate`, `curriculum`, `school_category`, `lead_campaign`.

`lead_source`, `lead_medium` and `lead_campaign` replace the requested `campaign_source`, `campaign_medium` and `campaign_name`. GA4 reserves those names and would overwrite its own traffic sources.

## 3. Steps in Google Analytics (Admin, property "Edualist")

1. **After the first real enquiry**: Data display > Events: mark `generate_lead` as a key event. Keep `whatsapp_click`. Remove the star from `chatbot_open` and `consultation_form_submit`.
2. Data display > Custom definitions > Create, scope **Event**, for each: `page_language`, `page_type`, `service_type`, `emirate`, `cta_location`, `lead_channel`, `package_type`. They only collect from the day they are created.
3. Data collection and modification > Data collection: turn **off** user-provided data collection. The live tag shows automatic detection is active (`ec_mode=a`). It can send scrambled emails and phone numbers to Google, and the website cannot switch it off.
4. Data collection and modification > Data retention: check it says **14 months**. The privacy policy promises this.
5. Test: open `https://www.edualist.com/tr/dubai/?ga_debug=1`, and click WhatsApp. The event should appear in Admin > DebugView.

**Google Ads:** Goals > Settings: turn off automatic enhanced conversions. Goals > Conversions: set the WhatsApp action and the blog button action (label `YZxyCOLI6cQcEMKG8_BD`) to **Secondary**. Both are clicks, not enquiries.

## 4. Search Console

The API gives the status of single addresses, not the site totals. Total indexed and non-indexed pages, "crawled, not indexed" and soft 404 lists can't be verified here. To analyse them: Search Console > Indexing > Pages > Export, and share the file.

Checked one by one on 23 December 2026:

| URL | Language | Page type | Indexing status | Priority | Action |
|---|---|---|---|---|---|
| /tr/ | TR | Homepage | Indexed | High | None |
| /en/ | EN | Homepage | Indexed | High | None |
| /tr/dubai/ | TR | Service | Not indexed: Google still prefers the old `/dubai/` | **Highest** | Request indexing by hand |
| /en/dubai/ | EN | Service | Indexed | High | Needs authority: position 36 |
| /tr/abu-dhabi/ | TR | Service | Indexed | High | None |
| /en/abu-dhabi/ | EN | Service | Unknown to Google | **High** | Request indexing by hand |
| /tr/uluslararasi-okul-danismanligi/ | TR | Service | Indexed | High | None |
| /en/international-school-consulting/ | EN | Service | Indexed | High | Position 41 |
| /tr/dubai/okul-degistirme/ | TR | Service | Indexed | High | None |
| /en/dubai/school-transfer/ | EN | Service | Discovered, not indexed | High | Request indexing by hand |
| /tr/uluslararasi-akademik-kocluk/ | TR | Service | Indexed | Medium | None |
| /tr/neden-biz/ | TR | Trust | Indexed | Medium | None |
| /tr/okul-ucretleri-karsilastirma/ | TR | Fees tool | Indexed | Medium | None |
| /tr/ozel-okul-ucretleri-karsilastirma-2026/ | TR | Fees tool | Unknown to Google (old address still shown) | Medium | Request indexing |
| /tr/blog/dubai-okul-kayit-rehberi/ | TR | Article | Indexed | High | None |
| /tr/blog/dubai-okul-ucretleri-2026/ | TR | Article | Indexed | High | None |
| /tr/blog/dubai-turk-aileler-okul-rehberi/ | TR | Article | Indexed | High | None |
| /tr/blog/khda-notu-nedir/ | TR | Article | Indexed | Medium | None |
| /tr/blog/abu-dhabi-okul-danismanligi/ | TR | Article | Not indexed: Google still prefers the old `/blog/` address | Medium | Wait for recrawl |
| /en/blog/how-to-apply-dubai-school/ | EN | Article | Indexed | Medium | Overlaps with the next page |
| /en/blog/dubai-school-registration/ | EN | Article | Indexed | Medium | Both show for "how to apply school admission dubai" |
| /en/blog/dubai-school-fees-2026/ | EN | Article | Indexed | Medium | None |
| /en/blog/what-is-a-khda-rating/ | EN | Article | Indexed | Medium | None |
| /en/blog/turkish-families-dubai-school-guide/ | EN | Article | Unknown to Google | Medium | Request indexing |

By hand: paste the address in the top search box of Search Console, then **Request indexing**.

## 5. Which Turkish page answers which search

| Search | Page | Note |
|---|---|---|
| Dubai okul kayıt danışmanlığı, Dubai okul danışmanı | /tr/dubai/ | |
| Dubai uluslararası okul kayıtları, Dubai özel okul kayıtları | /tr/blog/dubai-okul-kayit-rehberi/ | Guide; links to /tr/dubai/ |
| Dubai Türk aileler için okul | /tr/blog/dubai-turk-aileler-okul-rehberi/ | |
| Dubai okul ücretleri | /tr/blog/dubai-okul-ucretleri-2026/ | `/tr/blog/dubai-okul-ucretleri-tl/` stays on "TL" searches |
| Dubai'de çocuklar için okul seçimi | /tr/blog/dubai-okul-seciminde-5-hata/ | Closest match; no page owns this search |
| Abu Dhabi okul kayıt danışmanlığı | /tr/abu-dhabi/ | The blog guide of the same name must stay informational |

In the last 90 days Search Console listed almost no searches with "danışman" and "Dubai" together. These service searches look very small, or Google is hiding them for privacy. The fee, registration and "Türk okulu" articles are the realistic way in.

## 6. From search to customer

| Step | Measured in | Exact or partial |
|---|---|---|
| Google impressions and clicks | Search Console | Exact |
| Visit, service view, pricing view, button click | GA4 | Everyone except visitors who rejected cookies or block tracking |
| Enquiry form sent | Enquiry email with Lead ID | Exact |
| WhatsApp conversation | Lead register, by hand | Exact if every chat is entered |
| Qualified, consultation, customer, revenue | Lead register, by hand | Exact if kept up to date |

Count enquiries from the **register**, not GA4. Use GA4 to compare pages and channels.

**How the two connect:** each enquiry email ends with a Lead ID, the form page, landing page, source and button clicked. Copy these into `lead-register.xlsx`. The Lead ID is never sent to Google, so no analytics record can be traced to a family. If a visitor rejects cookies, the email describes only the current page.

## 7. Lead register

`measurement/lead-register.xlsx` has the requested fields, the nine statuses as a menu, and a monthly summary that calculates itself. Upload it to Google Drive, open it as a Google Sheet, and share it only with the people who handle enquiries. Do not write names, contact details or children's details in it. Never commit a filled-in copy to GitHub. No paid CRM is needed at the current volume (3 form enquiries in 28 days).

## 8. Looker Studio dashboard

At lookerstudio.google.com: Create > Report, then add three sources: **Search Console** (site impression, and URL impression as a second source), **Google Analytics** ("Edualist"), and **Google Sheets** (the register, tabs "Leads" and "Monthly"). All are free.

| Page | Charts | Source |
|---|---|---|
| Overview | Organic clicks, qualified leads, customers, revenue, enquiry-to-customer rate, change on last month | SC + register |
| Search | Clicks, impressions, CTR, position; by country; by landing page; TR and EN (page contains `/tr/` or `/en/`); brand (query contains `edualist`, `özlem`, `ozlem`) | SC |
| Website | Users, engaged sessions, top landing pages, `view_service`, `view_pricing`, language, device | GA4 |
| Conversions | `generate_lead`, `whatsapp_click`, `email_click`, each by landing page, `page_language`, `service_type`, channel | GA4 |
| Business | Leads by status, customers, revenue by source, landing page and package, average customer value | Register (typed by hand) |

- Indexed page totals are not available to Looker Studio. Type them in monthly from Search Console.
- Filter GA4 charts to exclude Direct before 23 December 2026: 707 Direct sessions had only 40 engaged ones, mostly from countries that look like automated traffic.

## 9. Sales pages: what is still missing

1. **School transfer pages (TR, EN)** have no form and no price.
2. **English service pages** (Dubai, Abu Dhabi, consulting) have no testimonials. Add only genuine, approved ones.
3. A booking tool would make `consultation_booked` measurable. Needs a decision; some are free.

## 10. Review after 30 days

GA4 numbers will drop once visitors are asked for permission. Do not compare them with the period before; use Search Console and the register.

| Check | Starting point (25 Nov to 22 Dec 2026) |
|---|---|
| Non-brand clicks / impressions / CTR / position | 635 / 61,067 / 1.04% / 9.6 |
| Brand clicks / impressions | 6 / 18 |
| Clicks from Türkiye / UAE | 304 / 114 |
| Form enquiries recorded in GA4 | 3 |
| WhatsApp clicks (78 pages untracked) | 6 |
| Organic sessions, engaged | 683, of which 430 engaged |
| Five pages not indexed that matter most | /tr/dubai/, /en/abu-dhabi/, /en/dubai/school-transfer/, /tr/ozel-okul-ucretleri-karsilastirma-2026/, /en/blog/turkish-families-dubai-school-guide/ |
| Qualified leads, customers, revenue | Not known; starts with the register |

Questions to answer: which landing pages brought enquiries, which language and service, how many WhatsApp clicks became conversations, and how many enquiries became customers. With numbers this small, look at each enquiry rather than percentages.
