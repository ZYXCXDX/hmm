---
id: meta.agent-role-mapping
title: Agent Role Mapping
type: spec
domain: _meta
---

# Agent Role Mapping

Detail lengkap di `_meta/orchestration/`.

## Ringkasan

| Aspek | Lokasi |
|---|---|
| 40 peran | `_meta/orchestration/roles.yaml` |
| Tier kapabilitas | `_meta/orchestration/capability-tiers.md` |
| Model registry | `_meta/orchestration/models.yaml` |
| Routing | `_meta/orchestration/routing.yaml` |
| Handoff | `_meta/orchestration/handoff-protocol.md` |
| Workflow | `_meta/orchestration/workflows/` |
| State | `_meta/orchestration/runtime/` |
| Prompts | `_meta/orchestration/prompts/` |
| Evals | `_meta/orchestration/evals/` |

## Peta Layer → Role

| Layer | Roles |
|---|---|
| presentation | frontend-component-builder, frontend-state-builder, frontend-routing-builder, frontend-styling-builder, accessibility-specialist, ui-designer, design-system-keeper |
| application-logic | backend-endpoint-builder, backend-logic-builder, backend-auth-builder, backend-integration-builder |
| data | schema-designer, migration-writer, query-optimizer |
| infrastructure | container-builder, ci-cd-builder, iac-builder, env-config-builder, release-manager |
| quality | unit-test-writer, integration-test-writer, e2e-test-writer, security-tester, performance-tester |
| security | threat-modeler, secret-manager, dependency-auditor |
| observability | observability-builder |
| cross-layer | orchestrator, tech-lead, reviewer-arbiter, architect, code-reviewer, debugger, refactorer, technical-writer, ops-runbook-writer |
| planning | requirements-analyst, user-story-writer, nfr-analyst |
