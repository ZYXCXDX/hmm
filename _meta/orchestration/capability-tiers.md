---
id: meta.orchestration.tiers
title: Capability Tiers
type: spec
domain: _meta
---

# Capability Tiers

## Tier A — Reasoning

Kapan: decision-making, security, arsitektur, review.

Kebutuhan: context ≥200k, cost rendah-sensitif, latency tinggi OK.

Role: orchestrator, architect, tech-lead, threat-modeler, security-tester, performance-tester, code-reviewer, debugger, query-optimizer, accessibility-specialist, nfr-analyst, design-system-keeper, reviewer-arbiter.

## Tier B — Balanced

Kapan: implementasi, tes, dokumentasi, UI.

Kebutuhan: context ≥100k, cost sedang.

Role: frontend-*, backend-*, schema-designer, migration-writer, container-builder, ci-cd-builder, unit-test-writer, integration-test-writer, e2e-test-writer, dependency-auditor, observability-builder, release-manager, technical-writer, ops-runbook-writer, ui-designer, requirements-analyst, user-story-writer, iac-builder, refactorer.

## Tier C — Mechanical

Kapan: tugas definitif, transformasi mekanis.

Kebutuhan: context ≥32k, harus murah & cepat.

Role: env-config-builder, secret-manager.

## Fallback

A→B→C→tolak. Jika turun tier, tambah prompt `"think step by step"`.
