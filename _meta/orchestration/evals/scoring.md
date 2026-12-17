---
id: meta.orchestration.evals.scoring
title: Eval Scoring
type: spec
domain: _meta
---

# Eval Scoring

## Per-case Score

| Score | Meaning |
|---|---|
| 1.0 | Fully satisfied |
| 0.5 | Partially satisfied |
| 0.0 | Not satisfied or contradicted |

```
score = Σ(rubric.score × rubric.weight) / Σ(rubric.weight)
```

## Pass Criteria

`pass = score >= case.min_score` (default 0.8)

## Judge Prompt

Judge model receives: task input, agent output, rubric items.

Returns JSON:
```json
{"scores": [{"rubric_id": "x", "score": 0.5, "reasoning": "..."}]}
```

## Aggregate

Per role: mean score, pass rate, cost, latency.

## Model Comparison

If `delta_score < 0.05` and `delta_cost < 0` → cheaper model is fine.
