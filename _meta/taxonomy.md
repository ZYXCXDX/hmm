---
id: meta.taxonomy
title: Repo Taxonomy
type: spec
domain: _meta
tags: [taxonomy, mapping, structure]
---

# Taxonomy — Domain → Layer → Category

## Sumbu 1 — Domain (modalitas)

| Domain | Fokus | Folder |
|---|---|---|
| Text | Modalitas bahasa | `Text/` |
| Coding | Konstruksi kode | `Coding/` |
| Image | Modalitas visual | `Image/` |
| Audio | Modalitas suara | `Audio/` |
| Video | Modalitas gerak | `Video/` |
| Data | Pemrosesan data & penalaran | `Data/` |

## Sumbu 2 — Layer Teknis (Coding/Tech-Stack)

| Layer | Folder |
|---|---|
| presentation | `Coding/Tech-Stack/Frontend/` |
| application-logic | `Coding/Tech-Stack/Backend/` |
| data | `Coding/Tech-Stack/Database/` |
| infrastructure | `Coding/Tech-Stack/Infrastructure/` |
| quality | `Coding/Tech-Stack/Quality/` |
| security | `Coding/Tech-Stack/Security/` |
| observability | `Coding/Tech-Stack/Observability/` |

## Sumbu 3 — Layer-Agnostic

| Folder | Peran |
|---|---|
| `Coding/General/` | Mikro-tugas lintas lapisan |
| `Coding/Languages/` | Referensi sintaks bahasa |
| `Coding/Frameworks/` | Referensi API framework |
| `Coding/Planning/` | Artefak perencanaan (PRD/PLAN/DESIGN/TASKS) |
| `Coding/Applications/` | Blueprint proyek end-to-end |
| `Coding/Tech-Stack/` | Katalog pemilihan komponen |

## Disambiguasi

| Pasangan | Perbedaan |
|---|---|
| Frameworks/React.md vs Tech-Stack/Frontend/.../options-catalog.md | Frameworks = referensi sintaks & API; Tech-Stack = katalog pemilihan |
| Applications/Web-Apps/ vs Tech-Stack/Frontend/ | Applications = blueprint proyek; Tech-Stack = komponen individual |
| Planning/PRD/NFR/Security.md vs Tech-Stack/Security/ | NFR = requirement; Tech-Stack = tool |

## Aturan Penempatan

1. Modalitas → domain modalitas
2. Konstruksi kode:
   - Bahasa → `Coding/Languages/`
   - Framework → `Coding/Frameworks/`
   - Mikro-tugas → `Coding/General/`
   - Perencanaan → `Coding/Planning/`
   - Katalog komponen → `Coding/Tech-Stack/<layer>/`
   - Blueprint app → `Coding/Applications/<jenis>/`
3. Concern repo → `_meta/`
