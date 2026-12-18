---
id: coding.applications.mobile-apps.native.android.jetpack-compose
title: "Blueprint: Android Jetpack Compose"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Mobile-Specific/kotlin.md
  - Coding/Languages/General-Purpose/java.md
---

# Android Jetpack Compose

UI deklaratif modern untuk Android, ditulis dengan Kotlin.

## Kapan Pakai (Use When)

- Proyek Android baru yang ingin UI deklaratif.
- Butuh theming dan animasi fleksibel.
- Ingin berbagi UI dengan Compose Multiplatform (opsional).

Jangan pakai bila: tim yang terikat banyak custom View lama tanpa waktu migrasi.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| UI | Jetpack Compose + Material 3 |
| State | ViewModel + StateFlow |
| Navigasi | Navigation Compose |
| Test | Compose UI test, screenshot test |

## Struktur Folder

```text
app/src/main/java/<pkg>/
  ui/<screen>/  Screen + ViewModel
  ui/theme/
  domain/  data/  di/
```

## Langkah Build (Build Steps)

1. Buat proyek dengan template Compose.
2. Definisikan tema (warna, tipografi) dan komponen dasar.
3. Kerjakan screen sebagai fungsi @Composable dengan state hoisting.
4. Atur navigasi dan uji UI.
5. Periksa recomposition dengan profiling, lalu rilis AAB.

## Checklist Rilis (Release Checklist)

- [ ] State bertahan saat rotasi dan process death.
- [ ] Permission dijelaskan sebelum diminta.
- [ ] Aksesibilitas (TalkBack/VoiceOver) diuji.
- [ ] Crash reporting aktif; rollout bertahap.
- [ ] Metadata dan kebijakan privasi sesuai ketentuan store.
- [ ] Layout dicek di berbagai ukuran layar.

Catatan: Compose dapat berdampingan dengan View lama lewat interop.
