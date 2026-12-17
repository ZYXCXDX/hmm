---
id: scripts.readme
title: Scripts — Index
type: readme
domain: _meta
---

# Scripts

| Script | Fungsi | Kapan |
|---|---|---|
| `validate_structure.py` | Validasi seluruh struktur | Pre-commit, CI |
| `generate_repomap.py` | Generate manifest + RepoMaps.html | Setelah perubahan struktur |
| `orchestrate.py` | CLI runtime orkestrasi | Fase orkestrasi |
| `run_evals.py` | Jalankan eval cases | Fase evaluasi |

## Usage

```bash
pip install pyyaml

# Setelah tambah/hapus/rename
python scripts/generate_repomap.py

# Sebelum commit
python scripts/validate_structure.py
```
