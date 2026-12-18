---
id: coding.applications.selection
title: "Applications Selection Rules"
type: selection-rules
domain: Coding
---

# Applications — Selection Rules

## Trigger → Target

| Trigger | Target |
|---|---|
| Struktur backend, modul, kontrak API | [API-Backend/Architecture](API-Backend/Architecture/README.md) |
| Login, role, token, OAuth | [API-Backend/Authentication](API-Backend/Authentication/README.md) |
| Pilih database atau BaaS | [API-Backend/Database-Providers](API-Backend/Database-Providers/README.md) |
| Script, cron, bot, workflow | [Automation](Automation/README.md) |
| Analisis data, ML, LLM, RAG | [Data-AI](Data-AI/README.md) |
| Desktop untuk banyak OS | [Desktop-Apps/Cross-Platform](Desktop-Apps/Cross-Platform/README.md) |
| Desktop satu OS, integrasi dalam | [Desktop-Apps/Native](Desktop-Apps/Native/README.md) |
| Web app yang bisa di-install, PWA | [Desktop-Apps/Web-Based](Desktop-Apps/Web-Based/README.md) |
| Game ringan di browser | [Game-Dev/Browser-Games](Game-Dev/Browser-Games/README.md) |
| Game dengan Godot/Unity/Unreal | [Game-Dev/Engine-Based](Game-Dev/Engine-Based/README.md) |
| Game dengan Pygame/SDL/raylib | [Game-Dev/Library-Based](Game-Dev/Library-Based/README.md) |
| Android + iOS satu codebase | [Mobile-Apps/Cross-Platform](Mobile-Apps/Cross-Platform/README.md) |
| Bungkus web app jadi mobile | [Mobile-Apps/Hybrid-Web](Mobile-Apps/Hybrid-Web/README.md) |
| Kotlin/Swift native | [Mobile-Apps/Native](Mobile-Apps/Native/README.md) |
| Command line tool | [Tools-CLI](Tools-CLI/README.md) |
| Situs tanpa framework | [Web-Apps/Multi-File-Project/Vanilla](Web-Apps/Multi-File-Project/Vanilla/README.md) |
| SPA, dashboard | [Web-Apps/Multi-File-Project/Framework-Based](Web-Apps/Multi-File-Project/Framework-Based/README.md) |
| SSR, SEO, fullstack web | [Web-Apps/Multi-File-Project/Meta-Framework](Web-Apps/Multi-File-Project/Meta-Framework/README.md) |
| Prototype komponen satu file | [Web-Apps/Single-File-App/Component-Based](Web-Apps/Single-File-App/Component-Based/README.md) |
| Satu file HTML | [Web-Apps/Single-File-App/Standalone](Web-Apps/Single-File-App/Standalone/README.md) |

## Aturan

1. Tentukan platform pengguna dulu, baru framework.
2. Pilih opsi paling sederhana yang memenuhi kebutuhan.
3. Project gabungan boleh memakai beberapa blueprint (mis. web + API + Authentication).

## Fallback

Jenis belum jelas: lengkapi [Overview](../Planning/PRD/Problem-Statement/Overview.md), lalu default ke web app.
