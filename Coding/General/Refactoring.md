---
id: coding.general.refactoring
title: "Refactoring"
type: reference
domain: Coding
related:
  - Coding/General/Testing.md
  - Coding/General/Code-Review.md
---

# Panduan Refactoring

Mengubah struktur kode tanpa mengubah perilaku.

## Input yang dibutuhkan
- Kode target dan alasan (duplikasi, sulit diuji, sulit diubah).
- Test yang ada.
- Batasan: API publik, format data, deadline.

## Langkah
1. Pastikan ada test; jika belum, tulis characterization test.
2. Tentukan target desain dan scope.
3. Lakukan langkah kecil: rename, extract function, inline, pindah modul.
4. Jalankan test dan commit tiap langkah.
5. Pisahkan commit refactor dari perubahan fitur dan bug fix.
6. Untuk perubahan besar pakai strangler pattern atau expand-contract.

## Contoh
```js
// Sebelum
function fee(u) {
  if (u) { if (u.active) { if (u.plan === "pro") return 0; else return 5; } }
  return null;
}

// Sesudah: guard clause, perilaku sama
function fee(u) {
  if (!u?.active) return null;
  return u.plan === "pro" ? 0 : 5;
}
```

## Contoh prompt
```
Refactor fungsi berikut agar lebih mudah diuji dengan memisahkan I/O
dari logika. Perilaku, signature publik, dan pesan error harus sama.
Tunjukkan langkah bertahap dan test yang perlu ada sebelum mulai.
Jika menemukan bug, laporkan terpisah, jangan diperbaiki diam-diam.
```

## Checklist
- [ ] Test lulus sebelum dan sesudah
- [ ] Perilaku tidak berubah
- [ ] Tidak ada perubahan di luar scope
- [ ] Pemanggil diperbarui
- [ ] Kode mati dihapus

## Kesalahan umum
- Big-bang rewrite.
- Abstraksi untuk kebutuhan yang belum ada.
- Mencampur reformat massal dengan perubahan logika.
