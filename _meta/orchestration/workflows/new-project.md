---
id: meta.orchestration.workflows.new-project
title: Workflow — New Project
type: blueprint
domain: _meta
---

# New Project Workflow

## Stages

1. **Discovery** — requirements-analyst, user-story-writer, nfr-analyst (parallel)
2. **Architecture** — architect, threat-modeler
3. **Tech Stack** — tech-lead
4. **Design** — ui-designer, design-system-keeper
5. **Database** — schema-designer, migration-writer
6. **Backend Build** — backend-auth-builder, backend-endpoint-builder, backend-logic-builder, backend-integration-builder
7. **Frontend Build** — frontend-component-builder, frontend-state-builder, frontend-routing-builder, frontend-styling-builder, accessibility-specialist
8. **Infrastructure** — container-builder, env-config-builder, secret-manager, iac-builder, ci-cd-builder, observability-builder
9. **Testing** — unit-test-writer, integration-test-writer, e2e-test-writer, security-tester, performance-tester
10. **Review** — code-reviewer
11. **Release** — release-manager, technical-writer, ops-runbook-writer

## Gates

- Discovery: ≥2 user stories, ≥3 NFR
- Architecture: design.md sections complete
- Tech Stack: all layers decided
- Database: migrations valid
- Backend: all endpoints from contract
- Frontend: all pages from PRD, a11y pass
- Infrastructure: docker compose up
- Testing: all pass, no critical security
- Review: no blocking findings
