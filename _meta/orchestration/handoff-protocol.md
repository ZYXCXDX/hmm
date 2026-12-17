---
id: meta.orchestration.handoff
title: Handoff Protocol
type: spec
domain: _meta
---

# Handoff Protocol

## Prinsip

1. Handoff via artifact, bukan percakapan
2. Setiap handoff dideklarasi di role (`handoff_to`)
3. State handoff di `_meta/orchestration/runtime/tasks/<task-id>.yaml`
4. Tidak ada akses implisit — agent hanya boleh read yang dideklarasi

## Artifact Types

| Tipe | Lokasi | Producer | Consumer |
|---|---|---|---|
| prd | workspace/<project>/prd/** | requirements-analyst | architect |
| design | workspace/<project>/design.md | architect | all builders |
| schema | workspace/<project>/db/schema/** | schema-designer | migration-writer |
| code | workspace/<project>/src/** | *-builder | test-writer, reviewer |
| test | workspace/<project>/tests/** | *-test-writer | release-manager |
| infra | workspace/<project>/infra/** | *-builder | release-manager |

## State File

Format: `_meta/orchestration/runtime/tasks/<task-id>.yaml`

Lihat `handoff.schema.json` untuk format lengkap.

## Aturan

### Selesai

1. Tulis semua artifact sesuai `write` path
2. Update state: status=done, artifacts_written, handoff_to
3. Orchestrator validasi artifact
4. Spawn role berikutnya

### Gagal

1. Tulis status=failed + error
2. Orchestrator: retry / delegate / escalate / ask_user

### Batasan

- No implicit reads
- No writes outside declared
- No cross-agent direct messaging
- No modification of generated artifacts
