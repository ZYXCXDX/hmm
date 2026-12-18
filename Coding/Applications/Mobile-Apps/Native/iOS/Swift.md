---
id: coding.applications.mobile-apps.native.ios.swift
title: "Blueprint: iOS Swift"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Mobile-Specific/swift.md
---

# iOS Swift

Aplikasi iOS native dengan Swift.

## Kapan Pakai (Use When)

- Butuh API Apple penuh (widget, notifikasi, HealthKit, dll.).
- Menarget ekosistem Apple saja.
- Ingin kualitas UX platform tertinggi.

Jangan pakai bila: tim tanpa Mac, atau yang harus lintas platform dengan sumber daya kecil.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | Swift + Swift Concurrency (async/await) |
| IDE/Build | Xcode, Swift Package Manager |
| Data | SwiftData / Core Data |
| Test | XCTest / Swift Testing, XCUITest |

## Struktur Folder

```text
App/
  Sources/<Feature>/
  Resources/  Assets
  Info.plist
Package.swift (modul)
AppTests/  AppUITests/
```

## Langkah Build (Build Steps)

1. Buat proyek Xcode; tetapkan deployment target.
2. Susun modul dengan Swift Package.
3. Kerjakan fitur per vertical slice.
4. Uji unit/UI; profiling dengan Instruments.
5. Archive, unggah ke App Store Connect, uji via TestFlight.

## Checklist Rilis (Release Checklist)

- [ ] Privacy manifest dan deskripsi izin (Info.plist) lengkap.
- [ ] State dipulihkan setelah app dimatikan sistem.
- [ ] Dynamic Type dan VoiceOver diuji.
- [ ] Diuji di perangkat nyata, bukan hanya simulator.
- [ ] Rilis lewat TestFlight lalu rollout bertahap.

Catatan: Butuh Mac dan akun developer Apple untuk distribusi.
