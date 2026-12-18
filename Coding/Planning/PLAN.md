---
id: coding.planning.plan
title: "PLAN"
type: doc
domain: Coding
---

# PLAN

Rencana eksekusi: apa yang dikerjakan, urutannya, dan risikonya. Salin ke project lalu isi.

## Ringkasan

- Project: `<nama>`
- Tujuan satu kalimat: `<masalah yang diselesaikan>`
- Dokumen acuan: [PRD](PRD/SELECTION-RULES.md), [DESIGN](DESIGN.md), [TASKS](TASKS.md)

## Milestone (CONTOH)

| Fase | Hasil | Selesai bila | Estimasi |
|---|---|---|---|
| 0 Discovery | PRD disetujui | Scope dan KPI jelas | 1 minggu |
| 1 Fondasi | Repo, CI, auth | Deploy staging otomatis | 1 minggu |
| 2 MVP | Alur utama | Acceptance criteria lulus | 3 minggu |
| 3 Rilis | Produksi | Checklist rilis lengkap | 1 minggu |

## Tim dan Tanggung Jawab

| Peran | Nama | Tanggung jawab |
|---|---|---|
| Product owner | `<nama>` | Prioritas dan keputusan scope |
| Developer | `<nama>` | Implementasi dan test |

## Risiko (CONTOH)

| Risiko | Dampak | Mitigasi | Owner |
|---|---|---|---|
| API pihak ketiga belum siap | Fase 2 mundur | Buat mock dari kontrak API | Developer |
| Scope bertambah | Jadwal mundur | Catat di backlog, evaluasi per fase | PO |

## Ritme Kerja

- Review progres mingguan, demo di akhir tiap fase.
- Keputusan penting dicatat: tanggal, pilihan, alasan.

## Definition of Done (Project)

- Requirement Must terpenuhi dan teruji.
- NFR terkait terverifikasi.
- Dokumentasi dan runbook tersedia.
