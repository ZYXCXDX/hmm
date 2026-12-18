---
id: coding.applications.desktop-apps.native.qt
title: "Blueprint: Qt (C++/QML)"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/cpp.md
  - Coding/Languages/General-Purpose/python.md
---

# Qt (C++/QML)

Toolkit GUI lintas OS dengan C++ (Widgets atau QML).

## Kapan Pakai (Use When)

- Aplikasi desktop/embedded berkinerja tinggi.
- Lintas Windows/macOS/Linux.
- UI kaya (QML) atau aplikasi ilmiah/industri.

Jangan pakai bila: tim tanpa pengalaman C++ dan tenggat pendek.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | C++ (atau Python via PySide) |
| Build | CMake, Qt Creator |
| UI | Qt Widgets atau QML |

## Struktur Folder

```text
src/
  main.cpp
  ui/ .qml
  core/
resources/ .qrc
CMakeLists.txt
tests/
```

## Langkah Build (Build Steps)

1. Pasang Qt dan buat proyek CMake.
2. Pisahkan core dari UI.
3. Bangun UI (Widgets atau QML).
4. Uji dengan Qt Test.
5. Deploy dengan windeployqt/macdeployqt/linuxdeploy.

## Checklist Rilis (Release Checklist)

- [ ] Instal dan uninstal bersih.
- [ ] DPI tinggi, keyboard, dan screen reader diuji.
- [ ] Penandatanganan kode (code signing) selesai.
- [ ] Crash report aktif tanpa data pribadi.
- [ ] Mekanisme update dirancang.

Catatan: Periksa ketentuan lisensi Qt (open source vs komersial) sebelum distribusi.
