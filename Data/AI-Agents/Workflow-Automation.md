---
id: data.ai-agents.workflow-automation
title: "Otomasi Alur Kerja"
type: reference
domain: Data
---

# Otomasi Alur Kerja

Panduan merancang otomasi alur kerja yang memadukan pemicu, model AI, dan tindakan.

## Kapan Dipakai

- Tugas berulang seperti memilah email atau menyalin data
- Notifikasi dan laporan berkala
- Memproses berkas yang masuk
- Tindakan berisiko perlu persetujuan manusia

## Alur Kerja

1. Petakan alur manual dan titik keputusan
2. Tentukan pemicu, masukan, dan keluaran
3. Rakit alur dengan alat visual atau kode
4. Uji dengan data contoh dan kasus tepi
5. Pasang pemantauan, batas, dan pemberitahuan galat

## Contoh Prompt

```text
Rancang alur otomasi: saat ada email masuk berlabel faktur, ekstrak pemasok dan total, simpan ke spreadsheet, dan kirim ringkasan ke saya untuk disetujui.
```

```text
Tulis daftar kasus tepi dan galat yang mungkin terjadi pada alur ini serta cara menanganinya.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- n8n untuk otomasi visual
- LangGraph untuk alur agen berbasis graf
- Claude Agent SDK dan OpenAI Agents SDK untuk agen berbasis kode
- Model Context Protocol (MCP) sebagai standar sambungan ke alat

## Checklist Kualitas

- [ ] Pemicu dan hasil terdefinisi
- [ ] Galat dan percobaan ulang ditangani
- [ ] Ada langkah persetujuan manusia untuk tindakan penting
- [ ] Log tersimpan
- [ ] Batas biaya dan laju ditetapkan

## Etika dan Persetujuan

- Beri agen izin sesempit mungkin
- Jangan menaruh kata sandi atau kunci di dalam prompt
- Minta persetujuan manusia sebelum mengirim, membayar, atau menghapus
- Patuhi kebijakan data dan persetujuan pengguna
