---
id: coding.applications.game-dev.library-based.pygame
title: "Blueprint: Pygame"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/python.md
---

# Pygame

Library Python untuk game 2D dengan kontrol manual penuh.

## Kapan Pakai (Use When)

- Belajar pemrograman game dengan Python.
- Prototipe 2D dan game jam.
- Game kecil desktop.

Jangan pakai bila: game besar atau butuh ekspor mobile yang mudah.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | Python |
| Library | pygame (atau pygame-ce) |
| Paket | PyInstaller / pygbag (web) |
| Test | pytest untuk logika |

## Struktur Folder

```text
game/
  main.py
  entities/  scenes/
  assets/
requirements.txt
tests/
```

## Langkah Build (Build Steps)

1. Buat virtualenv dan pasang pygame.
2. Tulis game loop dengan clock/delta time.
3. Pisahkan scene, entity, dan input.
4. Uji logika game.
5. Paketkan dengan PyInstaller.

## Checklist Rilis (Release Checklist)

- [ ] Teruji di hardware target termasuk spesifikasi minimum.
- [ ] Save/load aman antar versi.
- [ ] Lisensi engine/library dan aset dicek.
- [ ] Ketentuan store/platform dipenuhi.
- [ ] Profiling FPS dan memori selesai.

Catatan: Ada fork komunitas pygame-ce; cek mana yang aktif dirawat sebelum memilih.
