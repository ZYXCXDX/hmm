---
id: coding.planning.prd.nfr.compliance
title: "Compliance"
type: requirement
domain: Coding
related:
  - Coding/Tech-Stack/Security/Compliance/options-catalog.md
  - Coding/Tech-Stack/Security/Dependency-Audit/options-catalog.md
---

# Compliance

Mencatat regulasi, standar, dan kewajiban kontrak yang membatasi desain.

## Pertanyaan Penggali

- Di negara mana pengguna dan data berada?
- Apakah ada data kesehatan, keuangan, atau anak?
- Siapa yang menyetujui interpretasi legal?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Data pribadi | Sesuai UU PDP (Indonesia) | Checklist legal |
| Audit log | Disimpan 1 tahun | Konfigurasi logging |
| Consent | Tercatat dengan waktu dan versi kebijakan | Query database |

## Praktik yang Disarankan

- Petakan tiap kewajiban ke requirement dan owner.
- Simpan bukti (evidence) di satu tempat.
- Konsultasikan hal yang ambigu ke ahli hukum.

## Verifikasi

- Review checklist sebelum rilis major.
- Audit internal terjadwal.

## Hindari

- Menyalin daftar standar tanpa menilai relevansinya.
- Mengurus compliance setelah produk jadi.

## Legal-Licenses (Lisensi Open Source dan Ketentuan Layanan)

Pakai lisensi open source sesuai kewajibannya: lisensi permisif (MIT, BSD, Apache-2.0) umumnya hanya meminta atribusi, sedangkan copyleft (GPL, AGPL) dapat mewajibkan pembukaan source code turunan. Periksa kompatibilitas lisensi dengan model distribusi produk Anda. Terms of Service (ToS), kebijakan privasi, dan perjanjian pihak ketiga juga mengikat; konsultasikan dengan penasihat hukum.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPLIANCE-LEG-001: Seluruh dependensi punya lisensi tercatat (SBOM); lisensi di luar daftar yang diizinkan diblokir di CI (contoh).
NFR-COMPLIANCE-LEG-002: Notice atribusi pihak ketiga disertakan pada rilis (contoh).
NFR-COMPLIANCE-LEG-003: ToS dan kebijakan privasi memiliki versi, dan persetujuan pengguna tercatat (contoh).
```

Checklist:

- [ ] Daftar lisensi yang diizinkan dan dilarang ada
- [ ] Scan lisensi berjalan di CI
- [ ] Syarat API dan data pihak ketiga ditinjau
- [ ] ToS dan privacy policy sesuai fitur aktual
- [ ] Tinjauan hukum dilakukan sebelum rilis publik

## Legal-Licenses (Lisensi Open Source dan Ketentuan Layanan)

Pakai lisensi open source sesuai kewajibannya: lisensi permisif (MIT, BSD, Apache-2.0) umumnya hanya meminta atribusi, sedangkan copyleft (GPL, AGPL) dapat mewajibkan pembukaan source code turunan. Periksa kompatibilitas lisensi dengan model distribusi produk Anda. Terms of Service (ToS), kebijakan privasi, dan perjanjian pihak ketiga juga mengikat; konsultasikan dengan penasihat hukum.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPLIANCE-LEG-001: Seluruh dependensi punya lisensi tercatat (SBOM); lisensi di luar daftar yang diizinkan diblokir di CI (contoh).
NFR-COMPLIANCE-LEG-002: Notice atribusi pihak ketiga disertakan pada rilis (contoh).
NFR-COMPLIANCE-LEG-003: ToS dan kebijakan privasi memiliki versi, dan persetujuan pengguna tercatat (contoh).
```

Checklist:

- [ ] Daftar lisensi yang diizinkan dan dilarang ada
- [ ] Scan lisensi berjalan di CI
- [ ] Syarat API dan data pihak ketiga ditinjau
- [ ] ToS dan privacy policy sesuai fitur aktual
- [ ] Tinjauan hukum dilakukan sebelum rilis publik

## Legal-Licenses (Lisensi Open Source dan Ketentuan Layanan)

Pakai lisensi open source sesuai kewajibannya: lisensi permisif (MIT, BSD, Apache-2.0) umumnya hanya meminta atribusi, sedangkan copyleft (GPL, AGPL) dapat mewajibkan pembukaan source code turunan. Periksa kompatibilitas lisensi dengan model distribusi produk Anda. Terms of Service (ToS), kebijakan privasi, dan perjanjian pihak ketiga juga mengikat; konsultasikan dengan penasihat hukum.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPLIANCE-LEG-001: Seluruh dependensi punya lisensi tercatat (SBOM); lisensi di luar daftar yang diizinkan diblokir di CI (contoh).
NFR-COMPLIANCE-LEG-002: Notice atribusi pihak ketiga disertakan pada rilis (contoh).
NFR-COMPLIANCE-LEG-003: ToS dan kebijakan privasi memiliki versi, dan persetujuan pengguna tercatat (contoh).
```

Checklist:

- [ ] Daftar lisensi yang diizinkan dan dilarang ada
- [ ] Scan lisensi berjalan di CI
- [ ] Syarat API dan data pihak ketiga ditinjau
- [ ] ToS dan privacy policy sesuai fitur aktual
- [ ] Tinjauan hukum dilakukan sebelum rilis publik

## Legal-Licenses (Lisensi Open Source dan Ketentuan Layanan)

Pakai lisensi open source sesuai kewajibannya: lisensi permisif (MIT, BSD, Apache-2.0) umumnya hanya meminta atribusi, sedangkan copyleft (GPL, AGPL) dapat mewajibkan pembukaan source code turunan. Periksa kompatibilitas lisensi dengan model distribusi produk Anda. Terms of Service (ToS), kebijakan privasi, dan perjanjian pihak ketiga juga mengikat; konsultasikan dengan penasihat hukum.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COMPLIANCE-LEG-001: Seluruh dependensi punya lisensi tercatat (SBOM); lisensi di luar daftar yang diizinkan diblokir di CI (contoh).
NFR-COMPLIANCE-LEG-002: Notice atribusi pihak ketiga disertakan pada rilis (contoh).
NFR-COMPLIANCE-LEG-003: ToS dan kebijakan privasi memiliki versi, dan persetujuan pengguna tercatat (contoh).
```

Checklist:

- [ ] Daftar lisensi yang diizinkan dan dilarang ada
- [ ] Scan lisensi berjalan di CI
- [ ] Syarat API dan data pihak ketiga ditinjau
- [ ] ToS dan privacy policy sesuai fitur aktual
- [ ] Tinjauan hukum dilakukan sebelum rilis publik

## Template

```text
ID: NFR-COMPLIANCE-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
