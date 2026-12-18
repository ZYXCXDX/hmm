---
id: coding.applications.desktop-apps.native.wpf
title: "Blueprint: WPF (.NET)"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/csharp.md
---

# WPF (.NET)

Aplikasi desktop Windows dengan WPF dan XAML.

## Kapan Pakai (Use When)

- Aplikasi bisnis Windows dengan UI data-heavy.
- Tim C#/.NET dan butuh MVVM matang.
- Memelihara aplikasi WPF yang ada.

Jangan pakai bila: harus lintas OS (pakai Avalonia/Qt/Electron).

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | C# + XAML |
| Runtime | modern .NET (Windows only) |
| Pola | MVVM (CommunityToolkit.Mvvm) |
| Test | xUnit/NUnit |

## Struktur Folder

```text
App/
  Views/ .xaml
  ViewModels/
  Models/  Services/
App.Tests/
App.csproj
```

## Langkah Build (Build Steps)

1. Buat proyek WPF dengan .NET yang masih didukung.
2. Susun MVVM dan binding.
3. Bangun view dan resource dictionary.
4. Uji ViewModel; profiling memori dan startup.
5. `dotnet publish`, lalu paketkan (MSIX atau installer).

## Checklist Rilis (Release Checklist)

- [ ] Instal dan uninstal bersih.
- [ ] DPI tinggi, keyboard, dan screen reader diuji.
- [ ] Penandatanganan kode (code signing) selesai.
- [ ] Crash report aktif tanpa data pribadi.
- [ ] Mekanisme update dirancang.

Catatan: WPF dirawat bersama .NET; verifikasi roadmap terbaru di dokumentasi Microsoft sebelum memilih.
