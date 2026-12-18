---
id: coding.applications.tools-cli.cli-apps
title: "Blueprint CLI Apps"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Infrastructure/DevOps-and-CICD/options-catalog.md
  - Coding/Tech-Stack/Quality/Test-Frameworks/options-catalog.md
  - Coding/Tech-Stack/Security/Dependency-Audit/options-catalog.md
---

# Blueprint CLI Apps

## Kapan Pakai

- Alat untuk developer atau operator yang dipakai di terminal, skrip, dan CI.
- Butuh subcommand, flag, dan output yang bisa diparse mesin.

Jangan pakai bila: Pengguna non-teknis; pertimbangkan GUI atau web.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Python | Typer atau Click |
| Go | Cobra (binary tunggal) |
| Rust | clap |
| Node | Commander atau oclif |

## Struktur Folder

```text
tool/
  src/commands/    # satu file per subcommand
  src/core/        # logic tanpa I/O terminal
  tests/
  completions/
  README.md
```

## Langkah Build

1. Rancang command, argumen, dan exit code.
2. Pisahkan parsing dari logic.
3. Dukung --help, --version, dan --json.
4. Tulis error ke stderr, hasil ke stdout.
5. Paketkan (PyPI, npm, binary rilis, Homebrew) dan otomatiskan rilis.

## Checklist Rilis

- [ ] Aksi destruktif butuh konfirmasi atau --yes.
- [ ] Teruji di OS target dan instalasi bersih.
- [ ] Perilaku non-interaktif (CI) jelas.

## Keamanan (Security)

- Jangan mencetak secret ke log.
- Tanda tangani rilis dan publikasikan checksum.
