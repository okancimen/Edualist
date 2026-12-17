const SALARY_DATA = {
  aed_tl: 13.65,
  sectors: [
    {
      id: "insaat",
      tr: "İnşaat & Mimarlık",
      en: "Construction & Architecture",
      url_tr: "/blog/dubai-maaslar-insaat-mimarlik/",
      url_en: "/en/blog/dubai-construction-architecture-salaries/",
      positions: [
        {
          id: "proje-yoneticisi", tr: "Proje Yöneticisi", en: "Project Manager",
          levels: [
            { tr: "Junior / Asistan (0–3 yıl)", en: "Junior / Assistant (0–3 yrs)", aed_min: 8000,  aed_max: 14000, trk_min: 50000,  trk_max: 80000  },
            { tr: "Orta Seviye (4–8 yıl)",       en: "Mid-level (4–8 yrs)",         aed_min: 20000, aed_max: 35000, trk_min: 80000,  trk_max: 150000 },
            { tr: "Kıdemli (8–13 yıl)",           en: "Senior (8–13 yrs)",           aed_min: 30000, aed_max: 50000, trk_min: 120000, trk_max: 200000 },
            { tr: "Direktör (13+ yıl)",            en: "Director (13+ yrs)",          aed_min: 45000, aed_max: 80000, trk_min: 200000, trk_max: 350000 }
          ]
        },
        {
          id: "mimar", tr: "Mimar", en: "Architect",
          levels: [
            { tr: "Junior (0–3 yıl)",          en: "Junior (0–3 yrs)",      aed_min: 7000,  aed_max: 12000, trk_min: 40000,  trk_max: 70000  },
            { tr: "Orta Seviye (3–7 yıl)",      en: "Mid-level (3–7 yrs)",   aed_min: 12000, aed_max: 20000, trk_min: 50000,  trk_max: 90000  },
            { tr: "Kıdemli (7–12 yıl)",         en: "Senior (7–12 yrs)",     aed_min: 18000, aed_max: 32000, trk_min: 80000,  trk_max: 140000 },
            { tr: "Baş Mimar / Direktör (12+)", en: "Principal / Director (12+)", aed_min: 30000, aed_max: 55000, trk_min: 150000, trk_max: 280000 }
          ]
        },
        {
          id: "icmimar", tr: "İçmimar", en: "Interior Designer",
          levels: [
            { tr: "Junior / Orta (2–8 yıl)",  en: "Junior / Mid (2–8 yrs)",   aed_min: 7000,  aed_max: 18000, trk_min: 35000,  trk_max: 80000  },
            { tr: "Kıdemli / Baş (8+ yıl)",   en: "Senior / Head (8+ yrs)",   aed_min: 18000, aed_max: 35000, trk_min: 80000,  trk_max: 150000 }
          ]
        },
        {
          id: "muhendis", tr: "İnşaat / Civil Mühendisi", en: "Civil / Structural Engineer",
          levels: [
            { tr: "Junior (0–3 yıl)",          en: "Junior (0–3 yrs)",          aed_min: 6000,  aed_max: 10000, trk_min: 35000,  trk_max: 60000  },
            { tr: "Orta Seviye (3–7 yıl)",      en: "Mid-level (3–7 yrs)",       aed_min: 10000, aed_max: 18000, trk_min: 60000,  trk_max: 100000 },
            { tr: "Kıdemli (7–12 yıl)",         en: "Senior (7–12 yrs)",         aed_min: 18000, aed_max: 30000, trk_min: 90000,  trk_max: 150000 },
            { tr: "Baş Mühendis / Direktör (12+)", en: "Chief Engineer / Director (12+)", aed_min: 30000, aed_max: 55000, trk_min: 160000, trk_max: 280000 }
          ]
        },
        {
          id: "mep", tr: "MEP Mühendisi", en: "MEP Engineer",
          levels: [
            { tr: "Orta Seviye (3–8 yıl)",         en: "Mid-level (3–8 yrs)",       aed_min: 10000, aed_max: 18000, trk_min: 55000,  trk_max: 95000  },
            { tr: "Koordinatör / Direktör (10+ yıl)", en: "Coordinator / Director (10+ yrs)", aed_min: 22000, aed_max: 40000, trk_min: 120000, trk_max: 220000 }
          ]
        },
        {
          id: "qs", tr: "Quantity Surveyor (QS)", en: "Quantity Surveyor (QS)",
          levels: [
            { tr: "Junior (0–3 yıl)",               en: "Junior (0–3 yrs)",                aed_min: 7000,  aed_max: 12000, trk_min: 40000,  trk_max: 65000  },
            { tr: "Orta Seviye (3–7 yıl)",           en: "Mid-level (3–7 yrs)",             aed_min: 12000, aed_max: 20000, trk_min: 65000,  trk_max: 110000 },
            { tr: "Kıdemli (7–12 yıl)",              en: "Senior (7–12 yrs)",               aed_min: 20000, aed_max: 32000, trk_min: 70000,  trk_max: 130000 },
            { tr: "Ticari Direktör (15+ yıl)",       en: "Commercial Director (15+ yrs)",   aed_min: 40000, aed_max: 70000, trk_min: 140000, trk_max: 240000 }
          ]
        },
        {
          id: "bim", tr: "BIM Uzmanı / Yöneticisi", en: "BIM Specialist / Manager",
          levels: [
            { tr: "Junior Koordinatör (1–4 yıl)", en: "Junior Coordinator (1–4 yrs)", aed_min: 8000,  aed_max: 13000, trk_min: 45000,  trk_max: 70000  },
            { tr: "Orta Seviye (4–7 yıl)",         en: "Mid-level (4–7 yrs)",          aed_min: 12000, aed_max: 18000, trk_min: 70000,  trk_max: 120000 },
            { tr: "BIM Yöneticisi (6–10 yıl)",     en: "BIM Manager (6–10 yrs)",       aed_min: 18000, aed_max: 28000, trk_min: 100000, trk_max: 160000 },
            { tr: "BIM Direktörü (12+ yıl)",        en: "BIM Director (12+ yrs)",       aed_min: 35000, aed_max: 60000, trk_min: 150000, trk_max: 250000 }
          ]
        }
      ]
    },
    {
      id: "saglik",
      tr: "Sağlık",
      en: "Healthcare",
      url_tr: "/blog/dubai-maaslar-saglik/",
      url_en: "/en/blog/dubai-healthcare-salaries/",
      positions: [
        {
          id: "doktor-gp", tr: "Pratisyen Hekim (GP)", en: "General Practitioner (GP)",
          levels: [
            { tr: "Junior (0–3 yıl)",   en: "Junior (0–3 yrs)",  aed_min: 18000, aed_max: 28000, trk_min: 80000,  trk_max: 140000 },
            { tr: "Orta (3–7 yıl)",     en: "Mid (3–7 yrs)",     aed_min: 28000, aed_max: 45000, trk_min: 120000, trk_max: 200000 },
            { tr: "Kıdemli (7+ yıl)",   en: "Senior (7+ yrs)",   aed_min: 40000, aed_max: 60000, trk_min: 160000, trk_max: 280000 }
          ]
        },
        {
          id: "doktor-uzman", tr: "Uzman Doktor", en: "Specialist Doctor",
          levels: [
            { tr: "Uzman (5–10 yıl)",         en: "Specialist (5–10 yrs)",   aed_min: 35000, aed_max: 70000,  trk_min: 150000, trk_max: 300000 },
            { tr: "Konsültan (12+ yıl)",       en: "Consultant (12+ yrs)",    aed_min: 65000, aed_max: 120000, trk_min: 250000, trk_max: 500000 },
            { tr: "Acil Tıp Uzmanı (4–10 yıl)", en: "Emergency Medicine (4–10 yrs)", aed_min: 30000, aed_max: 55000, trk_min: 140000, trk_max: 260000 },
            { tr: "Yoğun Bakım Uzmanı (5–12 yıl)", en: "ICU Specialist (5–12 yrs)", aed_min: 40000, aed_max: 75000, trk_min: 180000, trk_max: 350000 }
          ]
        },
        {
          id: "hemsire", tr: "Hemşire", en: "Nurse",
          levels: [
            { tr: "Staff Nurse (0–3 yıl)",         en: "Staff Nurse (0–3 yrs)",          aed_min: 5000,  aed_max: 9000,  trk_min: 20000, trk_max: 35000  },
            { tr: "Kıdemli Hemşire (3–7 yıl)",     en: "Senior Staff Nurse (3–7 yrs)",   aed_min: 9000,  aed_max: 14000, trk_min: 35000, trk_max: 55000  },
            { tr: "Charge Nurse (7–12 yıl)",        en: "Charge Nurse (7–12 yrs)",        aed_min: 14000, aed_max: 22000, trk_min: 50000, trk_max: 80000  },
            { tr: "Hemşirelik Müdürü (12+ yıl)",   en: "Nursing Manager (12+ yrs)",      aed_min: 25000, aed_max: 42000, trk_min: 70000, trk_max: 120000 }
          ]
        },
        {
          id: "dis-hekimi", tr: "Diş Hekimi", en: "Dentist",
          levels: [
            { tr: "GP Diş Hekimi Junior (0–4 yıl)", en: "GP Dentist Junior (0–4 yrs)",  aed_min: 15000, aed_max: 25000, trk_min: 60000,  trk_max: 100000 },
            { tr: "GP Diş Hekimi Senior (4–9 yıl)", en: "GP Dentist Senior (4–9 yrs)",  aed_min: 25000, aed_max: 42000, trk_min: 100000, trk_max: 200000 },
            { tr: "Ortodontist (5+ yıl)",            en: "Orthodontist (5+ yrs)",         aed_min: 35000, aed_max: 65000, trk_min: 150000, trk_max: 300000 },
            { tr: "Klinik Direktörü (12+ yıl)",      en: "Clinical Director (12+ yrs)",   aed_min: 55000, aed_max: 90000, trk_min: 220000, trk_max: 400000 }
          ]
        },
        {
          id: "eczaci", tr: "Eczacı", en: "Pharmacist",
          levels: [
            { tr: "Junior (0–3 yıl)",         en: "Junior (0–3 yrs)",          aed_min: 8000,  aed_max: 13000, trk_min: 35000, trk_max: 60000  },
            { tr: "Kıdemli (3–7 yıl)",        en: "Senior (3–7 yrs)",          aed_min: 13000, aed_max: 22000, trk_min: 45000, trk_max: 70000  },
            { tr: "Klinik Eczacı (5–10 yıl)", en: "Clinical Pharmacist (5–10 yrs)", aed_min: 18000, aed_max: 28000, trk_min: 65000, trk_max: 100000 },
            { tr: "Eczane Direktörü (10+ yıl)", en: "Pharmacy Director (10+ yrs)", aed_min: 25000, aed_max: 40000, trk_min: 100000, trk_max: 160000 }
          ]
        },
        {
          id: "diger-saglik", tr: "Diğer (Fiz., Psik., Radyoloji)", en: "Other (Physio, Psych, Radiology)",
          levels: [
            { tr: "Fizyoterapist Junior (0–3 yıl)", en: "Physiotherapist Junior (0–3 yrs)", aed_min: 7000,  aed_max: 12000, trk_min: 25000, trk_max: 45000 },
            { tr: "Fizyoterapist Kıdemli (5+ yıl)", en: "Physiotherapist Senior (5+ yrs)",  aed_min: 12000, aed_max: 22000, trk_min: 50000, trk_max: 90000 },
            { tr: "Radyoloji Teknisyeni (2–8 yıl)", en: "Radiology Technician (2–8 yrs)",   aed_min: 7000,  aed_max: 15000, trk_min: 30000, trk_max: 60000 },
            { tr: "Klinik Psikolog (5–12 yıl)",     en: "Clinical Psychologist (5–12 yrs)",  aed_min: 15000, aed_max: 32000, trk_min: 55000, trk_max: 110000 }
          ]
        }
      ]
    },
    {
      id: "yazilim",
      tr: "Yazılım & Teknoloji",
      en: "Software & Technology",
      url_tr: "/blog/dubai-maaslar-yazilim-teknoloji/",
      url_en: "/en/blog/dubai-software-technology-salaries/",
      positions: [
        {
          id: "developer", tr: "Yazılım Geliştirici", en: "Software Developer",
          levels: [
            { tr: "Junior (0–2 yıl)",       en: "Junior (0–2 yrs)",       aed_min: 7000,  aed_max: 11000, trk_min: 20000,  trk_max: 35000  },
            { tr: "Mid-level (3–5 yıl)",    en: "Mid-level (3–5 yrs)",    aed_min: 12000, aed_max: 18000, trk_min: 50000,  trk_max: 90000  },
            { tr: "Senior (6–10 yıl)",      en: "Senior (6–10 yrs)",      aed_min: 18000, aed_max: 28000, trk_min: 90000,  trk_max: 160000 },
            { tr: "Lead / Staff (8–12 yıl)", en: "Lead / Staff (8–12 yrs)", aed_min: 25000, aed_max: 40000, trk_min: 150000, trk_max: 280000 },
            { tr: "Principal (12+ yıl)",    en: "Principal (12+ yrs)",    aed_min: 35000, aed_max: 55000, trk_min: 200000, trk_max: 350000 }
          ]
        },
        {
          id: "devops", tr: "DevOps / Cloud Mühendisi", en: "DevOps / Cloud Engineer",
          levels: [
            { tr: "Junior (1–3 yıl)",             en: "Junior (1–3 yrs)",             aed_min: 9000,  aed_max: 13000, trk_min: 30000,  trk_max: 50000  },
            { tr: "Mid-level (3–6 yıl)",           en: "Mid-level (3–6 yrs)",          aed_min: 15000, aed_max: 22000, trk_min: 60000,  trk_max: 110000 },
            { tr: "Senior / SRE (6–10 yıl)",       en: "Senior / SRE (6–10 yrs)",      aed_min: 22000, aed_max: 35000, trk_min: 100000, trk_max: 180000 },
            { tr: "Cloud Architect (8–12 yıl)",    en: "Cloud Architect (8–12 yrs)",   aed_min: 28000, aed_max: 45000, trk_min: 150000, trk_max: 260000 }
          ]
        },
        {
          id: "data-ai", tr: "Veri Bilimi / AI / ML", en: "Data Science / AI / ML",
          levels: [
            { tr: "Veri Analisti (1–4 yıl)",         en: "Data Analyst (1–4 yrs)",         aed_min: 8000,  aed_max: 14000, trk_min: 35000,  trk_max: 65000  },
            { tr: "Data Scientist Mid (3–6 yıl)",    en: "Data Scientist Mid (3–6 yrs)",   aed_min: 15000, aed_max: 24000, trk_min: 65000,  trk_max: 120000 },
            { tr: "Senior DS / ML Engineer (6–10 yıl)", en: "Senior DS / ML Engineer (6–10 yrs)", aed_min: 25000, aed_max: 40000, trk_min: 120000, trk_max: 220000 },
            { tr: "AI Lead / Baş Veri Bilimcisi (10+)", en: "AI Lead / Principal DS (10+)", aed_min: 38000, aed_max: 65000, trk_min: 200000, trk_max: 380000 }
          ]
        },
        {
          id: "siber-guvenlik", tr: "Siber Güvenlik", en: "Cybersecurity",
          levels: [
            { tr: "Junior Analist (1–3 yıl)",         en: "Junior Analyst (1–3 yrs)",      aed_min: 8000,  aed_max: 13000, trk_min: 35000,  trk_max: 60000  },
            { tr: "Orta Seviye Uzman (3–7 yıl)",       en: "Mid-level Specialist (3–7 yrs)",aed_min: 14000, aed_max: 22000, trk_min: 60000,  trk_max: 110000 },
            { tr: "Kıdemli / Pentest (7–12 yıl)",      en: "Senior / Pentest (7–12 yrs)",   aed_min: 22000, aed_max: 38000, trk_min: 100000, trk_max: 180000 },
            { tr: "Güvenlik Mimarı / CISO (12+ yıl)", en: "Security Architect / CISO (12+)", aed_min: 40000, aed_max: 80000, trk_min: 200000, trk_max: 400000 }
          ]
        },
        {
          id: "it-pm", tr: "IT Proje Yöneticisi / Tech Lead", en: "IT Project Manager / Tech Lead",
          levels: [
            { tr: "Scrum Master / Junior PM (1–3 yıl)", en: "Scrum Master / Junior PM (1–3 yrs)", aed_min: 10000, aed_max: 15000, trk_min: 45000,  trk_max: 80000  },
            { tr: "IT Proje Yöneticisi Mid (3–7 yıl)",  en: "IT Project Manager Mid (3–7 yrs)",   aed_min: 15000, aed_max: 24000, trk_min: 65000,  trk_max: 110000 },
            { tr: "Tech Lead / Sr IT PM (8–12 yıl)",    en: "Tech Lead / Sr IT PM (8–12 yrs)",    aed_min: 25000, aed_max: 38000, trk_min: 150000, trk_max: 280000 },
            { tr: "VP of Engineering (14+ yıl)",        en: "VP of Engineering (14+ yrs)",         aed_min: 45000, aed_max: 80000, trk_min: 250000, trk_max: 500000 }
          ]
        },
        {
          id: "cto-cio", tr: "CTO / CIO", en: "CTO / CIO",
          levels: [
            { tr: "CTO Startup / Orta Ölçek (12+ yıl)", en: "CTO Startup / Mid-size (12+ yrs)", aed_min: 35000, aed_max: 60000,  trk_min: 200000, trk_max: 400000 },
            { tr: "CTO Büyük Kurum (15+ yıl)",           en: "CTO Large Enterprise (15+ yrs)",    aed_min: 60000, aed_max: 120000, trk_min: 400000, trk_max: 800000 }
          ]
        }
      ]
    },
    {
      id: "finans",
      tr: "Finans, Muhasebe & Hukuk",
      en: "Finance, Accounting & Legal",
      url_tr: "/blog/dubai-maaslar-finans-muhasebe-hukuk/",
      url_en: "/en/blog/dubai-finance-accounting-legal-salaries/",
      positions: [
        {
          id: "finansal-analist", tr: "Finansal Analist / Bankacılık", en: "Financial Analyst / Banking",
          levels: [
            { tr: "Junior (0–3 yıl)",                en: "Junior (0–3 yrs)",               aed_min: 8000,  aed_max: 12000, trk_min: 35000,  trk_max: 60000  },
            { tr: "Orta Seviye (3–6 yıl)",            en: "Mid-level (3–6 yrs)",            aed_min: 13000, aed_max: 22000, trk_min: 60000,  trk_max: 100000 },
            { tr: "Kıdemli / Finans Müdürü (6–10 yıl)", en: "Senior / Finance Manager (6–10 yrs)", aed_min: 22000, aed_max: 38000, trk_min: 100000, trk_max: 200000 },
            { tr: "CFO (12+ yıl)",                    en: "CFO (12+ yrs)",                  aed_min: 35000, aed_max: 65000, trk_min: 200000, trk_max: 400000 }
          ]
        },
        {
          id: "yatirim", tr: "Yatırım Bankacılığı / Portföy", en: "Investment Banking / Portfolio",
          levels: [
            { tr: "Orta Seviye (5–10 yıl)", en: "Mid-level (5–10 yrs)", aed_min: 25000, aed_max: 45000, trk_min: 120000, trk_max: 250000 },
            { tr: "Kıdemli (6–12 yıl)",     en: "Senior (6–12 yrs)",    aed_min: 28000, aed_max: 55000, trk_min: 150000, trk_max: 300000 }
          ]
        },
        {
          id: "muhasebeci", tr: "Muhasebeci / Denetçi", en: "Accountant / Auditor",
          levels: [
            { tr: "Junior (0–3 yıl)",                en: "Junior (0–3 yrs)",                aed_min: 5000,  aed_max: 8000,  trk_min: 25000,  trk_max: 40000  },
            { tr: "Orta Seviye (3–6 yıl)",            en: "Mid-level (3–6 yrs)",             aed_min: 8000,  aed_max: 14000, trk_min: 40000,  trk_max: 65000  },
            { tr: "Kıdemli / Ekip Lideri (6–10 yıl)", en: "Senior / Team Lead (6–10 yrs)",   aed_min: 14000, aed_max: 22000, trk_min: 65000,  trk_max: 120000 },
            { tr: "Big 4 Müdür (6–10 yıl)",           en: "Big 4 Manager (6–10 yrs)",        aed_min: 18000, aed_max: 30000, trk_min: 80000,  trk_max: 150000 },
            { tr: "Finans Direktörü (10+ yıl)",        en: "Finance Director (10+ yrs)",      aed_min: 28000, aed_max: 50000, trk_min: 150000, trk_max: 280000 }
          ]
        },
        {
          id: "avukat", tr: "Avukat", en: "Lawyer",
          levels: [
            { tr: "Junior — Uluslararası Firma (1–3 yıl)", en: "Junior — Intl Firm (1–3 yrs)",  aed_min: 10000, aed_max: 16000, trk_min: 50000,  trk_max: 90000  },
            { tr: "Junior — Yerel Firma (1–3 yıl)",        en: "Junior — Local Firm (1–3 yrs)", aed_min: 6000,  aed_max: 11000, trk_min: 30000,  trk_max: 55000  },
            { tr: "Orta Seviye (4–8 yıl)",                 en: "Mid-level (4–8 yrs)",           aed_min: 18000, aed_max: 32000, trk_min: 80000,  trk_max: 150000 },
            { tr: "Kıdemli / Of Counsel (8–15 yıl)",       en: "Senior / Of Counsel (8–15 yrs)", aed_min: 30000, aed_max: 55000, trk_min: 150000, trk_max: 280000 },
            { tr: "Hukuk Direktörü (12+ yıl)",             en: "Legal Director (12+ yrs)",       aed_min: 40000, aed_max: 70000, trk_min: 220000, trk_max: 400000 }
          ]
        },
        {
          id: "risk-uyum", tr: "Risk / Compliance Uzmanı", en: "Risk / Compliance Specialist",
          levels: [
            { tr: "Orta Seviye (4–8 yıl)", en: "Mid-level (4–8 yrs)", aed_min: 15000, aed_max: 28000, trk_min: 65000,  trk_max: 130000 },
            { tr: "Kıdemli (8+ yıl)",       en: "Senior (8+ yrs)",     aed_min: 28000, aed_max: 50000, trk_min: 130000, trk_max: 250000 }
          ]
        }
      ]
    },
    {
      id: "otelcilik",
      tr: "Otelcilik, Turizm & Havacılık",
      en: "Hospitality, Tourism & Aviation",
      url_tr: "/blog/dubai-maaslar-otelcilik-turizm-havayollari/",
      url_en: "/en/blog/dubai-hospitality-tourism-aviation-salaries/",
      positions: [
        {
          id: "otel-yonetimi", tr: "Otel Yönetimi", en: "Hotel Management",
          levels: [
            { tr: "Resepsiyon / Concierge (0–5 yıl)", en: "Reception / Concierge (0–5 yrs)", aed_min: 3500,  aed_max: 8500,  trk_min: 20000,  trk_max: 40000  },
            { tr: "F&B Yöneticisi (5–10 yıl)",         en: "F&B Manager (5–10 yrs)",          aed_min: 12000, aed_max: 22000, trk_min: 60000,  trk_max: 100000 },
            { tr: "Revenue / Sales Direktörü (8–12 yıl)", en: "Revenue / Sales Director (8–12 yrs)", aed_min: 22000, aed_max: 42000, trk_min: 100000, trk_max: 180000 },
            { tr: "Genel Müdür — Orta Ölçek (12–18 yıl)", en: "GM — Mid-size Hotel (12–18 yrs)", aed_min: 25000, aed_max: 45000, trk_min: 120000, trk_max: 220000 },
            { tr: "Genel Müdür — 5 Yıldız Zincir (15+)", en: "GM — 5-Star Chain (15+ yrs)",    aed_min: 45000, aed_max: 80000, trk_min: 200000, trk_max: 400000 }
          ]
        },
        {
          id: "mutfak", tr: "Şef / Mutfak", en: "Chef / Kitchen",
          levels: [
            { tr: "Commis / Komi (0–2 yıl)", en: "Commis / Prep Cook (0–2 yrs)",  aed_min: 3500,  aed_max: 6000,  trk_min: 18000, trk_max: 35000  },
            { tr: "Sous Chef (4–8 yıl)",      en: "Sous Chef (4–8 yrs)",           aed_min: 10000, aed_max: 18000, trk_min: 50000, trk_max: 90000  },
            { tr: "Executive Chef (8–15 yıl)", en: "Executive Chef (8–15 yrs)",    aed_min: 20000, aed_max: 38000, trk_min: 90000, trk_max: 160000 }
          ]
        },
        {
          id: "turizm", tr: "Turizm / MICE", en: "Tourism / MICE",
          levels: [
            { tr: "Seyahat Danışmanı / Rehber (1–6 yıl)", en: "Travel Consultant / Guide (1–6 yrs)", aed_min: 5000,  aed_max: 10000, trk_min: 25000,  trk_max: 50000  },
            { tr: "MICE Yöneticisi (5–10 yıl)",            en: "MICE Manager (5–10 yrs)",             aed_min: 14000, aed_max: 25000, trk_min: 60000,  trk_max: 110000 },
            { tr: "Turizm Direktörü (12+ yıl)",            en: "Tourism Director (12+ yrs)",          aed_min: 28000, aed_max: 55000, trk_min: 120000, trk_max: 250000 }
          ]
        },
        {
          id: "kabin-gorevlisi", tr: "Kabin Görevlisi", en: "Cabin Crew",
          levels: [
            { tr: "Cabin Crew — Toplam Paket (0–2 yıl)", en: "Cabin Crew — Total Package (0–2 yrs)", aed_min: 8000,  aed_max: 12000, trk_min: 20000, trk_max: 35000 },
            { tr: "Senior Cabin Crew / Pursuer (5+ yıl)", en: "Senior Cabin Crew / Purser (5+ yrs)", aed_min: 7500,  aed_max: 11000, trk_min: 30000, trk_max: 55000 }
          ]
        },
        {
          id: "pilot", tr: "Pilot", en: "Pilot",
          levels: [
            { tr: "First Officer (2.500+ saat)",  en: "First Officer (2,500+ hrs)",  aed_min: 18000, aed_max: 28000, trk_min: 100000, trk_max: 180000 },
            { tr: "Kaptan (5.000+ saat)",          en: "Captain (5,000+ hrs)",         aed_min: 35000, aed_max: 60000, trk_min: 200000, trk_max: 400000 }
          ]
        },
        {
          id: "havacilk-diger", tr: "Havacılık (Mühendis / ATC)", en: "Aviation (Engineer / ATC)",
          levels: [
            { tr: "Havacılık Mühendisi MRO (4–9 yıl)", en: "Aviation Engineer MRO (4–9 yrs)", aed_min: 12000, aed_max: 22000, trk_min: 55000,  trk_max: 110000 },
            { tr: "Hava Trafik Kontrolörü (5–12 yıl)",  en: "Air Traffic Controller (5–12 yrs)", aed_min: 18000, aed_max: 30000, trk_min: 80000,  trk_max: 160000 }
          ]
        }
      ]
    },
    {
      id: "ogretmen",
      tr: "Öğretmen & Eğitim Yönetimi",
      en: "Teaching & Education Management",
      url_tr: "/blog/dubai-maaslar-ogretmen/",
      url_en: "/en/blog/dubai-teacher-salaries-2026/",
      positions: [
        {
          id: "ilkokul-ogretmeni", tr: "İlkokul Öğretmeni", en: "Primary School Teacher",
          levels: [
            { tr: "Junior (0–3 yıl)",   en: "Junior (0–3 yrs)",  aed_min: 8000,  aed_max: 12000, trk_min: 30000, trk_max: 45000 },
            { tr: "Orta (3–7 yıl)",     en: "Mid (3–7 yrs)",     aed_min: 10000, aed_max: 15000, trk_min: 35000, trk_max: 55000 },
            { tr: "Kıdemli (7+ yıl)",   en: "Senior (7+ yrs)",   aed_min: 14000, aed_max: 18000, trk_min: 45000, trk_max: 70000 }
          ]
        },
        {
          id: "lise-ogretmeni", tr: "Ortaokul / Lise Öğretmeni", en: "Secondary School Teacher",
          levels: [
            { tr: "Orta Seviye (3–7 yıl)", en: "Mid-level (3–7 yrs)",  aed_min: 12000, aed_max: 18000, trk_min: 40000, trk_max: 65000 },
            { tr: "Kıdemli (7+ yıl)",       en: "Senior (7+ yrs)",       aed_min: 16000, aed_max: 22000, trk_min: 55000, trk_max: 85000 }
          ]
        },
        {
          id: "zumre-hod", tr: "Zümre Başkanı / HOD", en: "Head of Department (HOD)",
          levels: [
            { tr: "HOD (8+ yıl)",                   en: "HOD (8+ yrs)",                 aed_min: 20000, aed_max: 28000, trk_min: 55000,  trk_max: 80000  },
            { tr: "Müfredat Koordinatörü (7+ yıl)", en: "Curriculum Coordinator (7+ yrs)", aed_min: 22000, aed_max: 30000, trk_min: 60000,  trk_max: 95000  }
          ]
        },
        {
          id: "okul-yonetimi", tr: "Okul Yönetimi", en: "School Management",
          levels: [
            { tr: "Müdür Yardımcısı (10+ yıl)",  en: "Deputy Head / VP (10+ yrs)",  aed_min: 24000, aed_max: 35000, trk_min: 80000,  trk_max: 120000 },
            { tr: "Okul Müdürü (12+ yıl)",        en: "Principal / Head (12+ yrs)",   aed_min: 30000, aed_max: 55000, trk_min: 120000, trk_max: 200000 }
          ]
        }
      ]
    },
    {
      id: "genel",
      tr: "Genel (Pazarlama, HR, Satış)",
      en: "General (Marketing, HR, Sales)",
      url_tr: "/blog/dubai-maaslar-2026/",
      url_en: "/en/blog/dubai-salaries-2026/",
      positions: [
        {
          id: "pazarlama", tr: "Pazarlama / Dijital Pazarlama", en: "Marketing / Digital Marketing",
          levels: [
            { tr: "Junior (0–3 yıl)",         en: "Junior (0–3 yrs)",         aed_min: 6000,  aed_max: 10000, trk_min: 25000,  trk_max: 50000  },
            { tr: "Orta Seviye (3–6 yıl)",    en: "Mid-level (3–6 yrs)",      aed_min: 10000, aed_max: 18000, trk_min: 55000,  trk_max: 100000 },
            { tr: "Kıdemli / Müdür (6–10 yıl)", en: "Senior / Manager (6–10 yrs)", aed_min: 18000, aed_max: 30000, trk_min: 100000, trk_max: 200000 },
            { tr: "CMO / Direktör (12+ yıl)", en: "CMO / Director (12+ yrs)", aed_min: 30000, aed_max: 60000, trk_min: 200000, trk_max: 400000 }
          ]
        },
        {
          id: "satis", tr: "Satış & İş Geliştirme", en: "Sales & Business Development",
          levels: [
            { tr: "Junior (0–3 yıl)",             en: "Junior (0–3 yrs)",               aed_min: 6000,  aed_max: 10000, trk_min: 25000,  trk_max: 50000  },
            { tr: "Account Manager (3–7 yıl)",    en: "Account Manager (3–7 yrs)",      aed_min: 10000, aed_max: 20000, trk_min: 55000,  trk_max: 110000 },
            { tr: "Sales Director (10+ yıl)",     en: "Sales Director (10+ yrs)",       aed_min: 25000, aed_max: 50000, trk_min: 150000, trk_max: 300000 }
          ]
        },
        {
          id: "hr", tr: "İnsan Kaynakları (HR)", en: "Human Resources (HR)",
          levels: [
            { tr: "HR Uzmanı / Generalist (2–5 yıl)", en: "HR Specialist / Generalist (2–5 yrs)", aed_min: 8000,  aed_max: 14000, trk_min: 35000,  trk_max: 70000  },
            { tr: "HR Müdürü (6–10 yıl)",             en: "HR Manager (6–10 yrs)",                aed_min: 15000, aed_max: 25000, trk_min: 70000,  trk_max: 140000 },
            { tr: "HR Direktörü / CHRO (12+ yıl)",   en: "HR Director / CHRO (12+ yrs)",         aed_min: 25000, aed_max: 45000, trk_min: 150000, trk_max: 280000 }
          ]
        },
        {
          id: "operasyon", tr: "Operasyon / Lojistik", en: "Operations / Logistics",
          levels: [
            { tr: "Uzman / Koordinatör (2–5 yıl)",  en: "Specialist / Coordinator (2–5 yrs)", aed_min: 7000,  aed_max: 12000, trk_min: 30000,  trk_max: 60000  },
            { tr: "Müdür (5–10 yıl)",                en: "Manager (5–10 yrs)",                 aed_min: 12000, aed_max: 22000, trk_min: 60000,  trk_max: 120000 },
            { tr: "Direktör (12+ yıl)",              en: "Director (12+ yrs)",                 aed_min: 22000, aed_max: 40000, trk_min: 120000, trk_max: 240000 }
          ]
        }
      ]
    }
  ]
};
