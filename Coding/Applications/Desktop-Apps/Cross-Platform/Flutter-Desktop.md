---
id: coding.applications.desktop-apps.cross-platform.flutter-desktop
title: "Blueprint: Flutter Desktop"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Mobile-and-Desktop/Flutter.md
  - Coding/Languages/Mobile-Specific/dart.md
---

# Flutter Desktop

Flutter untuk Windows, macOS, dan Linux dari satu codebase Dart.

## Kapan Pakai (Use When)

- Sudah memakai Flutter di mobile dan ingin berbagi kode.
- UI kustom konsisten lintas OS.
- Tim kecil, banyak target.

Jangan pakai bila: butuh kontrol widget native OS yang mendalam.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | Dart |
| Framework | Flutter (target desktop) |
| Plugin | federated plugins + FFI |
| Paket | MSIX, dmg/pkg, deb/AppImage/snap |

## Struktur Folder

```text
lib/
  features/  core/
windows/  macos/  linux/
test/  integration_test/
pubspec.yaml
```

## Langkah Build (Build Steps)

1. Aktifkan target desktop (`flutter config`).
2. Buat proyek dan susun fitur.
3. Tangani input mouse/keyboard, resize, dan menu.
4. Uji di tiap OS.
5. `flutter build windows`/`macos`/`linux`, lalu paketkan.

## Checklist Rilis (Release Checklist)

- [ ] Instal dan uninstal bersih.
- [ ] DPI tinggi, keyboard, dan screen reader diuji.
- [ ] Penandatanganan kode (code signing) selesai.
- [ ] Crash report aktif tanpa data pribadi.
- [ ] Mekanisme update dirancang.

Catatan: Cek dukungan plugin untuk tiap OS sebelum memilih dependensi.
