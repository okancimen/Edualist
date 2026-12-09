#!/usr/bin/env python3
"""
Patch author + publisher on all TR blog posts:
- Add @id to author, fix URL hakkimda/ → neden-biz/
- Add @id to publisher
"""
import json, re
from pathlib import Path

BLOG_DIR = Path('httpdocs/blog')

NEW_AUTHOR = {
    "@type": "Person",
    "@id": "https://www.edualist.com/#ozlem-cimen",
    "name": "Özlem Çimen",
    "jobTitle": "Uluslararası Eğitim Danışmanı",
    "url": "https://www.edualist.com/neden-biz/"
}
NEW_PUBLISHER = {
    "@type": "Organization",
    "@id": "https://www.edualist.com/#organization",
    "name": "Edualist",
    "url": "https://www.edualist.com",
    "logo": {
        "@type": "ImageObject",
        "url": "https://www.edualist.com/assets/favicon.svg"
    }
}

PATTERN = re.compile(
    r'(<script type="application/ld\+json">)(.*?)(</script>)',
    re.DOTALL
)

def patch_block(m):
    prefix, block, suffix = m.group(1), m.group(2), m.group(3)
    try:
        data = json.loads(block)
    except Exception:
        return m.group(0)

    if data.get('@type') != 'BlogPosting':
        return m.group(0)

    changed = False

    if 'author' in data:
        old = data['author']
        if old.get('@id') != NEW_AUTHOR['@id'] or old.get('url') != NEW_AUTHOR['url']:
            data['author'] = NEW_AUTHOR
            changed = True

    if 'publisher' in data:
        old = data['publisher']
        if old.get('@id') != NEW_PUBLISHER['@id']:
            data['publisher'] = NEW_PUBLISHER
            changed = True

    if not changed:
        return m.group(0)

    new_block = '\n' + json.dumps(data, ensure_ascii=False, indent=2) + '\n  '
    return f'{prefix}{new_block}{suffix}'


def patch_file(path):
    text = path.read_text(encoding='utf-8')
    new_text = PATTERN.sub(patch_block, text)
    if new_text != text:
        path.write_text(new_text, encoding='utf-8')
        return True
    return False


if __name__ == '__main__':
    patched = skipped = 0
    for path in sorted(BLOG_DIR.rglob('index.html')):
        if patch_file(path):
            patched += 1
        else:
            skipped += 1
    print(f'Patched: {patched}  Already up-to-date: {skipped}')
