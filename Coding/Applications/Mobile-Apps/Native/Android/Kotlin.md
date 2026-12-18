---
id: coding.applications.mobile-apps.native.android.kotlin
title: "Blueprint: Android Kotlin"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Mobile-Specific/kotlin.md
  - Coding/Languages/General-Purpose/java.md
---

# Android Kotlin

Aplikasi Android native dengan Kotlin sebagai bahasa utama.

## Kapan Pakai (Use When)

- Butuh akses penuh API Android, background work, sensor.
- Hanya menarget Android atau tim berfokus Android.
- Performa dan integrasi sistem jadi prioritas.

Jangan pakai bila: tim kecil yang harus merilis Android+iOS dengan fitur standar.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | Kotlin + Coroutines/Flow |
| Build | Gradle (Kotlin DSL), Android Studio |
| DI/DB | Hilt atau Koin; Room |
| Test | JUnit, Espresso, Compose test |

## Struktur Folder

```text
app/src/main/
  java/<pkg>/ui  domain  data  di
  res/
  AndroidManifest.xml
app/src/test  androidTest
build.gradle.kts
```

## Langkah Build (Build Steps)

1. Buat proyek di Android Studio; tetapkan minSdk.
2. Susun arsitektur MVVM + repository.
3. Kerjakan fitur per vertical slice.
4. Uji unit dan instrumented; profiling baterai.
5. Bangun AAB bertanda tangan dan unggah ke jalur internal testing.

## Checklist Rilis (Release Checklist)

- [ ] State bertahan saat rotasi dan process death.
- [ ] Permission dijelaskan sebelum diminta.
- [ ] Aksesibilitas (TalkBack/VoiceOver) diuji.
- [ ] Crash reporting aktif; rollout bertahap.
- [ ] Metadata dan kebijakan privasi sesuai ketentuan store.

Catatan: Kotlin adalah bahasa yang diutamakan Google untuk Android; Java tetap didukung.
