---
id: coding.applications.game-dev.browser-games.canvas-vanilla
title: "Blueprint: Canvas Vanilla"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Web-Core/javascript.md
  - Coding/Languages/Web-Core/html.md
  - Coding/Languages/Web-Core/typescript.md
---

# Canvas Vanilla

Game browser 2D memakai Canvas API dan JavaScript murni.

## Kapan Pakai (Use When)

- Game kecil/casual dengan ukuran minim.
- Belajar game loop dari dasar.
- Tanpa dependensi.

Jangan pakai bila: game besar dengan banyak aset dan fisika kompleks.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Render | Canvas 2D API |
| Loop | requestAnimationFrame + fixed timestep |
| Audio | Web Audio API |
| Build | Vite (opsional) |

## Struktur Folder

```text
index.html
src/
  main  game  input
  entities/  systems/
assets/
```

## Langkah Build (Build Steps)

1. Siapkan canvas dan penskalaan DPI.
2. Tulis game loop (update/render terpisah).
3. Tambah input, collision, dan state game.
4. Muat aset dengan preloader.
5. Bangun dan deploy sebagai situs statis.

## Checklist Rilis (Release Checklist)

- [ ] Teruji di hardware target termasuk spesifikasi minimum.
- [ ] Berjalan di touch dan keyboard.
- [ ] Audio menunggu interaksi pengguna (autoplay policy).
- [ ] Ukuran total aset dicek.
- [ ] Save di localStorage/IndexedDB teruji.

Catatan: Gunakan delta time agar kecepatan tidak bergantung frame rate.
