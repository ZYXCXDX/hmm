# START HERE

## Untuk AI Agent

1. Baca `_meta/manifest.yaml` — index machine-readable
2. Baca `_meta/taxonomy.md` — peta konsep
3. Baca `_meta/glossary.md` — definisi istilah
4. Navigasi via `Coding/SELECTION-RULES.md` atau domain SELECTION-RULES

## Untuk Manusia

1. `docs/RepoMaps.html` — peta visual (generated)
2. Baca domain relevan
3. `_meta/templates/` — pola standar

## Untuk Kontributor

1. `_meta/cross-link-spec.md` — format frontmatter + cross-link
2. `_meta/templates/` — 3 template
3. Setelah perubahan: `python scripts/generate_repomap.py && python scripts/validate_structure.py`

## Hierarki Baca

```
_meta/manifest.yaml → _meta/taxonomy.md → SELECTION-RULES → options-catalog → detail
```

## Aturan Emas

- Frontmatter wajib (kecuali README/START-HERE di root)
- Path max 6 level
- Cross-link via frontmatter `related:` (bukan inline)
- Generated artifacts jangan diedit manual
