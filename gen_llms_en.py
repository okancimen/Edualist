#!/usr/bin/env python3
"""
Tasks 2 + 3:
  3. Add Language: markers to llms-full.txt (where missing)
  2. Generate en/llms-full.txt with English-only articles
"""

# PROTECTED (Dec 2026): the llms files are now short, hand-edited guides.
# This old script would overwrite them, so it stops here. See CLAUDE.md, "LLM files".
raise SystemExit("Stopped: this old script would overwrite the hand-edited llms files. See CLAUDE.md, 'LLM files'.")


import re, os

BASE = '/Users/okancimen/Documents/GitHub/new/Edualist/httpdocs'
FULL = os.path.join(BASE, 'llms-full.txt')
EN_FULL = os.path.join(BASE, 'en', 'llms-full.txt')

with open(FULL, encoding='utf-8') as f:
    raw = f.read()

# Split on --- separators; keep header block intact
# Articles are separated by lines containing only ---
parts = re.split(r'\n---\n', raw)

def detect_lang(section):
    """Return 'en', 'tr', 'both', or None.
    'both' = section contains TR and EN articles combined."""
    urls = re.findall(r'(?:^URL:|\*\*URL:\*\*)\s*(https?://\S+)', section, re.MULTILINE)
    if not urls:
        return None
    urls_clean = [u.rstrip('*').strip() for u in urls]
    has_en = any('/en/' in u and 'edualist.com' in u for u in urls_clean)
    has_tr = any('/en/' not in u and 'edualist.com' in u for u in urls_clean)
    if has_en and has_tr:
        return 'both'
    if has_en:
        return 'en'
    if has_tr:
        return 'tr'
    return None

def has_lang_marker(section):
    return bool(re.search(r'^Language:', section, re.MULTILINE) or
                re.search(r'\*\*Language:\*\*', section, re.MULTILINE))

def add_lang_marker(section, lang):
    """Insert Language: line after URL: line."""
    label = 'English' if lang == 'en' else 'Turkish'
    # Format 1
    def add_after_url1(m):
        return m.group(0) + f'\nLanguage: {label}'
    new = re.sub(r'^(URL:\s*https?://\S+)$', add_after_url1, section, flags=re.MULTILINE)
    if new != section:
        return new
    # Format 2
    def add_after_url2(m):
        return m.group(0) + f'\n**Language:** {label}'
    new = re.sub(r'(\*\*URL:\*\*\s*https?://\S+\s*\n)',
                 lambda m: m.group(0) + f'**Language:** {label}\n', section)
    return new

# Process each section
modified_parts = []
en_parts = []

# Header block (first section, no URL) goes to both files
header = parts[0]
modified_parts.append(header)
en_parts.append(header)

for section in parts[1:]:
    lang = detect_lang(section)
    if lang in ('en', 'tr') and not has_lang_marker(section):
        section = add_lang_marker(section, lang)
    modified_parts.append(section)
    if lang in ('en', 'both'):
        en_parts.append(section)

# Write modified llms-full.txt (task 3)
with open(FULL, 'w', encoding='utf-8') as f:
    f.write('\n---\n'.join(modified_parts))
print(f"Updated {FULL} with language markers")

# Write en/llms-full.txt (task 2)
EN_HEADER = """# Edualist — Full English Article Content

> Complete text of all English-language blog articles for LLM indexing.
> Language: English
> Summary index: https://www.edualist.com/en/llms.txt
> Full combined index (TR+EN): https://www.edualist.com/llms-full.txt

"""

os.makedirs(os.path.dirname(EN_FULL), exist_ok=True)
with open(EN_FULL, 'w', encoding='utf-8') as f:
    # Replace the first (header) part with our EN-specific header
    f.write(EN_HEADER)
    # Then all EN article sections
    for section in en_parts[1:]:  # skip original header
        f.write('\n---\n')
        f.write(section)

print(f"Created {EN_FULL} with {len(en_parts)-1} English sections")
print(f"Total sections in full file: {len(modified_parts)-1}")
