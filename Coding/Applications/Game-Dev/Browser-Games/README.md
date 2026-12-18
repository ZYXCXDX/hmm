---
id: coding.applications.game-dev.browser-games
title: "Browser Games"
type: blueprint
domain: Coding
---

# Browser Games

## Kapan Pakai

- Game ringan yang langsung dimainkan lewat link.
- Game jam atau prototype mekanik.

Jangan pakai bila: Grafis 3D berat atau target console.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Render | Canvas 2D atau WebGL |
| Library | Phaser atau PixiJS; Three.js untuk 3D |
| Build | Vite + TypeScript |

## Struktur Folder

```text
game/
  src/
    scenes/  entities/  systems/
    main
  public/assets/
  index.html
```

## Langkah Build

1. Buat game loop dengan delta time.
2. Prototype mekanik inti dengan bentuk sederhana.
3. Tambah input keyboard dan touch.
4. Masukkan aset, audio, dan menu.
5. Optimasi ukuran dan uji di HP.

## Checklist Rilis

- [ ] Frame rate stabil di device target.
- [ ] Audio mulai setelah interaksi pengguna.
- [ ] Pause saat tab tidak aktif.
- [ ] Lisensi aset tercatat.

## Blueprint Detail

- [Canvas Vanilla](Canvas-Vanilla.md)
- [Phaser](Phaser.md)
- [Three.js](Three.js.md)
