---
id: coding.planning.tasks
title: "TASKS"
type: doc
domain: Coding
---

# TASKS

Pecahan pekerjaan yang bisa dieksekusi. Satu task idealnya selesai maksimal 1-2 hari.

## Status

`[ ]` belum, `[~]` berjalan, `[x]` selesai, `[!]` terblokir (tulis penyebabnya).

## Backlog (CONTOH)

### Fase 1 - Fondasi

- [ ] T-001 Setup repo, lint, dan format
- [ ] T-002 Pipeline CI: build dan test
- [ ] T-003 Skema database dan migrasi awal (depends: T-001)

### Fase 2 - MVP

- [ ] T-010 Registrasi dan login (ref: FR-UA-001)
- [ ] T-011 CRUD produk (ref: FR-CRUD-001)
- [ ] T-012 Alur status pesanan (ref: FR-BF-001)

### Fase 3 - Rilis

- [ ] T-020 Load test dan security scan
- [ ] T-021 Uji restore backup
- [ ] T-022 Runbook dan rencana rollback

## Template Task

```text
ID: T-<nomor>
Judul: <kata kerja + objek>
Ref: <FR/NFR/US>
Depends: <task lain>
Acceptance:
  - <hasil yang bisa dicek>
Owner: <nama>
```

## Definition of Done (Task)

- Acceptance criteria terpenuhi.
- Test ditambah dan CI hijau.
- Sudah di-review dan dokumentasi diperbarui.
