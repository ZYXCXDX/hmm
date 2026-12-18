---
id: coding.applications.game-dev.library-based.love2d
title: "Blueprint: LOVE (Love2D)"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/c.md
  - Coding/Languages/General-Purpose/python.md
---

# LOVE (Love2D)

Framework game 2D ringan memakai bahasa Lua.

## Kapan Pakai (Use When)

- Game 2D kecil dan game jam.
- Prototipe sangat cepat.
- Ukuran distribusi kecil.

Jangan pakai bila: game 3D atau butuh editor/ekosistem besar.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | Lua |
| Framework | LOVE |
| Paket | berkas .love + fuse |
| Test | busted (opsional) |

## Struktur Folder

```text
main.lua
conf.lua
src/
  states/  entities/
assets/
```

## Langkah Build (Build Steps)

1. Pasang LOVE dan buat main.lua.
2. Implementasi love.load, love.update, love.draw.
3. Pisahkan state dan entitas.
4. Uji manual dan dengan busted.
5. Zip menjadi .love dan fuse per OS.

## Checklist Rilis (Release Checklist)

- [ ] Teruji di hardware target termasuk spesifikasi minimum.
- [ ] Save/load aman antar versi.
- [ ] Lisensi engine/library dan aset dicek.
- [ ] Ketentuan store/platform dipenuhi.
- [ ] Profiling FPS dan memori selesai.

Catatan: Dukungan mobile ada tetapi terbatas dibanding desktop; cek dokumentasi resmi.
