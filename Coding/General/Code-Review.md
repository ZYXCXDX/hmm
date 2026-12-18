---
id: coding.general.code-review
title: "Code-Review"
type: reference
domain: Coding
related:
  - Coding/General/Testing.md
  - Coding/General/Refactoring.md
---

# Panduan Code Review

## Input yang dibutuhkan
- Diff atau PR beserta deskripsi tujuan.
- Requirement/issue terkait.
- Bahasa, framework, dan konvensi tim.
- Konteks risiko: menyentuh auth, pembayaran, migrasi data, atau API publik?

## Langkah
1. Pahami tujuan perubahan sebelum membaca baris kode.
2. Cek correctness: edge case, error handling, concurrency, kompatibilitas.
3. Cek security: validasi input, authorization, injection, secret.
4. Cek performa yang relevan: N+1, loop mahal, alokasi besar.
5. Cek test: apakah gagal jika perubahan dibatalkan?
6. Cek keterbacaan dan desain; serahkan style ke formatter/linter.
7. Verifikasi temuan (baca pemanggil, jalankan test) sebelum melaporkan.

## Format temuan
- Severity: `blocker`, `major`, `minor`, `nit`.
- Lokasi `file:baris`.
- Masalah, skenario gagal konkret, dan saran perbaikan.

## Contoh prompt
```
Review diff berikut (Python, FastAPI). Tujuan: menambah endpoint refund.
Fokus pada correctness dan security; abaikan style yang ditangani ruff.
Untuk tiap temuan beri severity, file:baris, skenario input yang gagal,
dan saran fix. Jika ragu, tandai sebagai pertanyaan, jangan sebagai fakta.
<diff>
```

## Checklist
- [ ] Sesuai requirement, tanpa perubahan di luar scope
- [ ] Error path ditangani
- [ ] Authorization dicek, tidak ada secret
- [ ] Test ada dan relevan
- [ ] Migrasi bisa di-rollback
- [ ] Docs/changelog diperbarui bila perlu

## Kesalahan umum
- Hanya mengomentari style.
- Review PR terlalu besar sekaligus; minta dipecah.
- Komentar menyerang orang, bukan kode.
