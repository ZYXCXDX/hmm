---
id: coding.applications.game-dev.library-based.libgdx
title: "Blueprint: LibGDX"
type: blueprint
domain: Coding
related:
  - Coding/Languages/General-Purpose/java.md
  - Coding/Languages/Mobile-Specific/kotlin.md
---

# LibGDX

Framework game Java/Kotlin lintas platform berbasis kode (tanpa editor).

## Kapan Pakai (Use When)

- Game 2D lintas desktop, Android, dan web.
- Tim JVM yang ingin kontrol penuh.
- Performa baik tanpa engine berat.

Jangan pakai bila: tim yang membutuhkan editor visual.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | Java/Kotlin |
| Build | Gradle (gdx-liftoff) |
| Modul | core, lwjgl3, android, html |
| Aset | TexturePacker, Tiled |

## Struktur Folder

```text
core/src/      # logika game
lwjgl3/        # desktop
android/
html/
assets/
```

## Langkah Build (Build Steps)

1. Buat proyek lewat gdx-liftoff.
2. Tulis game di modul core.
3. Kelola aset dengan AssetManager.
4. Uji di desktop lalu Android.
5. Paketkan per platform.

## Checklist Rilis (Release Checklist)

- [ ] Teruji di hardware target termasuk spesifikasi minimum.
- [ ] Save/load aman antar versi.
- [ ] Lisensi engine/library dan aset dicek.
- [ ] Ketentuan store/platform dipenuhi.
- [ ] Profiling FPS dan memori selesai.

Catatan: Logika harus berada di modul core agar dipakai semua platform.
