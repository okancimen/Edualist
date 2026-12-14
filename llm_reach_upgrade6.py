#!/usr/bin/env python3
"""
Google Search Improvement — tasks 1, 3, 4, 5:
  1. Add `offers` to Course schema on TR homepage + add Course schema to EN homepage
  3. Add FAQPage schema to en/about page
  4. Fix 6 post titles that contain truncation ellipsis (… )
  5. Add loading=lazy to 1 missing img tag
"""

import os, re, json

BASE = '/Users/okancimen/Documents/GitHub/new/Edualist/httpdocs'

# ═══════════════════════════════════════════════════════════════════════════════
#  Task 1 — Course schema `offers`
# ═══════════════════════════════════════════════════════════════════════════════

# Pricing from the site: Relocation packages AED 3,500 / 7,000; Coaching 900 AED/mo
TR_COURSE_OFFERS = {
    'Akademik Koçluk & Özel Ders Desteği': {
        '@type': 'Offer',
        'priceCurrency': 'AED',
        'price': '900',
        'priceValidUntil': '2027-12-31',
        'url': 'https://www.edualist.com/tr/#services',
        'availability': 'https://schema.org/InStock',
    },
    'Eğitim Relokasyon Desteği': {
        '@type': 'Offer',
        'priceCurrency': 'AED',
        'price': '3500',
        'priceValidUntil': '2027-12-31',
        'url': 'https://www.edualist.com/tr/#services',
        'availability': 'https://schema.org/InStock',
    },
}

EN_COURSES = [
    {
        '@context': 'https://schema.org',
        '@type': 'Course',
        'name': 'Academic & Transition Coaching',
        'description': 'Weekly 1-to-1 online coaching for students transitioning into IB, A-Level or a new international curriculum — EAL support, study strategies and academic confidence.',
        'provider': {'@id': 'https://www.edualist.com/en/#business'},
        'educationalLevel': 'Primary and Secondary',
        'hasCourseInstance': {
            '@type': 'CourseInstance',
            'courseMode': 'online',
            'instructor': {'@id': 'https://www.edualist.com/en/#ozlem-cimen'},
            'inLanguage': ['en', 'tr'],
        },
        'offers': {
            '@type': 'Offer',
            'priceCurrency': 'AED',
            'price': '900',
            'priceValidUntil': '2027-12-31',
            'url': 'https://www.edualist.com/en/#services',
            'availability': 'https://schema.org/InStock',
        },
        'url': 'https://www.edualist.com/en/academic-coaching/',
    },
    {
        '@context': 'https://schema.org',
        '@type': 'Course',
        'name': 'Education Relocation Support',
        'description': 'In-depth student assessment, curriculum guidance, school shortlist (up to 4 schools) and admissions application support for families relocating abroad.',
        'provider': {'@id': 'https://www.edualist.com/en/#business'},
        'educationalLevel': 'K-12',
        'hasCourseInstance': {
            '@type': 'CourseInstance',
            'courseMode': 'online',
            'instructor': {'@id': 'https://www.edualist.com/en/#ozlem-cimen'},
            'inLanguage': ['en', 'tr'],
        },
        'offers': {
            '@type': 'Offer',
            'priceCurrency': 'AED',
            'price': '3500',
            'priceValidUntil': '2027-12-31',
            'url': 'https://www.edualist.com/en/#services',
            'availability': 'https://schema.org/InStock',
        },
        'url': 'https://www.edualist.com/en/international-school-consulting/',
    },
]


def fix_tr_course_offers():
    path = os.path.join(BASE, 'tr', 'index.html')
    with open(path, encoding='utf-8') as f:
        content = f.read()

    pattern = r'(<script type="application/ld\+json">)(.*?)(</script>)'
    blocks = list(re.finditer(pattern, content, re.DOTALL))
    changed = 0

    for m in blocks:
        block_text = m.group(2)
        if 'Course' not in block_text:
            continue
        try:
            d = json.loads(block_text)
        except Exception:
            continue

        if '@graph' not in d:
            continue

        modified = False
        for node in d['@graph']:
            if node.get('@type') != 'Course':
                continue
            if 'offers' in node:
                continue
            course_name = node.get('name', '')
            offers = TR_COURSE_OFFERS.get(course_name)
            if offers:
                node['offers'] = offers
                modified = True
                changed += 1

        if modified:
            new_block = json.dumps(d, indent=2, ensure_ascii=False)
            content = content[:m.start(2)] + new_block + content[m.end(2):]

    if changed:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
    print(f'  TR homepage: {changed} Course nodes updated with offers')


def add_en_course_schemas():
    path = os.path.join(BASE, 'en', 'index.html')
    with open(path, encoding='utf-8') as f:
        content = f.read()

    if '"@type": "Course"' in content:
        print('  EN homepage: Course schema already present')
        return

    inject = ''
    for course in EN_COURSES:
        inject += f'\n  <script type="application/ld+json">\n{json.dumps(course, indent=2, ensure_ascii=False)}\n  </script>\n'

    content = content.replace('</body>', inject + '</body>', 1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'  EN homepage: {len(EN_COURSES)} Course schemas added with offers')


# ═══════════════════════════════════════════════════════════════════════════════
#  Task 3 — FAQPage on en/about
# ═══════════════════════════════════════════════════════════════════════════════

EN_ABOUT_FAQ = {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    'mainEntity': [
        {
            '@type': 'Question',
            'name': 'Who is Özlem Çimen?',
            'acceptedAnswer': {
                '@type': 'Answer',
                'text': 'Özlem Çimen is an international education consultant with over 20 years of experience teaching and leading at prestigious schools including TED Istanbul College, ENKA Schools and IICS in Dubai. She holds a Marketing MBA from the USA, a Differentiated Instruction certificate from Harvard Graduate School of Education, and deep IB curriculum expertise. As an expat mother who has lived in Singapore, Myanmar, France, Azerbaijan and Dubai, she understands firsthand the challenges families face when relocating internationally.',
            },
        },
        {
            '@type': 'Question',
            'name': 'What schools has Özlem Çimen worked at?',
            'acceptedAnswer': {
                '@type': 'Answer',
                'text': 'Özlem Çimen has worked at TED Istanbul College and ENKA Schools in Istanbul, and at IICS (Istanbul International Community School) in Dubai, serving as an English teacher, department head and school administrator across these institutions.',
            },
        },
        {
            '@type': 'Question',
            'name': 'What certifications does Özlem Çimen hold?',
            'acceptedAnswer': {
                '@type': 'Answer',
                'text': 'Özlem Çimen holds a Harvard Graduate School of Education certificate in Differentiated Instruction, an IB curriculum specialisation, and a Marketing MBA from the United States. She also has hands-on experience as an expat parent navigating international school systems across five countries.',
            },
        },
        {
            '@type': 'Question',
            'name': 'How many families has Özlem Çimen helped through Edualist?',
            'acceptedAnswer': {
                '@type': 'Answer',
                'text': 'Through Edualist, Özlem Çimen has helped more than 100 Turkish families worldwide — primarily in Dubai — to successfully navigate the international school selection and admissions process.',
            },
        },
    ],
}


def add_en_about_faqpage():
    path = os.path.join(BASE, 'en', 'about', 'index.html')
    with open(path, encoding='utf-8') as f:
        content = f.read()

    if 'FAQPage' in content:
        print('  en/about: FAQPage already present')
        return

    inject = f'\n  <script type="application/ld+json">\n{json.dumps(EN_ABOUT_FAQ, indent=2, ensure_ascii=False)}\n  </script>\n'
    content = content.replace('</body>', inject + '</body>', 1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print('  en/about: FAQPage schema added (4 Q&A)')


# ═══════════════════════════════════════════════════════════════════════════════
#  Task 4 — Fix 6 truncated post titles
# ═══════════════════════════════════════════════════════════════════════════════

TITLE_FIXES = {
    'httpdocs/en/blog/nord-anglia-dubai-review/index.html': (
        'Nord Anglia Dubai 2026: Fees, IB &amp; A-Level Results&#8230; | Edualist',
        'Nord Anglia Dubai 2026: Fees, IB &amp; A-Level Review | Edualist',
    ),
    'httpdocs/en/blog/my-childs-character-strengths/index.html': (
        "My Child&#8217;s Character Strengths: 24 Examples, Signs &amp; Free VIA&#8230;",
        "My Child&#8217;s Character Strengths: 24 Examples &amp; Free VIA Test",
    ),
    'httpdocs/en/blog/gems-world-academy-dubai-review/index.html': (
        'GEMS World Academy Dubai Review 2026: IB Scores, Fees &amp; Expat&#8230;',
        'GEMS World Academy Dubai 2026: IB, Fees &amp; KHDA Review | Edualist',
    ),
    'httpdocs/en/blog/dubai-vs-abu-dhabi-cost-of-living/index.html': (
        'Dubai vs Abu Dhabi 2026: Cost of Living, Schools &amp;&#8230; | Edualist',
        'Dubai vs Abu Dhabi 2026: Schools &amp; Cost of Living | Edualist',
    ),
    'httpdocs/blog/dess-desc-dubai-incelemesi/index.html': (
        'DESS &amp; DESC Dubai &#304;ncelemesi 2026: KHDA Outstanding, &#220;cretler&#8230;',
        'DESS &amp; DESC Dubai &#304;ncelemesi 2026: KHDA, &#220;cretler, G&#246;r&#252;&#351;ler',
    ),
    'httpdocs/en/blog/dess-desc-dubai-review/index.html': (
        'DESS &amp; DESC Dubai Review 2026: Outstanding British Schools at&#8230;',
        'DESS &amp; DESC Dubai Review 2026: Fees &amp; KHDA Outstanding',
    ),
}


def fix_truncated_titles():
    fixed = 0
    for rel_path, (old_title, new_title) in TITLE_FIXES.items():
        fp = os.path.join('/Users/okancimen/Documents/GitHub/new/Edualist', rel_path)
        with open(fp, encoding='utf-8') as f:
            content = f.read()

        # Try the encoded version first, then a raw version with actual Unicode chars
        old_tag = f'<title>{old_title}</title>'
        new_tag = f'<title>{new_title}</title>'

        if old_tag in content:
            content = content.replace(old_tag, new_tag, 1)
            with open(fp, 'w', encoding='utf-8') as f:
                f.write(content)
            # Verify length after decode
            decoded = re.sub(r'&amp;', '&', re.sub(r'&#\d+;', 'X', new_title))
            print(f'  {rel_path.split("httpdocs/")[-1]}: {len(decoded)}c — fixed')
            fixed += 1
        else:
            # Try regex with the actual Unicode characters
            m = re.search(r'<title>([^<]+)</title>', content)
            if m:
                current = m.group(1)
                if '…' in current or '…' in current:
                    # Replace just the ellipsis and trailing content
                    clean = re.sub(r'[……].*$', '', current).strip()
                    # Apply our fix by rebuilding
                    content = content.replace(f'<title>{current}</title>', f'<title>{new_title}</title>', 1)
                    with open(fp, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f'  {rel_path.split("httpdocs/")[-1]}: fixed (unicode path)')
                    fixed += 1
                else:
                    print(f'  {rel_path.split("httpdocs/")[-1]}: SKIP — title already clean: {current[:60]}')
            else:
                print(f'  {rel_path.split("httpdocs/")[-1]}: SKIP — title not found')

    return fixed


# ═══════════════════════════════════════════════════════════════════════════════
#  Task 5 — Add loading=lazy to 1 missing img
# ═══════════════════════════════════════════════════════════════════════════════

def fix_lazy_loading():
    path = os.path.join(BASE, 'blog/dubai-turk-okulu-arayanlara/index.html')
    with open(path, encoding='utf-8') as f:
        content = f.read()

    # Find img tags without loading=
    imgs = re.findall(r'<img(?![^>]*loading=)[^>]+>', content)
    if not imgs:
        print('  dubai-turk-okulu-arayanlara: all imgs already have loading= attribute')
        return

    new_content = content
    for img in imgs:
        # Insert loading="lazy" before the closing >
        fixed_img = img[:-1] + ' loading="lazy">'
        if img.endswith('/>'):
            fixed_img = img[:-2] + ' loading="lazy"/>'
        new_content = new_content.replace(img, fixed_img, 1)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f'  dubai-turk-okulu-arayanlara: {len(imgs)} img(s) → loading="lazy" added')


# ═══════════════════════════════════════════════════════════════════════════════
#  Main
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    print(f'\n{"="*60}')
    print('Task 1 — Course schema: add offers')
    print('='*60)
    fix_tr_course_offers()
    add_en_course_schemas()

    print(f'\n{"="*60}')
    print('Task 3 — en/about: add FAQPage schema')
    print('='*60)
    add_en_about_faqpage()

    print(f'\n{"="*60}')
    print('Task 4 — Fix 6 truncated post titles')
    print('='*60)
    fix_truncated_titles()

    print(f'\n{"="*60}')
    print('Task 5 — Fix missing loading=lazy')
    print('='*60)
    fix_lazy_loading()

    print('\nDone.')
