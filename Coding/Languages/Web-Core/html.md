---
id: coding.languages.web-core.html
title: "html"
type: reference
domain: Coding
related:
  - Coding/Languages/Web-Core/css.md
  - Coding/Languages/Web-Core/javascript.md
---

# HTML

## Kapan dipakai
Struktur dan semantik halaman web. Semantik yang benar memberi accessibility, SEO, dan perilaku bawaan secara gratis.

## Sintaks inti
```html
<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Daftar</title>
</head>
<body>
  <header><nav aria-label="Utama"><a href="/">Beranda</a></nav></header>
  <main>
    <h1>Daftar akun</h1>
    <form method="post" action="/register">
      <label for="email">Email</label>
      <input id="email" name="email" type="email" autocomplete="email" required>
      <button type="submit">Kirim</button>
    </form>
    <img src="foto.jpg" alt="Tim di kantor" width="800" height="450" loading="lazy">
    <button popovertarget="info">Info</button>
    <div id="info" popover>Keterangan tambahan</div>
  </main>
  <script type="module" src="app.js"></script>
</body>
</html>
```

## Idiom
- `button` untuk aksi, `a` untuk navigasi.
- Satu `main`; urutan heading logis.
- Elemen bawaan: `dialog`, `details`, `popover`.
- ARIA hanya jika elemen native tidak cukup.

## Pitfalls
- `div` dengan `onclick` sebagai tombol.
- Placeholder dipakai sebagai pengganti label.
- `img` tanpa `alt` (dekoratif: `alt=""`) atau tanpa dimensi (layout shift).
- `loading="lazy"` pada gambar utama di atas fold.
- Validasi hanya di client.
- `target="_blank"` ke situs tak tepercaya: sertakan `rel="noopener noreferrer"`.

## Tooling dan testing
- W3C validator, `html-validate`.
- Accessibility: axe, Lighthouse, uji keyboard dan screen reader.
