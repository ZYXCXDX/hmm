---
id: coding.applications.game-dev.browser-games.three-js
title: "Blueprint: Three.js"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Web-Core/javascript.md
  - Coding/Languages/Web-Core/typescript.md
---

# Three.js

Library 3D WebGL/WebGPU untuk game dan visual interaktif di browser.

## Kapan Pakai (Use When)

- Game/pengalaman 3D ringan di web.
- Visualisasi produk atau data 3D.
- Kontrol penuh atas scene.

Jangan pakai bila: butuh editor, fisika, dan tooling lengkap bawaan; pakai engine.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Library | three (+ addons) |
| Bahasa | TypeScript |
| Fisika | Rapier atau cannon-es |
| Build | Vite; model glTF |

## Struktur Folder

```text
src/
  main  scene  loop
  entities/  systems/
public/models/ .glb
index.html
```

## Langkah Build (Build Steps)

1. Siapkan renderer, kamera, dan scene.
2. Muat model glTF dan tekstur.
3. Tulis game loop dan input.
4. Tambah fisika/collision.
5. Optimasi draw call lalu deploy statis.

## Checklist Rilis (Release Checklist)

- [ ] Teruji di hardware target termasuk spesifikasi minimum.
- [ ] Fallback bila WebGL gagal.
- [ ] Model dioptimasi (draco/ktx2).
- [ ] Geometri/tekstur di-dispose untuk cegah kebocoran.
- [ ] Teruji di GPU low-end dan mobile.

Catatan: Three.js adalah library rendering, bukan engine penuh; arsitektur game dibuat sendiri.
