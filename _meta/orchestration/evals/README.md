---
id: meta.orchestration.evals.readme
title: Evals — Index
type: readme
domain: _meta
---

# Evals

Test cases untuk mengukur kualitas output role AI agent.

## Struktur

```
evals/
├── README.md
├── scoring.md
├── cases/<role-id>.yaml
└── reports/                # GENERATED
```

## Usage

```bash
python scripts/run_evals.py --role architect
python scripts/run_evals.py --all
```

## Tujuan

- Regression — deteksi penurunan kualitas
- Comparison — bandingkan model
- Calibration — apakah tier A perlu A, atau B cukup
