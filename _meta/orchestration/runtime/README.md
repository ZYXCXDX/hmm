---
id: meta.orchestration.runtime.readme
title: Runtime State — Index
type: readme
domain: _meta
---

# Runtime State

Folder untuk state task aktif.

## Struktur

```
runtime/
├── tasks/<task-id>.yaml
└── logs/<task-id>.log
```

## Format `<task-id>`

`YYYYMMDD-<slug>` (contoh: `20250101-user-auth`).

## Status

`pending` · `in_progress` · `done` · `failed` · `skipped`

## Retention

- done: hapus setelah 30 hari
- failed: pertahankan sampai resolve
- logs: rotasi 7 hari
