---
id: coding.general.testing
title: "Testing"
type: reference
domain: Coding
related:
  - Coding/General/Debugging.md
  - Coding/General/Code-Review.md
---

# Panduan Testing

## Input yang dibutuhkan
- Kode/fitur dan perilaku yang diharapkan.
- Framework test yang dipakai.
- Dependency eksternal (DB, API, waktu).
- Area berisiko dan bug yang pernah terjadi.

## Langkah
1. Daftar skenario: normal, batas, input tidak valid, error, concurrency.
2. Pilih level: unit (banyak), integration (boundary), E2E (alur kritis).
3. Pola Arrange, Act, Assert.
4. Mock hanya di boundary; pakai database asli via container bila penting.
5. Kontrol waktu, random, dan network agar deterministik.
6. Pastikan test bisa gagal (rusak kode sebentar atau tulis test dulu).

## Contoh
```python
import pytest

@pytest.mark.parametrize("total, expected", [(0, 0), (99_999, 0), (100_000, 10_000)])
def test_discount_threshold(total, expected):
    assert discount(total) == expected

def test_discount_rejects_negative():
    with pytest.raises(ValueError):
        discount(-1)
```

## Contoh prompt
```
Tulis unit test pytest untuk fungsi discount berikut.
Aturan: 10% jika total >= 100000, total negatif melempar ValueError.
Cakup nilai batas. Jangan ubah kode produksi; jika kode tidak sesuai
aturan, biarkan test gagal dan jelaskan.
```

## Checklist
- [ ] Nama test menjelaskan perilaku
- [ ] Nilai batas dan error path tercakup
- [ ] Independen, bisa dijalankan acak
- [ ] Tidak memanggil layanan production
- [ ] Jalan di CI

## Kesalahan umum
- Mengejar angka coverage tanpa assertion berarti.
- Menguji detail implementasi.
- Test flaky karena `sleep`.
- Menyesuaikan expected dengan output yang salah.
