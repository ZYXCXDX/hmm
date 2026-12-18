---
id: coding.planning.prd.nfr.privacy
title: "Privacy"
type: requirement
domain: Coding
related:
  - Coding/Tech-Stack/Security/Compliance/options-catalog.md
  - Coding/Planning/PRD/NFR/Compliance.md
---

# Privacy

Mengatur data pribadi: dikumpulkan seperlunya, dipakai sesuai tujuan, bisa dihapus.

## Pertanyaan Penggali

- Data pribadi apa saja yang disimpan dan untuk apa?
- Siapa yang boleh mengaksesnya?
- Kapan data dihapus?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Data minimization | Tiap field punya tujuan tertulis | Data inventory |
| Permintaan hapus | Selesai maks. 14 hari | Tiket permintaan |
| Akses data sensitif | Tercatat di audit log | Audit log |

## Praktik yang Disarankan

- Buat data inventory dan klasifikasi.
- Mask atau anonymize data di non-produksi.
- Sediakan export dan delete untuk pemilik data.

## Verifikasi

- Uji alur hapus akun sampai ke backup dan log sesuai kebijakan.
- Review akses berkala.

## Hindari

- Menyalin database produksi ke laptop.
- Mengumpulkan data "siapa tahu berguna".

## Data-Privacy (PII, Retensi, Consent)

PII (Personally Identifiable Information / data pribadi) harus dikumpulkan seperlunya (data minimization), dipakai sesuai tujuan, punya masa retensi, dan berdasarkan consent (persetujuan) atau dasar hukum lain. Pengguna perlu bisa mengakses, mengoreksi, dan menghapus datanya. Cocokkan dengan regulasi yang berlaku, mis. UU PDP (UU No. 27 Tahun 2022) di Indonesia atau GDPR bila melayani pengguna Eropa; verifikasi dengan penasihat hukum.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PRIVACY-DATA-001: Hanya field PII yang dibutuhkan tujuan yang dikumpulkan; inventaris PII ada (contoh).
NFR-PRIVACY-DATA-002: Data akun dihapus atau dianonimkan 30 hari setelah permintaan penghapusan (contoh).
NFR-PRIVACY-DATA-003: Log aplikasi dan retensi data transaksi maksimum 12 bulan kecuali ada kewajiban hukum (contoh).
NFR-PRIVACY-DATA-004: Consent dicatat (waktu, versi kebijakan) dan bisa dicabut semudah memberikannya (contoh).
```

Checklist:

- [ ] Inventaris PII dan tujuan pemakaiannya ada
- [ ] Masa retensi per jenis data ditetapkan dan dijalankan otomatis
- [ ] Consent dan pencabutannya tercatat
- [ ] Alur akses, koreksi, hapus data diuji
- [ ] PII dimasking di log dan lingkungan non-produksi

## Data-Privacy (PII, Retensi, Consent)

PII (Personally Identifiable Information / data pribadi) harus dikumpulkan seperlunya (data minimization), dipakai sesuai tujuan, punya masa retensi, dan berdasarkan consent (persetujuan) atau dasar hukum lain. Pengguna perlu bisa mengakses, mengoreksi, dan menghapus datanya. Cocokkan dengan regulasi yang berlaku, mis. UU PDP (UU No. 27 Tahun 2022) di Indonesia atau GDPR bila melayani pengguna Eropa; verifikasi dengan penasihat hukum.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PRIVACY-DATA-001: Hanya field PII yang dibutuhkan tujuan yang dikumpulkan; inventaris PII ada (contoh).
NFR-PRIVACY-DATA-002: Data akun dihapus atau dianonimkan 30 hari setelah permintaan penghapusan (contoh).
NFR-PRIVACY-DATA-003: Log aplikasi dan retensi data transaksi maksimum 12 bulan kecuali ada kewajiban hukum (contoh).
NFR-PRIVACY-DATA-004: Consent dicatat (waktu, versi kebijakan) dan bisa dicabut semudah memberikannya (contoh).
```

Checklist:

- [ ] Inventaris PII dan tujuan pemakaiannya ada
- [ ] Masa retensi per jenis data ditetapkan dan dijalankan otomatis
- [ ] Consent dan pencabutannya tercatat
- [ ] Alur akses, koreksi, hapus data diuji
- [ ] PII dimasking di log dan lingkungan non-produksi

## Data-Privacy (PII, Retensi, Consent)

PII (Personally Identifiable Information / data pribadi) harus dikumpulkan seperlunya (data minimization), dipakai sesuai tujuan, punya masa retensi, dan berdasarkan consent (persetujuan) atau dasar hukum lain. Pengguna perlu bisa mengakses, mengoreksi, dan menghapus datanya. Cocokkan dengan regulasi yang berlaku, mis. UU PDP (UU No. 27 Tahun 2022) di Indonesia atau GDPR bila melayani pengguna Eropa; verifikasi dengan penasihat hukum.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PRIVACY-DATA-001: Hanya field PII yang dibutuhkan tujuan yang dikumpulkan; inventaris PII ada (contoh).
NFR-PRIVACY-DATA-002: Data akun dihapus atau dianonimkan 30 hari setelah permintaan penghapusan (contoh).
NFR-PRIVACY-DATA-003: Log aplikasi dan retensi data transaksi maksimum 12 bulan kecuali ada kewajiban hukum (contoh).
NFR-PRIVACY-DATA-004: Consent dicatat (waktu, versi kebijakan) dan bisa dicabut semudah memberikannya (contoh).
```

Checklist:

- [ ] Inventaris PII dan tujuan pemakaiannya ada
- [ ] Masa retensi per jenis data ditetapkan dan dijalankan otomatis
- [ ] Consent dan pencabutannya tercatat
- [ ] Alur akses, koreksi, hapus data diuji
- [ ] PII dimasking di log dan lingkungan non-produksi

## Data-Privacy (PII, Retensi, Consent)

PII (Personally Identifiable Information / data pribadi) harus dikumpulkan seperlunya (data minimization), dipakai sesuai tujuan, punya masa retensi, dan berdasarkan consent (persetujuan) atau dasar hukum lain. Pengguna perlu bisa mengakses, mengoreksi, dan menghapus datanya. Cocokkan dengan regulasi yang berlaku, mis. UU PDP (UU No. 27 Tahun 2022) di Indonesia atau GDPR bila melayani pengguna Eropa; verifikasi dengan penasihat hukum.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PRIVACY-DATA-001: Hanya field PII yang dibutuhkan tujuan yang dikumpulkan; inventaris PII ada (contoh).
NFR-PRIVACY-DATA-002: Data akun dihapus atau dianonimkan 30 hari setelah permintaan penghapusan (contoh).
NFR-PRIVACY-DATA-003: Log aplikasi dan retensi data transaksi maksimum 12 bulan kecuali ada kewajiban hukum (contoh).
NFR-PRIVACY-DATA-004: Consent dicatat (waktu, versi kebijakan) dan bisa dicabut semudah memberikannya (contoh).
```

Checklist:

- [ ] Inventaris PII dan tujuan pemakaiannya ada
- [ ] Masa retensi per jenis data ditetapkan dan dijalankan otomatis
- [ ] Consent dan pencabutannya tercatat
- [ ] Alur akses, koreksi, hapus data diuji
- [ ] PII dimasking di log dan lingkungan non-produksi

## Template

```text
ID: NFR-PRIVACY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
