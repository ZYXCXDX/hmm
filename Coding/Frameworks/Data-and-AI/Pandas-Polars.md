---
id: coding.frameworks.data-and-ai.pandas-polars
title: "Pandas-Polars"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/python.md
  - Coding/Languages/Query-and-Shell/sql.md
---

# pandas dan Polars

## Kapan dipakai
pandas: ekosistem paling luas, eksplorasi dan integrasi library. Polars: multithreaded, lazy query, lebih cocok untuk data besar.

## pandas
```python
import pandas as pd

df = pd.read_csv("sales.csv", parse_dates=["date"])
out = (
    df.dropna(subset=["amount"])
      .assign(month=lambda d: d["date"].dt.to_period("M"))
      .groupby(["region", "month"], as_index=False)
      .agg(total=("amount", "sum"), n=("amount", "size"))
)
df.loc[df["amount"] < 0, "amount"] = 0
```

## Polars
```python
import polars as pl

out = (
    pl.scan_csv("sales.csv", try_parse_dates=True)
      .filter(pl.col("amount").is_not_null())
      .with_columns(month=pl.col("date").dt.truncate("1mo"))
      .group_by("region", "month")
      .agg(total=pl.col("amount").sum(), n=pl.len())
      .collect()
)
```

## Perubahan pandas 3.0
- Copy-on-Write menjadi default: chained assignment (`df[mask]["a"] = 1`) tidak mengubah `df`.
- Kolom teks default bertipe `str`, bukan `object`.

## Idiom
- Operasi vectorized/expression; hindari `iterrows` dan `apply` per baris.
- Tetapkan `dtype` saat membaca; simpan sebagai Parquet.
- `merge(..., validate="many_to_one")` untuk mencegah duplikasi.

## Pitfalls
- Join membengkak karena key duplikat.
- Polars tidak punya index; urutan `group_by` tidak dijamin.
- Konversi bolak-balik pandas/Polars tanpa perlu.
- Mengabaikan timezone.

## Tooling dan testing
- `pandas.testing.assert_frame_equal`, `polars.testing.assert_frame_equal`.
- Validasi schema: Pandera. Query file langsung: DuckDB.
