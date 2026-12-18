---
id: coding.tech-stack.frontend.state-and-fetching.client-state.options
title: "Client-State Options Catalog"
type: options-catalog
domain: Coding
layer: presentation
selection_rules: Coding/Tech-Stack/Frontend/SELECTION-RULES.md
version: 0.1.0
---

# Client-State — Options Catalog

State milik UI/klien (bukan cache data server).

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Frontend/SELECTION-RULES.md`, misalnya:

- State dibagi banyak component
- Prop drilling mulai menyulitkan
- Ada flow UI kompleks (wizard, editor, cart)

## Pilihan

### 1. Built-in (useState/Context)

- **Kapan pilih:** State lokal atau jarang berubah
- **Kelebihan:** Tanpa dependency, mudah dipahami
- **Kekurangan:** Context memicu re-render luas jika value sering berubah
- **Use case:** Theme, locale, toggle, form kecil
- **Referensi:** <https://react.dev>

### 2. Zustand

- **Kapan pilih:** Global state React skala kecil-menengah
- **Kelebihan:** API kecil, tanpa provider, selector mencegah re-render
- **Kekurangan:** Struktur store harus didisiplinkan sendiri
- **Use case:** Cart, preferensi, state panel
- **Referensi:** <https://zustand.docs.pmnd.rs>

### 3. Redux Toolkit

- **Kapan pilih:** Aplikasi besar, banyak tim, butuh pola baku
- **Kelebihan:** DevTools kuat, alur update eksplisit
- **Kekurangan:** Boilerplate lebih banyak
- **Use case:** Aplikasi enterprise dengan state saling terkait
- **Referensi:** <https://redux-toolkit.js.org>

### 4. Jotai

- **Kapan pilih:** State granular berbasis atom
- **Kelebihan:** Re-render presisi, mudah composable
- **Kekurangan:** Alur data bisa tersebar di banyak atom
- **Use case:** Editor, canvas, spreadsheet-like UI
- **Referensi:** <https://jotai.org>

### 5. Pinia

- **Kapan pilih:** Project Vue
- **Kelebihan:** Store resmi Vue, TypeScript dan DevTools bagus
- **Kekurangan:** Khusus Vue
- **Use case:** Global state aplikasi Vue/Nuxt
- **Referensi:** <https://pinia.vuejs.org>

## Perbandingan

| Kriteria | Built-in (useState/Context) | Zustand | Redux Toolkit | Jotai | Pinia |
|---|---|---|---|---|---|
| Framework | React | React | React | React | Vue |
| Boilerplate | Sangat rendah | Rendah | Sedang | Rendah | Rendah |
| Skala cocok | Kecil | Kecil-menengah | Besar | Menengah | Semua |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Built-in dulu, lalu Zustand (React) atau Pinia (Vue)**, alasan: tambah library hanya saat state benar-benar global.

## Catatan Status (per Desember 2026)

- Data dari API masuk ke server-state library, jangan diduplikasi ke client store.
- Recoil sudah diarsipkan; jangan dipakai untuk project baru.
