---
id: coding.applications.web-apps.multi-file-project.meta-framework
title: "Web dengan Meta-Framework"
type: blueprint
domain: Coding
---

# Web dengan Meta-Framework

## Kapan Pakai

- Butuh SSR/SSG, SEO, dan fullstack dalam satu project.
- E-commerce, blog, portal konten, SaaS.

Jangan pakai bila: Widget kecil atau SPA internal sederhana.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| React | Next.js |
| Vue | Nuxt |
| Svelte | SvelteKit |
| Konten | Astro |

## Struktur Folder

```text
app/            # atau src/routes
  (halaman, layout, endpoint)
components/
server/         # data dan logic khusus server
public/
tests/
```

## Langkah Build

1. Tentukan mode render per halaman: static, SSR, atau client.
2. Scaffold dan pisahkan kode server.
3. Implementasi data fetching dan cache.
4. Tambah metadata, sitemap, auth.
5. Preview deploy lalu produksi.

## Checklist Rilis

- [ ] Secret hanya di server.
- [ ] Aturan cache tidak membocorkan data antar pengguna.
- [ ] Core Web Vitals diperiksa.
- [ ] Halaman 404 dan error tersedia.

## Blueprint Detail

- [Next.js](Next.js.md)
- [Nuxt](Nuxt.md)
- [SvelteKit](SvelteKit.md)
- [Astro](Astro.md)
