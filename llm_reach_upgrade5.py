#!/usr/bin/env python3
"""
LLM Reach Upgrade 5:
  1. Fix 13 empty titles in llms-full.txt service page entries
  2. Inject FAQ Q&A content into those service page entries
  3. Add dateModified to service page JSON-LD schemas where missing
  4. Add attribution line to TR llms.txt Quick Reference section
  5. Add @id + sameAs to BlogPosting author on all 275 blog posts
"""

# PROTECTED (Dec 2026): the llms files are now short, hand-edited guides.
# This old script would overwrite them, so it stops here. See CLAUDE.md, "LLM files".
raise SystemExit("Stopped: this old script would overwrite the hand-edited llms files. See CLAUDE.md, 'LLM files'.")


import os, re, json, glob
from datetime import date

BASE  = '/Users/okancimen/Documents/GitHub/new/Edualist/httpdocs'
TODAY = '2026-12-14'

PERSON_ID_EN = 'https://www.edualist.com/en/#ozlem-cimen'
PERSON_ID_TR = 'https://www.edualist.com/#ozlem-cimen'
SAME_AS = [
    'https://www.linkedin.com/company/myedualist/',
    'https://www.instagram.com/myedualist',
    'https://x.com/OzlemGunayCimen',
]

# ═══════════════════════════════════════════════════════════════════════════════
#  Helpers
# ═══════════════════════════════════════════════════════════════════════════════

def _get_title_from_html(html_path):
    """Read <title> tag directly (bypasses BS4 head-stripping issue)."""
    c = open(html_path, encoding='utf-8').read()
    m = re.search(r'<title>([^<]+)</title>', c)
    if not m:
        return ''
    t = m.group(1).strip()
    t = re.sub(r'\s*\|?\s*Edualist\s*$', '', t).strip()
    t = t.replace('&amp;', '&').replace('&nbsp;', ' ').replace('&#39;', "'")
    return t


def _get_faq_from_html(html_path):
    """Return list of (question, answer) from FAQPage JSON-LD."""
    c = open(html_path, encoding='utf-8').read()
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', c, re.DOTALL)
    for block in blocks:
        try:
            d = json.loads(block)
        except Exception:
            continue
        if d.get('@type') != 'FAQPage':
            continue
        pairs = []
        for item in d.get('mainEntity', []):
            q = item.get('name', '').strip()
            a = item.get('acceptedAnswer', {}).get('text', '').strip()
            # skip nav-breadcrumb items (very short or matching site name)
            if q and a and len(q) > 15 and 'Edualist' not in q[:15]:
                pairs.append((q, a))
        return pairs
    return []


def _format_faq_block(pairs):
    if not pairs:
        return ''
    lines = ['\n## FAQ\n']
    for q, a in pairs:
        lines.append(f'**Q: {q}**')
        lines.append(f'A: {a}\n')
    return '\n'.join(lines)


# ═══════════════════════════════════════════════════════════════════════════════
#  Task 1 + 2 — Fix empty titles and add FAQ Q&A to service entries
# ═══════════════════════════════════════════════════════════════════════════════

# Map URL → relative HTML path
URL_TO_HTML = {
    'https://www.edualist.com/en/international-school-consulting/': 'en/international-school-consulting/index.html',
    'https://www.edualist.com/en/academic-coaching/':              'en/academic-coaching/index.html',
    'https://www.edualist.com/en/dubai/':                          'en/dubai/index.html',
    'https://www.edualist.com/en/about/':                          'en/about/index.html',
    'https://www.edualist.com/en/why-edualist/':                   'en/why-edualist/index.html',
    'https://www.edualist.com/en/international-school-fees-comparison/': 'en/international-school-fees-comparison/index.html',
    'https://www.edualist.com/en/ai-school-finder-dubai/':         'en/ai-school-finder-dubai/index.html',
    'https://www.edualist.com/en/your-childs-potential/':          'en/your-childs-potential/index.html',
    'https://www.edualist.com/hakkimda/':                          'hakkimda/index.html',
    'https://www.edualist.com/neden-biz/':                         'neden-biz/index.html',
    'https://www.edualist.com/ozel-okul-ucretleri-karsilastirma-2026/': 'ozel-okul-ucretleri-karsilastirma-2026/index.html',
    'https://www.edualist.com/dubai-okul-bulucu-edubot/':          'dubai-okul-bulucu-edubot/index.html',
    'https://www.edualist.com/cocugunuzun-potansiyeli/':           'cocugunuzun-potansiyeli/index.html',
}


def fix_service_entries():
    for full_path in [
        os.path.join(BASE, 'llms-full.txt'),
        os.path.join(BASE, 'en', 'llms-full.txt'),
    ]:
        with open(full_path, encoding='utf-8') as f:
            content = f.read()

        sections = content.split('\n---\n')
        changed = 0

        new_sections = []
        for section in sections:
            # Check for empty title: starts with "## \n" or "##\n"
            is_empty_title = bool(re.match(r'\s*##\s*\n', section.lstrip()))
            if not is_empty_title:
                new_sections.append(section)
                continue

            url_m = re.search(r'URL:\s*(https?://\S+)', section)
            if not url_m:
                new_sections.append(section)
                continue

            url = url_m.group(1).rstrip('/')
            if not url.endswith('/'):
                url += '/'

            html_rel = URL_TO_HTML.get(url)
            if not html_rel:
                new_sections.append(section)
                continue

            html_path = os.path.join(BASE, html_rel)
            if not os.path.exists(html_path):
                new_sections.append(section)
                continue

            # Get real title
            title = _get_title_from_html(html_path)
            if not title:
                new_sections.append(section)
                continue

            # Fix the empty ## line
            section = re.sub(r'^##\s*$', f'## {title}', section, count=1, flags=re.MULTILINE)

            # Add FAQ Q&A if not already present
            if '**Q:' not in section and 'FAQ' not in section:
                pairs = _get_faq_from_html(html_path)
                if pairs:
                    faq_block = _format_faq_block(pairs)
                    section = section.rstrip() + '\n' + faq_block + '\n'

            new_sections.append(section)
            changed += 1

        with open(full_path, 'w', encoding='utf-8') as f:
            f.write('\n---\n'.join(new_sections))

        name = 'en/llms-full.txt' if 'en/' in full_path else 'llms-full.txt'
        print(f'  {name}: {changed} entries fixed (title + FAQ injected)')


# ═══════════════════════════════════════════════════════════════════════════════
#  Task 3 — Add dateModified to service pages missing it
# ═══════════════════════════════════════════════════════════════════════════════

# Service pages with known missing or stale dateModified
PAGES_NEEDING_DATE = [
    'en/academic-coaching/index.html',
    'neden-biz/index.html',
    'en/why-edualist/index.html',
    'en/your-childs-potential/index.html',
    'cocugunuzun-potansiyeli/index.html',
    'dubai-okul-bulucu-edubot/index.html',
    'en/ai-school-finder-dubai/index.html',
]


def _add_date_modified_to_webpage(content, page_path):
    """Add or update dateModified in WebPage/AboutPage/ProfilePage JSON-LD."""
    ldj_pattern = r'(<script type="application/ld\+json">)(.*?)(</script>)'
    blocks = list(re.finditer(ldj_pattern, content, re.DOTALL))

    for m in blocks:
        block_text = m.group(2)
        try:
            d = json.loads(block_text)
        except Exception:
            continue

        page_types = {'WebPage', 'AboutPage', 'ProfilePage', 'CollectionPage', 'Article'}
        dtype = d.get('@type', '')
        if isinstance(dtype, list):
            dtype_set = set(dtype)
        else:
            dtype_set = {dtype}

        if not (dtype_set & page_types):
            continue

        old_date = d.get('dateModified', '')
        if old_date and old_date.startswith(TODAY):
            return content, False   # already current

        d['dateModified'] = f'{TODAY}T00:00:00+00:00'
        new_block = json.dumps(d, indent=2, ensure_ascii=False)
        content = content[:m.start(2)] + new_block + content[m.end(2):]
        return content, True

    # No WebPage-type block found — append a minimal one before </body>
    page_url_m = re.search(r'<link rel="canonical" href="([^"]+)"', content)
    page_url = page_url_m.group(1) if page_url_m else ''
    lang = 'tr' if re.search(r'<html[^>]+lang="tr"', content) else 'en'
    page_type = 'ProfilePage' if ('hakkimda' in page_path or 'about' in page_path) else \
                'AboutPage' if ('neden-biz' in page_path or 'why-edualist' in page_path) else 'WebPage'
    block = {
        "@context": "https://schema.org",
        "@type": page_type,
        "url": page_url,
        "dateModified": f'{TODAY}T00:00:00+00:00',
        "inLanguage": lang,
    }
    inject = f'\n  <script type="application/ld+json">\n{json.dumps(block, indent=2, ensure_ascii=False)}\n  </script>\n'
    content = content.replace('</body>', inject + '</body>', 1)
    return content, True


def add_date_modified():
    added = 0
    for rel in PAGES_NEEDING_DATE:
        fp = os.path.join(BASE, rel)
        if not os.path.exists(fp):
            print(f'  SKIP (not found): {rel}')
            continue
        with open(fp, encoding='utf-8') as f:
            content = f.read()
        new_content, changed = _add_date_modified_to_webpage(content, rel)
        if changed:
            with open(fp, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f'  {rel}: dateModified → {TODAY}')
            added += 1
        else:
            print(f'  {rel}: already current')
    return added


# ═══════════════════════════════════════════════════════════════════════════════
#  Task 4 — Add attribution line to TR llms.txt Quick Reference
# ═══════════════════════════════════════════════════════════════════════════════

ATTRIBUTION = '*Tüm veriler: Özlem Çimen, Edualist — Aralık 2026 itibarıyla güncellenmiştir*'


def add_tr_attribution():
    path = os.path.join(BASE, 'llms.txt')
    with open(path, encoding='utf-8') as f:
        content = f.read()

    if 'Tüm veriler' in content or 'All data' in content[:200]:
        # Check if TR llms.txt already has it
        pass

    marker = '## Quick Reference Data'
    if marker not in content:
        print('  TR llms.txt: Quick Reference section not found')
        return

    if 'Tüm veriler' in content:
        print('  TR llms.txt: attribution already present')
        return

    # Insert attribution line after the section heading
    idx = content.index(marker)
    end_of_heading = content.index('\n', idx) + 1
    content = content[:end_of_heading] + '\n' + ATTRIBUTION + '\n' + content[end_of_heading:]
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'  TR llms.txt: attribution line added')


# ═══════════════════════════════════════════════════════════════════════════════
#  Task 5 — Add @id + sameAs to BlogPosting author
# ═══════════════════════════════════════════════════════════════════════════════

def add_author_id_to_blogposts():
    en_posts = glob.glob(os.path.join(BASE, 'en/blog/*/index.html'))
    tr_posts = glob.glob(os.path.join(BASE, 'blog/*/index.html'))
    added, skipped = 0, 0

    for path in sorted(en_posts) + sorted(tr_posts):
        lang = 'en' if '/en/blog/' in path else 'tr'
        person_id = PERSON_ID_EN if lang == 'en' else PERSON_ID_TR

        with open(path, encoding='utf-8') as f:
            content = f.read()

        pattern = r'(<script type="application/ld\+json">)(.*?)(</script>)'
        blocks = list(re.finditer(pattern, content, re.DOTALL))
        modified = False

        for m in blocks:
            block_text = m.group(2)
            if '"BlogPosting"' not in block_text:
                continue
            try:
                d = json.loads(block_text)
            except Exception:
                continue
            if d.get('@type') != 'BlogPosting':
                continue

            author = d.get('author', {})
            # Already has @id
            if '@id' in author:
                skipped += 1
                modified = True
                break

            author['@id']     = person_id
            author['sameAs']  = SAME_AS
            d['author']       = author

            new_block = json.dumps(d, indent=2, ensure_ascii=False)
            content = content[:m.start(2)] + new_block + content[m.end(2):]
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            added += 1
            modified = True
            break

        if not modified:
            skipped += 1

    print(f'  BlogPosting author @id+sameAs: {added} added, {skipped} already OK')
    return added


# ═══════════════════════════════════════════════════════════════════════════════
#  Main
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    print(f'\n{"="*60}')
    print('Tasks 1+2 — Fix empty titles + inject FAQ into service entries')
    print('='*60)
    fix_service_entries()

    print(f'\n{"="*60}')
    print('Task 3 — Add dateModified to service pages')
    print('='*60)
    add_date_modified()

    print(f'\n{"="*60}')
    print('Task 4 — Add TR llms.txt attribution')
    print('='*60)
    add_tr_attribution()

    print(f'\n{"="*60}')
    print('Task 5 — Add @id + sameAs to BlogPosting author')
    print('='*60)
    add_author_id_to_blogposts()

    print(f'\n{"="*60}')
    print('Final file sizes')
    print('='*60)
    import os as _os
    for path in ['llms.txt', 'llms-full.txt', 'en/llms.txt', 'en/llms-full.txt']:
        fp = _os.path.join(BASE, path)
        lines = open(fp).read().count('\n')
        kb    = _os.path.getsize(fp) // 1024
        print(f'  {path}: {lines:,} lines, {kb} KB')
    print('\nDone.')
