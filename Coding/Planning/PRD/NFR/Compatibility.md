---
id: coding.planning.prd.nfr.compatibility
title: "Compatibility"
type: requirement
domain: Coding
related:
  - Coding/Tech-Stack/Frontend/Build-and-Bundlers/options-catalog.md
  - Coding/Tech-Stack/Frontend/UI-UX-Design/Design-Tokens-UX/options-catalog.md
---

# Compatibility

Menetapkan platform, browser, device, dan versi yang wajib didukung.

## Pertanyaan Penggali

- Device apa yang dipakai mayoritas pengguna?
- Versi OS atau browser terlama yang didukung?
- Ada integrasi dengan sistem lama?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Browser | Dua versi major terakhir Chrome, Firefox, Safari, Edge | Test matrix |
| Lebar layar | Mulai 360 px | Uji responsive |
| API versioning | v1 tetap jalan minimal 6 bulan setelah v2 | Contract test |

## Praktik yang Disarankan

- Tulis support matrix dan publikasikan.
- Gunakan progressive enhancement dan feature detection.
- Versikan API serta format data.

## Verifikasi

- Jalankan E2E test pada matrix utama di CI.
- Uji manual pada satu device kelas bawah.

## Hindari

- Mendukung "semua browser".
- Breaking change tanpa masa deprecation.

## Layout-Viewport (Responsive, Adaptive, Mobile-First, Desktop-First)

Layout-Viewport mengatur bagaimana UI menyesuaikan ukuran layar, orientasi, dan input (sentuh vs mouse). Pilih satu pendekatan dan tulis breakpoint yang didukung.

Opsi pendekatan layout:

| Opsi | Cara kerja | Kelebihan | Kekurangan |
|---|---|---|---|
| Responsive Design | Satu layout fluid, menyesuaikan lewat grid fleksibel dan media/container query | Satu codebase, mulus di semua lebar | Desain dan pengujian lebih rumit |
| Adaptive Design | Beberapa layout tetap per breakpoint/device, dipilih saat load | Kontrol penuh per device | Banyak layout dirawat; celah di lebar di antaranya |
| Adaptive-Responsive (hybrid) | Layout adaptif per kelas device, fluid di dalam tiap kelas | Seimbang antara kontrol dan fleksibilitas | Kompleksitas tertinggi |
| Mobile-First | Mulai dari layar kecil, tambah fitur untuk layar besar (min-width) | CSS ringan, memaksa prioritas konten | Desktop perlu usaha tambahan |
| Desktop-First | Mulai dari layar besar, kurangi untuk layar kecil (max-width) | Cocok untuk aplikasi padat data | Mobile sering terabaikan dan berat |

Kapan memilih:

- Responsive: pilihan default untuk web umum, konten, dan e-commerce.
- Adaptive: kebutuhan khusus per device atau sistem lama yang sulit dibuat fluid.
- Adaptive-Responsive: produk besar dengan pengalaman berbeda jelas (mis. tablet kasir vs ponsel).
- Mobile-First: mayoritas pengguna di ponsel atau jaringan lambat.
- Desktop-First: tools internal, dashboard, atau editor yang dipakai di desktop.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-LAY-001: UI berfungsi tanpa scroll horizontal pada lebar 360 px sampai 1920 px (contoh).
NFR-COMPATIBILITY-LAY-002: Breakpoint utama 640, 1024, 1280 px; pendekatan Mobile-First (contoh).
NFR-COMPATIBILITY-LAY-003: Target sentuh minimal 44x44 px pada layar sentuh (contoh).
```

Checklist:

- [ ] Pendekatan layout dipilih dan alasannya dicatat
- [ ] Meta viewport diatur
- [ ] Diuji pada device nyata atau emulator di tiap breakpoint
- [ ] Orientasi portrait dan landscape diuji
- [ ] Gambar responsif (srcset) dipakai

## Progressive-Web-App (PWA)

PWA membuat web app terasa seperti aplikasi: web app manifest (nama, ikon, start_url, display, theme_color), service worker (cache, offline, background sync, push), dan installability (butuh HTTPS, manifest valid, service worker). Dukungan fitur berbeda antar browser dan OS, jadi verifikasi di matrix target.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-PWA-001: Manifest valid dan app bisa di-install di Chrome Android dan Edge desktop (contoh).
NFR-COMPATIBILITY-PWA-002: Halaman inti dan aset statis tersedia offline lewat service worker; ada halaman fallback offline (contoh).
NFR-COMPATIBILITY-PWA-003: Strategi cache dan versi service worker terdokumentasi; update tidak membuat pengguna terjebak versi lama (contoh).
```

Checklist:

- [ ] Disajikan lewat HTTPS
- [ ] Manifest memuat ikon (termasuk maskable) dan start_url
- [ ] Strategi cache dipilih (cache-first, network-first, stale-while-revalidate)
- [ ] Alur update service worker diuji
- [ ] Perilaku offline dan fallback diuji
- [ ] Audit Lighthouse PWA/installability dijalankan

## SEO-Discoverability (SEO dan Kemudahan Ditemukan)

SEO (Search Engine Optimization) membuat halaman publik mudah dirayapi dan diindeks: HTML semantik, title dan meta description, URL bersih, sitemap.xml, robots.txt, structured data, kecepatan, dan render yang dapat dibaca crawler (SSR/SSG untuk konten penting).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-SEO-001: Halaman publik punya title unik, meta description, dan canonical URL (contoh).
NFR-COMPATIBILITY-SEO-002: sitemap.xml dan robots.txt tersedia dan valid (contoh).
NFR-COMPATIBILITY-SEO-003: Konten penting dapat dibaca tanpa JavaScript (SSR/SSG) dan Core Web Vitals berstatus baik (contoh).
```

Checklist:

- [ ] Halaman privat diberi noindex
- [ ] Struktur heading dan data terstruktur valid
- [ ] Redirect 301 untuk URL yang berubah
- [ ] Dipantau di Search Console atau setara
- [ ] Open Graph untuk berbagi di media sosial

## Layout-Viewport (Responsive, Adaptive, Mobile-First, Desktop-First)

Layout-Viewport mengatur bagaimana UI menyesuaikan ukuran layar, orientasi, dan input (sentuh vs mouse). Pilih satu pendekatan dan tulis breakpoint yang didukung.

Opsi pendekatan layout:

| Opsi | Cara kerja | Kelebihan | Kekurangan |
|---|---|---|---|
| Responsive Design | Satu layout fluid, menyesuaikan lewat grid fleksibel dan media/container query | Satu codebase, mulus di semua lebar | Desain dan pengujian lebih rumit |
| Adaptive Design | Beberapa layout tetap per breakpoint/device, dipilih saat load | Kontrol penuh per device | Banyak layout dirawat; celah di lebar di antaranya |
| Adaptive-Responsive (hybrid) | Layout adaptif per kelas device, fluid di dalam tiap kelas | Seimbang antara kontrol dan fleksibilitas | Kompleksitas tertinggi |
| Mobile-First | Mulai dari layar kecil, tambah fitur untuk layar besar (min-width) | CSS ringan, memaksa prioritas konten | Desktop perlu usaha tambahan |
| Desktop-First | Mulai dari layar besar, kurangi untuk layar kecil (max-width) | Cocok untuk aplikasi padat data | Mobile sering terabaikan dan berat |

Kapan memilih:

- Responsive: pilihan default untuk web umum, konten, dan e-commerce.
- Adaptive: kebutuhan khusus per device atau sistem lama yang sulit dibuat fluid.
- Adaptive-Responsive: produk besar dengan pengalaman berbeda jelas (mis. tablet kasir vs ponsel).
- Mobile-First: mayoritas pengguna di ponsel atau jaringan lambat.
- Desktop-First: tools internal, dashboard, atau editor yang dipakai di desktop.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-LAY-001: UI berfungsi tanpa scroll horizontal pada lebar 360 px sampai 1920 px (contoh).
NFR-COMPATIBILITY-LAY-002: Breakpoint utama 640, 1024, 1280 px; pendekatan Mobile-First (contoh).
NFR-COMPATIBILITY-LAY-003: Target sentuh minimal 44x44 px pada layar sentuh (contoh).
```

Checklist:

- [ ] Pendekatan layout dipilih dan alasannya dicatat
- [ ] Meta viewport diatur
- [ ] Diuji pada device nyata atau emulator di tiap breakpoint
- [ ] Orientasi portrait dan landscape diuji
- [ ] Gambar responsif (srcset) dipakai

## Progressive-Web-App (PWA)

PWA membuat web app terasa seperti aplikasi: web app manifest (nama, ikon, start_url, display, theme_color), service worker (cache, offline, background sync, push), dan installability (butuh HTTPS, manifest valid, service worker). Dukungan fitur berbeda antar browser dan OS, jadi verifikasi di matrix target.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-PWA-001: Manifest valid dan app bisa di-install di Chrome Android dan Edge desktop (contoh).
NFR-COMPATIBILITY-PWA-002: Halaman inti dan aset statis tersedia offline lewat service worker; ada halaman fallback offline (contoh).
NFR-COMPATIBILITY-PWA-003: Strategi cache dan versi service worker terdokumentasi; update tidak membuat pengguna terjebak versi lama (contoh).
```

Checklist:

- [ ] Disajikan lewat HTTPS
- [ ] Manifest memuat ikon (termasuk maskable) dan start_url
- [ ] Strategi cache dipilih (cache-first, network-first, stale-while-revalidate)
- [ ] Alur update service worker diuji
- [ ] Perilaku offline dan fallback diuji
- [ ] Audit Lighthouse PWA/installability dijalankan

## SEO-Discoverability (SEO dan Kemudahan Ditemukan)

SEO (Search Engine Optimization) membuat halaman publik mudah dirayapi dan diindeks: HTML semantik, title dan meta description, URL bersih, sitemap.xml, robots.txt, structured data, kecepatan, dan render yang dapat dibaca crawler (SSR/SSG untuk konten penting).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-SEO-001: Halaman publik punya title unik, meta description, dan canonical URL (contoh).
NFR-COMPATIBILITY-SEO-002: sitemap.xml dan robots.txt tersedia dan valid (contoh).
NFR-COMPATIBILITY-SEO-003: Konten penting dapat dibaca tanpa JavaScript (SSR/SSG) dan Core Web Vitals berstatus baik (contoh).
```

Checklist:

- [ ] Halaman privat diberi noindex
- [ ] Struktur heading dan data terstruktur valid
- [ ] Redirect 301 untuk URL yang berubah
- [ ] Dipantau di Search Console atau setara
- [ ] Open Graph untuk berbagi di media sosial

## Layout-Viewport (Responsive, Adaptive, Mobile-First, Desktop-First)

Layout-Viewport mengatur bagaimana UI menyesuaikan ukuran layar, orientasi, dan input (sentuh vs mouse). Pilih satu pendekatan dan tulis breakpoint yang didukung.

Opsi pendekatan layout:

| Opsi | Cara kerja | Kelebihan | Kekurangan |
|---|---|---|---|
| Responsive Design | Satu layout fluid, menyesuaikan lewat grid fleksibel dan media/container query | Satu codebase, mulus di semua lebar | Desain dan pengujian lebih rumit |
| Adaptive Design | Beberapa layout tetap per breakpoint/device, dipilih saat load | Kontrol penuh per device | Banyak layout dirawat; celah di lebar di antaranya |
| Adaptive-Responsive (hybrid) | Layout adaptif per kelas device, fluid di dalam tiap kelas | Seimbang antara kontrol dan fleksibilitas | Kompleksitas tertinggi |
| Mobile-First | Mulai dari layar kecil, tambah fitur untuk layar besar (min-width) | CSS ringan, memaksa prioritas konten | Desktop perlu usaha tambahan |
| Desktop-First | Mulai dari layar besar, kurangi untuk layar kecil (max-width) | Cocok untuk aplikasi padat data | Mobile sering terabaikan dan berat |

Kapan memilih:

- Responsive: pilihan default untuk web umum, konten, dan e-commerce.
- Adaptive: kebutuhan khusus per device atau sistem lama yang sulit dibuat fluid.
- Adaptive-Responsive: produk besar dengan pengalaman berbeda jelas (mis. tablet kasir vs ponsel).
- Mobile-First: mayoritas pengguna di ponsel atau jaringan lambat.
- Desktop-First: tools internal, dashboard, atau editor yang dipakai di desktop.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-LAY-001: UI berfungsi tanpa scroll horizontal pada lebar 360 px sampai 1920 px (contoh).
NFR-COMPATIBILITY-LAY-002: Breakpoint utama 640, 1024, 1280 px; pendekatan Mobile-First (contoh).
NFR-COMPATIBILITY-LAY-003: Target sentuh minimal 44x44 px pada layar sentuh (contoh).
```

Checklist:

- [ ] Pendekatan layout dipilih dan alasannya dicatat
- [ ] Meta viewport diatur
- [ ] Diuji pada device nyata atau emulator di tiap breakpoint
- [ ] Orientasi portrait dan landscape diuji
- [ ] Gambar responsif (srcset) dipakai

## Progressive-Web-App (PWA)

PWA membuat web app terasa seperti aplikasi: web app manifest (nama, ikon, start_url, display, theme_color), service worker (cache, offline, background sync, push), dan installability (butuh HTTPS, manifest valid, service worker). Dukungan fitur berbeda antar browser dan OS, jadi verifikasi di matrix target.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-PWA-001: Manifest valid dan app bisa di-install di Chrome Android dan Edge desktop (contoh).
NFR-COMPATIBILITY-PWA-002: Halaman inti dan aset statis tersedia offline lewat service worker; ada halaman fallback offline (contoh).
NFR-COMPATIBILITY-PWA-003: Strategi cache dan versi service worker terdokumentasi; update tidak membuat pengguna terjebak versi lama (contoh).
```

Checklist:

- [ ] Disajikan lewat HTTPS
- [ ] Manifest memuat ikon (termasuk maskable) dan start_url
- [ ] Strategi cache dipilih (cache-first, network-first, stale-while-revalidate)
- [ ] Alur update service worker diuji
- [ ] Perilaku offline dan fallback diuji
- [ ] Audit Lighthouse PWA/installability dijalankan

## SEO-Discoverability (SEO dan Kemudahan Ditemukan)

SEO (Search Engine Optimization) membuat halaman publik mudah dirayapi dan diindeks: HTML semantik, title dan meta description, URL bersih, sitemap.xml, robots.txt, structured data, kecepatan, dan render yang dapat dibaca crawler (SSR/SSG untuk konten penting).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-SEO-001: Halaman publik punya title unik, meta description, dan canonical URL (contoh).
NFR-COMPATIBILITY-SEO-002: sitemap.xml dan robots.txt tersedia dan valid (contoh).
NFR-COMPATIBILITY-SEO-003: Konten penting dapat dibaca tanpa JavaScript (SSR/SSG) dan Core Web Vitals berstatus baik (contoh).
```

Checklist:

- [ ] Halaman privat diberi noindex
- [ ] Struktur heading dan data terstruktur valid
- [ ] Redirect 301 untuk URL yang berubah
- [ ] Dipantau di Search Console atau setara
- [ ] Open Graph untuk berbagi di media sosial

## Layout-Viewport (Responsive, Adaptive, Mobile-First, Desktop-First)

Layout-Viewport mengatur bagaimana UI menyesuaikan ukuran layar, orientasi, dan input (sentuh vs mouse). Pilih satu pendekatan dan tulis breakpoint yang didukung.

Opsi pendekatan layout:

| Opsi | Cara kerja | Kelebihan | Kekurangan |
|---|---|---|---|
| Responsive Design | Satu layout fluid, menyesuaikan lewat grid fleksibel dan media/container query | Satu codebase, mulus di semua lebar | Desain dan pengujian lebih rumit |
| Adaptive Design | Beberapa layout tetap per breakpoint/device, dipilih saat load | Kontrol penuh per device | Banyak layout dirawat; celah di lebar di antaranya |
| Adaptive-Responsive (hybrid) | Layout adaptif per kelas device, fluid di dalam tiap kelas | Seimbang antara kontrol dan fleksibilitas | Kompleksitas tertinggi |
| Mobile-First | Mulai dari layar kecil, tambah fitur untuk layar besar (min-width) | CSS ringan, memaksa prioritas konten | Desktop perlu usaha tambahan |
| Desktop-First | Mulai dari layar besar, kurangi untuk layar kecil (max-width) | Cocok untuk aplikasi padat data | Mobile sering terabaikan dan berat |

Kapan memilih:

- Responsive: pilihan default untuk web umum, konten, dan e-commerce.
- Adaptive: kebutuhan khusus per device atau sistem lama yang sulit dibuat fluid.
- Adaptive-Responsive: produk besar dengan pengalaman berbeda jelas (mis. tablet kasir vs ponsel).
- Mobile-First: mayoritas pengguna di ponsel atau jaringan lambat.
- Desktop-First: tools internal, dashboard, atau editor yang dipakai di desktop.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-LAY-001: UI berfungsi tanpa scroll horizontal pada lebar 360 px sampai 1920 px (contoh).
NFR-COMPATIBILITY-LAY-002: Breakpoint utama 640, 1024, 1280 px; pendekatan Mobile-First (contoh).
NFR-COMPATIBILITY-LAY-003: Target sentuh minimal 44x44 px pada layar sentuh (contoh).
```

Checklist:

- [ ] Pendekatan layout dipilih dan alasannya dicatat
- [ ] Meta viewport diatur
- [ ] Diuji pada device nyata atau emulator di tiap breakpoint
- [ ] Orientasi portrait dan landscape diuji
- [ ] Gambar responsif (srcset) dipakai

## Progressive-Web-App (PWA)

PWA membuat web app terasa seperti aplikasi: web app manifest (nama, ikon, start_url, display, theme_color), service worker (cache, offline, background sync, push), dan installability (butuh HTTPS, manifest valid, service worker). Dukungan fitur berbeda antar browser dan OS, jadi verifikasi di matrix target.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-PWA-001: Manifest valid dan app bisa di-install di Chrome Android dan Edge desktop (contoh).
NFR-COMPATIBILITY-PWA-002: Halaman inti dan aset statis tersedia offline lewat service worker; ada halaman fallback offline (contoh).
NFR-COMPATIBILITY-PWA-003: Strategi cache dan versi service worker terdokumentasi; update tidak membuat pengguna terjebak versi lama (contoh).
```

Checklist:

- [ ] Disajikan lewat HTTPS
- [ ] Manifest memuat ikon (termasuk maskable) dan start_url
- [ ] Strategi cache dipilih (cache-first, network-first, stale-while-revalidate)
- [ ] Alur update service worker diuji
- [ ] Perilaku offline dan fallback diuji
- [ ] Audit Lighthouse PWA/installability dijalankan

## SEO-Discoverability (SEO dan Kemudahan Ditemukan)

SEO (Search Engine Optimization) membuat halaman publik mudah dirayapi dan diindeks: HTML semantik, title dan meta description, URL bersih, sitemap.xml, robots.txt, structured data, kecepatan, dan render yang dapat dibaca crawler (SSR/SSG untuk konten penting).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPATIBILITY-SEO-001: Halaman publik punya title unik, meta description, dan canonical URL (contoh).
NFR-COMPATIBILITY-SEO-002: sitemap.xml dan robots.txt tersedia dan valid (contoh).
NFR-COMPATIBILITY-SEO-003: Konten penting dapat dibaca tanpa JavaScript (SSR/SSG) dan Core Web Vitals berstatus baik (contoh).
```

Checklist:

- [ ] Halaman privat diberi noindex
- [ ] Struktur heading dan data terstruktur valid
- [ ] Redirect 301 untuk URL yang berubah
- [ ] Dipantau di Search Console atau setara
- [ ] Open Graph untuk berbagi di media sosial

## Template

```text
ID: NFR-COMPATIBILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
