#!/usr/bin/env python3
"""
Google Indexing API + IndexNow — URL submit script
Kullanım: python3 indexing_api.py
"""

import json
import sys
import urllib.request
from pathlib import Path

try:
    import google.auth
    from google.oauth2 import service_account
    from googleapiclient.discovery import build
except ImportError:
    print("Önce kütüphaneleri kur:")
    print("  pip3 install google-auth google-auth-httplib2 google-api-python-client")
    sys.exit(1)

# ── Ayarlar ───────────────────────────────────────────────────────────────────

KEY_FILE = Path.home() / "Downloads/aibot-92369-5069a2de1bb0.json"

INDEXNOW_KEY      = "5017990445f8bb07d511f1beeadb647d"
INDEXNOW_HOST     = "www.edualist.com"
INDEXNOW_ENDPOINTS = [
    "https://api.indexnow.org/indexnow",
    "https://www.bing.com/indexnow",
    "https://yandex.com/indexnow",
]

URLS = [
    # 🔝 En son değişen sayfalar — daima en üste ekle (quota önceliği: ilk işlenenler önce gönderilir)
    # Kural: yeni veya güncellenen URL'leri bu satırın hemen altına ekle; eski girdileri silme.
    # Reddedilenler: çalıştırmadan sonra kota nedeniyle reddedilen güncel sayfaları en üste taşı.
    # Quota: 200/gün — liste 200'ü geçerse alt satırlardaki eski girdiler o gün gönderilemez.

    # 25 Aralık 2026 — yeni seminer sayfaları ve güncellenen ana sayfalar
    "https://www.edualist.com/tr/ucretsiz-seminer/",
    "https://www.edualist.com/tr/",
    "https://www.edualist.com/en/free-webinar/",
    "https://www.edualist.com/en/",
    "https://www.edualist.com/tr/blog/",
    "https://www.edualist.com/en/blog/",

    # 24 Aralık 2026 kotasında reddedilen güncel sayfalar — bir sonraki çalıştırmada önce gönderilsin
    "https://www.edualist.com/en/academic-coaching/",
    "https://www.edualist.com/en/blog/international-education-cost/",
    "https://www.edualist.com/en/blog/international-school-interview-questions/",
    "https://www.edualist.com/en/blog/jess-dubai-review/",
    "https://www.edualist.com/en/blog/jumeirah-college-dubai-review/",
    "https://www.edualist.com/en/blog/raffles-world-academy-dubai-review/",
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-uk-schools/",
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-us-schools/",
    "https://www.edualist.com/en/blog/repton-school-dubai-review/",
    "https://www.edualist.com/en/blog/school-enrolment-france/",
    "https://www.edualist.com/en/blog/school-enrolment-germany/",
    "https://www.edualist.com/en/blog/school-enrolment-italy/",
    "https://www.edualist.com/en/blog/school-enrolment-netherlands/",
    "https://www.edualist.com/en/blog/uk-school-enrolment/",
    "https://www.edualist.com/en/blog/what-is-a-khda-rating/",
    "https://www.edualist.com/en/blog/what-is-an-international-school/",
    "https://www.edualist.com/en/blog/year-6-to-year-7-transition-dubai/",
    "https://www.edualist.com/tr/blog/cat4-ornek-sorular/",
    "https://www.edualist.com/tr/blog/cat4-sinavi-nedir/",
    "https://www.edualist.com/tr/blog/eal-nedir/",
    "https://www.edualist.com/tr/blog/turkiyeden-dubaya-tasima-cocuk-okul/",
    "https://www.edualist.com/tr/blog/uluslararasi-okul-mulakat-sorulari/",
    "https://www.edualist.com/tr/blog/dubai-okul-kayit-rehberi/",
    "https://www.edualist.com/en/blog/",

    # 24 Aralık 2026 — sohbet asistanının adı Edua oldu: okul bulucu sayfaları (TR + EN)
    "https://www.edualist.com/tr/dubai-okul-bulucu-edubot/",
    "https://www.edualist.com/en/ai-school-finder-dubai/",

    # 24 Aralık 2026 — Jumeirah Golf Estates bölümü ve okul bilgisi düzeltmeleri (TR + EN)
    "https://www.edualist.com/tr/blog/dubai-semt-rehberi/",
    "https://www.edualist.com/en/blog/dubai-neighbourhood-school-guide/",

    # 24 Aralık 2026 — YENİ: okul danışmanı gerekli mi (TR + EN)
    "https://www.edualist.com/tr/blog/dubai-okul-danismani-gerekli-mi/",
    "https://www.edualist.com/en/blog/do-you-need-a-school-consultant-in-dubai/",

    # 24 Aralık 2026 — düzeltilen sayfalar: yaş sınırı, apostil, KHDA/ADEK, kurucu ve paket bilgileri
    "https://www.edualist.com/tr/",
    "https://www.edualist.com/en/",
    "https://www.edualist.com/tr/dubai/",
    "https://www.edualist.com/en/dubai/",
    "https://www.edualist.com/en/abu-dhabi/",
    "https://www.edualist.com/tr/hakkimda/",
    "https://www.edualist.com/en/about/",
    "https://www.edualist.com/tr/uluslararasi-akademik-kocluk/",
    "https://www.edualist.com/en/academic-coaching/",
    "https://www.edualist.com/tr/neden-biz/",
    "https://www.edualist.com/en/why-edualist/",
    "https://www.edualist.com/en/blog/abu-dhabi-international-schools/",
    "https://www.edualist.com/en/blog/dubai-school-enrollment-documents-guide/",
    "https://www.edualist.com/en/blog/dubai-school-year-groups/",
    "https://www.edualist.com/tr/blog/abu-dhabi-okul-danismanligi/",
    "https://www.edualist.com/tr/blog/abu-dhabi-uluslararasi-okullar/",
    "https://www.edualist.com/tr/blog/dubai-okul-kaydi-apostil-rehberi/",
    "https://www.edualist.com/tr/blog/dubai-okul-yil-grubu-kayit-yasi/",
    "https://www.edualist.com/tr/blog/",
    "https://www.edualist.com/tr/blog/khda-notu-nedir/",

    # 24 Aralık 2026 — hizmet sayfalarına yeni bağlantılar, iki İngilizce danışmanlık sayfasının ayrıştırılması
    "https://www.edualist.com/en/international-school-consulting/",
    "https://www.edualist.com/en/dubai/",
    "https://www.edualist.com/en/blog/american-school-of-dubai-review/",
    "https://www.edualist.com/en/blog/brighton-college-dubai-review/",
    "https://www.edualist.com/en/blog/cat4-test-dubai/",
    "https://www.edualist.com/en/blog/dubai-education-system/",
    "https://www.edualist.com/en/blog/dubai-ib-school-selection/",
    "https://www.edualist.com/en/blog/dubai-neighbourhood-school-guide/",
    "https://www.edualist.com/en/blog/dubai-private-vs-government-school/",
    "https://www.edualist.com/en/blog/dubai-school-application-timeline-2027/",
    "https://www.edualist.com/en/blog/dubai-school-comparison/",
    "https://www.edualist.com/en/blog/dubai-school-enrollment-documents-guide/",
    "https://www.edualist.com/en/blog/dubai-school-hidden-costs/",
    "https://www.edualist.com/en/blog/dubai-school-registration/",
    "https://www.edualist.com/en/blog/dubai-school-selection-mistakes/",
    "https://www.edualist.com/en/blog/dubai-school-waiting-list/",
    "https://www.edualist.com/en/blog/dubai-school-year-groups/",
    "https://www.edualist.com/en/blog/dubai-schools-mid-year-admissions/",
    "https://www.edualist.com/en/blog/dubai-top-schools/",
    "https://www.edualist.com/en/blog/gems-world-academy-dubai-review/",
    "https://www.edualist.com/en/blog/international-education-cost/",
    "https://www.edualist.com/en/blog/international-school-interview-questions/",
    "https://www.edualist.com/en/blog/jess-dubai-review/",
    "https://www.edualist.com/en/blog/jumeirah-college-dubai-review/",
    "https://www.edualist.com/en/blog/qatar-international-schools/",
    "https://www.edualist.com/en/blog/raffles-world-academy-dubai-review/",
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-uk-schools/",
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-us-schools/",
    "https://www.edualist.com/en/blog/repton-school-dubai-review/",
    "https://www.edualist.com/en/blog/school-enrolment-canada/",
    "https://www.edualist.com/en/blog/school-enrolment-france/",
    "https://www.edualist.com/en/blog/school-enrolment-germany/",
    "https://www.edualist.com/en/blog/school-enrolment-italy/",
    "https://www.edualist.com/en/blog/school-enrolment-netherlands/",
    "https://www.edualist.com/en/blog/uk-school-enrolment/",
    "https://www.edualist.com/en/blog/what-is-a-khda-rating/",
    "https://www.edualist.com/en/blog/what-is-an-international-school/",
    "https://www.edualist.com/en/blog/year-6-to-year-7-transition-dubai/",
    "https://www.edualist.com/tr/blog/cat4-ornek-sorular/",
    "https://www.edualist.com/tr/blog/cat4-sinavi-nedir/",
    "https://www.edualist.com/tr/blog/eal-nedir/",
    "https://www.edualist.com/tr/blog/turkiyeden-dubaya-tasima-cocuk-okul/",
    "https://www.edualist.com/tr/blog/uluslararasi-okul-mulakat-sorulari/",

    # 23 Aralık 2026 — /tr/ ana sayfa, şehir sayfaları, yeni başlık ve açıklamalar
    "https://www.edualist.com/tr/",
    "https://www.edualist.com/en/",
    "https://www.edualist.com/tr/dubai/",
    "https://www.edualist.com/dubai/",  # eski adres — Google 301 yönlendirmesini görsün
    "https://www.edualist.com/tr/abu-dhabi/",
    "https://www.edualist.com/tr/dubai/okul-degistirme/",
    "https://www.edualist.com/tr/uluslararasi-akademik-kocluk/",
    # 23 Aralık 2026 — 3. hafta: yazı güncellemeleri, iki birleştirme (eski adresler 301 görsün)
    "https://www.edualist.com/tr/blog/dubai-turk-okulu-var-mi/",
    "https://www.edualist.com/tr/blog/dubai-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/dubai-top-10-okullari/",
    "https://www.edualist.com/tr/blog/dubai-en-iyi-uluslararasi-okullar/",
    "https://www.edualist.com/tr/blog/dubai-turk-aileler-okul-rehberi/",
    "https://www.edualist.com/tr/blog/abu-dhabi-uluslararasi-okullar/",
    "https://www.edualist.com/tr/blog/cocugumun-guclu-yonleri/",
    "https://www.edualist.com/tr/blog/dubai-turk-okulu-arayanlara/",
    "https://www.edualist.com/tr/blog/cocugunuzun-guclu-yonleri/",
    "https://www.edualist.com/tr/blog/dubai-okul-ucretleri-2026/",
    "https://www.edualist.com/tr/blog/dubai-okul-kayit-sezonu-ne-zaman-baslar/",
    "https://www.edualist.com/tr/blog/dubai-okul-tatil-tarihleri/",
    "https://www.edualist.com/tr/blog/dubai-egitim-sistemi/",
    "https://www.edualist.com/tr/blog/dubai-turk-toplulugu-mahalleler/",
    "https://www.edualist.com/tr/blog/eal-nedir/",
    "https://www.edualist.com/en/blog/dubai-school-fees-2026/",
    "https://www.edualist.com/en/blog/dubai-school-registration/",
    "https://www.edualist.com/en/abu-dhabi/",
    "https://www.edualist.com/en/dubai/",
    "https://www.edualist.com/tr/uluslararasi-okul-danismanligi/",
    "https://www.edualist.com/en/international-school-consulting/",
    "https://www.edualist.com/tr/blog/robert-kolej-ucreti-2026/",
    "https://www.edualist.com/en/blog/dubai-school-holidays/",
    "https://www.edualist.com/en/blog/ib-diploma-university-requirements/",
    "https://www.edualist.com/tr/blog/international-school-nedir/",
    "https://www.edualist.com/en/blog/dubai-school-fees-2026/",
    "https://www.edualist.com/tr/blog/dubai-okul-tatil-tarihleri/",
    "https://www.edualist.com/en/blog/how-to-apply-dubai-school/",
    "https://www.edualist.com/en/blog/dubai-school-registration/",
    "https://www.edualist.com/tr/blog/dubai-top-10-okullari/",
    "https://www.edualist.com/tr/blog/abu-dhabi-uluslararasi-okullar/",
    "https://www.edualist.com/tr/blog/cocugumu-yurtdisinda-okutmali-miyim/",
    "https://www.edualist.com/tr/blog/yapay-zekaya-direncli-meslekler/",
    "https://www.edualist.com/en/blog/academic-coaching-ib-students-dubai/",
    "https://www.edualist.com/en/blog/american-school-of-dubai-review/",
    "https://www.edualist.com/en/blog/cat4-test-dubai/",
    "https://www.edualist.com/en/blog/cat4-test-preparation-dubai/",
    "https://www.edualist.com/en/blog/dess-desc-dubai-review/",
    "https://www.edualist.com/en/blog/dubai-british-school-review/",
    "https://www.edualist.com/en/blog/dubai-british-schools-a-level/",
    "https://www.edualist.com/en/blog/dubai-college-review/",
    "https://www.edualist.com/en/blog/dubai-construction-architecture-salaries/",
    "https://www.edualist.com/en/blog/dubai-cost-of-living-2026/",
    "https://www.edualist.com/en/blog/dubai-healthcare-salaries/",
    "https://www.edualist.com/en/blog/dubai-international-academy-review/",
    "https://www.edualist.com/en/blog/dubai-private-vs-government-school/",
    "https://www.edualist.com/en/blog/dubai-relocation-timeline-2027/",
    "https://www.edualist.com/en/blog/dubai-residence-visa-guide/",
    "https://www.edualist.com/en/blog/dubai-school-application-timeline-2027/",
    "https://www.edualist.com/en/blog/dubai-school-enrollment-documents-guide/",
    "https://www.edualist.com/en/blog/dubai-school-hidden-costs/",
    "https://www.edualist.com/en/blog/dubai-school-university-destinations/",
    "https://www.edualist.com/en/blog/dubai-schools-mid-year-admissions/",
    "https://www.edualist.com/en/blog/dubai-schools-with-strong-eal-support/",
    "https://www.edualist.com/en/blog/dubai-software-technology-salaries/",
    "https://www.edualist.com/en/blog/dubai-special-education-sen-guide/",
    "https://www.edualist.com/en/blog/dubai-teacher-salaries-2026/",
    "https://www.edualist.com/en/blog/dubai-vs-abu-dhabi-cost-of-living/",
    "https://www.edualist.com/en/blog/extracurricular-activities-university-application/",
    "https://www.edualist.com/en/blog/gems-dubai-american-academy-review/",
    "https://www.edualist.com/en/blog/gems-jumeirah-primary-school-dubai-review/",
    "https://www.edualist.com/en/blog/gems-wellington-dubai-review/",
    "https://www.edualist.com/en/blog/gems-world-academy-dubai-review/",
    "https://www.edualist.com/en/blog/ib-vs-a-level-vs-ap/",
    "https://www.edualist.com/en/blog/international-university-preparation-high-school/",
    "https://www.edualist.com/en/blog/is-your-child-ready-for-international-school/",
    "https://www.edualist.com/en/blog/jess-dubai-review/",
    "https://www.edualist.com/en/blog/my-child-cant-learn-english/",
    "https://www.edualist.com/en/blog/my-child-is-changing-schools/",
    "https://www.edualist.com/en/blog/my-sons-english-was-good-enough/",
    "https://www.edualist.com/en/blog/raffles-world-academy-dubai-review/",
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-uk-schools/",
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-us-schools/",
    "https://www.edualist.com/en/blog/safa-community-school-dubai-review/",
    "https://www.edualist.com/en/blog/school-enrolment-italy/",
    "https://www.edualist.com/en/blog/teen-moving-abroad-adjustment/",
    "https://www.edualist.com/en/blog/turkish-families-dubai-school-guide/",
    "https://www.edualist.com/en/blog/what-is-eal/",
    "https://www.edualist.com/tr/blog/abu-dhabi-okul-ucretleri-2026-2027/",
    "https://www.edualist.com/tr/blog/almanya-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/almanyada-turk-okulu-var-mi/",
    "https://www.edualist.com/tr/blog/cat4-hazirligi-dubai/",
    "https://www.edualist.com/tr/blog/cocugum-ib-ye-basliyor/",
    "https://www.edualist.com/tr/blog/cocugum-ib-ye-hazir-mi/",
    "https://www.edualist.com/tr/blog/cocugum-uluslararasi-okula-geciyor/",
    "https://www.edualist.com/tr/blog/dess-desc-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/dubai-egitim-sistemi/",
    "https://www.edualist.com/tr/blog/dubai-en-iyi-uluslararasi-okullar/",
    "https://www.edualist.com/tr/blog/dubai-expat-cocuk-akademik-destek/",
    "https://www.edualist.com/tr/blog/dubai-ikamet-vize/",
    "https://www.edualist.com/tr/blog/dubai-ilkokul-ortaokul-gecisi/",
    "https://www.edualist.com/tr/blog/dubai-international-academy-incelemesi/",
    "https://www.edualist.com/tr/blog/dubai-okul-basvuru-nasil-yapilir/",
    "https://www.edualist.com/tr/blog/dubai-okul-kaydi-apostil-rehberi/",
    "https://www.edualist.com/tr/blog/dubai-okul-universite-yerlesim/",
    "https://www.edualist.com/tr/blog/dubai-okul-yil-grubu-kayit-yasi/",
    "https://www.edualist.com/tr/blog/dubai-ozel-egitim-sen-rehberi/",
    "https://www.edualist.com/tr/blog/dubai-ozel-okul-mu-devlet-okulu-mu/",
    "https://www.edualist.com/tr/blog/dubai-semt-okul-haritasi/",
    "https://www.edualist.com/tr/blog/dubai-tasima-takvimi-2027/",
    "https://www.edualist.com/tr/blog/dubai-turk-aileler-okul-rehberi/",
    "https://www.edualist.com/tr/blog/gems-jumeirah-primary-school-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/gems-world-academy-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/ib-alevel-amerikan-mufredat-karsilastirma/",
    "https://www.edualist.com/tr/blog/ib-de-zorlaniyorum-akademik-koc/",
    "https://www.edualist.com/tr/blog/ib-gecisinde-akademik-kocluk/",
    "https://www.edualist.com/tr/blog/ingilizce-bilmeden-dubai-okul/",
    "https://www.edualist.com/tr/blog/ingiltere-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/lise-ogrencisi-staj-is-deneyimi/",
    "https://www.edualist.com/tr/blog/nord-anglia-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/oglumun-ingilizcesi-iyiydi/",
    "https://www.edualist.com/tr/blog/online-akademik-kocluk/",
    "https://www.edualist.com/tr/blog/ozel-ders-mi-akademik-koc-mu/",
    "https://www.edualist.com/tr/blog/pisa-2025-erken-is-deneyimi/",
    "https://www.edualist.com/tr/blog/pisa-2025-turkiye-sonuclari/",
    "https://www.edualist.com/tr/blog/pisa-nedir/",
    "https://www.edualist.com/tr/blog/raffles-world-academy-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/turkiyeden-dubaya-tasima-cocuk-okul/",
    "https://www.edualist.com/tr/blog/uluslararasi-okul-mulakat-sorulari/",
    "https://www.edualist.com/tr/blog/uluslararasi-okul-mulakati-nasil-gecilir/",

    # 23 Aralık 2026 — Resmî okul ücretleri, GEMS Founders ve Safa düzeltmeleri
    "https://www.edualist.com/en/blog/brighton-college-dubai-review/",
    "https://www.edualist.com/en/blog/dess-desc-dubai-review/",
    "https://www.edualist.com/en/blog/dubai-boarding-schools-guide/",
    "https://www.edualist.com/en/blog/dubai-cost-of-living-2026/",
    "https://www.edualist.com/en/blog/dubai-education-system/",
    "https://www.edualist.com/en/blog/dubai-ib-school-selection/",
    "https://www.edualist.com/en/blog/dubai-ib-schools-graduate-success/",
    "https://www.edualist.com/en/blog/dubai-international-academy-review/",
    "https://www.edualist.com/en/blog/dubai-international-schools-khda-fees-2026/",
    "https://www.edualist.com/en/blog/dubai-khda-outstanding-schools/",
    "https://www.edualist.com/en/blog/dubai-private-vs-government-school/",
    "https://www.edualist.com/en/blog/dubai-school-application-timeline-2027/",
    "https://www.edualist.com/en/blog/dubai-school-comparison/",
    "https://www.edualist.com/en/blog/dubai-school-fees-2026/",
    "https://www.edualist.com/en/blog/dubai-schools-mid-year-admissions/",
    "https://www.edualist.com/en/blog/dubai-secondary-school-guide/",
    "https://www.edualist.com/en/blog/dubai-top-schools/",
    "https://www.edualist.com/en/blog/dubai-vs-abu-dhabi-cost-of-living/",
    "https://www.edualist.com/en/blog/gems-dubai-american-academy-review/",
    "https://www.edualist.com/en/blog/gems-founders-school-dubai-review/",
    "https://www.edualist.com/en/blog/gems-jumeirah-primary-school-dubai-review/",
    "https://www.edualist.com/en/blog/gems-wellington-dubai-review/",
    "https://www.edualist.com/en/blog/gems-winchester-school-dubai-review/",
    "https://www.edualist.com/en/blog/gems-world-academy-dubai-review/",
    "https://www.edualist.com/en/blog/greenfield-international-school-dubai-review/",
    "https://www.edualist.com/en/blog/",
    "https://www.edualist.com/en/blog/jess-dubai-review/",
    "https://www.edualist.com/en/blog/jumeirah-college-dubai-review/",
    "https://www.edualist.com/en/blog/kings-school-dubai-review/",
    "https://www.edualist.com/en/blog/nord-anglia-dubai-review/",
    "https://www.edualist.com/en/blog/raffles-world-academy-dubai-review/",
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-uk-schools/",
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-us-schools/",
    "https://www.edualist.com/en/blog/repton-school-dubai-review/",
    "https://www.edualist.com/en/blog/robert-kolej-fees-2026/",
    "https://www.edualist.com/en/blog/safa-community-school-dubai-review/",
    "https://www.edualist.com/en/blog/sunmarke-school-dubai-review/",
    "https://www.edualist.com/en/blog/turkey-vs-dubai-school-fees/",
    "https://www.edualist.com/en/international-school-fees-comparison/",
    "https://www.edualist.com/tr/blog/brighton-college-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/dess-desc-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/dubai-egitim-sistemi/",
    "https://www.edualist.com/tr/blog/dubai-en-iyi-uluslararasi-okullar/",
    "https://www.edualist.com/tr/blog/dubai-ib-okullari-mezun-basarisi/",
    "https://www.edualist.com/tr/blog/dubai-international-academy-incelemesi/",
    "https://www.edualist.com/tr/blog/dubai-khda-okul-dereceleri-ucret-karsilastirmasi/",
    "https://www.edualist.com/tr/blog/dubai-lise-secimi/",
    "https://www.edualist.com/tr/blog/dubai-mi-abu-dhabi-mi-yasam-maliyeti/",
    "https://www.edualist.com/tr/blog/dubai-okul-basvuru-takvimi-2027/",
    "https://www.edualist.com/tr/blog/dubai-top-10-okullari/",
    "https://www.edualist.com/tr/blog/dubai-okul-ucretleri-2026/",
    "https://www.edualist.com/tr/blog/dubai-okul-ucretleri-tl/",
    "https://www.edualist.com/tr/blog/dubai-okul-yil-ortasi-kayit/",
    "https://www.edualist.com/tr/blog/dubai-ozel-okul-mu-devlet-okulu-mu/",
    "https://www.edualist.com/tr/blog/dubai-semt-okul-haritasi/",
    "https://www.edualist.com/tr/blog/dubai-semt-rehberi/",
    "https://www.edualist.com/tr/blog/dubai-top-10-okullari/",
    "https://www.edualist.com/tr/blog/dubai-yasam-maliyeti-2026/",
    "https://www.edualist.com/tr/blog/dubai-yatili-okul-rehberi/",
    "https://www.edualist.com/tr/blog/gems-dubai-american-academy-incelemesi/",
    "https://www.edualist.com/tr/blog/gems-founders-school-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/gems-jumeirah-primary-school-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/gems-wellington-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/gems-winchester-school-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/gems-world-academy-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/greenfield-international-school-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/",
    "https://www.edualist.com/tr/blog/jess-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/jumeirah-college-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/kings-school-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/nord-anglia-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/raffles-world-academy-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/repton-school-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/robert-kolej-ucreti-2026/",
    "https://www.edualist.com/tr/blog/safa-community-school-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/sunmarke-school-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/turkiye-dubai-okul-ucreti-karsilastirma/",

    # 23 Aralık 2026 — TR stil/görsel yolu düzeltmesi, görünür SSS, kurucu bilgileri ve SEN tavsiyesi güncellemesi
    "https://www.edualist.com/tr/",
    "https://www.edualist.com/en/about/",
    "https://www.edualist.com/en/abu-dhabi/",
    "https://www.edualist.com/en/academic-coaching/",
    "https://www.edualist.com/en/dubai/",
    "https://www.edualist.com/en/international-school-consulting/",
    "https://www.edualist.com/tr/abu-dhabi/",
    "https://www.edualist.com/tr/dubai/",
    "https://www.edualist.com/tr/dubai/okul-degistirme/",
    "https://www.edualist.com/tr/hakkimda/",
    "https://www.edualist.com/tr/uluslararasi-akademik-kocluk/",
    "https://www.edualist.com/tr/uluslararasi-okul-danismanligi/",
    "https://www.edualist.com/en/dubai-salary-calculator/",
    "https://www.edualist.com/tr/okul-ucretleri-karsilastirma/",
    "https://www.edualist.com/tr/dubai-okul-bulucu-edubot/",
    "https://www.edualist.com/tr/neden-biz/",
    "https://www.edualist.com/tr/ozel-okul-ucretleri-karsilastirma-2026/",
    "https://www.edualist.com/en/blog/how-to-pass-international-school-interview/",
    "https://www.edualist.com/en/blog/limited-english-child-dubai-school/",
    "https://www.edualist.com/tr/blog/cocugumu-yurtdisinda-okutmali-miyim/",
    "https://www.edualist.com/tr/blog/dubai-eal-destekli-okullar/",
    "https://www.edualist.com/tr/blog/dubai-ozel-egitim-sen-rehberi/",
    "https://www.edualist.com/en/blog/",
    "https://www.edualist.com/en/blog/dubai-relocation-timeline-2027/",
    "https://www.edualist.com/en/blog/dubai-school-selection-mistakes/",
    "https://www.edualist.com/en/blog/dubai-schools-with-strong-eal-support/",
    "https://www.edualist.com/en/blog/dubai-special-education-sen-guide/",
    "https://www.edualist.com/en/blog/eduentry-international-assessment/",
    "https://www.edualist.com/en/blog/safa-community-school-dubai-review/",
    "https://www.edualist.com/en/blog/should-my-child-study-abroad/",
    "https://www.edualist.com/en/blog/third-culture-kids-guide/",
    "https://www.edualist.com/en/blog/turkey-46000-children-abroad/",
    "https://www.edualist.com/en/blog/turkish-school-in-dubai/",
    "https://www.edualist.com/tr/blog/",
    "https://www.edualist.com/tr/blog/dubai-okul-seciminde-5-hata/",
    "https://www.edualist.com/tr/blog/dubai-tasima-takvimi-2027/",
    "https://www.edualist.com/tr/blog/dubai-turk-okulu-var-mi/",
    "https://www.edualist.com/tr/blog/eduentry-uluslararasi-akademik-degerlendirme-nedir/",
    "https://www.edualist.com/tr/blog/ingilizcesi-yetersiz-cocuk-dubai-okulu-uyum/",
    "https://www.edualist.com/tr/blog/turk-egitim-sisteminden-uluslararasi-okula-gecis/",
    "https://www.edualist.com/tr/blog/turkiye-yilda-46000-cocugunu-yurt-disina-gonderiyor/",
    "https://www.edualist.com/tr/blog/ucuncu-kultur-cocugu-tck-rehberi/",
    "https://www.edualist.com/tr/blog/uluslararasi-okul-mulakati-nasil-gecilir/",
    "https://www.edualist.com/en/blog/anxious-generation-teen-mental-health/",
    "https://www.edualist.com/en/blog/before-moving-to-dubai/",
    "https://www.edualist.com/en/blog/dubai-boarding-schools-guide/",
    "https://www.edualist.com/en/blog/dubai-school-university-destinations/",
    "https://www.edualist.com/en/blog/ib-diploma-university-requirements/",
    "https://www.edualist.com/en/blog/school-enrolment-germany/",
    "https://www.edualist.com/en/blog/turkey-to-dubai-international-school/",
    "https://www.edualist.com/en/blog/turkish-students-succeeding-in-dubai/",
    "https://www.edualist.com/en/blog/what-does-an-education-coach-do/",
    "https://www.edualist.com/en/blog/what-is-an-academic-coach/",
    "https://www.edualist.com/en/blog/what-is-eal/",
    "https://www.edualist.com/en/blog/why-high-achievers-struggle-with-ib/",
    "https://www.edualist.com/en/blog/why-turkish-education-falls-short/",
    "https://www.edualist.com/tr/blog/cocugum-ib-ye-hazir-mi/",
    "https://www.edualist.com/tr/blog/dubai-ib-ogrencileri-akademik-kocluk/",
    "https://www.edualist.com/tr/blog/dubai-ib-okul-secimi/",
    "https://www.edualist.com/tr/blog/dubai-okul-universite-yerlesim/",
    "https://www.edualist.com/tr/blog/dubai-okul-yil-ortasi-kayit/",
    "https://www.edualist.com/tr/blog/dubai-ozel-okul-mu-devlet-okulu-mu/",
    "https://www.edualist.com/tr/blog/dubai-turk-aileler-okul-rehberi/",
    "https://www.edualist.com/tr/blog/ingiltere-devlet-ozel-okul/",
    "https://www.edualist.com/tr/blog/turkiye-egitim-sistemi-neden-yetmiyor/",
    "https://www.edualist.com/tr/blog/turkiyeden-dubaya-tasima-cocuk-okul/",
    "https://www.edualist.com/en/blog/cat4-test-preparation-dubai/",
    "https://www.edualist.com/en/blog/dubai-school-enrollment-documents-guide/",
    "https://www.edualist.com/en/blog/what-students-should-learn-for-ai-era/",
    "https://www.edualist.com/tr/blog/abd-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/abu-dhabi-okul-danismanligi/",
    "https://www.edualist.com/tr/blog/abu-dhabi-okul-ucretleri-2026-2027/",
    "https://www.edualist.com/tr/blog/abu-dhabi-uluslararasi-okullar/",
    "https://www.edualist.com/tr/blog/akademik-koc-nedir/",
    "https://www.edualist.com/tr/blog/almanya-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/almanyada-turk-okulu-var-mi/",
    "https://www.edualist.com/tr/blog/anxious-generation-ergen-ruh-sagligi/",
    "https://www.edualist.com/tr/blog/anxious-generation-oyun-temelli-cocukluk/",
    "https://www.edualist.com/tr/blog/basarili-ogrenciler-ib-de-neden-zorlanir/",
    "https://www.edualist.com/tr/blog/cat4-hazirligi-dubai/",
    "https://www.edualist.com/tr/blog/cat4-sinavi-nedir/",
    "https://www.edualist.com/tr/blog/cocugum-akademik-olarak-geride-kaliyor/",
    "https://www.edualist.com/tr/blog/cocugum-ders-calismak-istemiyor/",
    "https://www.edualist.com/tr/blog/cocugum-ib-ye-basliyor/",
    "https://www.edualist.com/tr/blog/cocugum-motivasyonunu-kaybetti/",
    "https://www.edualist.com/tr/blog/cocugum-okul-degistiriyor/",
    "https://www.edualist.com/tr/blog/cocugum-ozguvensiz-ve-cekingen/",
    "https://www.edualist.com/tr/blog/cocugum-sinav-kaygisi-yasiyor/",
    "https://www.edualist.com/tr/blog/cocugum-telefona-ekrana-bagimli/",
    "https://www.edualist.com/tr/blog/cocugum-uluslararasi-okula-geciyor/",
    "https://www.edualist.com/tr/blog/cocugumun-guclu-yonleri/",
    "https://www.edualist.com/tr/blog/cocugunuzun-gercek-akademik-seviyesi/",
    "https://www.edualist.com/tr/blog/dubai-amerikan-mufredat-ap-okullari/",
    "https://www.edualist.com/tr/blog/dubai-basarili-turk-ogrenciler/",
    "https://www.edualist.com/tr/blog/dubai-british-okullari-rehberi/",
    "https://www.edualist.com/tr/blog/dubai-egitim-sistemi/",
    "https://www.edualist.com/tr/blog/dubai-en-iyi-uluslararasi-okullar/",
    "https://www.edualist.com/tr/blog/dubai-expat-cocuk-akademik-destek/",
    "https://www.edualist.com/tr/blog/dubai-gelmeden-once-bilmeniz-gerekenler/",
    "https://www.edualist.com/tr/blog/dubai-ib-okullari-mezun-basarisi/",
    "https://www.edualist.com/tr/blog/dubai-ikamet-vize/",
    "https://www.edualist.com/tr/blog/dubai-ingiliz-okullari-a-level/",
    "https://www.edualist.com/tr/blog/dubai-khda-okul-dereceleri-ucret-karsilastirmasi/",
    "https://www.edualist.com/tr/blog/dubai-lise-secimi/",
    "https://www.edualist.com/tr/blog/dubai-maaslar-2026/",
    "https://www.edualist.com/tr/blog/dubai-maaslar-finans-muhasebe-hukuk/",
    "https://www.edualist.com/tr/blog/dubai-maaslar-insaat-mimarlik/",
    "https://www.edualist.com/tr/blog/dubai-maaslar-ogretmen/",
    "https://www.edualist.com/tr/blog/dubai-maaslar-otelcilik-turizm-havayollari/",
    "https://www.edualist.com/tr/blog/dubai-maaslar-saglik/",
    "https://www.edualist.com/tr/blog/dubai-maaslar-yazilim-teknoloji/",
    "https://www.edualist.com/tr/blog/dubai-mi-abu-dhabi-mi-yasam-maliyeti/",
    "https://www.edualist.com/tr/blog/dubai-okul-basvuru-nasil-yapilir/",
    "https://www.edualist.com/tr/blog/dubai-okul-basvuru-takvimi-2027/",
    "https://www.edualist.com/tr/blog/dubai-okul-bekleme-listesi/",
    "https://www.edualist.com/tr/blog/dubai-okul-burs-imkanlari/",
    "https://www.edualist.com/tr/blog/dubai-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/dubai-okul-kayit-sezonu-ne-zaman-baslar/",
    "https://www.edualist.com/tr/blog/dubai-okul-tatil-tarihleri/",
    "https://www.edualist.com/tr/blog/dubai-okul-ucretleri-2026/",
    "https://www.edualist.com/tr/blog/dubai-okul-ucretleri-tl/",
    "https://www.edualist.com/tr/blog/dubai-semt-okul-haritasi/",
    "https://www.edualist.com/tr/blog/dubai-semt-rehberi/",
    "https://www.edualist.com/tr/blog/dubai-top-10-okullari/",
    "https://www.edualist.com/tr/blog/dubai-turk-toplulugu-mahalleler/",
    "https://www.edualist.com/tr/blog/dubai-turkce-dil-koruma/",
    "https://www.edualist.com/tr/blog/dubai-yasam-maliyeti-2026/",
    "https://www.edualist.com/tr/blog/eal-nedir/",
    "https://www.edualist.com/tr/blog/egitim-kocu-ne-yapar/",
    "https://www.edualist.com/tr/blog/farklilastirilmis-ogretim-nedir/",
    "https://www.edualist.com/tr/blog/fransa-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/gelecegin-meslekleri-ebeveyn-sorulari/",
    "https://www.edualist.com/tr/blog/gems-world-academy-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/hollanda-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/ib-alevel-amerikan-mufredat-karsilastirma/",
    "https://www.edualist.com/tr/blog/ib-de-zorlaniyorum-akademik-koc/",
    "https://www.edualist.com/tr/blog/ib-diploma-universite-basvuru/",
    "https://www.edualist.com/tr/blog/ib-gecisinde-akademik-kocluk/",
    "https://www.edualist.com/tr/blog/ingilizce-bilmeden-dubai-okul/",
    "https://www.edualist.com/tr/blog/ingiltere-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/ingilterede-turk-okulu-var-mi/",
    "https://www.edualist.com/tr/blog/international-school-nedir/",
    "https://www.edualist.com/tr/blog/ispanya-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/isvicre-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/italya-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/kanada-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/katar-okul-kayit-rehberi/",
    "https://www.edualist.com/tr/blog/khda-notu-nedir/",
    "https://www.edualist.com/tr/blog/kizim-sinifin-zemininde-yatiyordu/",
    "https://www.edualist.com/tr/blog/lgs-surecinde-ders-calis-savaslari/",
    "https://www.edualist.com/tr/blog/lise-ogrencisi-staj-is-deneyimi/",
    "https://www.edualist.com/tr/blog/lise-ogrencisi-yaz-programlari/",
    "https://www.edualist.com/tr/blog/lise-yurt-disi-tasinma-adaptasyon/",
    "https://www.edualist.com/tr/blog/oglumun-ingilizcesi-iyiydi/",
    "https://www.edualist.com/tr/blog/ogretmen-tembel-dedi/",
    "https://www.edualist.com/tr/blog/online-akademik-kocluk/",
    "https://www.edualist.com/tr/blog/ozel-ders-mi-akademik-koc-mu/",
    "https://www.edualist.com/tr/blog/pisa-2025-erken-is-deneyimi/",
    "https://www.edualist.com/tr/blog/pisa-2025-turkiye-sonuclari/",
    "https://www.edualist.com/tr/blog/pisa-nedir/",
    "https://www.edualist.com/tr/blog/raffles-world-academy-dubai-incelemesi/",
    "https://www.edualist.com/tr/blog/robert-kolej-ucreti-2026/",
    "https://www.edualist.com/tr/blog/turkiye-dubai-okul-ucreti-karsilastirma/",
    "https://www.edualist.com/tr/blog/turkiye-ozel-okuldan-dubai-uluslararasi-okula-gecis/",
    "https://www.edualist.com/tr/blog/uluslararasi-okul-mulakat-sorulari/",
    "https://www.edualist.com/tr/blog/universitede-fark-yaratan-aktiviteler/",
    "https://www.edualist.com/tr/blog/yapay-zeka-caginda-ogrenciler-ne-ogrenmeli/",
    "https://www.edualist.com/tr/blog/yapay-zekaya-direncli-meslekler/",
    "https://www.edualist.com/tr/blog/yurt-disi-universite-hazirlik-lisede/",
    "https://www.edualist.com/tr/blog/yurt-disina-tasinirken-okul-secimi/",
    "https://www.edualist.com/tr/blog/yurtdisi-egitim-maliyet-karsilastirma/",

    # 21 Aralık 2026 — Recommendation #5: school transfer pages + hub page optimizations (brand tagline, 20yr experience, Service schema, FAQs, blog CTAs)
    "https://www.edualist.com/tr/dubai/okul-degistirme/",
    "https://www.edualist.com/en/dubai/school-transfer/",
    "https://www.edualist.com/tr/dubai/",
    "https://www.edualist.com/en/dubai/",
    "https://www.edualist.com/tr/abu-dhabi/",
    "https://www.edualist.com/en/abu-dhabi/",

    # 21 Aralık 2026 — New Abu Dhabi landing pages + SEO updates (TR/EN homepages, Dubai pages, blog CTAs)
    "https://www.edualist.com/tr/abu-dhabi/",
    "https://www.edualist.com/en/abu-dhabi/",
    "https://www.edualist.com/tr/blog/abu-dhabi-okul-danismanligi/",
    "https://www.edualist.com/tr/blog/abu-dhabi-okul-ucretleri-2026-2027/",
    "https://www.edualist.com/tr/blog/abu-dhabi-uluslararasi-okullar/",
    "https://www.edualist.com/en/blog/abu-dhabi-international-schools/",

    # 21 Aralık 2026 — Section 2 SEO: en/ title+H1+credentials+testimonials; consulting page credentials
    "https://www.edualist.com/en/",
    "https://www.edualist.com/en/international-school-consulting/",

    # 21 Aralık 2026 — Section 1 SEO: canonical / → TR root, hreflang parity, blog badge fix
    "https://www.edualist.com/tr/",
    "https://www.edualist.com/tr/",

    # 21 Aralık 2026 — /en/eduentry/ new landing page
    "https://www.edualist.com/en/eduentry/",

    # 20 Aralık 2026 — /en/ H1 brand-level; /en/international-school-consulting/ multi-country depth + destinations section
    "https://www.edualist.com/en/",
    "https://www.edualist.com/en/international-school-consulting/",

    # 20 Aralık 2026 — /en/dubai/ + /en/international-school-consulting/ repositioned for expat families
    "https://www.edualist.com/en/dubai/",

    # 20 Aralık 2026 — /dubai/ + /blog/ converted to redirect pages; /tr/dubai/ unblocked
    "https://www.edualist.com/dubai/",
    "https://www.edualist.com/blog/",
    "https://www.edualist.com/tr/dubai/",
    "https://www.edualist.com/tr/blog/",

    # 20 Aralık 2026 — FAQPage schema + Person sameAs (IICS/ENKA/TED) + Organization foundingDate
    "https://www.edualist.com/hakkimda/",
    "https://www.edualist.com/en/about/",
    "https://www.edualist.com/tr/blog/dubai-okul-yil-ortasi-kayit/",
    "https://www.edualist.com/tr/blog/dubai-eal-destekli-okullar/",
    "https://www.edualist.com/tr/blog/dubai-ib-ogrencileri-akademik-kocluk/",
    "https://www.edualist.com/en/blog/what-students-should-learn-for-ai-era/",

    # 19 Aralık 2026 — alternateName Ozlem Cimen; /en/ title→Expat Families; root title fix; /tr/ desc→real queries
    "https://www.edualist.com/hakkimda/",
    "https://www.edualist.com/en/",
    "https://www.edualist.com/tr/",
    "https://www.edualist.com/tr/",
    # 19 Aralık 2026 — CTR fix: okul-ucretleri-karsilastirma description now includes %147 stat and country list
    "https://www.edualist.com/okul-ucretleri-karsilastirma/",
    # 19 Aralık 2026 — CTR fix x4: ogretmen desc truncation fix; ai-proof-jobs 2026-27; insaat add işçi; maaslar-2026 broaden title
    "https://www.edualist.com/blog/dubai-maaslar-ogretmen/",
    "https://www.edualist.com/en/blog/ai-proof-jobs/",
    "https://www.edualist.com/blog/dubai-maaslar-insaat-mimarlik/",
    "https://www.edualist.com/blog/dubai-maaslar-2026/",
    # 19 Aralık 2026 — CTR fix: boarding-schools-guide title/meta rewrite; international-school-nedir description fix
    "https://www.edualist.com/en/blog/dubai-boarding-schools-guide/",
    "https://www.edualist.com/blog/international-school-nedir/",

    # 18 Aralık 2026 — YENİ: 3 yeni blog yazısı + EduBot CTAs + og:title/og:description düzeltmeleri
    "https://www.edualist.com/blog/dubai-okul-ucretleri-tl/",
    "https://www.edualist.com/blog/dubai-turk-toplulugu-mahalleler/",
    "https://www.edualist.com/blog/dubai-turkce-dil-koruma/",
    "https://www.edualist.com/blog/dubai-okul-seciminde-5-hata/",
    "https://www.edualist.com/blog/dubai-turk-aileler-okul-rehberi/",
    "https://www.edualist.com/blog/robert-kolej-ucreti-2026/",
    "https://www.edualist.com/blog/international-school-nedir/",
    "https://www.edualist.com/blog/eal-nedir/",
    "https://www.edualist.com/blog/dubai-okul-tatil-tarihleri/",
    "https://www.edualist.com/blog/dubai-okul-kayit-sezonu-ne-zaman-baslar/",
    "https://www.edualist.com/blog/dubai-turk-okulu-var-mi/",
    "https://www.edualist.com/en/blog/dubai-school-holidays/",
    "https://www.edualist.com/en/blog/ib-diploma-university-requirements/",
    "https://www.edualist.com/blog/",

    # 18 Aralık 2026 — GÜNCELLEME: 5 sayfa pozisyon kayıpları için güncellendi (GEMS alternatifleri, 2026-27 tatil tarihleri, 2027-28 ücret öngörüsü, keyword türevleri, okul kayıt SSS)
    "https://www.edualist.com/en/blog/dubai-top-schools/",
    "https://www.edualist.com/en/blog/dubai-school-holidays/",
    "https://www.edualist.com/en/blog/dubai-school-fees-2026/",
    "https://www.edualist.com/blog/dubai-okul-kayit-rehberi/",

    # 17 Aralık 2026 — YENİ: Dubai Maaş Hesaplayıcı (TR + EN) + inline widget tüm 14 maaş blog yazısında
    "https://www.edualist.com/dubai-maas-hesaplayici/",
    "https://www.edualist.com/en/dubai-salary-calculator/",
    "https://www.edualist.com/blog/dubai-maaslar-insaat-mimarlik/",
    "https://www.edualist.com/blog/dubai-maaslar-saglik/",
    "https://www.edualist.com/blog/dubai-maaslar-yazilim-teknoloji/",
    "https://www.edualist.com/blog/dubai-maaslar-finans-muhasebe-hukuk/",
    "https://www.edualist.com/blog/dubai-maaslar-otelcilik-turizm-havayollari/",
    "https://www.edualist.com/blog/dubai-maaslar-ogretmen/",
    "https://www.edualist.com/blog/dubai-maaslar-2026/",
    "https://www.edualist.com/en/blog/dubai-construction-architecture-salaries/",
    "https://www.edualist.com/en/blog/dubai-healthcare-salaries/",
    "https://www.edualist.com/en/blog/dubai-software-technology-salaries/",
    "https://www.edualist.com/en/blog/dubai-finance-accounting-legal-salaries/",
    "https://www.edualist.com/en/blog/dubai-hospitality-tourism-aviation-salaries/",
    "https://www.edualist.com/en/blog/dubai-teacher-salaries-2026/",
    "https://www.edualist.com/en/blog/dubai-salaries-2026/",

    # 17 Aralık 2026 — llms files updated: JESS/Sunmarke fixes, Emirates ID correction, Dec 2026 Q&A blocks; .htaccess charset fix; en/dubai/ date fix
    "https://www.edualist.com/llms.txt",
    "https://www.edualist.com/llms-full.txt",
    "https://www.edualist.com/en/llms.txt",
    "https://www.edualist.com/en/llms-full.txt",
    "https://www.edualist.com/en/dubai/",

    # 17 Aralık 2026 — new TR+EN school reviews: EIS, Greenfield, GEMS Winchester
    "https://www.edualist.com/blog/emirates-international-school-dubai-incelemesi/",
    "https://www.edualist.com/en/blog/emirates-international-school-dubai-review/",
    "https://www.edualist.com/blog/greenfield-international-school-dubai-incelemesi/",
    "https://www.edualist.com/en/blog/greenfield-international-school-dubai-review/",
    "https://www.edualist.com/blog/gems-winchester-school-dubai-incelemesi/",
    "https://www.edualist.com/en/blog/gems-winchester-school-dubai-review/",

    # 16 Aralık 2026 — new TR+EN post: yapay-zeka-caginda-ogrenciler-ne-ogrenmeli / what-students-should-learn-for-ai-era
    "https://www.edualist.com/blog/yapay-zeka-caginda-ogrenciler-ne-ogrenmeli/",
    "https://www.edualist.com/en/blog/what-students-should-learn-for-ai-era/",

    # 15 Aralık 2026 — title/meta/H1/dateModified: Tier 2 + Tier 3 pages (pos 5–26)
    "https://www.edualist.com/en/blog/dubai-top-schools/",
    "https://www.edualist.com/en/blog/dubai-school-scholarships/",
    "https://www.edualist.com/en/blog/dubai-khda-outstanding-schools/",
    "https://www.edualist.com/en/blog/dubai-education-system/",
    "https://www.edualist.com/en/blog/what-is-a-khda-rating/",
    "https://www.edualist.com/en/blog/dubai-salaries-2026/",
    "https://www.edualist.com/en/blog/dubai-ib-schools-graduate-success/",
    "https://www.edualist.com/en/blog/dubai-boarding-schools-guide/",

    # 15 Aralık 2026 — re-crawl request: biggest position drops from GSC alerts
    "https://www.edualist.com/en/blog/dubai-cost-of-living-2026/",
    "https://www.edualist.com/en/blog/dubai-school-fees-2026/",
    "https://www.edualist.com/en/blog/dubai-british-school-review/",

    # 14 Aralık 2026 — title/meta/dateModified fix: school reviews + AI jobs + TR salary
    "https://www.edualist.com/en/blog/repton-school-dubai-review/",
    "https://www.edualist.com/en/blog/brighton-college-dubai-review/",
    "https://www.edualist.com/en/blog/jumeirah-college-dubai-review/",
    "https://www.edualist.com/en/blog/kings-school-dubai-review/",
    "https://www.edualist.com/en/blog/sunmarke-school-dubai-review/",
    "https://www.edualist.com/en/blog/ai-proof-jobs/",
    "https://www.edualist.com/blog/dubai-maaslar-saglik/",

    # 10 Aralık 2026 — 3 yeni blog yazısı (akademik koçluk kampanyası) + coaching sayfaları
    "https://www.edualist.com/blog/ib-de-zorlaniyorum-akademik-koc/",
    "https://www.edualist.com/blog/online-akademik-kocluk/",
    "https://www.edualist.com/en/blog/academic-coaching-ib-students-dubai/",
    "https://www.edualist.com/uluslararasi-akademik-kocluk/",
    "https://www.edualist.com/en/academic-coaching/",

    # 10 Aralık 2026 — 2 yeni TR blog yazısı
    "https://www.edualist.com/blog/dubai-semt-okul-haritasi/",
    "https://www.edualist.com/blog/ingilizce-bilmeden-dubai-okul/",

    # 9 Aralık 2026 — new standalone TR pages
    "https://www.edualist.com/ozel-okul-ucretleri-karsilastirma-2026/",
    "https://www.edualist.com/dubai-okul-bulucu-edubot/",

    # 9 Aralık 2026 — Eduentry baseline CTA added to 4 EN reviews (missed in prior pass)
    "https://www.edualist.com/en/blog/american-school-of-dubai-review/",
    "https://www.edualist.com/en/blog/dubai-college-review/",
    "https://www.edualist.com/en/blog/dubai-international-academy-review/",
    "https://www.edualist.com/en/blog/gems-wellington-dubai-review/",

    # 9 Aralık 2026 — new: 4 relocation-corridor landing pages
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-uk-schools/",
    "https://www.edualist.com/en/blog/relocating-to-dubai-from-us-schools/",
    "https://www.edualist.com/en/blog/dubai-schools-with-strong-eal-support/",
    "https://www.edualist.com/en/blog/dubai-schools-mid-year-admissions/",
    # 9 Aralık 2026 — new: /en/international-school-fees-comparison/ + hreflang on TR fees page
    "https://www.edualist.com/en/international-school-fees-comparison/",
    "https://www.edualist.com/okul-ucretleri-karsilastirma/",
    # 9 Aralık 2026 — new: /en/ai-school-finder-dubai/ (EduBot landing page)
    "https://www.edualist.com/en/ai-school-finder-dubai/",
    # 9 Aralık 2026 — fix: /en/dubai/ + /dubai/ commission-free messaging + pricing
    "https://www.edualist.com/en/dubai/",
    "https://www.edualist.com/dubai/",

    # 8 Aralık 2026 — new TR+EN post: dubai-ikamet-vize / dubai-residence-visa-guide
    "https://www.edualist.com/blog/dubai-ikamet-vize/",
    "https://www.edualist.com/en/blog/dubai-residence-visa-guide/",
    # 7 Aralık 2026 — new EN post: dubai-teacher-salaries-2026 (EN translation of maaslar-ogretmen)
    "https://www.edualist.com/en/blog/dubai-teacher-salaries-2026/",
    # 7 Aralık 2026 — new EN post: cat4-test-preparation-dubai (EN translation of cat4-hazirligi-dubai)
    "https://www.edualist.com/en/blog/cat4-test-preparation-dubai/",
    # 7 Aralık 2026 — new: /en/llms.txt (EN LLM content index)
    "https://www.edualist.com/en/llms.txt",
    # 7 Aralık 2026 — mid-article CTA + Dataset schema: best-schools, fees-2026, fees-comparison; bulk article:modified_time (138 pages)
    "https://www.edualist.com/blog/dubai-en-iyi-uluslararasi-okullar/",
    # 7 Aralık 2026 — content update: okul-ucretleri-karsilastirma (visible summary table added above chart)
    "https://www.edualist.com/okul-ucretleri-karsilastirma/",
    # 7 Aralık 2026 — Dubai bridge CTA added: cocugunuzun-guclu-yonleri
    # 7 Aralık 2026 — Dubai bridge CTA added: yapay-zekaya-direncli-meslekler
    "https://www.edualist.com/blog/yapay-zekaya-direncli-meslekler/",
    # 7 Aralık 2026 — article:modified_time added: dubai-okul-ucretleri-2026, dubai-maaslar-2026
    "https://www.edualist.com/blog/dubai-okul-ucretleri-2026/",
    "https://www.edualist.com/blog/dubai-maaslar-2026/",

    # 7 Aralık 2026 — new post: Dubai öğretmen maaşları (teacher salaries, child school discount)
    "https://www.edualist.com/blog/dubai-maaslar-ogretmen/",
    # 7 Aralık 2026 — new post: CAT4 hazırlık rehberi (how to prepare, 6-week plan, score interpretation)
    "https://www.edualist.com/blog/cat4-hazirligi-dubai/",
    # 7 Aralık 2026 — title rewrite: dubai-ib-graduate-success EN ("best IB schools" query match)
    "https://www.edualist.com/en/blog/dubai-ib-schools-graduate-success/",
    # 7 Aralık 2026 — title + desc rewrite: almanyada-turk-okulu (Maarif 6 şehir specifics)
    "https://www.edualist.com/blog/almanyada-turk-okulu-var-mi/",
    # 7 Aralık 2026 — title rewrite: dubai-salaries EN (AED range added)
    "https://www.edualist.com/en/blog/dubai-salaries-2026/",
    # 7 Aralık 2026 — year update 2026-27: repton, jess, jumeirah-college, ASD reviews EN
    "https://www.edualist.com/en/blog/repton-school-dubai-review/",
    "https://www.edualist.com/en/blog/jess-dubai-review/",
    "https://www.edualist.com/en/blog/jumeirah-college-dubai-review/",
    "https://www.edualist.com/en/blog/american-school-of-dubai-review/",
    # 7 Aralık 2026 — ai-proof-jobs EN: 2 new FAQ items added (AI-proof careers, which jobs safe from AI)
    "https://www.edualist.com/en/blog/ai-proof-jobs/",
    # 7 Aralık 2026 — meta rewrite: dubai-okul-tatil-tarihleri (2026-27 & 2027-28 both years added to title)
    "https://www.edualist.com/blog/dubai-okul-tatil-tarihleri/",
    # 7 Aralık 2026 — title fix: yapay-zekaya-direncli-meslekler ("en az etkilenecek" query match)
    "https://www.edualist.com/blog/yapay-zekaya-direncli-meslekler/",
    # 7 Aralık 2026 — meta rewrite: dubai-top-schools EN (2026-27, KHDA ratings + fees in title)
    "https://www.edualist.com/en/blog/dubai-top-schools/",
    # 7 Aralık 2026 — meta rewrite: dubai-cost-of-living EN (2026-27 + AED total in description)
    "https://www.edualist.com/en/blog/dubai-cost-of-living-2026/",
    # 7 Aralık 2026 — meta + OG rewrite: robert-kolej (range 2.488.200–2.619.000 TL, ek giderler dahil değil) + inline consultation link
    "https://www.edualist.com/blog/robert-kolej-ucreti-2026/",
    # 7 Aralık 2026 — meta rewrite: international-school-nedir (IB/British/AP farkları hook)
    "https://www.edualist.com/blog/international-school-nedir/",
    # 7 Aralık 2026 — meta + OG rewrite: dubai-school-holidays EN (2026-27 & 2027-28 both years)
    "https://www.edualist.com/en/blog/dubai-school-holidays/",
    # 7 Aralık 2026 — meta + OG rewrite: ib-diploma-university-requirements EN (description shortened)
    "https://www.edualist.com/en/blog/ib-diploma-university-requirements/",
    # 7 Aralık 2026 — CTA strengthened: ai-proof-jobs EN (AI→curriculum bridge)
    "https://www.edualist.com/en/blog/ai-proof-jobs/",
    # 7 Aralık 2026 — internal link added: international-education-cost → what-is-an-international-school
    "https://www.edualist.com/en/blog/international-education-cost/",
    # 7 Aralık 2026 — internal link added: dubai-international-academy-review → interview questions
    "https://www.edualist.com/en/blog/dubai-international-academy-review/",
    # 7 Aralık 2026 — internal link update: what-is-an-international-school → salary hub link added
    "https://www.edualist.com/en/blog/what-is-an-international-school/",
    # 7 Aralık 2026 — internal link update: dubai-top-schools → what-is-an-international-school link added
    "https://www.edualist.com/en/blog/dubai-top-schools/",

    # 22 Kasım 2026 — YENİ EN: dubai-special-education-sen-guide (SEN guide: dyslexia, ADHD, autism, gifted)
    "https://www.edualist.com/en/blog/dubai-special-education-sen-guide/",
    # 22 Kasım 2026 — YENİ EN: dubai-school-university-destinations (IB/A-Level/American → university)
    "https://www.edualist.com/en/blog/dubai-school-university-destinations/",
    # 22 Kasım 2026 — YENİ TR: dubai-ozel-egitim-sen-rehberi (disleksi, ADHD, otizm, gifted rehberi) + hreflang güncellendi
    "https://www.edualist.com/blog/dubai-ozel-egitim-sen-rehberi/",
    # 22 Kasım 2026 — YENİ TR: dubai-okul-universite-yerlesim (IB/A-Level/Amerikan → üniversite) + hreflang güncellendi
    "https://www.edualist.com/blog/dubai-okul-universite-yerlesim/",
    # 22 Kasım 2026 — YENİ TR: cocugum-ib-ye-hazir-mi (8 soruda IB hazırlık değerlendirme)
    "https://www.edualist.com/blog/cocugum-ib-ye-hazir-mi/",
    # 22 Kasım 2026 — YENİ EN: dubai-relocation-timeline-2027 (7-step school-centred relocation guide)
    "https://www.edualist.com/en/blog/dubai-relocation-timeline-2027/",
    # 22 Kasım 2026 — YENİ TR: dubai-tasima-takvimi-2027 (taşınma takvimi, okul merkezli)
    "https://www.edualist.com/blog/dubai-tasima-takvimi-2027/",

    # 21 Kasım 2026 — YENİ EN: dubai-software-technology-salaries + TR hreflang/og/thumbnail güncellendi
    "https://www.edualist.com/en/blog/dubai-software-technology-salaries/",
    # 21 Kasım 2026 — dubai-salaries-2026 EN: cluster box updated with software-technology link
    "https://www.edualist.com/en/blog/dubai-salaries-2026/",
    # 21 Kasım 2026 — YENİ TR: dubai-maaslar-yazilim-teknoloji (developer/DevOps/data/siber güvenlik)
    "https://www.edualist.com/blog/dubai-maaslar-yazilim-teknoloji/",
    # 21 Kasım 2026 — repton: JSON-LD headline yıl düzeltmesi (2026→2027), dateModified güncellendi
    "https://www.edualist.com/blog/repton-school-dubai-incelemesi/",
    # 21 Kasım 2026 — dubai-egitim-sistemi: truncated meta açıklaması düzeltildi
    "https://www.edualist.com/blog/dubai-egitim-sistemi/",
    # 21 Kasım 2026 — dubai-school-holidays: JSON-LD yıl düzeltmesi (2027-28→2026-27)
    "https://www.edualist.com/en/blog/dubai-school-holidays/",

    # 19 Kasım 2026 — Page 3 iç link yapısı: 3 hedef sayfaya 9 inline body link eklendi
    "https://www.edualist.com/en/blog/dubai-top-schools/",
    "https://www.edualist.com/en/blog/dubai-khda-outstanding-schools/",
    "https://www.edualist.com/en/blog/dubai-school-scholarships/",
    "https://www.edualist.com/en/blog/cat4-test-dubai/",
    "https://www.edualist.com/en/blog/international-school-interview-questions/",

    # 19 Kasım 2026 — Medium-term SERP: title 2026→2026-27, meta desc güncellendi (3 EN sayfa)
    "https://www.edualist.com/en/blog/dubai-british-schools-a-level/",
    "https://www.edualist.com/en/blog/ib-diploma-university-requirements/",
    "https://www.edualist.com/en/blog/what-is-eal/",

    # 19 Kasım 2026 — GA bounce fix: EN ana sayfa header güncellendi + 6 sayfaya iç link eklendi
    "https://www.edualist.com/en/",
    "https://www.edualist.com/en/blog/my-childs-character-strengths/",
    "https://www.edualist.com/en/blog/dubai-education-system/",
    "https://www.edualist.com/en/blog/international-education-cost/",
    "https://www.edualist.com/blog/anxious-generation-oyun-temelli-cocukluk/",

    # 19 Kasım 2026 — İç link eklendi: dubai-gcse-nedir + fransa bounce fix
    "https://www.edualist.com/blog/dubai-gcse-nedir/",
    "https://www.edualist.com/blog/dubai-ingiliz-okullari-a-level/",
    "https://www.edualist.com/blog/dubai-en-iyi-uluslararasi-okullar/",
    "https://www.edualist.com/blog/dubai-top-10-okullari/",
    "https://www.edualist.com/blog/fransa-okul-kayit-rehberi/",

    # 19 Kasım 2026 — YENİ: Dubai okul kaydı belgeleri rehberi (apostil, TC, Emirates ID, KHDA)
    "https://www.edualist.com/blog/dubai-okul-kaydi-apostil-rehberi/",
    "https://www.edualist.com/en/blog/dubai-school-enrollment-documents-guide/",

    # 14-18 Kasım 2026 — 6 yeni okul incelemesi (DESS/DESC, GEMS World Academy, Raffles World Academy)
    "https://www.edualist.com/blog/dess-desc-dubai-incelemesi/",
    "https://www.edualist.com/en/blog/dess-desc-dubai-review/",
    "https://www.edualist.com/blog/gems-world-academy-dubai-incelemesi/",
    "https://www.edualist.com/en/blog/gems-world-academy-dubai-review/",
    "https://www.edualist.com/blog/raffles-world-academy-dubai-incelemesi/",
    "https://www.edualist.com/en/blog/raffles-world-academy-dubai-review/",

    # Nov 2026 — GSC "Discovered not indexed" push: 11 EN blog pages never crawled
    "https://www.edualist.com/en/blog/academic-support-expat-child-dubai/",
    "https://www.edualist.com/en/blog/cat4-practice-test-sample-questions/",
    "https://www.edualist.com/en/blog/child-starting-international-school-dubai/",
    "https://www.edualist.com/en/blog/dubai-school-application-timeline-2027/",
    "https://www.edualist.com/en/blog/dubai-school-comparison/",
    "https://www.edualist.com/en/blog/dubai-school-hidden-costs/",
    "https://www.edualist.com/en/blog/dubai-school-selection-mistakes/",
    "https://www.edualist.com/en/blog/dubai-secondary-school-guide/",
    "https://www.edualist.com/en/blog/gems-founders-school-dubai-review/",
    "https://www.edualist.com/en/blog/searching-for-turkish-school-dubai/",
    "https://www.edualist.com/en/blog/year-6-to-year-7-transition-dubai/",

    # Nov 2026 — SEO CTR fix: title/meta/OG/twitter updated for 7 high-impression low-CTR pages
    "https://www.edualist.com/en/blog/dubai-school-holidays/",
    "https://www.edualist.com/blog/robert-kolej-ucreti-2026/",
    "https://www.edualist.com/en/blog/cat4-test-dubai/",
    "https://www.edualist.com/blog/international-school-nedir/",
    "https://www.edualist.com/en/blog/what-is-eal/",
    "https://www.edualist.com/en/blog/ib-diploma-university-requirements/",
    "https://www.edualist.com/en/blog/repton-school-dubai-review/",

    # Nov 2026 — Grup 2 visibility fix: title/meta/OG/content update for 10 low-ranking pages
    "https://www.edualist.com/blog/pisa-2025-turkiye-sonuclari/",
    "https://www.edualist.com/blog/pisa-2025-erken-is-deneyimi/",
    "https://www.edualist.com/blog/cocugum-ib-ye-basliyor/",
    "https://www.edualist.com/blog/gems-jumeirah-primary-school-dubai-incelemesi/",
    "https://www.edualist.com/blog/nord-anglia-dubai-incelemesi/",
    "https://www.edualist.com/blog/dubai-ilkokul-ortaokul-gecisi/",
    "https://www.edualist.com/blog/cocugum-uluslararasi-okula-geciyor/",
    "https://www.edualist.com/blog/dubai-international-academy-incelemesi/",

    # Nov 2026 — Yeni post: Abu Dhabi okul ücretleri 2026-2027 (Top 15 ADEK guide)
    "https://www.edualist.com/blog/abu-dhabi-okul-ucretleri-2026-2027/",

    # Nov 2026 — CTR fix: 5 blog title/meta/OG update (GSC CTR 0% despite impressions)
    "https://www.edualist.com/blog/dubai-turk-aileler-okul-rehberi/",
    "https://www.edualist.com/blog/oglumun-ingilizcesi-iyiydi/",
    "https://www.edualist.com/blog/turkiyeden-dubaya-tasima-cocuk-okul/",
    "https://www.edualist.com/blog/dubai-gelmeden-once-bilmeniz-gerekenler/",
    "https://www.edualist.com/blog/lgs-surecinde-ders-calis-savaslari/",

    # Nov 2026 — CTR fix: eal-nedir + ib-vs-a-level-vs-ap title/meta updates
    "https://www.edualist.com/blog/eal-nedir/",
    "https://www.edualist.com/en/blog/ib-vs-a-level-vs-ap/",

    # Nov 2026 — Internal linking: related-section cluster fix + 96 pages with new in-text links
    "https://www.edualist.com/blog/cat4-sinavi-nedir/",
    "https://www.edualist.com/blog/cat4-ornek-sorular/",
    "https://www.edualist.com/blog/cocugum-sinav-kaygisi-yasiyor/",
    "https://www.edualist.com/blog/dubai-expat-cocuk-akademik-destek/",
    "https://www.edualist.com/blog/oglumun-ingilizcesi-iyiydi/",
    "https://www.edualist.com/blog/dubai-top-10-okullari/",
    "https://www.edualist.com/blog/dubai-ib-okullari-mezun-basarisi/",
    "https://www.edualist.com/blog/dubai-en-iyi-uluslararasi-okullar/",
    "https://www.edualist.com/blog/dubai-okul-ucretleri-2026/",
    "https://www.edualist.com/blog/dubai-ilkokul-ortaokul-gecisi/",
    "https://www.edualist.com/blog/cocugunuzun-gercek-akademik-seviyesi/",
    "https://www.edualist.com/blog/dubai-okul-kayit-rehberi/",
    "https://www.edualist.com/blog/dubai-turk-aileler-okul-rehberi/",
    "https://www.edualist.com/blog/international-school-nedir/",
    "https://www.edualist.com/blog/eal-nedir/",

    # Kasım 2026 — x-default hreflang fix (111 EN pages) + 4 missing pages + internal links
    "https://www.edualist.com/en/blog/",
    "https://www.edualist.com/en/blog/academic-support-expat-child-dubai/",
    "https://www.edualist.com/en/blog/cat4-practice-test-sample-questions/",
    "https://www.edualist.com/en/blog/child-starting-international-school-dubai/",
    "https://www.edualist.com/en/blog/dubai-construction-architecture-salaries/",
    "https://www.edualist.com/en/blog/dubai-finance-accounting-legal-salaries/",
    "https://www.edualist.com/en/blog/dubai-healthcare-salaries/",
    "https://www.edualist.com/en/blog/dubai-hospitality-tourism-aviation-salaries/",
    "https://www.edualist.com/en/blog/dubai-ib-school-selection/",
    "https://www.edualist.com/en/blog/dubai-school-application-timeline-2027/",
    "https://www.edualist.com/en/blog/dubai-school-comparison/",
    "https://www.edualist.com/en/blog/dubai-school-hidden-costs/",
    "https://www.edualist.com/en/blog/dubai-school-selection-mistakes/",
    "https://www.edualist.com/en/blog/dubai-school-year-groups/",
    "https://www.edualist.com/en/blog/dubai-secondary-school-guide/",
    "https://www.edualist.com/en/blog/dubai-vs-abu-dhabi-cost-of-living/",
    "https://www.edualist.com/en/blog/gems-founders-school-dubai-review/",
    "https://www.edualist.com/en/blog/searching-for-turkish-school-dubai/",
    "https://www.edualist.com/en/blog/year-6-to-year-7-transition-dubai/",
    "https://www.edualist.com/en/blog/best-ap-schools-dubai/",
    "https://www.edualist.com/en/blog/turkish-families-dubai-school-guide/",
    "https://www.edualist.com/en/blog/turkish-school-in-dubai/",
    "https://www.edualist.com/en/blog/turkey-to-dubai-international-school/",
    "https://www.edualist.com/en/blog/abu-dhabi-international-schools/",
    "https://www.edualist.com/en/blog/dubai-neighbourhood-school-guide/",
    "https://www.edualist.com/en/blog/dubai-school-registration/",
    # Kasım 2026 — TR yapay-zekaya-direncli-meslekler: tam 65 meslek tablosu eklendi
    "https://www.edualist.com/blog/yapay-zekaya-direncli-meslekler/",
    # Kasım 2026 — 7 EN çevirisi
    "https://www.edualist.com/en/blog/my-child-cant-learn-english/",
    "https://www.edualist.com/en/blog/my-child-is-changing-schools/",
    "https://www.edualist.com/en/blog/is-your-child-ready-for-international-school/",
    "https://www.edualist.com/en/blog/turkish-families-dubai-school-guide/",
    "https://www.edualist.com/en/blog/my-sons-english-was-good-enough/",
    "https://www.edualist.com/en/blog/extracurricular-activities-university-application/",
    "https://www.edualist.com/en/blog/international-university-preparation-high-school/",

    # Nov 2026 — GSC 404 fix destinations (re-crawl after redirect rules deployed)
    "https://www.edualist.com/blog/ingilizcesi-yetersiz-cocuk-dubai-okulu-uyum/",
    "https://www.edualist.com/en/blog/ib-vs-a-level-vs-ap/",
    "https://www.edualist.com/en/blog/dubai-khda-outstanding-schools/",

    # Nov 2026 — 3 new EN pages + cross-link updates on 3 EN salary pages
    "https://www.edualist.com/en/blog/dubai-healthcare-salaries/",
    "https://www.edualist.com/en/blog/dubai-construction-architecture-salaries/",
    "https://www.edualist.com/en/blog/dubai-vs-abu-dhabi-cost-of-living/",

    "https://www.edualist.com/blog/dubai-gcse-nedir/",

    # Nov 2026 — CTR fixes + content upgrades (page-2 push campaign)
    "https://www.edualist.com/en/blog/ib-diploma-university-requirements/",
    "https://www.edualist.com/en/blog/ai-proof-jobs/",
    "https://www.edualist.com/blog/international-school-nedir/",
    "https://www.edualist.com/en/blog/dubai-british-schools-a-level/",
    "https://www.edualist.com/en/blog/dubai-school-holidays/",
    "https://www.edualist.com/blog/robert-kolej-ucreti-2026/",
    "https://www.edualist.com/en/blog/cat4-test-dubai/",
    "https://www.edualist.com/blog/dubai-egitim-sistemi/",
    "https://www.edualist.com/en/blog/my-childs-character-strengths/",
    "https://www.edualist.com/blog/dubai-yasam-maliyeti-2026/",

    "https://www.edualist.com/blog/dubai-mi-abu-dhabi-mi-yasam-maliyeti/",
    "https://www.edualist.com/blog/dubai-en-iyi-uluslararasi-okullar/",
    "https://www.edualist.com/en/blog/dubai-international-schools-khda-fees-2026/",
    "https://www.edualist.com/blog/dubai-british-school-incelemesi/",
    "https://www.edualist.com/blog/brighton-college-dubai-incelemesi/",
    "https://www.edualist.com/blog/sunmarke-school-dubai-incelemesi/",
    "https://www.edualist.com/blog/jumeirah-college-dubai-incelemesi/",
    "https://www.edualist.com/blog/dubai-expat-cocuk-akademik-destek/",
    "https://www.edualist.com/blog/turkiye-dubai-okul-ucreti-karsilastirma/",
    "https://www.edualist.com/en/blog/dubai-education-system/",
    "https://www.edualist.com/blog/ib-gecisinde-akademik-kocluk/",
    "https://www.edualist.com/blog/turkiye-ozel-okuldan-dubai-uluslararasi-okula-gecis/",
    "https://www.edualist.com/blog/dubai-okul-yil-grubu-kayit-yasi/",
    "https://www.edualist.com/en/blog/dubai-school-year-groups/",
    "https://www.edualist.com/blog/cocugunuzun-gercek-akademik-seviyesi/",
    "https://www.edualist.com/en/blog/childs-real-academic-level/",
    "https://www.edualist.com/blog/dubai-okul-tatil-tarihleri/",
    "https://www.edualist.com/blog/cat4-ornek-sorular/",
    "https://www.edualist.com/blog/dubai-okul-gizli-maliyetler/",
    "https://www.edualist.com/blog/dubai-ilkokul-ortaokul-gecisi/",
    "https://www.edualist.com/blog/dubai-yatili-okul-rehberi/",
    "https://www.edualist.com/blog/dubai-ib-okul-secimi/",
    "https://www.edualist.com/en/blog/dubai-ib-school-selection/",
    "https://www.edualist.com/blog/dubai-ib-okullari-mezun-basarisi/",
    "https://www.edualist.com/en/blog/dubai-ib-schools-graduate-success/",
    "https://www.edualist.com/blog/dubai-maaslar-2026/",
    "https://www.edualist.com/en/blog/dubai-salaries-2026/",
    "https://www.edualist.com/blog/dubai-maaslar-finans-muhasebe-hukuk/",
    "https://www.edualist.com/en/blog/dubai-finance-accounting-legal-salaries/",
    "https://www.edualist.com/blog/dubai-maaslar-otelcilik-turizm-havayollari/",
    "https://www.edualist.com/en/blog/dubai-hospitality-tourism-aviation-salaries/",
    "https://www.edualist.com/blog/dubai-maaslar-saglik/",
    "https://www.edualist.com/blog/dubai-maaslar-insaat-mimarlik/",

    # ── Core site pages (service pages + listings — always keep) ─────────────
    "https://www.edualist.com/dubai/",
    "https://www.edualist.com/tr/",
    "https://www.edualist.com/en/",
    "https://www.edualist.com/blog/",
    "https://www.edualist.com/en/blog/",
    "https://www.edualist.com/en/dubai/",
    "https://www.edualist.com/uluslararasi-okul-danismanligi/",
    "https://www.edualist.com/en/international-school-consulting/",
    "https://www.edualist.com/uluslararasi-akademik-kocluk/",
    "https://www.edualist.com/en/academic-coaching/",
    "https://www.edualist.com/hakkimda/",
    "https://www.edualist.com/neden-biz/",
    "https://www.edualist.com/en/about/",
    "https://www.edualist.com/en/why-edualist/",
    "https://www.edualist.com/cocugunuzun-potansiyeli/",
    "https://www.edualist.com/en/your-childs-potential/",
    "https://www.edualist.com/okul-ucretleri-karsilastirma/",
]

# ──────────────────────────────────────────────────────────────────────────────

SCOPES = ["https://www.googleapis.com/auth/indexing"]

def submit_urls(urls: list[str], key_file: Path) -> None:
    if not key_file.exists():
        print(f"HATA: JSON key dosyası bulunamadı: {key_file}")
        print("Doğru yolu KEY_FILE değişkenine gir.")
        sys.exit(1)

    credentials = service_account.Credentials.from_service_account_file(
        str(key_file), scopes=SCOPES
    )
    service = build("indexing", "v3", credentials=credentials)

    ok, fail = 0, 0
    for url in urls:
        try:
            body = {"url": url, "type": "URL_UPDATED"}
            response = service.urlNotifications().publish(body=body).execute()
            notify_time = response.get("urlNotificationMetadata", {}) \
                                  .get("latestUpdate", {}) \
                                  .get("notifyTime", "—")
            print(f"  ✓  {url}  ({notify_time})")
            ok += 1
        except Exception as e:
            print(f"  ✗  {url}  → {e}")
            fail += 1

    print(f"\n{ok} başarılı, {fail} hatalı / toplam {len(urls)} URL")

def submit_indexnow(urls: list[str]) -> None:
    for endpoint in INDEXNOW_ENDPOINTS:
        name = endpoint.split("/")[2]
        # Yandex rejects non-HTML URLs (e.g. .txt files)
        batch = [u for u in urls if not u.endswith(".txt")] if "yandex" in endpoint else urls
        payload = json.dumps({
            "host": INDEXNOW_HOST,
            "key": INDEXNOW_KEY,
            "keyLocation": f"https://{INDEXNOW_HOST}/{INDEXNOW_KEY}.txt",
            "urlList": batch,
        }).encode()
        req = urllib.request.Request(
            endpoint,
            data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                print(f"  IndexNow [{name}] → HTTP {resp.status} ({len(batch)} URL)")
        except urllib.error.HTTPError as e:
            print(f"  IndexNow [{name}] HATA → HTTP {e.code}: {e.read().decode()}")
        except Exception as e:
            print(f"  IndexNow [{name}] HATA → {e}")


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else len(URLS)
    urls = list(dict.fromkeys(URLS))[:limit]  # tekrarları atla (quota)
    print(f"Google Indexing API — {len(urls)} URL gönderiliyor (toplam listede {len(URLS)})...\n")
    submit_urls(urls, KEY_FILE)

    print(f"\nIndexNow — {len(urls)} URL gönderiliyor...")
    submit_indexnow(urls)
