---
id: coding.applications.api-backend.architecture.rest
title: "Blueprint REST API"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/API-Architecture/options-catalog.md
  - Coding/Frameworks/Backend-API/FastAPI.md
  - Coding/Frameworks/Backend-API/NestJS.md
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
---

# Blueprint REST API

## Kapan Pakai

- API CRUD berbasis resource untuk web, mobile, atau integrasi pihak ketiga.
- Butuh caching HTTP, tooling luas, dan kontrak yang mudah dipahami tim.

Jangan pakai bila: Klien butuh query fleksibel lintas banyak entitas dalam satu request (pertimbangkan GraphQL) atau komunikasi dua arah real-time.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Spesifikasi | OpenAPI sebagai sumber kebenaran kontrak |
| Framework | FastAPI, NestJS, Express, atau Spring Boot |
| Validasi | Skema request/response (Pydantic, Zod, class-validator) |
| Dokumentasi | Swagger UI atau Redoc dari OpenAPI |

## Struktur Folder

```text
api/
  openapi.yaml
  src/
    routes/        # URL, method, status code
    controllers/   # mapping HTTP ke service
    services/      # business logic
    schemas/       # validasi + serialisasi
    middleware/    # auth, rate limit, error handler
```

## Langkah Build

1. Daftarkan resource (kata benda jamak) dan relasinya; hindari verba di URL.
2. Tulis OpenAPI dulu, generate stub atau validator dari kontrak.
3. Tetapkan konvensi: status code, format error, pagination (cursor/offset), filter, dan idempotency key untuk POST sensitif.
4. Implementasi satu resource penuh sebagai pola referensi.
5. Tambah versioning strategy (prefix /v1 atau header) dan kebijakan deprecation.

## Checklist Rilis

- [ ] Kontrak OpenAPI sinkron dengan kode.
- [ ] Pagination dan rate limit aktif di endpoint daftar.
- [ ] Error format konsisten dan tidak membocorkan stack trace.

## Keamanan (Security)

- Autentikasi pada setiap endpoint non-publik; otorisasi dicek per resource (cegah BOLA/IDOR).
- Batasi ukuran body, set CORS ketat, aktifkan HTTPS dan header keamanan.
