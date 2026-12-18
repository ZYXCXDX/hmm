---
id: coding.applications.game-dev.browser-games.phaser
title: "Blueprint: Phaser"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Web-Core/javascript.md
  - Coding/Languages/Web-Core/typescript.md
---

# Phaser

Framework game 2D HTML5 dengan scene, fisika, dan animasi.

## Kapan Pakai (Use When)

- Game 2D browser/mobile web yang butuh fitur lengkap.
- Prototipe cepat dengan banyak contoh.
- Distribusi web atau dibungkus (Capacitor/Electron).

Jangan pakai bila: game 3D penuh.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Framework | Phaser |
| Bahasa | TypeScript/JavaScript |
| Build | Vite |
| Aset | Tiled, texture atlas |

## Struktur Folder

```text
src/
  main  scenes/ Boot Preload Game
  objects/
public/assets/
index.html
```

## Langkah Build (Build Steps)

1. Scaffold dari template resmi Phaser + Vite.
2. Buat scene Boot, Preload, dan Game.
3. Atur physics (Arcade/Matter) dan input.
4. Optimasi atlas dan audio.
5. Build dan deploy.

## Checklist Rilis (Release Checklist)

- [ ] Teruji di hardware target termasuk spesifikasi minimum.
- [ ] Penskalaan layar dan orientasi teruji.
- [ ] Aset dikompres/atlas.
- [ ] Fallback bila WebGL tidak tersedia.
- [ ] Lisensi aset dicek.

Catatan: Cek versi mayor Phaser di dokumentasi resmi; API antar versi bisa berbeda.
