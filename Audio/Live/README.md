---
id: audio.live.readme
title: "Suara Langsung (Live)"
type: reference
domain: Audio
---

# Suara Langsung (Live)

Panduan merancang asisten suara atau percakapan waktu nyata.

## Kapan Dipakai

- Layanan tanya jawab lewat suara
- Latihan percakapan bahasa
- Pendamping saat tangan sibuk

## Alur Kerja

1. Tentukan tugas sempit dan kapan dialihkan ke manusia
2. Pilih arsitektur: suara ke suara atau STT, model, TTS
3. Atur deteksi giliran bicara dan interupsi
4. Uji di lingkungan bising dan beragam logat
5. Pantau latensi dan galat

## Contoh Prompt

```text
Kamu asisten suara klinik. Jawab singkat, satu pertanyaan per giliran, ulangi tanggal janji, dan alihkan ke petugas untuk keluhan medis.
```

```text
Buat 15 skenario uji percakapan, termasuk interupsi, derau, dan permintaan di luar cakupan.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- OpenAI Realtime API: percakapan suara latensi rendah
- Gemini Live API: interaksi suara dan video waktu nyata
- LiveKit Agents dan Pipecat: kerangka sumber terbuka untuk agen suara

## Checklist Kualitas

- [ ] Jeda respons terasa wajar
- [ ] Bisa disela pengguna
- [ ] Konfirmasi untuk data penting
- [ ] Ada jalur ke manusia

## Etika dan Persetujuan

- Sampaikan sejak awal bahwa lawan bicara adalah AI
- Minta persetujuan bila percakapan direkam
- Jangan menyimpan data suara lebih lama dari perlu

## Daftar Panduan

- [Realtime Voice Chat](Realtime-Voice-Chat.md): Percakapan suara dua arah dengan AI
