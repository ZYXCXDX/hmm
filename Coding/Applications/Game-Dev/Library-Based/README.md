---
id: coding.applications.game-dev.library-based
title: "Game dengan Library"
type: blueprint
domain: Coding
---

# Game dengan Library

## Kapan Pakai

- Ingin kontrol penuh atas loop dan arsitektur.
- Belajar fondasi game atau butuh runtime kecil.

Jangan pakai bila: Butuh editor visual dan banyak fitur siap pakai.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Python | Pygame |
| C/C++ | SDL atau raylib |
| Java | libGDX |
| Rust | Bevy (lebih dekat ke engine berbasis kode) |

## Struktur Folder

```text
game/
  src/
    core/      # loop, waktu, input
    world/     # entity dan aturan
    render/
  assets/
  tests/       # aturan game
```

## Langkah Build

1. Siapkan window dan fixed timestep.
2. Pisahkan update logic dari render.
3. Implementasi input, collision, dan state.
4. Tambah aset serta loader.
5. Paketkan per platform.

## Checklist Rilis

- [ ] Kecepatan game tidak bergantung frame rate.
- [ ] Tidak ada kebocoran resource.
- [ ] Build jalan di mesin bersih.
- [ ] Lisensi library dan aset tercatat.

## Blueprint Detail

- [Pygame](Pygame.md)
- [LibGDX](LibGDX.md)
- [LOVE (Love2D)](Love2D.md)
