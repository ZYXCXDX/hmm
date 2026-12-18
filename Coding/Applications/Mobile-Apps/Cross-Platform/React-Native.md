---
id: coding.applications.mobile-apps.cross-platform.react-native
title: "Blueprint: React Native"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Mobile-and-Desktop/React-Native.md
  - Coding/Frameworks/Frontend-Web/React.md
  - Coding/Languages/Web-Core/typescript.md
---

# React Native

Satu codebase (React Native (Expo atau CLI)) untuk Android dan iOS.

## Kapan Pakai (Use When)

- Tim kecil harus merilis dua platform dengan fitur setara.
- UI konsisten antar platform.
- Ingin berbagi logika bisnis dan sebagian UI.

Jangan pakai bila: butuh fitur platform sangat spesifik atau performa grafis ekstrem tanpa jalur native.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | TypeScript |
| Framework | React Native (Expo atau CLI) |
| State | sesuai ekosistem (Riverpod/Bloc, Zustand, ViewModel) |
| Test | unit, widget/component, integrasi |

## Struktur Folder

```text
src/
  screens/  components/
  navigation/  api/
android/  ios/   # bila bare workflow
app.json  package.json
```

## Langkah Build (Build Steps)

1. Siapkan toolchain (SDK + Android Studio + Xcode).
2. Buat proyek dan atur struktur fitur.
3. Bangun UI dan lapisan data bersama.
4. Tulis kode platform-spesifik hanya bila perlu.
5. Build rilis Android (AAB) dan iOS (IPA), uji di perangkat nyata.

## Checklist Rilis (Release Checklist)

- [ ] State bertahan saat rotasi dan process death.
- [ ] Permission dijelaskan sebelum diminta.
- [ ] Aksesibilitas (TalkBack/VoiceOver) diuji.
- [ ] Plugin/modul native dikunci versinya.
- [ ] Diuji di perangkat low-end dan OS minimum.

Catatan: Cek dokumentasi resmi React Native untuk jalur yang direkomendasikan (Expo atau CLI).
