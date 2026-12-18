---
id: coding.general.translation
title: "Translation"
type: reference
domain: Coding
related:
  - Coding/General/Testing.md
  - Coding/General/Refactoring.md
---

# Panduan Code Translation

Memindahkan kode antar bahasa atau framework.

## Input yang dibutuhkan
- Kode sumber beserta dependency.
- Bahasa/framework dan versi target.
- Test atau contoh input/output dari sistem lama.
- Apakah diinginkan 1:1 atau idiomatis.

## Langkah
1. Petakan fitur dan library sumber ke padanannya.
2. Tandai perbedaan semantik.
3. Buat golden test dari perilaku sistem lama.
4. Terjemahkan bertahap, mulai dari logika murni.
5. Jalankan test yang sama dan bandingkan output.
6. Rapikan menjadi idiomatis setelah perilaku cocok.

## Perbedaan semantik yang sering menjebak
- Integer overflow, pembagian, dan modulo bilangan negatif.
- Floating point vs decimal untuk uang.
- `null`/`undefined`/`None`/zero value.
- Exception vs error value.
- Index string: byte, UTF-16 code unit, atau code point.
- Timezone dan format tanggal.
- Model concurrency dan urutan iterasi map.

## Contoh prompt
```
Terjemahkan modul JavaScript ini ke Go. Buat idiomatis (error return,
bukan panic). Pertahankan format JSON keluaran. Sertakan tabel
pemetaan library, daftar perbedaan perilaku yang mungkin, dan
table-driven test dari contoh input/output terlampir.
```

## Checklist
- [ ] Output sama untuk golden test
- [ ] Error dan edge case setara
- [ ] Tidak ada library fiktif
- [ ] Gaya sesuai bahasa target
- [ ] Performa dan security ditinjau
- [ ] Lisensi kode sumber mengizinkan

## Kesalahan umum
- Menerjemahkan baris per baris sehingga tidak idiomatis.
- Menganggap library padanan berperilaku identik.
- Memindahkan sekaligus tanpa bisa membandingkan hasil.
