---
id: coding.applications.desktop-apps.native.gtk
title: "Blueprint: GTK"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/c.md
  - Coding/Languages/General-Purpose/python.md
---

# GTK

Toolkit GUI untuk aplikasi Linux/GNOME (juga lintas OS).

## Kapan Pakai (Use When)

- Aplikasi native GNOME/Linux.
- UI yang mengikuti HIG GNOME.
- Bahasa C, Python, Rust, atau Vala.

Jangan pakai bila: target utama Windows/macOS dengan tampilan native.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Toolkit | GTK 4 (+ libadwaita) |
| Bahasa | C, Python (PyGObject), atau Rust |
| Build | Meson |
| Paket | Flatpak |

## Struktur Folder

```text
src/
  main  window
  ui/ .blp atau .ui
data/  .desktop  metainfo
meson.build
po/
```

## Langkah Build (Build Steps)

1. Siapkan SDK GTK dan Meson.
2. Buat window dan resource UI.
3. Pisahkan logika dari widget.
4. Tambah .desktop, ikon, dan metainfo.
5. Paketkan sebagai Flatpak.

## Checklist Rilis (Release Checklist)

- [ ] Instal dan uninstal bersih.
- [ ] Metadata AppStream valid.
- [ ] Terjemahan (gettext) siap.
- [ ] Diuji di Wayland dan X11.
- [ ] Sandbox Flatpak dengan izin minimal.

Catatan: GTK 4 dan libadwaita adalah target proyek baru; GTK 3 untuk kompatibilitas.
