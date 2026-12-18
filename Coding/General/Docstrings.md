---
id: coding.general.docstrings
title: "Docstrings"
type: reference
domain: Coding
related:
  - Coding/General/Code-Review.md
---

# Panduan Docstrings

## Input yang dibutuhkan
- Kode yang akan didokumentasikan beserta pemanggilnya.
- Gaya yang dipakai tim (Google, NumPy, JSDoc, KDoc, Javadoc, XML doc).
- Audiens: API publik atau internal.

## Langkah
1. Prioritaskan API publik dan logika yang tidak jelas.
2. Tulis ringkasan satu kalimat tentang apa yang dilakukan.
3. Dokumentasikan parameter (satuan, rentang), return, exception, side effect.
4. Jelaskan alasan (why), bukan menerjemahkan kode baris per baris.
5. Cocokkan dengan perilaku nyata; jalankan contoh bila ada (doctest).

## Contoh
```python
def retry(fn: Callable[[], T], attempts: int = 3, delay: float = 0.5) -> T:
    """Jalankan fn dan ulangi jika gagal dengan exponential backoff.

    Args:
        fn: Operasi idempotent tanpa argumen.
        attempts: Total percobaan, minimal 1.
        delay: Jeda awal dalam detik; berlipat dua tiap percobaan.

    Returns:
        Nilai balik fn pada percobaan pertama yang berhasil.

    Raises:
        ValueError: Jika attempts kurang dari 1.
        Exception: Exception terakhir dari fn jika semua gagal.
    """
```

```ts
/** @param amount - Nominal dalam rupiah (integer). @throws {RangeError} jika negatif. */
```

## Contoh prompt
```
Tambahkan docstring gaya Google untuk fungsi publik di file ini.
Jangan ubah kode. Jika perilaku tidak jelas dari kode, tandai sebagai
pertanyaan, jangan mengarang.
```

## Checklist
- [ ] Sesuai perilaku aktual
- [ ] Error dan edge case disebut
- [ ] Tidak mengulang type hint tanpa info tambahan
- [ ] Gaya konsisten dan lolos linter docs

## Kesalahan umum
- Docstring basi setelah refactor.
- Komentar seperti "mengambil user" pada `get_user`.
