---
id: coding.applications.tools-cli.libraries-packages
title: "Blueprint Libraries dan Packages"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Security/Dependency-Audit/options-catalog.md
  - Coding/Tech-Stack/Quality/Test-Frameworks/options-catalog.md
  - Coding/Tech-Stack/Infrastructure/DevOps-and-CICD/options-catalog.md
---

# Blueprint Libraries dan Packages

## Kapan Pakai

- Kode yang dipakai ulang lintas proyek atau dibagikan sebagai paket.
- API publik perlu stabil dan terdokumentasi.

Jangan pakai bila: Kode hanya dipakai satu proyek; cukup modul internal.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Registry | npm, PyPI, crates.io, atau Maven |
| Build | tsup/vite, hatch/uv, cargo, Gradle |
| Docs | TypeDoc, Sphinx/mkdocs, rustdoc |
| Rilis | Semantic Versioning + changelog otomatis |

## Struktur Folder

```text
lib/
  src/             # API publik via satu entry point
  tests/
  examples/
  docs/
  LICENSE  CHANGELOG.md
```

## Langkah Build

1. Definisikan API publik sekecil mungkin.
2. Tulis tes dan contoh pemakaian.
3. Atur build dan field package (exports, types, files).
4. Pilih lisensi dan terapkan SemVer.
5. Rilis dari CI dengan provenance dan tag git.

## Checklist Rilis

- [ ] Paket diuji dari tarball hasil pack di proyek bersih.
- [ ] Dependensi minimal dan terawasi.
- [ ] Breaking change tercatat di changelog.

## Keamanan (Security)

- Aktifkan 2FA akun registry dan trusted publishing.
- Audit dependensi rutin; waspadai typosquatting.
