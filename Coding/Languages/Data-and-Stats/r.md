---
id: coding.languages.data-and-stats.r
title: "r"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Data-and-AI/Pandas-Polars.md
---

# R

## Kapan dipakai
Statistik, riset, visualisasi, dan bioinformatics. Cocok untuk analisis eksploratif dan laporan reproducible.

## Sintaks inti
```r
library(dplyr)
library(ggplot2)

sales <- readr::read_csv("sales.csv")

summary_tbl <- sales |>
  filter(!is.na(amount)) |>
  group_by(region) |>
  summarise(total = sum(amount), n = n(), .groups = "drop") |>
  arrange(desc(total))

ggplot(summary_tbl, aes(reorder(region, total), total)) +
  geom_col() +
  coord_flip() +
  labs(x = NULL, y = "Total")

model <- lm(amount ~ region + qty, data = sales)
summary(model)

safe_mean <- function(x) {
  stopifnot(is.numeric(x))
  mean(x, na.rm = TRUE)
}
```

## Idiom
- Operasi vectorized, bukan loop elemen.
- Native pipe `|>`; lambda `\(x) x + 1`.
- `vapply` atau `purrr::map_*` agar tipe hasil pasti.
- Data tidy: satu variabel per kolom, satu observasi per baris.

## Pitfalls
- Indexing mulai dari 1.
- `NA` menular pada agregasi.
- `1:length(x)` salah saat `x` kosong; pakai `seq_along(x)`.
- Subset satu kolom data.frame bisa turun menjadi vector (`drop = FALSE`).
- `setwd()` dan `rm(list = ls())` di script bersama.

## Tooling dan testing
- IDE: RStudio atau Positron.
- Dependency: `renv`.
- Test: `testthat`; lint: `lintr`; format: `styler`.
- Laporan: Quarto atau R Markdown.
- Data besar: `data.table`, `arrow`, `duckdb`.
