---
id: audio.stt.readme
title: "Suara ke Teks (STT)"
type: reference
domain: Audio
---

# Suara ke Teks (STT)

Panduan membuat transkrip dari rekaman atau percakapan.

## Kapan Dipakai

- Notulen rapat dan wawancara
- Takarir video
- Catatan suara menjadi teks

## Alur Kerja

1. Dapatkan persetujuan sebelum merekam
2. Rekam di tempat tenang dengan mikrofon dekat
3. Siapkan daftar nama dan istilah
4. Transkripsikan dengan penanda pembicara dan waktu
5. Koreksi sambil mendengarkan bagian meragukan

## Contoh Prompt

```text
Rapikan transkrip ini: buang kata pengisi, pertahankan makna, tandai [tidak jelas] bila ragu: [transkrip]
```

```text
Buat takarir dari transkrip bertanda waktu ini, maksimal dua baris per tampilan.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- Whisper: model terbuka yang bisa dijalankan lokal (beberapa model transkripsi di API OpenAI dijadwalkan diganti)
- Deepgram dan AssemblyAI: API transkripsi
- Azure AI Speech dan Google Cloud Speech-to-Text: layanan awan

## Checklist Kualitas

- [ ] Nama dan angka benar
- [ ] Pembicara tidak tertukar
- [ ] Waktu takarir sinkron
- [ ] Tidak ada kalimat karangan pada bagian hening

## Etika dan Persetujuan

- Beri tahu semua peserta bahwa percakapan direkam
- Simpan rekaman aman dan tetapkan masa hapus
- Samarkan data sensitif sebelum dibagikan

## Daftar Panduan

- [Audio Transcription](Audio-Transcription.md): Mengubah rekaman menjadi teks
- [Subtitles Generation](Subtitles-Generation.md): Subjudul dan takarir untuk video
