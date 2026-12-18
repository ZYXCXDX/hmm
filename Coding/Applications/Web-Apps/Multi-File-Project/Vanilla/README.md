---
id: coding.applications.web-apps.multi-file-project.vanilla
title: "Web Multi-File Vanilla"
type: blueprint
domain: Coding
---

# Web Multi-File Vanilla

## Kapan Pakai

- Situs kecil-menengah tanpa framework.
- Landing page, dokumentasi, latihan fundamental.

Jangan pakai bila: Banyak state dan komponen interaktif.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Markup | HTML semantik |
| Style | CSS dengan custom properties |
| Script | ES modules |
| Build | Tanpa build, atau Vite |

## Struktur Folder

```text
site/
  index.html
  pages/
  styles/   base.css  components.css
  scripts/  main.js   modules/
  assets/
```

## Langkah Build

1. Susun halaman dan HTML semantik.
2. Buat style dasar mobile-first.
3. Tambah interaksi per module.
4. Validasi HTML dan cek accessibility.
5. Deploy ke static hosting.

## Checklist Rilis

- [ ] Responsive mulai 360 px.
- [ ] Gambar terkompresi dengan alt.
- [ ] Meta title dan description ada.
- [ ] Tidak ada error console.

## Blueprint Detail

- [Vanilla JS Multi-File](Vanilla-JS.md)
- [Vanilla TypeScript Multi-File](Vanilla-TS.md)
