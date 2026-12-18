---
id: coding.applications.web-apps.single-file-app.component-based
title: "Single-File Component App"
type: blueprint
domain: Coding
---

# Single-File Component App

## Kapan Pakai

- Prototype atau artifact satu file dengan komponen dan state.
- Demo yang mudah dibagikan.

Jangan pakai bila: Project akan tumbuh besar atau dikerjakan banyak orang.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Komponen | React (.jsx/.tsx), Vue SFC, atau Svelte |
| Runtime | Host artifact atau template Vite |
| State | State lokal bawaan framework |

## Struktur Folder

```text
App.tsx  (urutan isi)
  1. imports
  2. konstanta dan data contoh
  3. komponen kecil
  4. komponen App
  5. export default
```

## Langkah Build

1. Tulis satu tujuan utama aplikasi.
2. Buat data contoh dan state.
3. Pecah UI menjadi komponen dalam file.
4. Tambah validasi dan empty state.
5. Pindah ke multi-file bila sulit dibaca.

## Checklist Rilis

- [ ] Jalan di runtime target tanpa dependensi tambahan.
- [ ] Tidak ada secret.
- [ ] Keyboard dan label form berfungsi.
- [ ] Nasib data saat reload jelas bagi pengguna.

## Blueprint Detail

- [Single-File JSX](jsx.md)
- [Single-File TSX](tsx.md)
- [Single-File Vue (SFC)](vue.md)
- [Single-File Svelte](svelte.md)
