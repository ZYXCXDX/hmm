---
id: coding.general.debugging
title: "Debugging"
type: reference
domain: Coding
related:
  - Coding/General/Testing.md
---

# Panduan Debugging

## Input yang dibutuhkan
- Error message dan stack trace lengkap.
- Langkah reproduksi, input, expected vs actual.
- Environment: OS, versi runtime, dependency, config (tanpa secret).
- Kapan mulai terjadi dan perubahan terakhir.
- Log relevan.

## Langkah
1. Reproduksi secara konsisten.
2. Baca error dari penyebab paling dasar, bukan hanya baris terakhir.
3. Persempit: minimal reproducible example, `git bisect`.
4. Buat hipotesis, tentukan cara membuktikan atau membantahnya.
5. Amati dengan debugger, log, atau trace; ubah satu variabel setiap kali.
6. Perbaiki root cause, bukan gejala.
7. Tambahkan regression test yang gagal sebelum fix.
8. Cek pola bug serupa di tempat lain.

## Contoh prompt
```
Endpoint POST /orders kadang 500 saat beban tinggi (sekitar 1 dari 50).
Expected: 201. Stack trace: <paste>. Kode: <paste>.
Stack: Node, PostgreSQL. Mulai setelah perubahan connection pool.
Beri 3 hipotesis berurutan dari paling mungkin, dan cara memverifikasi
masing-masing sebelum mengusulkan fix.
```

## Teknik per kasus
- Intermittent: log dengan correlation ID, periksa race dan timeout.
- Hanya di production: bandingkan config, versi, dan data.
- Memory leak: bandingkan heap snapshot.
- Lambat: profiling (lihat Optimization).

## Checklist
- [ ] Bisa direproduksi
- [ ] Root cause bisa dijelaskan dan terbukti
- [ ] Fix diverifikasi pada skenario asli
- [ ] Regression test ditambahkan
- [ ] Log debug sementara dibersihkan

## Kesalahan umum
- Menebak dan mengubah banyak hal sekaligus.
- Menutup error dengan `try/catch` kosong atau retry buta.
- Menempel secret atau data pribadi ke tool eksternal.
