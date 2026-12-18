---
id: coding.applications.api-backend.database-providers.firebase-firestore
title: "Blueprint Firebase Firestore"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Database/Document-NoSQL/options-catalog.md
  - Coding/Tech-Stack/Backend/Authentication/Auth-Providers-and-SSO/options-catalog.md
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
---

# Blueprint Firebase Firestore

## Kapan Pakai

- Aplikasi mobile/web dengan sinkronisasi real-time dan dukungan offline.
- Data berbentuk dokumen dengan akses langsung dari klien lewat rules.

Jangan pakai bila: Butuh join kompleks, agregasi berat, atau transaksi relasional luas.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Database | Cloud Firestore (document/collection) |
| Akses | SDK klien dan Admin SDK |
| Aturan | Security Rules |
| Uji | Firebase Emulator Suite |

## Struktur Folder

```text
firebase/
  firestore.rules
  firestore.indexes.json
  functions/       # trigger, validasi sisi server
src/data/          # akses Firestore terpusat
firebase.json
```

## Langkah Build

1. Rancang koleksi berdasarkan pola baca, bukan normalisasi.
2. Tentukan denormalisasi dan batas ukuran dokumen.
3. Tulis Security Rules dan uji di emulator.
4. Definisikan indeks komposit yang dibutuhkan query.
5. Pantau jumlah read/write dan pasang batas anggaran.

## Checklist Rilis

- [ ] Rules tidak membuka akses terlalu luas.
- [ ] Indeks ter-deploy lewat CI.
- [ ] Query tidak memindai koleksi besar tanpa batas.

## Keamanan (Security)

- Mode uji (allow all) tidak boleh sampai produksi.
- Validasi data penting di Cloud Functions.
