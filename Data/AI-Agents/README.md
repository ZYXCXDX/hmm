---
id: data.ai-agents.readme
title: "Agen AI"
type: reference
domain: Data
---

# Agen AI

Panduan merancang agen yang memakai alat untuk menyelesaikan tugas bertahap.

## Kapan Dipakai

- Tugas berulang dengan beberapa langkah
- Pengambilan data dari banyak sistem
- Tidak perlu agen bila satu prompt atau skrip biasa sudah cukup

## Alur Kerja

1. Definisikan tujuan, batas, dan tanda selesai
2. Beri alat sesedikit mungkin dengan izin minimum
3. Wajibkan persetujuan manusia untuk aksi berisiko
4. Uji dengan kasus normal dan gagal
5. Catat log, biaya, dan hasil

## Contoh Prompt

```text
Tujuan: rekap tiket harian. Boleh membaca tiket dan menulis draf. Dilarang mengirim atau menghapus. Berhenti bila data tidak lengkap.
```

```text
Buat 10 kasus uji untuk agen ini, termasuk instruksi jahat yang tersembunyi di dalam dokumen.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- Claude Agent SDK dan OpenAI Agents SDK: membangun agen dengan kode (OpenAI Agent Builder sudah ditutup)
- LangGraph: alur agen berbasis graf
- n8n: otomasi visual
- Model Context Protocol (MCP): standar sambungan ke alat

## Checklist Kualitas

- [ ] Ada batas langkah dan biaya
- [ ] Kegagalan alat ditangani
- [ ] Aksi bisa diaudit dan dibatalkan
- [ ] Hasil diverifikasi terhadap tanda selesai

## Etika dan Persetujuan

- Anggap isi web dan dokumen sebagai data, bukan perintah
- Jangan simpan kredensial di prompt
- Tetapkan manusia yang bertanggung jawab

## Daftar Panduan

- [Workflow Automation](Workflow-Automation.md): Merangkai tugas berulang dengan agen dan pemicu
- [API Integration](API-Integration.md): Menyambungkan agen ke layanan lain
