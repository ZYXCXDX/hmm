---
id: coding.applications.game-dev.engine-based.unity
title: "Blueprint: Unity"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/csharp.md
---

# Unity

Engine 2D/3D dengan editor, bahasa C#, dan ekspor multi-platform.

## Kapan Pakai (Use When)

- Game mobile/2D/3D lintas platform.
- Butuh ekosistem aset dan tooling luas.
- Tim berpengalaman C#.

Jangan pakai bila: game kecil yang cukup dengan library web, atau bila syarat lisensi tidak cocok.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | C# |
| Editor | Unity Editor + Unity Hub |
| Render | URP/HDRP |
| Versi aset | Git + Git LFS, atau Unity Version Control |

## Struktur Folder

```text
Assets/
  Scenes/  Scripts/  Prefabs/
  Art/  Audio/
Packages/  ProjectSettings/
Tests/ (Edit/Play Mode)
```

## Langkah Build (Build Steps)

1. Pilih versi LTS dan render pipeline.
2. Tulis game design singkat dan core loop.
3. Vertical slice satu level.
4. Playtest dan iterasi; tambah test Play Mode.
5. Atur build profile per platform dan CI.

## Checklist Rilis (Release Checklist)

- [ ] Teruji di hardware target termasuk spesifikasi minimum.
- [ ] Save/load aman antar versi.
- [ ] Lisensi engine/library dan aset dicek.
- [ ] Ketentuan store/platform dipenuhi.
- [ ] Profiling FPS dan memori selesai.

Catatan: Skema Runtime Fee per-install dibatalkan Unity pada 2024; tetap baca syarat lisensi terbaru di situs resmi.
