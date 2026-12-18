---
id: coding.applications.desktop-apps.native
title: "Desktop Native"
type: blueprint
domain: Coding
---

# Desktop Native

## Kapan Pakai

- Satu platform utama, butuh performa dan tampilan khas OS.
- Integrasi driver, shell, atau API sistem.

Jangan pakai bila: Harus jalan di banyak OS dengan tim kecil.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Windows | C# dengan WinUI 3 atau WPF |
| macOS | Swift dengan SwiftUI/AppKit |
| Linux | GTK atau Qt |

## Struktur Folder

```text
App/
  Views/
  ViewModels/
  Services/    # akses OS dan data
  Models/
App.Tests/
```

## Langkah Build

1. Pilih platform dan versi OS minimum.
2. Susun pola MVVM.
3. Kerjakan alur utama lalu integrasi OS.
4. Profiling memori dan startup.
5. Paketkan dan tandatangani.

## Checklist Rilis

- [ ] Izin OS diminta seperlunya.
- [ ] Mendukung DPI tinggi, keyboard, dan screen reader.
- [ ] Crash report aktif tanpa data pribadi.
- [ ] Instal dan uninstal bersih.

## Blueprint Detail

- [WPF (.NET)](WPF.md)
- [Windows Forms](WinForms.md)
- [Qt (C++/QML)](Qt.md)
- [GTK](GTK.md)
