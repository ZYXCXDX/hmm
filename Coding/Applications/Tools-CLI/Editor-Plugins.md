---
id: coding.applications.tools-cli.editor-plugins
title: "Blueprint Editor Plugins"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Security/Dependency-Audit/options-catalog.md
  - Coding/Tech-Stack/Quality/Test-Frameworks/options-catalog.md
  - Coding/Tech-Stack/Infrastructure/DevOps-and-CICD/options-catalog.md
---

# Blueprint Editor Plugins

## Kapan Pakai

- Memperluas VS Code, JetBrains, Neovim, atau Obsidian untuk alur kerja tim.
- Butuh integrasi dengan bahasa, formatter, atau layanan eksternal.

Jangan pakai bila: Cukup konfigurasi, snippet, atau tugas di workspace.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| VS Code | Extension API (TypeScript) + vsce |
| JetBrains | Plugin SDK (Kotlin/Java) |
| Neovim | Lua plugin |
| Bahasa | Language Server Protocol untuk dukungan bahasa |

## Struktur Folder

```text
plugin/
  src/extension.ts   # titik aktivasi
  src/commands/
  package.json       # contributes, activationEvents
  test/
  CHANGELOG.md
```

## Langkah Build

1. Tentukan masalah dan event aktivasi yang lazy.
2. Buat command, pengaturan, dan UI minimal.
3. Pindahkan kerja berat ke proses terpisah atau language server.
4. Tulis tes integrasi di host editor.
5. Siapkan ikon, README, dan publikasi ke marketplace.

## Checklist Rilis

- [ ] Aktivasi tidak memperlambat startup editor.
- [ ] Pengaturan terdokumentasi dan punya default.
- [ ] Changelog dan versi rilis konsisten.

## Keamanan (Security)

- Minta izin workspace trust; jangan menjalankan perintah dari file tak tepercaya.
- Audit dependensi sebelum rilis.
