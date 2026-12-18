---
id: coding.applications.game-dev.engine-based
title: "Game dengan Engine"
type: blueprint
domain: Coding
---

# Game dengan Engine

## Kapan Pakai

- Game 2D/3D dengan scene, physics, animasi, dan editor.
- Rilis ke desktop, mobile, atau console.

Jangan pakai bila: Game sangat kecil yang cukup dengan library web.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Engine | Godot, Unity, atau Unreal |
| Bahasa | GDScript, C#, atau C++ |
| Versi aset | Git LFS atau sejenis |

## Struktur Folder

```text
project/
  scenes/
  scripts/
  assets/
    art/  audio/
  tests/
  builds/      # tidak di-commit
```

## Langkah Build

1. Tulis game design singkat dan core loop.
2. Pilih engine sesuai target dan kemampuan tim.
3. Vertical slice satu level.
4. Playtest dan iterasi.
5. Atur export preset dan CI build.

## Checklist Rilis

- [ ] Teruji di hardware target.
- [ ] Save/load aman antar versi.
- [ ] Lisensi engine dan aset dicek.
- [ ] Ketentuan store atau platform dipenuhi.

## Blueprint Detail

- [Unity](Unity.md)
- [Godot](Godot.md)
- [Unreal Engine](Unreal.md)
