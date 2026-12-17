---
id: <domain>.<path>.selection
title: <Folder> Selection Rules
type: selection-rules
domain: <domain>
---

# <Folder> — Selection Rules

## Tujuan

Memandu routing task → sub-folder.

## Trigger → Target

| Trigger | Target |
|---|---|
| <trigger 1> | `<sub-a>/options-catalog.md` |
| <trigger 2> | `<sub-b>/options-catalog.md` |

## Fallback

Jika tidak ada cocok → tanya user, atau default ke `<default-target>`.

## Referensi

- `_meta/selection-algorithm.md`
- `_meta/taxonomy.md`
