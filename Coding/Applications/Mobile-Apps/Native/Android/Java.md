---
id: coding.applications.mobile-apps.native.android.java
title: "Blueprint: Android Java"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/java.md
  - Coding/Languages/Mobile-Specific/kotlin.md
---

# Android Java

Aplikasi Android native berbasis Java, umumnya untuk basis kode lama.

## Kapan Pakai (Use When)

- Memelihara aplikasi Java yang sudah ada.
- Tim sangat berpengalaman di Java.
- Library internal yang masih Java.

Jangan pakai bila: proyek baru tanpa alasan khusus; Kotlin lebih diutamakan.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | Java |
| Build | Gradle, Android Studio |
| UI | XML layout + ViewBinding |
| Test | JUnit, Mockito, Espresso |

## Struktur Folder

```text
app/src/main/
  java/<pkg>/ui  data  util
  res/layout  values
  AndroidManifest.xml
app/src/test  androidTest
```

## Langkah Build (Build Steps)

1. Buat proyek atau buka yang ada; aktifkan ViewBinding.
2. Pisahkan UI, data, dan logika (MVVM dengan ViewModel).
3. Tambah Kotlin bertahap bila ingin migrasi (interop dua arah).
4. Uji unit dan UI.
5. Bangun AAB dan rilis bertahap.

## Checklist Rilis (Release Checklist)

- [ ] State bertahan saat rotasi dan process death.
- [ ] Permission dijelaskan sebelum diminta.
- [ ] Aksesibilitas (TalkBack/VoiceOver) diuji.
- [ ] Crash reporting aktif; rollout bertahap.
- [ ] Metadata dan kebijakan privasi sesuai ketentuan store.

Catatan: Migrasi bertahap ke Kotlin dimungkinkan karena interop penuh.
