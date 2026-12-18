---
id: coding.tech-stack.infrastructure.server-and-hosting.options
title: "Server-and-Hosting Options Catalog"
type: options-catalog
domain: Coding
layer: infrastructure
selection_rules: Coding/Tech-Stack/Infrastructure/SELECTION-RULES.md
version: 0.1.0
---

# Server-and-Hosting — Options Catalog

Tempat menjalankan aplikasi.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Infrastructure/SELECTION-RULES.md`, misalnya:

- Memilih hosting untuk static site, API, atau full-stack app

## Pilihan

### 1. VPS

- **Kapan pilih:** Kontrol penuh dengan biaya terprediksi
- **Kelebihan:** Fleksibel, portable
- **Kekurangan:** Patch, backup, monitoring sendiri
- **Use case:** Monolith, side project
- **Referensi:** <https://www.hetzner.com>

### 2. Hyperscaler (AWS/GCP/Azure)

- **Kapan pilih:** Butuh layanan lengkap dan compliance
- **Kelebihan:** Skala dan region luas
- **Kekurangan:** Kompleks; biaya bisa melonjak
- **Use case:** Enterprise
- **Referensi:** <https://aws.amazon.com>

### 3. Vercel

- **Kapan pilih:** Frontend dan Next.js
- **Kelebihan:** Preview deploy, CDN
- **Kekurangan:** Batas function; lock-in fitur tertentu
- **Use case:** Web marketing, SaaS frontend
- **Referensi:** <https://vercel.com>

### 4. Cloudflare Workers

- **Kapan pilih:** Edge compute dan static assets
- **Kelebihan:** Cold start rendah, global
- **Kekurangan:** Runtime bukan Node penuh
- **Use case:** API ringan, middleware
- **Referensi:** <https://developers.cloudflare.com/workers/>

### 5. PaaS (Render, Railway, Fly.io)

- **Kapan pilih:** Deploy cepat tanpa kelola server
- **Kelebihan:** Git push deploy, database add-on
- **Kekurangan:** Kontrol terbatas
- **Use case:** MVP, API kecil-menengah
- **Referensi:** <https://render.com>

### 6. Coolify

- **Kapan pilih:** PaaS self-host di server sendiri
- **Kelebihan:** Open source, UI deploy
- **Kekurangan:** Tetap harus merawat server
- **Use case:** Banyak app kecil di satu VPS
- **Referensi:** <https://coolify.io>

## Perbandingan

| Kriteria | VPS | Hyperscaler (AWS/GCP/Azure) | Vercel | Cloudflare Workers | PaaS (Render, Railway, Fly.io) | Coolify |
|---|---|---|---|---|---|---|
| Ops | Tinggi | Sedang-tinggi | Rendah | Rendah | Rendah | Sedang |
| Portabilitas | Tinggi | Sedang | Sedang | Rendah-sedang | Sedang | Tinggi |
| Cocok | Umum | Enterprise | Frontend | Edge | MVP | Self-host |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **PaaS atau Vercel untuk MVP; VPS + Coolify jika ingin kontrol**, alasan: mulai dengan ops terendah.

## Catatan Status (per Desember 2026)

- Heroku masuk mode sustaining engineering (2026); jangan jadikan pilihan pertama untuk project baru.
- Region penting untuk latency dan data residency (mis. Jakarta/Singapore).
