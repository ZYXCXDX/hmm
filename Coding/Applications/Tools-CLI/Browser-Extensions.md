---
id: coding.applications.tools-cli.browser-extensions
title: "Blueprint Browser Extensions"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
  - Coding/Tech-Stack/Security/Dependency-Audit/options-catalog.md
  - Coding/Tech-Stack/Quality/Test-Frameworks/options-catalog.md
---

# Blueprint Browser Extensions

## Kapan Pakai

- Menambah fitur di browser: ubah halaman, pintasan, atau integrasi layanan.
- Butuh akses ke tab, storage, atau konteks situs tertentu.

Jangan pakai bila: Fungsi cukup sebagai web app biasa atau bookmarklet.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Standar | Manifest V3 (service worker sebagai background) |
| Bahasa | TypeScript |
| Tooling | WXT, Plasmo, atau Vite + polyfill webextension |
| Lintas browser | Chrome, Edge, Firefox (cek perbedaan API) |

## Struktur Folder

```text
extension/
  manifest.json
  src/background/  # service worker
  src/content/     # script halaman
  src/popup/  options/
  tests/
```

## Langkah Build

1. Mulai dari manifest dengan izin minimum dan host permission sempit.
2. Daftarkan listener di top-level service worker (sinkron).
3. Simpan state di storage, bukan variabel global.
4. Gunakan Alarms API, bukan setTimeout panjang.

## Checklist Rilis

- [ ] Izin minimum dan dijelaskan di kebijakan privasi.
- [ ] Tidak ada kode yang diambil dari jarak jauh.
- [ ] Pengujian manual di profil bersih.

## Keamanan (Security)

- Sanitasi data halaman sebelum dimasukkan ke DOM; atur CSP.

## Catatan Status

- MV3 mewajibkan service worker nonpersisten dan melarang kode eksekusi jarak jauh (dokumentasi Chrome); cek status MV2 dan kebijakan store terbaru.
