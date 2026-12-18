---
id: coding.applications.mobile-apps.hybrid-web.ionic
title: "Blueprint: Ionic Framework"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Angular.md
  - Coding/Frameworks/Frontend-Web/React.md
  - Coding/Frameworks/Frontend-Web/Vue.md
---

# Ionic Framework

Aplikasi web yang dikemas (Ionic Framework) menjadi aplikasi mobile atau aplikasi terpasang.

## Kapan Pakai (Use When)

- Sudah punya aplikasi web dan ingin ke store/terpasang.
- Tim berkeahlian web.
- Fitur native cukup lewat plugin.

Jangan pakai bila: game berat, AR, atau UI native yang sangat kompleks.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| UI | Ionic Framework (Angular/React/Vue) |
| Native | Capacitor |
| Build | Vite / Angular CLI |
| Test | Jest/Vitest, Cypress/Playwright |

## Struktur Folder

```text
src/
  pages/  components/
  theme/variables.css
capacitor.config.ts
android/  ios/
```

## Langkah Build (Build Steps)

1. Buat proyek `ionic start` dengan framework pilihan.
2. Susun halaman dan navigasi tab/stack.
3. Sesuaikan tema dengan CSS variables.
4. Tambah platform Capacitor dan sync.
5. Uji di perangkat lalu rilis ke store.

## Checklist Rilis (Release Checklist)

- [ ] Aplikasi usable offline sesuai kebutuhan.
- [ ] Permission dan plugin diuji di perangkat nyata.
- [ ] Splash, ikon, dan metadata lengkap.
- [ ] Performa scroll dan startup diukur.
- [ ] Kebijakan store dipenuhi (bukan sekadar situs terbungkus).

Catatan: Layanan cloud Appflow milik Ionic dihentikan; framework dan Capacitor tetap ada. Siapkan CI sendiri atau alternatif, dan cek blog resmi untuk status terbaru.
