---
id: coding.applications.game-dev.engine-based.godot
title: "Blueprint: Godot"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/cpp.md
  - Coding/Languages/General-Purpose/csharp.md
---

# Godot

Engine open source ringan dengan sistem scene/node, GDScript, dan C#.

## Kapan Pakai (Use When)

- Game 2D (kuat) maupun 3D skala kecil-menengah.
- Ingin engine open source tanpa royalti.
- Iterasi cepat dengan editor ringan.

Jangan pakai bila: butuh dukungan console siap pakai tanpa pihak ketiga atau ekosistem aset terbesar.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | GDScript, C# (build .NET), C++ (GDExtension) |
| Editor | Godot Editor |
| Ekspor | export presets |
| Versi | Git (aset berbasis teks, mudah di-diff) |

## Struktur Folder

```text
project.godot
scenes/  scripts/
assets/ art  audio
addons/
export_presets.cfg
```

## Langkah Build (Build Steps)

1. Buat proyek; atur resolusi dan input map.
2. Desain scene sebagai komposisi node.
3. Vertical slice satu level.
4. Tambah test (mis. GUT) dan playtest.
5. Ekspor lewat preset tiap platform.

## Checklist Rilis (Release Checklist)

- [ ] Teruji di hardware target termasuk spesifikasi minimum.
- [ ] Save/load aman antar versi.
- [ ] Lisensi engine/library dan aset dicek.
- [ ] Ketentuan store/platform dipenuhi.
- [ ] Profiling FPS dan memori selesai.

Catatan: Godot berlisensi MIT; ekspor ke web, desktop, dan mobile didukung, console lewat pihak ketiga.
