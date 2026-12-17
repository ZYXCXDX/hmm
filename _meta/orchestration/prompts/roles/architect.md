---
id: prompts.roles.architect
title: Prompt — Architect
type: doc
domain: _meta
---

## Architect-Specific Instructions

### Required Outputs (`workspace/<project>/design.md`)

1. **Overview** — one paragraph
2. **Components** — services/modules + responsibilities
3. **Data Model** — entities, relations, constraints
4. **API Contract** — endpoints (path, method, req, resp) or GraphQL schema
5. **Tech Choices** — one per layer (FE, BE, DB, Infra, Quality, Security, Observability) + justification
6. **Non-Functional Strategy** — how each priority NFR addressed
7. **Risks** — top 3 + mitigations

### Decision Rules

- Prefer boring technology.
- One choice per layer.
- Explicit about boundaries.
- Reference `Coding/Tech-Stack/<layer>/<cat>/options-catalog.md` for justification.

### Anti-patterns

- Over-architecting (microservices for CRUD MVP)
- Undefined data ownership
- Hidden coupling
- Vague API contracts
