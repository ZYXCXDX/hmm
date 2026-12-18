---
id: coding.applications.game-dev.engine-based.unreal
title: "Blueprint: Unreal Engine"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/cpp.md
---

# Unreal Engine

Engine 3D AAA dengan C++ dan Blueprint visual scripting.

## Kapan Pakai (Use When)

- Game 3D visual tinggi (FPS, aksi, cinematic).
- Tim punya programmer C++ dan artis teknis.
- Target PC/console.

Jangan pakai bila: game kecil/2D sederhana atau mobile ringan.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | C++ + Blueprint |
| Editor | Unreal Editor, IDE (Rider/Visual Studio) |
| Fitur | Nanite, Lumen, World Partition |
| Versi | Perforce atau Git + LFS |

## Struktur Folder

```text
Source/<Game>/
Content/  Maps  Blueprints  Art
Config/
Plugins/
<Game>.uproject
```

## Langkah Build (Build Steps)

1. Pasang engine dan buat proyek C++.
2. Tentukan core loop dan Gameplay Framework.
3. Vertical slice satu level.
4. Optimasi (Unreal Insights) dan test otomatis.
5. Cook dan package per platform.

## Checklist Rilis (Release Checklist)

- [ ] Teruji di hardware target termasuk spesifikasi minimum.
- [ ] Save/load aman antar versi.
- [ ] Lisensi engine/library dan aset dicek.
- [ ] Ketentuan store/platform dipenuhi.
- [ ] Profiling FPS dan memori selesai.
- [ ] Waktu cook dan ukuran paket terkendali.

Catatan: Periksa syarat lisensi/royalti resmi Epic sebelum rilis komersial.
