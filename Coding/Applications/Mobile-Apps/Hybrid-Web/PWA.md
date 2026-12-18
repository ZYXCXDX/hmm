---
id: coding.applications.mobile-apps.hybrid-web.pwa
title: "Blueprint: Progressive Web App (PWA)"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Web-Core/html.md
  - Coding/Languages/Web-Core/javascript.md
  - Coding/Frameworks/Frontend-Web/Astro.md
---

# Progressive Web App (PWA)

Aplikasi web yang dikemas (PWA) menjadi aplikasi mobile atau aplikasi terpasang.

## Kapan Pakai (Use When)

- Sudah punya aplikasi web dan ingin ke store/terpasang.
- Tim berkeahlian web.
- Fitur native cukup lewat plugin.

Jangan pakai bila: game berat, AR, atau UI native yang sangat kompleks.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Inti | Web App Manifest + Service Worker |
| Build | Vite + plugin PWA, atau Workbox |
| Data | IndexedDB / Cache Storage |

## Struktur Folder

```text
public/
  manifest.webmanifest
  icons/
src/
  sw.js    # service worker
  app/
index.html
```

## Langkah Build (Build Steps)

1. Pastikan situs berjalan di HTTPS.
2. Buat manifest (nama, ikon, display, start_url).
3. Daftarkan service worker dan strategi cache.
4. Tambah halaman offline dan alur pembaruan.
5. Uji installability dengan Lighthouse.

## Checklist Rilis (Release Checklist)

- [ ] Aplikasi usable offline sesuai kebutuhan.
- [ ] Permission dan plugin diuji di perangkat nyata.
- [ ] Splash, ikon, dan metadata lengkap.
- [ ] Performa scroll dan startup diukur.
- [ ] Kebijakan store dipenuhi (bukan sekadar situs terbungkus).

Catatan: Dukungan fitur (push, instalasi) berbeda antar browser/OS; cek caniuse sebelum menjanjikan fitur.
