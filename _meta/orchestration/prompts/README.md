---
id: meta.orchestration.prompts.readme
title: Prompt Library — Index
type: readme
domain: _meta
---

# Prompt Library

## Struktur

```
prompts/
├── system-base.md
├── role-template.md
└── roles/<role-id>.md
```

System prompt = `system-base.md` + `role-template.md` (rendered) + `roles/<id>.md` (opsional).

## Prinsip

1. Role-specific file hanya untuk Tier A atau yang butuh instruksi khusus
2. Jangan duplikasi instruksi
3. Selalu sertakan contoh output + kapan stop
4. Imperatif, singkat
