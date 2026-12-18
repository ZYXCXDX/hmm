---
id: coding.applications.automation.scrapers
title: "Blueprint Scrapers"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Infrastructure/DevOps-and-CICD/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
  - Coding/Tech-Stack/Quality/Test-Frameworks/options-catalog.md
---

# Blueprint Scrapers

## Kapan Pakai

- Mengambil data publik dari web ketika tidak ada API resmi.
- Pengumpulan berkala untuk riset atau pemantauan.

Jangan pakai bila: Tersedia API resmi atau feed data, atau situs melarang pengambilan otomatis.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Statis | requests/httpx + BeautifulSoup atau lxml |
| Dinamis | Playwright |
| Skala | Scrapy untuk crawl besar |
| Penyimpanan | SQLite/Postgres atau file terstruktur |

## Struktur Folder

```text
scraper/
  src/fetch/       # HTTP, retry, rate limit
  src/parse/       # selector, murni
  src/store/
  fixtures/        # HTML contoh untuk tes
  tests/
```

## Langkah Build

1. Periksa robots.txt, ketentuan layanan, dan hukum data setempat.
2. Cari API atau endpoint resmi lebih dulu.
3. Pisahkan fetch dan parse; uji parser dengan fixture.
4. Terapkan delay, backoff, dan User-Agent yang jujur.
5. Simpan data mentah dan terproses, jadwalkan dengan cron/CI.

## Checklist Rilis

- [ ] Rate limit sopan dan retry terbatas.
- [ ] Deteksi perubahan struktur halaman (alert bila parse kosong).
- [ ] Data diduplikasi dan diberi timestamp.

## Keamanan (Security)

- Jangan mengumpulkan data pribadi tanpa dasar hukum.
- Jangan menembus login atau proteksi yang bukan hak Anda.
