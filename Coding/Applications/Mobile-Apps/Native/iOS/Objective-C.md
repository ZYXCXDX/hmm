---
id: coding.applications.mobile-apps.native.ios.objective-c
title: "Blueprint: iOS Objective-C"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/c.md
  - Coding/Languages/Mobile-Specific/swift.md
---

# iOS Objective-C

Aplikasi iOS berbasis Objective-C, terutama untuk kode warisan.

## Kapan Pakai (Use When)

- Memelihara basis kode Objective-C yang ada.
- Library C/C++ lama yang dibungkus Objective-C(++).
- Bridging ke Swift pada migrasi bertahap.

Jangan pakai bila: proyek baru; Swift adalah pilihan utama Apple saat ini.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | Objective-C (+ Swift via bridging header) |
| IDE | Xcode |
| Dependensi | Swift Package Manager / CocoaPods |
| Test | XCTest |

## Struktur Folder

```text
App/
  Classes/ .h .m
  Resources/
  App-Bridging-Header.h
AppTests/
```

## Langkah Build (Build Steps)

1. Audit kode lama dan target OS.
2. Aktifkan ARC dan nullability annotation.
3. Tambah Swift untuk fitur baru lewat bridging header.
4. Uji dan jalankan static analyzer.
5. Archive lalu rilis via TestFlight.

## Checklist Rilis (Release Checklist)

- [ ] Privacy manifest dan deskripsi izin (Info.plist) lengkap.
- [ ] State dipulihkan setelah app dimatikan sistem.
- [ ] Dynamic Type dan VoiceOver diuji.
- [ ] Diuji di perangkat nyata, bukan hanya simulator.
- [ ] Rilis lewat TestFlight lalu rollout bertahap.

Catatan: Objective-C masih didukung toolchain Apple, tetapi arah platform dan dokumentasi condong ke Swift.
