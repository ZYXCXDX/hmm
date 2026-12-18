---
id: coding.applications.tools-cli
title: "Tools dan CLI"
type: blueprint
domain: Coding
---

# Tools dan CLI

## Kapan Pakai

- Alat untuk developer atau operator di terminal.
- Perlu dipakai di script dan CI.

Jangan pakai bila: Penggunanya non-teknis; pertimbangkan GUI.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Python | Typer atau Click |
| Go | Cobra |
| Rust | clap |
| Node | Commander |

## Struktur Folder

```text
tool/
  cmd/ atau src/commands/  # satu file per subcommand
  src/core/                # logic tanpa I/O terminal
  tests/
  README
```

## Langkah Build

1. Rancang command, argument, dan exit code.
2. Pisahkan parsing dari logic.
3. Dukung --help, --version, dan output JSON.
4. Tulis error ke stderr.
5. Paketkan dan publikasikan.

## Checklist Rilis

- [ ] Exit code 0 sukses, non-zero gagal.
- [ ] Aksi destruktif butuh konfirmasi atau --yes.
- [ ] Teruji di OS target.
- [ ] Instalasi bersih terverifikasi.

## Daftar Blueprint

- [CLI-Apps](CLI-Apps.md): Aplikasi baris perintah
- [Browser-Extensions](Browser-Extensions.md): Ekstensi browser (Manifest V3)
- [Editor-Plugins](Editor-Plugins.md): Plugin editor
- [Libraries-Packages](Libraries-Packages.md): Library dan paket
