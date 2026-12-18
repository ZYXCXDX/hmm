---
id: coding.planning.prd.selection
title: "PRD Selection Rules"
type: selection-rules
domain: Coding
---

# PRD — Selection Rules

Pilih dokumen sesuai pertanyaan yang sedang dijawab.

## Trigger → Target

| Trigger | Target |
|---|---|
| Masalah apa yang diselesaikan | [Overview](Problem-Statement/Overview.md) |
| Tujuan, metrik, KPI | [Goals-KPI](Goals-and-Users/Goals-KPI.md) |
| Siapa penggunanya | [Target-Users](Goals-and-Users/Target-Users.md) |
| Apa yang masuk atau tidak masuk | [Boundaries](Scope/Boundaries.md) |
| Cerita dari sudut pengguna | [Stories](User-Stories/Stories.md) |
| Asumsi, vendor, tim lain | [Dependencies](Assumptions-Dependencies/Dependencies.md) |
| Registrasi, login, session, role, dan permission | [User-Access](Functional-Requirements/User-Access.md) |
| Create, read, update, delete untuk entity utama | [Data-CRUD](Functional-Requirements/Data-CRUD.md) |
| Alur bisnis multi-langkah, status, dan aturan | [Business-Flows](Functional-Requirements/Business-Flows.md) |
| Pencarian, filter, sorting, dan struktur navigasi | [Search-Navigation](Functional-Requirements/Search-Navigation.md) |
| Notifikasi in-app, email, push, atau chat | [Notifications](Functional-Requirements/Notifications.md) |
| Koneksi ke layanan eksternal dan webhook | [Integrations](Functional-Requirements/Integrations.md) |
| Laporan, dashboard, dan export data | [Reports-Export](Functional-Requirements/Reports-Export.md) |
| Panel admin, moderasi konten, dan audit | [Admin-Moderation](Functional-Requirements/Admin-Moderation.md) |
| Kualitas: cepat, aman, andal | [NFR](NFR/README.md) |

## Aturan

1. Fitur (apa yang dilakukan sistem) masuk Functional-Requirements.
2. Kualitas (seberapa baik) masuk NFR.
3. Jangan menduplikasi; tautkan lewat ID.

## Fallback

Belum jelas masuk mana: mulai dari Overview, lalu catat sebagai pertanyaan terbuka di Boundaries.
