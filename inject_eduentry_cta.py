#!/usr/bin/env python3
"""
Inject eduentry.com free CAT4-style baseline test CTA into school review
and CAT4/Year 7 guide pages on edualist.com.

Injection points:
  - School reviews + Year 7 page: after <!-- MID-PAGE CTA --> outer </div>
  - CAT4 pages: after blog-personal-note </div> (or blog-summary if no personal note)

Idempotent: skips files that already contain "EDUENTRY BASELINE CTA".
"""

import os
import re
import glob

ROOT = os.path.join(os.path.dirname(__file__), "httpdocs")

# ── CTA HTML snippets ──────────────────────────────────────────────────────────

EN_CTA = """
          <!-- EDUENTRY BASELINE CTA -->
          <div style="display:flex;align-items:flex-start;gap:1rem;padding:1.25rem 1.5rem;background:hsla(43,60%,52%,.1);border:1px solid hsla(43,60%,52%,.35);border-radius:12px;margin:1.5rem 0 2rem;flex-wrap:wrap">
            <div style="flex:1;min-width:200px">
              <p style="margin:0 0 .3rem;font-size:.75rem;text-transform:uppercase;letter-spacing:.1em;color:var(--accent,#DBAF2E);font-weight:700">Before the admissions test</p>
              <p style="margin:0 0 .6rem;font-size:.97rem;font-weight:600;color:var(--primary,#0b213a);line-height:1.4">Know your child's Verbal &amp; Non-Verbal Reasoning level before applying</p>
              <p style="margin:0;font-size:.87rem;color:var(--text-muted,#2a3a4e);line-height:1.65">Eduentry's free CAT4-style baseline test benchmarks Verbal Reasoning and Non-Verbal Reasoning against international standards — same IRT methodology as CAT4. 60–90 min, done at home. See the percentile before the school's own assessment.</p>
            </div>
            <a href="https://eduentry.com/auth/register" target="_blank" rel="noopener noreferrer" onclick="if(typeof gtag==='function'){gtag('event','eduentry_cta_click',{event_category:'engagement',event_label:'School Review CTA'});}" style="display:inline-flex;align-items:center;gap:.4rem;background:var(--accent,#DBAF2E);color:var(--primary,#0b213a);font-weight:700;padding:.65rem 1.25rem;border-radius:8px;white-space:nowrap;font-size:.9rem;text-decoration:none;align-self:flex-start;margin-top:.25rem">Free Baseline Test →</a>
          </div>
"""

TR_CTA = """
          <!-- EDUENTRY BASELINE CTA -->
          <div style="display:flex;align-items:flex-start;gap:1rem;padding:1.25rem 1.5rem;background:hsla(43,60%,52%,.1);border:1px solid hsla(43,60%,52%,.35);border-radius:12px;margin:1.5rem 0 2rem;flex-wrap:wrap">
            <div style="flex:1;min-width:200px">
              <p style="margin:0 0 .3rem;font-size:.75rem;text-transform:uppercase;letter-spacing:.1em;color:var(--accent,#DBAF2E);font-weight:700">Kabul testi öncesinde</p>
              <p style="margin:0 0 .6rem;font-size:.97rem;font-weight:600;color:var(--primary,#0b213a);line-height:1.4">Başvurmadan önce çocuğunuzun Sözel ve Sözel Olmayan Muhakeme düzeyini öğrenin</p>
              <p style="margin:0;font-size:.87rem;color:var(--text-muted,#2a3a4e);line-height:1.65">Eduentry'nin ücretsiz CAT4 tarzı baseline testi, Sözel Muhakeme ve Sözel Olmayan Muhakeme becerilerini uluslararası standartlarla karşılaştırır — CAT4 ile aynı IRT metodolojisi. Evde 60–90 dakikada tamamlanır. Okulun kendi testinden önce yüzdelik diliminizi öğrenin.</p>
            </div>
            <a href="https://eduentry.com/auth/register" target="_blank" rel="noopener noreferrer" onclick="if(typeof gtag==='function'){gtag('event','eduentry_cta_click',{event_category:'engagement',event_label:'School Review CTA TR'});}" style="display:inline-flex;align-items:center;gap:.4rem;background:var(--accent,#DBAF2E);color:var(--primary,#0b213a);font-weight:700;padding:.65rem 1.25rem;border-radius:8px;white-space:nowrap;font-size:.9rem;text-decoration:none;align-self:flex-start;margin-top:.25rem">Ücretsiz Baseline Test →</a>
          </div>
"""

EN_CTA_CAT4 = """
          <!-- EDUENTRY BASELINE CTA -->
          <div style="display:flex;align-items:flex-start;gap:1rem;padding:1.25rem 1.5rem;background:hsla(43,60%,52%,.1);border:1px solid hsla(43,60%,52%,.35);border-radius:12px;margin:1.5rem 0 2rem;flex-wrap:wrap">
            <div style="flex:1;min-width:200px">
              <p style="margin:0 0 .3rem;font-size:.75rem;text-transform:uppercase;letter-spacing:.1em;color:var(--accent,#DBAF2E);font-weight:700">Start with a baseline</p>
              <p style="margin:0 0 .6rem;font-size:.97rem;font-weight:600;color:var(--primary,#0b213a);line-height:1.4">Take the free CAT4-style Verbal &amp; Non-Verbal Reasoning test — before you prepare</p>
              <p style="margin:0;font-size:.87rem;color:var(--text-muted,#2a3a4e);line-height:1.65">Eduentry's free adaptive test measures Verbal Reasoning and Non-Verbal Reasoning using the same IRT methodology as CAT4. Know exactly which batteries need work before spending time on preparation. 60–90 min, done at home, free to register.</p>
            </div>
            <a href="https://eduentry.com/auth/register" target="_blank" rel="noopener noreferrer" onclick="if(typeof gtag==='function'){gtag('event','eduentry_cta_click',{event_category:'engagement',event_label:'CAT4 Guide CTA'});}" style="display:inline-flex;align-items:center;gap:.4rem;background:var(--accent,#DBAF2E);color:var(--primary,#0b213a);font-weight:700;padding:.65rem 1.25rem;border-radius:8px;white-space:nowrap;font-size:.9rem;text-decoration:none;align-self:flex-start;margin-top:.25rem">Free Baseline Test →</a>
          </div>
"""

TR_CTA_CAT4 = """
          <!-- EDUENTRY BASELINE CTA -->
          <div style="display:flex;align-items:flex-start;gap:1rem;padding:1.25rem 1.5rem;background:hsla(43,60%,52%,.1);border:1px solid hsla(43,60%,52%,.35);border-radius:12px;margin:1.5rem 0 2rem;flex-wrap:wrap">
            <div style="flex:1;min-width:200px">
              <p style="margin:0 0 .3rem;font-size:.75rem;text-transform:uppercase;letter-spacing:.1em;color:var(--accent,#DBAF2E);font-weight:700">Önce başlangıç noktasını belirleyin</p>
              <p style="margin:0 0 .6rem;font-size:.97rem;font-weight:600;color:var(--primary,#0b213a);line-height:1.4">Hazırlığa başlamadan önce ücretsiz CAT4 tarzı Sözel ve Sözel Olmayan Muhakeme testini yapın</p>
              <p style="margin:0;font-size:.87rem;color:var(--text-muted,#2a3a4e);line-height:1.65">Eduentry'nin ücretsiz adaptif testi, Sözel Muhakeme ve Sözel Olmayan Muhakeme'yi CAT4 ile aynı IRT metodolojisini kullanarak ölçer. Hazırlık zamanınızı nereye harcamanız gerektiğini önceden öğrenin. Evde 60–90 dakikada tamamlanır, ücretsiz kayıt.</p>
            </div>
            <a href="https://eduentry.com/auth/register" target="_blank" rel="noopener noreferrer" onclick="if(typeof gtag==='function'){gtag('event','eduentry_cta_click',{event_category:'engagement',event_label:'CAT4 Guide CTA TR'});}" style="display:inline-flex;align-items:center;gap:.4rem;background:var(--accent,#DBAF2E);color:var(--primary,#0b213a);font-weight:700;padding:.65rem 1.25rem;border-radius:8px;white-space:nowrap;font-size:.9rem;text-decoration:none;align-self:flex-start;margin-top:.25rem">Ücretsiz Baseline Test →</a>
          </div>
"""


# ── Injection helpers ──────────────────────────────────────────────────────────

def find_div_close(content, div_start):
    """Given the position of a '<div' tag, find its matching '</div>' position."""
    pos = div_start
    depth = 0
    while pos < len(content):
        next_open = content.find("<div", pos)
        next_close = content.find("</div>", pos)
        if next_close == -1:
            return -1
        if next_open != -1 and next_open < next_close:
            depth += 1
            pos = next_open + 4
        else:
            depth -= 1
            if depth == 0:
                return next_close + 6  # end of </div>
            pos = next_close + 6
    return -1


def inject_after_mid_page_cta(content, cta_html):
    """Find <!-- MID-PAGE CTA --> and inject cta_html after its outer </div>.
    Falls back to finding the dark-bg CTA div that contains a consulting link."""
    marker = "<!-- MID-PAGE CTA -->"
    idx = content.find(marker)
    if idx == -1:
        # Fallback: dark primary-bg CTA div (reviews without the comment)
        fallback = 'background:var(--primary,hsl(212,66%,13%));border-radius:12px;color:#fff">'
        idx2 = content.find(fallback)
        if idx2 == -1:
            return None
        div_start = content.rfind("<div", 0, idx2)
        if div_start == -1:
            return None
        end = find_div_close(content, div_start)
        if end == -1:
            return None
        return content[:end] + cta_html + content[end:]
    div_start = content.find("<div", idx)
    if div_start == -1:
        return None
    end = find_div_close(content, div_start)
    if end == -1:
        return None
    return content[:end] + cta_html + content[end:]


def inject_after_class_div(content, class_name, cta_html):
    """Find first <div class="class_name"> and inject cta_html after its </div>."""
    marker = f'class="{class_name}"'
    idx = content.find(marker)
    if idx == -1:
        return None
    div_start = content.rfind("<div", 0, idx)
    if div_start == -1:
        return None
    end = find_div_close(content, div_start)
    if end == -1:
        return None
    return content[:end] + cta_html + content[end:]


def process_file(filepath, cta_html, strategy):
    """
    Read file, inject CTA if not already present, write back.
    strategy: 'mid-page-cta' | 'personal-note-or-summary'
    """
    with open(filepath, encoding="utf-8") as f:
        content = f.read()

    if "EDUENTRY BASELINE CTA" in content:
        print(f"  SKIP (already injected): {os.path.basename(os.path.dirname(filepath))}")
        return False

    if strategy == "mid-page-cta":
        new_content = inject_after_mid_page_cta(content, cta_html)
    elif strategy == "personal-note-or-summary":
        # Prefer blog-personal-note, fall back to blog-summary
        new_content = inject_after_class_div(content, "blog-personal-note", cta_html)
        if new_content is None:
            new_content = inject_after_class_div(content, "blog-summary", cta_html)

    if new_content is None:
        print(f"  FAIL (anchor not found): {os.path.basename(os.path.dirname(filepath))}")
        return False

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(new_content)
    print(f"  OK: {os.path.basename(os.path.dirname(filepath))}")
    return True


# ── File lists ─────────────────────────────────────────────────────────────────

EN_REVIEW_FILES = sorted(glob.glob(
    os.path.join(ROOT, "en/blog/*review*/index.html")
))

TR_REVIEW_FILES = sorted(glob.glob(
    os.path.join(ROOT, "blog/*incelemesi*/index.html")
))

EN_CAT4_FILES = [
    os.path.join(ROOT, "en/blog/cat4-test-dubai/index.html"),
    os.path.join(ROOT, "en/blog/cat4-test-preparation-dubai/index.html"),
    os.path.join(ROOT, "en/blog/cat4-practice-test-sample-questions/index.html"),
]

TR_CAT4_FILES = [
    os.path.join(ROOT, "blog/cat4-hazirligi-dubai/index.html"),
    os.path.join(ROOT, "blog/cat4-ornek-sorular/index.html"),
    os.path.join(ROOT, "blog/cat4-sinavi-nedir/index.html"),
]

YEAR7_FILES = [
    os.path.join(ROOT, "en/blog/year-6-to-year-7-transition-dubai/index.html"),
]


# ── Main ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    changed = []

    print("\n=== EN school reviews ===")
    for f in EN_REVIEW_FILES:
        if process_file(f, EN_CTA, "mid-page-cta"):
            changed.append(f)

    print("\n=== TR school reviews ===")
    for f in TR_REVIEW_FILES:
        if process_file(f, TR_CTA, "mid-page-cta"):
            changed.append(f)

    print("\n=== EN CAT4 / Year 7 guides ===")
    for f in EN_CAT4_FILES + YEAR7_FILES:
        strategy = "mid-page-cta" if "year-6-to-year-7" in f else "personal-note-or-summary"
        if process_file(f, EN_CTA_CAT4, strategy):
            changed.append(f)

    print("\n=== TR CAT4 guides ===")
    for f in TR_CAT4_FILES:
        if process_file(f, TR_CTA_CAT4, "personal-note-or-summary"):
            changed.append(f)

    print(f"\nDone. {len(changed)} files modified.")
