---
id: data.ai-agents.api-integration
title: "Integrasi API"
type: reference
domain: Data
---

# Integrasi API

Panduan menyambungkan agen AI dan aplikasi ke API layanan lain dengan aman.

## Kapan Dipakai

- Mengambil atau mengirim data ke layanan lain
- Memberi agen akses ke alat dan basis data
- Membangun fitur AI di aplikasi sendiri
- Perlu desain otorisasi yang cermat

## Alur Kerja

1. Baca dokumentasi API resmi dan batas pemakaian
2. Tentukan metode otentikasi dan lingkup izin
3. Bangun panggilan kecil lalu uji pada lingkungan percobaan
4. Tangani galat, batas laju, dan percobaan ulang
5. Catat penggunaan dan pantau perubahan versi API

## Contoh Prompt

```text
Tulis fungsi yang memanggil API ini, menangani kode galat umum, dan mencoba ulang dengan jeda bertambah: [dokumentasi]
```

```text
Rancang definisi alat untuk agen yang hanya boleh membaca data pesanan, bukan mengubahnya.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- Model Context Protocol (MCP) untuk sambungan standar ke alat
- Claude Agent SDK dan OpenAI Agents SDK untuk panggilan alat
- n8n untuk menyambung layanan tanpa banyak kode
- Alat uji API untuk memeriksa permintaan dan jawaban

## Checklist Kualitas

- [ ] Kunci disimpan di tempat aman
- [ ] Izin sesempit mungkin
- [ ] Galat dan batas laju ditangani
- [ ] Data sensitif tidak tercatat di log
- [ ] Dokumentasi terbaru dirujuk

## Etika dan Persetujuan

- Jangan menaruh kunci API di kode publik
- Patuhi syarat layanan penyedia API
- Lindungi data pengguna yang melewati integrasi
- Cabut akses yang tidak lagi dipakai
