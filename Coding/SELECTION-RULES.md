---
id: coding.selection
title: "Coding Selection Rules"
type: selection-rules
domain: Coding
---

# Coding — Selection Rules

Gabungkan maksimal yang perlu: satu dokumen tugas, lalu bahasa, lalu framework.

## Trigger → Target

| Trigger | Target |
|---|---|
| Menulis kode baru | [General/Generation](General/Generation.md) |
| Melengkapi kode | [General/Completion](General/Completion.md) |
| Error, bug, perilaku aneh | [General/Debugging](General/Debugging.md) |
| Review kode atau PR | [General/Code-Review](General/Code-Review.md) |
| Merapikan tanpa ubah perilaku | [General/Refactoring](General/Refactoring.md) |
| Kode lambat atau boros | [General/Optimization](General/Optimization.md) |
| Menulis test | [General/Testing](General/Testing.md) |
| Docstring dan komentar | [General/Docstrings](General/Docstrings.md) |
| Konversi antar bahasa | [General/Translation](General/Translation.md) |
| Menyebut bahasa atau ekstensi file | [Languages](Languages/README.md) |
| Menyebut framework atau library utama | [Frameworks](Frameworks/README.md) |
| Ide produk, requirement, PRD | [PRD rules](Planning/PRD/SELECTION-RULES.md) |
| Arsitektur, jadwal, pecahan task | [Planning](Planning/README.md) |
| Memilih database, auth, hosting, CI/CD, observability, security | [Tech-Stack rules](Tech-Stack/SELECTION-RULES.md) |
| "Buatkan aplikasi ..." | [Applications rules](Applications/SELECTION-RULES.md) |

## Urutan Prioritas

1. Project baru: Applications, lalu Planning, lalu Tech-Stack.
2. Kode yang sudah ada: General, lalu Languages dan Frameworks.
3. Konvensi repo pengguna mengalahkan panduan umum.

## Fallback

Tidak ada yang cocok: mulai dari [General/Generation](General/Generation.md) dan tanyakan satu hal yang paling menentukan.
