---
id: coding.applications.desktop-apps.native.winforms
title: "Blueprint: Windows Forms"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/csharp.md
---

# Windows Forms

Aplikasi desktop Windows dengan Windows Forms (designer drag-and-drop).

## Kapan Pakai (Use When)

- Alat internal dan CRUD cepat.
- Memelihara aplikasi WinForms lama.
- Tim ingin produktivitas designer visual.

Jangan pakai bila: UI modern dengan theming kaya atau lintas OS.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | C# (atau VB.NET) |
| Runtime | modern .NET (Windows only) |
| Designer | Visual Studio |
| Test | xUnit/NUnit; logika dipisah dari form |

## Struktur Folder

```text
App/
  Forms/ .cs .Designer.cs
  Services/  Models/
App.Tests/
App.csproj
```

## Langkah Build (Build Steps)

1. Buat proyek WinForms.
2. Pisahkan logika bisnis dari code-behind.
3. Susun form dan kontrol; aktifkan dukungan high-DPI.
4. Uji logika dan alur utama.
5. `dotnet publish`, lalu buat installer.

## Checklist Rilis (Release Checklist)

- [ ] Instal dan uninstal bersih.
- [ ] DPI tinggi, keyboard, dan screen reader diuji.
- [ ] Penandatanganan kode (code signing) selesai.
- [ ] Crash report aktif tanpa data pribadi.
- [ ] Mekanisme update dirancang.

Catatan: WinForms tetap didukung di .NET modern; fokus pembaruan umumnya kompatibilitas dan perbaikan, bukan fitur UI baru.
