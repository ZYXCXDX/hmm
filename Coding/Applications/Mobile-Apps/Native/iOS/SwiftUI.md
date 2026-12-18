---
id: coding.applications.mobile-apps.native.ios.swiftui
title: "Blueprint: iOS SwiftUI"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Mobile-Specific/swift.md
---

# iOS SwiftUI

UI deklaratif Apple untuk iOS (dan platform Apple lain).

## Kapan Pakai (Use When)

- Proyek baru dengan target OS yang cukup baru.
- Berbagi UI ke iPadOS/macOS/watchOS.
- Prototipe UI cepat dengan preview.

Jangan pakai bila: butuh kontrol UIKit mendalam; gabungkan lewat UIViewRepresentable.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| UI | SwiftUI |
| State | @Observable / @State / @Environment |
| Navigasi | NavigationStack |
| Test | XCTest, snapshot test (opsional) |

## Struktur Folder

```text
App/
  AppEntry.swift   # @main
  Features/<nama>/ View + ViewModel
  Components/
  Services/
```

## Langkah Build (Build Steps)

1. Tetapkan deployment target (menentukan fitur SwiftUI yang tersedia).
2. Bangun komponen dan tema bersama.
3. Kelola state dengan satu sumber kebenaran.
4. Gunakan Preview dan uji UI.
5. Archive dan distribusikan via TestFlight.

## Checklist Rilis (Release Checklist)

- [ ] Privacy manifest dan deskripsi izin (Info.plist) lengkap.
- [ ] State dipulihkan setelah app dimatikan sistem.
- [ ] Dynamic Type dan VoiceOver diuji.
- [ ] Diuji di perangkat nyata, bukan hanya simulator.
- [ ] Rilis lewat TestFlight lalu rollout bertahap.

Catatan: Fitur SwiftUI bergantung versi OS; cek ketersediaan API sebelum dipakai.
