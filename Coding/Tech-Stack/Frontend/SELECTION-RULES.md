---
id: coding.tech-stack.frontend.selection
title: "Frontend Selection Rules"
type: selection-rules
domain: Coding
---

# Frontend — Selection Rules

## Tujuan

Mengarahkan task Frontend ke katalog yang tepat. UI web: build, state, data fetching, styling, component, dan desain.

## Trigger → Target

| Trigger | Target |
|---|---|
| build, bundler, dev server, HMR, Vite, webpack | `Build-and-Bundlers/options-catalog.md` |
| global state, store, prop drilling | `State-and-Fetching/Client-State/options-catalog.md` |
| fetch API, cache data server, pagination, mutation | `State-and-Fetching/Server-State-Fetching/options-catalog.md` |
| CSS, styling, theme, responsive | `Styling-and-Components/Styling/options-catalog.md` |
| component UI, dialog, table, design system di kode | `Styling-and-Components/Component-Libraries/options-catalog.md` |
| mockup, wireframe, prototype, handoff | `UI-UX-Design/Design-Tools/options-catalog.md` |
| design token, accessibility, WCAG, dark mode | `UI-UX-Design/Design-Tokens-UX/options-catalog.md` |

## Aturan Routing

1. Cocokkan semua trigger; task bisa menuju lebih dari satu target.
2. Ikuti stack yang sudah ada di project sebelum menyarankan yang baru.
3. Constraint eksplisit dari user (lisensi, self-host, bahasa, budget) mengalahkan Rekomendasi Default.

## Fallback

Jika tidak ada yang cocok atau task ambigu → tanya user tujuan dan constraint. Jika tidak bisa bertanya, default ke `Styling-and-Components/Styling/options-catalog.md` dan sebutkan asumsi yang dipakai.

## Referensi

- `_meta/selection-algorithm.md`
- `_meta/taxonomy.md`
