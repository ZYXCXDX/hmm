---
id: coding.general.generation
title: "Generation"
type: reference
domain: Coding
related:
  - Coding/General/Testing.md
  - Coding/General/Completion.md
---

# Panduan Code Generation

Membuat fitur, modul, atau project baru dari spesifikasi.

## Input yang dibutuhkan
- Tujuan dan pengguna.
- Stack, versi, dan batasan dependency.
- Kontrak input/output (contoh data, schema, API).
- Non-functional requirement: security, performa, platform.
- Acceptance criteria.

## Langkah
1. Klarifikasi ambiguitas; tulis asumsi.
2. Minta rencana dan struktur file sebelum kode untuk tugas besar.
3. Bangun bertahap: skeleton yang bisa jalan, lalu fitur per fitur.
4. Sertakan error handling, validasi, dan test.
5. Jalankan: build, lint, test.
6. Review hasil; verifikasi dependency benar-benar ada dan terawat.

## Contoh prompt
```
Buat CLI Python untuk menggabungkan file CSV dalam satu folder.
Input: --dir, --out. Kolom harus sama; jika beda, exit code 2 dan
sebutkan nama filenya. Tanpa dependency di luar standard library.
Sertakan test pytest untuk folder kosong, header beda, dan kasus normal.
Jelaskan rencana dulu, lalu tulis kode.
```

## Checklist
- [ ] Semua acceptance criteria terpenuhi
- [ ] Bisa dijalankan dari clone bersih
- [ ] Tidak ada secret hardcoded
- [ ] Input divalidasi
- [ ] Test lulus
- [ ] Petunjuk menjalankan jelas
- [ ] Lisensi dependency sesuai

## Kesalahan umum
- Prompt terlalu umum ("buatkan aplikasi toko").
- Meminta semuanya dalam satu langkah.
- Package fiktif atau salah nama (risiko supply chain).
- API usang; cek dokumentasi terbaru untuk library yang cepat berubah.
