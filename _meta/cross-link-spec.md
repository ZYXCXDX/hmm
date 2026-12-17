---
id: meta.cross-link-spec
title: Cross-Link & Frontmatter Spec
type: spec
domain: _meta
---

# Cross-Link & Frontmatter Spec

## Frontmatter Wajib

Setiap `.md` (kecuali root README & START-HERE):

```yaml
---
id: coding.frameworks.react
title: React Framework Reference
type: reference
domain: Coding
---
```

## Schema

| Key | Wajib | Tipe |
|---|---|---|
| id | ✅ | string dot-separated |
| title | ✅ | string |
| type | ✅ | enum |
| domain | ✅ | enum |
| layer | ❌ | enum |
| tags | ❌ | list[string] |
| related | ❌ | list[path] |
| selection_rules | ❌ | path (untuk options-catalog) |
| status | ❌ | draft \| stable \| deprecated |
| version | ❌ | semver |

## Type Enum

`doc`, `options-catalog`, `selection-rules`, `readme`, `template`, `spec`, `index`, `reference`, `blueprint`, `requirement`

## Domain Enum

`Text`, `Coding`, `Image`, `Audio`, `Video`, `Data`, `_meta`

## Aturan `related`

- Hanya di frontmatter — bukan inline body
- Path relatif terhadap root repo
- Semua related wajib ada (divalidasi CI)

Contoh valid:
```yaml
related:
  - Coding/Frameworks/Frontend-Web/React.md
  - Coding/Tech-Stack/Frontend/State-and-Fetching/Client-State/options-catalog.md
```
