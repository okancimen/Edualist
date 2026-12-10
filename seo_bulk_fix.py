#!/usr/bin/env python3
"""
SEO bulk fixes:
1. Trim <title> tags > 62 chars (TR + EN blog posts)
2. Trim meta description > 155 chars (TR + EN blog posts)
3. Fix dateModified bare dates → ISO 8601 with timezone
4. Fix blog listing og:title to match <title>
5. Update sitemap lastmod for TR homepage
"""

import os
import re
import html
import glob

BLOG_DIR   = "/Users/okancimen/Documents/GitHub/new/Edualist/httpdocs/blog"
EN_BLOG_DIR= "/Users/okancimen/Documents/GitHub/new/Edualist/httpdocs/en/blog"
BLOG_INDEX = "/Users/okancimen/Documents/GitHub/new/Edualist/httpdocs/blog/index.html"
SITEMAP    = "/Users/okancimen/Documents/GitHub/new/Edualist/httpdocs/sitemap.xml"

MAX_TITLE = 62
MAX_DESC  = 155

# ── helpers ──────────────────────────────────────────────────────────────────

def html_len(s):
    """Character length after decoding HTML entities."""
    return len(html.unescape(s))

def _fit_words(text, budget):
    """Return the longest prefix of `text` (by complete words) that fits in `budget` chars."""
    if len(text) <= budget:
        return text
    words = text.split(' ')
    chunk = ''
    for w in words:
        candidate = chunk + (' ' if chunk else '') + w
        if len(candidate) > budget:
            break
        chunk = candidate
    return chunk or text[:budget]  # fallback: hard-cut if single word is too long


def shorten_title(raw, max_len=MAX_TITLE):
    """Return HTML-encoded title ≤ max_len chars. raw is already HTML-encoded."""
    decoded = html.unescape(raw)
    if len(decoded) <= max_len:
        return raw  # already fine

    brand = ' | Edualist'
    has_brand = decoded.endswith(brand)
    base   = decoded[:-len(brand)] if has_brand else decoded
    suffix = brand if has_brand else ''

    # 1. Without brand — might already be short enough
    if has_brand and len(base) <= max_len:
        return html.escape(base, quote=False)

    # 2. Split at first separator (': ' or ' — ')
    sep, sep_len = None, 0
    for s in [': ', ' — ']:
        idx = base.find(s)
        if idx > 15:
            sep, sep_len = s, len(s)
            break

    if sep:
        colon = base.find(sep)
        main  = base[:colon]
        sub   = base[colon + sep_len:]
        budget = max_len - len(main) - sep_len - len(suffix)

        if budget >= 8:
            if len(sub) <= budget:
                result = f"{main}{sep}{sub}{suffix}"
            else:
                chunk  = _fit_words(sub, budget - 1)   # -1 for '…'
                result = f"{main}{sep}{chunk}…{suffix}"
            if len(result) <= max_len + 1:              # allow 1 extra for ellipsis char
                return html.escape(result, quote=False)

        # Can't fit any subtitle — use main part alone
        if len(main + suffix) <= max_len:
            return html.escape(main + suffix, quote=False)

    # 3. Fallback: fit whole title by words within max_len
    budget2 = max_len - len(suffix) - 1               # 1 for '…'
    chunk   = _fit_words(base, budget2)
    result  = chunk + '…' + suffix
    return html.escape(result, quote=False)


def shorten_desc(raw, max_len=MAX_DESC):
    """Return HTML-encoded description ≤ max_len chars."""
    decoded = html.unescape(raw)
    if len(decoded) <= max_len:
        return raw

    target = max_len - 1  # room for '…'
    text = decoded[:target + 20]  # slight over-read to find boundary

    # Prefer full-sentence break
    for end_char in ['. ', '! ', '? ']:
        pos = decoded.rfind(end_char, 0, target)
        if pos > 80:
            return html.escape(decoded[:pos + 1] + '…', quote=False)

    # Comma break
    pos = decoded.rfind(', ', 0, target)
    if pos > 80:
        return html.escape(decoded[:pos] + '…', quote=False)

    # Word break
    pos = decoded.rfind(' ', 0, target)
    if pos > 80:
        return html.escape(decoded[:pos] + '…', quote=False)

    return html.escape(decoded[:target] + '…', quote=False)


# ── fix routines ─────────────────────────────────────────────────────────────

def fix_title_in_file(path):
    with open(path, encoding='utf-8') as f:
        content = f.read()

    m = re.search(r'<title>([^<]+)</title>', content)
    if not m:
        return False

    old = m.group(1)
    new = shorten_title(old)
    if new == old:
        return False

    content = content.replace(f'<title>{old}</title>', f'<title>{new}</title>', 1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"  TITLE  {os.path.basename(os.path.dirname(path))}")
    print(f"    OLD ({html_len(old):3d}): {html.unescape(old)}")
    print(f"    NEW ({html_len(new):3d}): {html.unescape(new)}")
    return True


def fix_description_in_file(path):
    with open(path, encoding='utf-8') as f:
        content = f.read()

    m = re.search(r'(<meta\s+name="description"\s+content=")([^"]+)(")', content)
    if not m:
        return False

    old = m.group(2)
    new = shorten_desc(old)
    if new == old:
        return False

    content = content.replace(m.group(0), m.group(1) + new + m.group(3), 1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"  DESC   {os.path.basename(os.path.dirname(path))}")
    print(f"    OLD ({html_len(old):3d}): {html.unescape(old)[:90]}…")
    print(f"    NEW ({html_len(new):3d}): {html.unescape(new)[:90]}…")
    return True


def fix_date_modified_in_file(path):
    """Convert bare date strings like "2026-11-13" to "2026-11-13T00:00:00+00:00"."""
    with open(path, encoding='utf-8') as f:
        content = f.read()

    # Match bare ISO dates inside JSON (not already with T time)
    pattern = r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})"'
    matches = re.findall(pattern, content)
    if not matches:
        return False

    new_content = re.sub(
        pattern,
        lambda m: f'"dateModified": "{m.group(1)}T00:00:00+00:00"',
        content
    )
    if new_content == content:
        return False

    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f"  DATE   {os.path.basename(os.path.dirname(path))} → added T00:00:00+00:00")
    return True


def fix_blog_listing_og_title():
    with open(BLOG_INDEX, encoding='utf-8') as f:
        content = f.read()

    # Get the <title> value
    m_title = re.search(r'<title>([^<]+)</title>', content)
    if not m_title:
        print("  Could not find <title> in blog listing")
        return False

    page_title = m_title.group(1)

    # Find og:title
    m_og = re.search(r'(<meta\s+property="og:title"\s+content=")([^"]+)(")', content)
    if not m_og:
        print("  Could not find og:title in blog listing")
        return False

    old_og = m_og.group(2)
    if old_og == page_title:
        print("  Blog listing og:title already matches <title>")
        return False

    new_content = content.replace(
        m_og.group(0),
        m_og.group(1) + page_title + m_og.group(3),
        1
    )
    with open(BLOG_INDEX, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f"  BLOG OG:TITLE")
    print(f"    OLD: {html.unescape(old_og)}")
    print(f"    NEW: {html.unescape(page_title)}")
    return True


def fix_sitemap_tr_homepage_lastmod():
    with open(SITEMAP, encoding='utf-8') as f:
        content = f.read()

    # Find the /tr/ homepage entry and update lastmod
    old_pattern = r'(<loc>https://www\.edualist\.com/tr/</loc>.*?<lastmod>)([\d-]+)(</lastmod>)'
    m = re.search(old_pattern, content, re.DOTALL)
    if not m:
        print("  Could not find /tr/ in sitemap")
        return False

    old_date = m.group(2)
    new_date = '2026-12-10'
    if old_date == new_date:
        print(f"  Sitemap /tr/ lastmod already {new_date}")
        return False

    new_content = content.replace(
        m.group(0),
        m.group(1) + new_date + m.group(3),
        1
    )
    with open(SITEMAP, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f"  SITEMAP /tr/ lastmod: {old_date} → {new_date}")
    return True


# ── main ─────────────────────────────────────────────────────────────────────

def process_dir(label, blog_dir):
    files = sorted(glob.glob(os.path.join(blog_dir, '*/index.html')))
    title_fixed = desc_fixed = date_fixed = 0

    print(f"\n{'='*60}")
    print(f"Processing {label} ({len(files)} posts)")
    print('='*60)

    for path in files:
        if fix_title_in_file(path):
            title_fixed += 1
        if fix_description_in_file(path):
            desc_fixed += 1
        if fix_date_modified_in_file(path):
            date_fixed += 1

    print(f"\n{label} summary: {title_fixed} titles fixed, "
          f"{desc_fixed} descriptions fixed, {date_fixed} dates fixed")
    return title_fixed, desc_fixed, date_fixed


if __name__ == '__main__':
    t1, d1, dt1 = process_dir("TR Blog", BLOG_DIR)
    t2, d2, dt2 = process_dir("EN Blog", EN_BLOG_DIR)

    print(f"\n{'='*60}")
    print("Other fixes")
    print('='*60)
    fix_blog_listing_og_title()
    fix_sitemap_tr_homepage_lastmod()

    print(f"\n{'='*60}")
    print("TOTAL SUMMARY")
    print('='*60)
    print(f"Titles fixed:       {t1 + t2}")
    print(f"Descriptions fixed: {d1 + d2}")
    print(f"Dates fixed:        {dt1 + dt2}")
    print("Done.")
