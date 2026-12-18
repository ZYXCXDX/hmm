---
id: coding.general.completion
title: "Completion"
type: reference
domain: Coding
related:
  - Coding/General/Generation.md
---

# Panduan Code Completion

Melengkapi kode yang sudah ada (fungsi, blok, atau bagian TODO) agar konsisten dengan sekitarnya.

## Input yang dibutuhkan
- Kode sebelum dan sesudah titik yang dilengkapi.
- Signature, tipe, dan interface yang dipakai.
- Contoh fungsi serupa di codebase.
- Perilaku yang diharapkan, termasuk edge case.
- Versi bahasa/library bila API-nya sensitif versi.

## Langkah
1. Baca konteks sekitar dan tiru konvensinya (naming, error handling).
2. Pastikan hanya memakai symbol yang benar-benar ada.
3. Isi hanya bagian yang diminta.
4. Tangani input kosong, `null`, dan error.
5. Jalankan type check, lint, dan test.

## Contoh prompt
```
Lengkapi body fungsi ini. Jangan ubah signature atau kode lain.
Gunakan Money dan RepoError yang sudah ada.
Jika amount <= 0 lempar ValueError.

def apply_discount(order: Order, percent: int) -> Money:
    """Diskon 0-100 persen, dibulatkan ke bawah."""
    # TODO
```

Untuk completion di IDE, komentar niat dan nama yang deskriptif membantu:
```ts
// Kelompokkan transaksi per bulan (YYYY-MM), urut terbaru dulu
function groupByMonth(txs: Transaction[]): [string, Transaction[]][] {
```

## Checklist
- [ ] Signature tidak berubah
- [ ] Tidak ada API atau import fiktif
- [ ] Konsisten dengan gaya sekitar
- [ ] Edge case sesuai spesifikasi
- [ ] Lolos compile/type check dan test
- [ ] Tidak ada placeholder tersisa

## Kesalahan umum
- Menerima suggestion panjang tanpa dibaca.
- Konteks tipe tidak disertakan sehingga model menebak.
- Menulis ulang file padahal hanya perlu satu blok.
