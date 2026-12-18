---
id: coding.applications.mobile-apps.native
title: "Mobile Native"
type: blueprint
domain: Coding
---

# Mobile Native

## Kapan Pakai

- Butuh performa, sensor, background task, atau UX platform penuh.
- Hanya satu platform, atau tim punya keahlian dua platform.

Jangan pakai bila: Budget tim kecil untuk dua platform dengan fitur standar.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Android | Kotlin dan Jetpack Compose |
| iOS | Swift dan SwiftUI |
| Arsitektur | MVVM atau unidirectional data flow |

## Struktur Folder

```text
app/
  ui/        # screen dan komponen
  domain/    # use case, model
  data/      # API, database, repository
  di/
tests/
```

## Langkah Build

1. Tetapkan versi OS minimum.
2. Buat design system dasar.
3. Kerjakan fitur per vertical slice.
4. Uji unit dan UI; profiling baterai.
5. Rilis lewat internal testing / TestFlight.

## Checklist Rilis

- [ ] State bertahan saat rotasi atau process death.
- [ ] Permission dijelaskan sebelum diminta.
- [ ] Accessibility teruji.
- [ ] Rollout bertahap.

## Blueprint Detail

- [Android](Android/README.md): Kotlin, Java, Jetpack Compose
- [iOS](iOS/README.md): Swift, SwiftUI, Objective-C
