---
id: meta.changelog
title: Structure Changelog
type: spec
domain: _meta
---

# Structure Changelog

## v2 — Initial Scaffold

### Added
- `_meta/` (taxonomy, glossary, manifest, templates, cross-link-spec)
- `scripts/` (validate, generate, orchestrate, run_evals, lib/)
- `Coding/Planning/` (PRD, NFR flat, PLAN, DESIGN, TASKS)
- `Coding/Tech-Stack/{Quality,Security,Observability}/` — first-class disciplines
- `_meta/orchestration/` (40 roles, 3 tiers, models, routing, workflows, prompts, evals)
- CI validation workflow
- Frontmatter YAML + cross-link via frontmatter

### Structure Decisions
- Data_Agents → Data (konsistensi)
- Planning-and-Specs → Coding/Planning (semantik)
- Monitoring-and-Security → split: Observability + Security + Networking
- NFR folders → 13 flat files (max 2 levels)
