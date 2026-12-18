---
id: coding.tech-stack.infrastructure.selection
title: "Infrastructure Selection Rules"
type: selection-rules
domain: Coding
---

# Infrastructure — Selection Rules

## Tujuan

Mengarahkan task Infrastructure ke katalog yang tepat. Menjalankan dan mengirim aplikasi: container, CI/CD, network, hosting.

## Trigger → Target

| Trigger | Target |
|---|---|
| Docker, container, Kubernetes, scaling | `Containers-and-Orchestration/options-catalog.md` |
| pipeline, deploy, GitOps, Terraform, IaC | `DevOps-and-CICD/options-catalog.md` |
| domain, TLS, reverse proxy, load balancer, CDN, VPN | `Networking/options-catalog.md` |
| hosting, VPS, serverless, PaaS, region | `Server-and-Hosting/options-catalog.md` |

## Aturan Routing

1. Cocokkan semua trigger; task bisa menuju lebih dari satu target.
2. Ikuti stack yang sudah ada di project sebelum menyarankan yang baru.
3. Constraint eksplisit dari user (lisensi, self-host, bahasa, budget) mengalahkan Rekomendasi Default.

## Fallback

Jika tidak ada yang cocok atau task ambigu → tanya user tujuan dan constraint. Jika tidak bisa bertanya, default ke `Server-and-Hosting/options-catalog.md` dan sebutkan asumsi yang dipakai.

## Referensi

- `_meta/selection-algorithm.md`
- `_meta/taxonomy.md`
