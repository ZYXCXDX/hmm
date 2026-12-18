---
id: coding.applications.web-apps.single-file-app.standalone.html
title: "Blueprint: Single-File HTML"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Web-Core/html.md
  - Coding/Languages/Web-Core/css.md
  - Coding/Languages/Web-Core/javascript.md
---

# Single-File HTML

Satu berkas .html berisi markup, style, dan script; langsung dibuka di browser tanpa build.

## Kapan Pakai (Use When)

- Prototype cepat, kalkulator, formulir, atau visualisasi kecil.
- Alat yang dibagikan sebagai satu berkas (email, flashdisk).
- Demo konsep sebelum memilih framework.

Jangan pakai bila: data sensitif, banyak halaman, atau butuh server/auth.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Markup | HTML semantik |
| Style | CSS inline di <style>, CSS variables |
| Logic | JavaScript modul inline (<script type=module>) |
| Data | localStorage / export-import JSON |

## Struktur Folder

```text
app.html
  <head>    meta viewport, <style>
  <body>    markup semantik
  <script>  state -> render() -> event handler
```

## Langkah Build (Build Steps)

1. Buat kerangka HTML5 dengan meta viewport.
2. Susun CSS responsive (flex/grid, variables).
3. Tulis state tunggal dan fungsi render().
4. Tambah simpan data dan tombol export bila perlu.
5. Uji lewat file:// dan satu server statis sederhana.

## Checklist Rilis (Release Checklist)

- [ ] Bekerja offline (tanpa CDN, atau dependensi di-inline).
- [ ] Input pengguna tidak masuk lewat innerHTML.
- [ ] Teruji di desktop dan HP.
- [ ] Ada nama dan versi di footer.
- [ ] Tanpa console error.

Catatan: Tidak ada toolchain; jika memakai CDN, kunci versi dan pertimbangkan atribut integrity (SRI).
