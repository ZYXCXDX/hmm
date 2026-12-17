---
id: meta.orchestration.readme
title: Orchestration — Index
type: readme
domain: _meta
---

# Orchestration

## File

| File | Fungsi |
|---|---|
| `config.yaml` | Runtime config |
| `capability-tiers.md` | Tier A/B/C |
| `models.yaml` | Model registry |
| `roles.yaml` | 40 peran |
| `routing.yaml` | Task → workflow |
| `handoff-protocol.md` | Serah-terima |
| `workflows/` | Resep eksekusi |
| `schemas/` | JSON schemas |
| `runtime/` | State task |
| `prompts/` | Prompt library |
| `evals/` | Test cases |

## Alur

```
User request → orchestrator → workflow → roles → handoff → artifacts
```

## Aturan Emas

1. Satu task = satu file state
2. Setiap role deklarasi read/write/tier/handoff_to
3. Tidak boleh menulis ke folder terlarang
4. Generated artifacts jangan ditulis agent
5. Handoff via artifact, bukan percakapan
