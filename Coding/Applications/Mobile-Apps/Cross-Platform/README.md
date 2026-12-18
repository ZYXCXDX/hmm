---
id: coding.applications.mobile-apps.cross-platform
title: "Mobile Cross-Platform"
type: blueprint
domain: Coding
---

# Mobile Cross-Platform

## Kapan Pakai

- Android dan iOS dari satu codebase.
- Aplikasi CRUD, commerce, atau konten.

Jangan pakai bila: Sangat bergantung pada fitur native terbaru.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Framework | Flutter atau React Native |
| Berbagi logic | Kotlin Multiplatform |
| Data lokal | SQLite; secure storage untuk token |

## Struktur Folder

```text
app/
  src/
    features/<nama>/  # screen, state, data
    shared/           # ui, api, util
  android/
  ios/
  test/
```

## Langkah Build

1. Tentukan OS minimum dan device uji.
2. Scaffold, navigasi, dan theme.
3. Integrasi API serta penanganan offline.
4. Tambah permission dan push bila perlu.
5. Uji di device fisik, lalu distribusi beta.

## Checklist Rilis

- [ ] Teruji di Android dan iOS nyata.
- [ ] Signing key tersimpan aman.
- [ ] Privacy form store sesuai praktik data.
- [ ] Crash monitoring aktif.

## Blueprint Detail

- [Flutter Mobile](Flutter.md)
- [React Native](React-Native.md)
- [Kotlin Multiplatform](KMP.md)
