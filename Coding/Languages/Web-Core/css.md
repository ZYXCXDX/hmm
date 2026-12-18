---
id: coding.languages.web-core.css
title: "css"
type: reference
domain: Coding
related:
  - Coding/Languages/Web-Core/html.md
---

# CSS

## Kapan dipakai
Styling dan layout web. Gunakan CSS modern dulu sebelum menambah library atau JavaScript.

## Sintaks inti
```css
@layer reset, base, components;

:root { --space: 1rem; --accent: oklch(55% 0.18 255); color-scheme: light dark; }

*, *::before, *::after { box-sizing: border-box; }

.grid {
  display: grid;
  gap: var(--space);
  grid-template-columns: repeat(auto-fit, minmax(min(16rem, 100%), 1fr));
}

.toolbar { display: flex; flex-wrap: wrap; justify-content: space-between; }

.card {
  container-type: inline-size;
  & h2 { font-size: clamp(1.1rem, 1rem + 1vw, 1.6rem); }
  &:has(img) { padding: 0; }
}

@container (width > 30rem) { .card-body { display: flex; } }

@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
```

## Idiom
- Flexbox untuk satu dimensi, Grid untuk dua dimensi.
- Mobile-first; unit relatif (`rem`, `%`, `ch`, `dvh`).
- Custom properties untuk design token; logical properties (`margin-inline`).
- Specificity rendah: class selector, `:where()`, `@layer`.

## Pitfalls
- Perang `!important` dan selector ID.
- `z-index` gagal karena stacking context.
- Flex item meluap: tambahkan `min-width: 0`.
- Menghapus outline tanpa pengganti `:focus-visible`.
- Animasi `width`/`top` memicu layout; pakai `transform`/`opacity`.
- Cek dukungan browser untuk fitur baru (MDN, Baseline).

## Tooling dan testing
- Lint: Stylelint; format: Prettier.
- DevTools: inspector Grid/Flex, Lighthouse.
- Visual regression: Playwright `toHaveScreenshot()`.
- Opsi ekosistem: CSS Modules, Tailwind CSS, Sass.
