---
id: coding.applications.desktop-apps.web-based
title: "Desktop Berbasis Web (PWA)"
type: blueprint
domain: Coding
---

# Desktop Berbasis Web (PWA)

## Kapan Pakai

- Sudah punya web app dan ingin bisa di-install.
- Distribusi tanpa installer, cukup dukungan browser.

Jangan pakai bila: Perlu akses file sistem atau hardware yang tidak disediakan browser.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| App | React, Vue, atau Svelte dengan Vite |
| Offline | Service worker dan IndexedDB |
| Manifest | Web App Manifest |

## Struktur Folder

```text
web/
  src/
  public/
    manifest.webmanifest
    icons/
  sw          # service worker
tests/
```

## Langkah Build

1. Pastikan web app responsive untuk jendela desktop.
2. Tambah manifest dan ikon.
3. Tentukan strategi cache per jenis resource.
4. Tangani offline dan pemberitahuan update.
5. Uji install di browser target.

## Checklist Rilis

- [ ] Disajikan lewat HTTPS.
- [ ] Bisa di-install dan dibuka ulang.
- [ ] Versi baru tidak tertahan cache lama.
- [ ] Keterbatasan per browser terdokumentasi.

## Blueprint Detail

- [Electron](Electron.md)
- [Tauri](Tauri.md)
