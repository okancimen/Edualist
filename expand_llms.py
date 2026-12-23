#!/usr/bin/env python3
"""
Expand all four llms files by extracting content from HTML files
that are currently missing, and improve existing entries with richer summaries.

Targets:
  - httpdocs/llms-full.txt          : add 4 missing TR articles
  - httpdocs/en/llms-full.txt       : add 14 missing EN articles
  - httpdocs/llms.txt               : add 5 missing TR article stubs
  - httpdocs/en/llms.txt            : add 7 missing EN article stubs
"""

# PROTECTED (Dec 2026): the llms files are now short, hand-edited guides.
# This old script would overwrite them, so it stops here. See CLAUDE.md, "LLM files".
raise SystemExit("Stopped: this old script would overwrite the hand-edited llms files. See CLAUDE.md, 'LLM files'.")


import re, os
from bs4 import BeautifulSoup

BASE = '/Users/okancimen/Documents/GitHub/new/Edualist/httpdocs'


# ─── HTML extraction ──────────────────────────────────────────────────────────

def parse_article(html_path, url, lang='en'):
    with open(html_path, encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    # Title
    h1 = soup.find(class_='blog-post-title')
    title = h1.get_text(strip=True) if h1 else ''
    if not title:
        og_title = soup.find('meta', property='og:title')
        title = og_title['content'] if og_title else ''

    # Description
    og_desc = soup.find('meta', property='og:description')
    description = og_desc['content'] if og_desc else ''

    # Dates
    pub = soup.find('meta', property='article:published_time')
    mod = soup.find('meta', property='article:modified_time')
    published = pub['content'] if pub else ''
    modified = mod['content'] if mod else ''

    # Body content
    body = soup.find(class_='blog-post-body')
    if not body:
        return None

    # Extract structured content: headings, paragraphs, lists, tables, FAQs
    sections = []

    # Q&A blocks (data-faq or faq-q/faq-a pattern)
    qa_pairs = []
    faq_items = body.find_all(class_='faq-item')
    for item in faq_items:
        q_el = item.find(class_='faq-q')
        a_el = item.find(class_='faq-a')
        if q_el and a_el:
            qa_pairs.append((q_el.get_text(strip=True), a_el.get_text(strip=True)))

    # Walk through body elements in order
    for el in body.children:
        if not hasattr(el, 'name') or el.name is None:
            continue

        tag = el.name
        text = el.get_text(separator=' ', strip=True)
        if not text or len(text) < 10:
            continue

        if tag in ('h2', 'h3', 'h4'):
            sections.append(f'\n## {text}\n')
        elif tag == 'p':
            # Skip very short or nav-like paragraphs
            if len(text) > 30:
                sections.append(text)
        elif tag in ('ul', 'ol'):
            items = [li.get_text(strip=True) for li in el.find_all('li') if li.get_text(strip=True)]
            for item in items:
                sections.append(f'- {item}')
        elif tag == 'table':
            # Extract table as markdown-ish text
            rows = []
            for tr in el.find_all('tr'):
                cells = [td.get_text(strip=True) for td in tr.find_all(['th', 'td'])]
                if cells:
                    rows.append(' | '.join(cells))
            if rows:
                sections.append('\n' + '\n'.join(rows) + '\n')
        elif tag in ('div', 'section'):
            # Callout/summary blocks
            classes = el.get('class', [])
            if any(c in classes for c in ['blog-summary', 'blog-callout', 'callout']):
                callout_text = el.get_text(separator=' ', strip=True)
                if len(callout_text) > 20:
                    sections.append(f'> {callout_text}')

    # Build final text
    body_text = '\n'.join(s for s in sections if s.strip())

    # Add Q&A pairs if found and not already in body
    if qa_pairs:
        qa_text = '\n\n## FAQ\n'
        for q, a in qa_pairs:
            qa_text += f'\n**Q: {q}**\nA: {a}\n'
        body_text += qa_text

    # Clean up excessive blank lines
    body_text = re.sub(r'\n{4,}', '\n\n\n', body_text)

    return {
        'title': title,
        'url': url,
        'description': description,
        'published': published,
        'modified': modified,
        'lang': 'English' if lang == 'en' else 'Turkish',
        'body': body_text.strip(),
    }


def format_entry(article):
    """Format a parsed article as an llms-full.txt section."""
    lines = []
    lines.append(f'## {article["title"]}')
    lines.append('')
    lines.append(f'URL: {article["url"]}')
    lines.append(f'Language: {article["lang"]}')
    if article['published']:
        lines.append(f'Published: {article["published"]}')
    if article['modified'] and article['modified'] != article['published']:
        lines.append(f'Updated: {article["modified"]}')
    lines.append('')
    if article['description']:
        lines.append(f'> {article["description"]}')
        lines.append('')
    lines.append(article['body'])
    lines.append('')
    return '\n'.join(lines)


# ─── Missing articles ─────────────────────────────────────────────────────────

TR_MISSING_FULL = [
    ('abu-dhabi-okul-ucretleri-2026-2027', 'https://www.edualist.com/blog/abu-dhabi-okul-ucretleri-2026-2027/'),
    ('dess-desc-dubai-incelemesi',          'https://www.edualist.com/blog/dess-desc-dubai-incelemesi/'),
    ('gems-world-academy-dubai-incelemesi', 'https://www.edualist.com/blog/gems-world-academy-dubai-incelemesi/'),
    ('raffles-world-academy-dubai-incelemesi', 'https://www.edualist.com/blog/raffles-world-academy-dubai-incelemesi/'),
]

EN_MISSING_FULL = [
    ('dess-desc-dubai-review',                  'https://www.edualist.com/en/blog/dess-desc-dubai-review/'),
    ('dubai-relocation-timeline-2027',           'https://www.edualist.com/en/blog/dubai-relocation-timeline-2027/'),
    ('dubai-residence-visa-guide',               'https://www.edualist.com/en/blog/dubai-residence-visa-guide/'),
    ('dubai-school-enrollment-documents-guide',  'https://www.edualist.com/en/blog/dubai-school-enrollment-documents-guide/'),
    ('dubai-special-education-sen-guide',        'https://www.edualist.com/en/blog/dubai-special-education-sen-guide/'),
    ('extracurricular-activities-university-application', 'https://www.edualist.com/en/blog/extracurricular-activities-university-application/'),
    ('gems-world-academy-dubai-review',          'https://www.edualist.com/en/blog/gems-world-academy-dubai-review/'),
    ('international-university-preparation-high-school', 'https://www.edualist.com/en/blog/international-university-preparation-high-school/'),
    ('is-your-child-ready-for-international-school', 'https://www.edualist.com/en/blog/is-your-child-ready-for-international-school/'),
    ('my-child-cant-learn-english',              'https://www.edualist.com/en/blog/my-child-cant-learn-english/'),
    ('my-child-is-changing-schools',             'https://www.edualist.com/en/blog/my-child-is-changing-schools/'),
    ('my-sons-english-was-good-enough',          'https://www.edualist.com/en/blog/my-sons-english-was-good-enough/'),
    ('raffles-world-academy-dubai-review',       'https://www.edualist.com/en/blog/raffles-world-academy-dubai-review/'),
    ('turkish-families-dubai-school-guide',      'https://www.edualist.com/en/blog/turkish-families-dubai-school-guide/'),
]

# ─── Missing stub descriptions for llms.txt index files ──────────────────────

TR_MISSING_INDEX = {
    'cocugum-ib-ye-basliyor': (
        'https://www.edualist.com/blog/cocugum-ib-ye-basliyor/',
        'Çocuğum IB\'ye Başlıyor: İlk Yıl Sizi Neyin Beklediğini Bilmeniz Gerekiyor',
        'IB\'ye yeni başlayan öğrenciler için ilk yılda karşılaşılan zorluklar: Extended Essay, TOK, iç değerlendirmeler ve ebeveyn desteği. IB akademik koçluk rehberi.',
    ),
    'cocugum-uluslararasi-okula-geciyor': (
        'https://www.edualist.com/blog/cocugum-uluslararasi-okula-geciyor/',
        'Çocuğum Uluslararası Okula Geçiyor: Ailelerin Bilmesi Gerekenler',
        'Türk çocukların uluslararası okul geçişinde yaşadıkları akademik ve sosyal uyum süreçleri; hazırlık adımları, ilk dönem destek planı ve ebeveyn rehberi.',
    ),
    'dubai-ib-okul-secimi': (
        'https://www.edualist.com/blog/dubai-ib-okul-secimi/',
        'Dubai\'de IB Okul Seçimi: Kapsamlı Rehber 2026',
        'Dubai\'deki IB okullarının karşılaştırması — DIA (tam IB, %96–98 geçiş oranı), GEMS World Academy, Nord Anglia, GEMS Wellington; IB vs A-Level karar çerçevesi, Türkçe dil seçeneği.',
    ),
    'dubai-ikamet-vize': (
        'https://www.edualist.com/blog/dubai-ikamet-vize/',
        'Dubai ve BAE İkamet Vizesi Rehberi 2026: Çalışma, Bağımlı ve Golden Visa',
        'Dubai\'ye taşınan aileler için kapsamlı vize rehberi: çalışma vizesi (AED 2.500–3.500), bağımlı aile vizesi (AED 2.000–2.800/kişi), Golden Visa (10 yıl, AED 2M mülk veya AED 30.000/ay gelir); Emirates ID süreci ve okul kaydı bağlantısı.',
    ),
    'ozel-ders-mi-akademik-koc-mu': (
        'https://www.edualist.com/blog/ozel-ders-mi-akademik-koc-mu/',
        'Özel Ders mi, Akademik Koç mu? Bu Farkı Bilmek Yüzlerce Saat Kazandırır',
        'Özel ders ve akademik koçluk arasındaki farklar: özel ders konu bazlı çalışırken akademik koçluk çalışma becerileri, motivasyon ve öğrenme stratejilerini geliştirir. Uluslararası okullarda hangi yaklaşımın daha etkili olduğu ve ne zaman hangisini seçmeniz gerektiği.',
    ),
}

EN_MISSING_INDEX = {
    'dubai-boarding-schools-guide': (
        'https://www.edualist.com/en/blog/dubai-boarding-schools-guide/',
        'Dubai Boarding Schools Guide 2026',
        'Guide to boarding schools in Dubai: Repton Dubai (AED 66,500–72,000/year on top of tuition), Abu Dhabi alternatives, and when UK boarding makes more sense than Dubai. Comparison of boarding vs day school for expat families.',
    ),
    'dubai-school-holidays': (
        'https://www.edualist.com/en/blog/dubai-school-holidays/',
        'Dubai School Holidays 2026-27 & 2027-28: Term Dates + UAE Public Holidays',
        'Dubai school holiday dates 2026-27 and 2027-28: term start/end, October and February half-terms, Ramadan breaks and UAE national days. Covers all curricula — British, IB, American — in one table.',
    ),
    'dubai-school-registration-season': (
        'https://www.edualist.com/en/blog/dubai-school-registration-season/',
        'Dubai School Registration Season: When Does It Open?',
        'When Dubai school registration opens each year: KHDA Outstanding schools typically open registration October–January for the following September. School-by-school timeline, what happens if you miss the window, and how to join a waiting list.',
    ),
    'how-to-apply-dubai-school': (
        'https://www.edualist.com/en/blog/how-to-apply-dubai-school/',
        'How to Apply to a Dubai International School: Step-by-Step Guide',
        'Complete guide to applying to a Dubai international school: document checklist (transcripts, apostille, Transfer Certificate, Emirates ID), online registration portals, CAT4 scheduling, interview prep and what happens after you apply.',
    ),
    'robert-kolej-fees-2026': (
        'https://www.edualist.com/en/blog/robert-kolej-fees-2026/',
        'Robert Kolej Fees 2026: Is Istanbul\'s Top School Still Worth It?',
        'Robert Kolej 2026-27 annual fee: TL 2,488,200 (~AED 182,000 equiv. at 13.65 TL/AED). Comparison with Dubai KHDA Outstanding schools — Dubai options cost 30–60% less while offering IB and British qualifications with international recognition.',
    ),
    'searching-for-turkish-school-dubai': (
        'https://www.edualist.com/en/blog/searching-for-turkish-school-dubai/',
        'Looking for a Turkish School in Dubai? What Expat Families Actually Find',
        'Turkish-language schooling options in Dubai: no official Turkish Ministry of Education school exists; Turkish families\' actual options (bilingual IB schools, Turkish Saturday school, private tutoring, home study); Turkish community resources in Dubai.',
    ),
    'turkey-to-dubai-international-school': (
        'https://www.edualist.com/en/blog/turkey-to-dubai-international-school/',
        'Moving from Turkey to Dubai: School Transition Guide for Families',
        'Practical guide for Turkish families transferring children from Turkish private schools to Dubai international schools: curriculum gap analysis, Turkish academic calendar vs Dubai term dates, document apostille process, EAL support strategy, and first-term adaptation plan.',
    ),
}


# ─── Append to llms-full.txt ──────────────────────────────────────────────────

def append_to_full(full_path, missing_list, blog_base, lang):
    added = []
    skipped = []

    with open(full_path, encoding='utf-8') as f:
        existing = f.read()

    with open(full_path, 'a', encoding='utf-8') as f:
        for slug, url in missing_list:
            html_path = os.path.join(blog_base, slug, 'index.html')
            if not os.path.exists(html_path):
                skipped.append(slug)
                continue
            # Skip if URL already present
            if url in existing:
                skipped.append(f'{slug} (already present)')
                continue

            article = parse_article(html_path, url, lang=lang)
            if not article or not article['body']:
                skipped.append(f'{slug} (no body content)')
                continue

            entry = format_entry(article)
            f.write(f'\n---\n\n{entry}')
            added.append(slug)

    return added, skipped


# ─── Update llms.txt index files ──────────────────────────────────────────────

def add_to_index(index_path, missing_dict, section_header, is_tr=False):
    """Append missing article entries under the appropriate section in llms.txt."""
    with open(index_path, encoding='utf-8') as f:
        content = f.read()

    additions = []
    for slug, (url, title, desc) in missing_dict.items():
        if url in content:
            continue
        if is_tr:
            additions.append(f'- [TR] [{title}]({url}): {desc}')
        else:
            additions.append(f'- [{title}]({url}): {desc}')

    if not additions:
        return 0

    # Insert before the Questions section or at end of blog section
    insert_before = '\n---\n\n## Questions This Site Answers'
    if insert_before in content:
        inject = '\n' + '\n'.join(additions) + '\n'
        content = content.replace(insert_before, inject + insert_before)
    else:
        content += '\n' + '\n'.join(additions) + '\n'

    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(content)

    return len(additions)


# ─── Main ─────────────────────────────────────────────────────────────────────

print('\n=== Expanding TR llms-full.txt ===')
added, skipped = append_to_full(
    full_path=os.path.join(BASE, 'llms-full.txt'),
    missing_list=TR_MISSING_FULL,
    blog_base=os.path.join(BASE, 'blog'),
    lang='tr',
)
print(f'  Added: {added}')
print(f'  Skipped: {skipped}')

print('\n=== Expanding EN articles into combined llms-full.txt ===')
added, skipped = append_to_full(
    full_path=os.path.join(BASE, 'llms-full.txt'),
    missing_list=EN_MISSING_FULL,
    blog_base=os.path.join(BASE, 'en', 'blog'),
    lang='en',
)
print(f'  Added: {added}')
print(f'  Skipped: {skipped}')

print('\n=== Adding missing entries to TR llms.txt ===')
n = add_to_index(
    index_path=os.path.join(BASE, 'llms.txt'),
    missing_dict=TR_MISSING_INDEX,
    section_header='### Akademik Koçluk & Ebeveyn',
    is_tr=True,
)
print(f'  Added {n} entries')

print('\n=== Adding missing entries to EN llms.txt ===')
n = add_to_index(
    index_path=os.path.join(BASE, 'en', 'llms.txt'),
    missing_dict=EN_MISSING_INDEX,
    section_header='### Dubai School Admissions & Selection',
    is_tr=False,
)
print(f'  Added {n} entries')

print('\n=== File sizes after expansion ===')
for path in [
    'llms.txt', 'llms-full.txt',
    'en/llms.txt', 'en/llms-full.txt',
]:
    full = os.path.join(BASE, path)
    lines = open(full).read().count('\n')
    size_kb = os.path.getsize(full) // 1024
    print(f'  {path}: {lines} lines, {size_kb} KB')
