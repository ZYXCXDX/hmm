---
id: meta.orchestration.workflows.readme
title: Workflows — Index
type: readme
domain: _meta
---

# Workflows

| Workflow | Trigger | Estimasi |
|---|---|---|
| `new-project.md` | app baru dari nol | 20+ role |
| `new-feature.md` | tambah fitur | 8–12 role |
| `bug-fix.md` | perbaiki bug | 4–6 role |
| `security-audit.md` | audit keamanan | 5–8 role |

## Struktur

Setiap workflow berisi:
1. Trigger
2. Stages (id, role, status)
3. Gates
4. Artifacts
5. Failure path

## Machine-readable

`*.stages.yaml` untuk executor, `*.md` untuk dokumentasi manusia.
