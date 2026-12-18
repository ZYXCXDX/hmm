---
id: coding.applications.desktop-apps.cross-platform
title: "Desktop Cross-Platform"
type: blueprint
domain: Coding
---

# Desktop Cross-Platform

## Kapan Pakai

- Satu codebase untuk Windows, macOS, dan Linux.
- UI custom dengan akses file atau OS secukupnya.

Jangan pakai bila: Butuh integrasi OS sangat dalam atau performa grafis maksimal.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Opsi UI web | Tauri atau Electron |
| Opsi non-web | Flutter atau .NET MAUI (tanpa Linux resmi) |
| Data lokal | SQLite |

## Struktur Folder

```text
app/
  ui/          # tampilan
  core/        # logic tanpa dependensi UI
  platform/    # adapter per OS
  assets/
tests/
```

## Langkah Build

1. Daftar OS target dan fitur native.
2. Scaffold project dan pisahkan core dari UI.
3. Buat adapter file, tray, notifikasi.
4. Uji di tiap OS lewat CI matrix.
5. Siapkan installer, signing, dan auto-update.

## Checklist Rilis

- [ ] Teruji di semua OS target.
- [ ] Installer ditandatangani (dan notarized di macOS).
- [ ] Update dan rollback teruji.
- [ ] Data pengguna aman saat upgrade.

## Blueprint Detail

- [JavaFX](JavaFX.md)
- [Flutter Desktop](Flutter-Desktop.md)
