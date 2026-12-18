---
id: coding.general.optimization
title: "Optimization"
type: reference
domain: Coding
related:
  - Coding/General/Debugging.md
  - Coding/General/Refactoring.md
---

# Panduan Optimization

## Input yang dibutuhkan
- Metrik yang bermasalah: latency (p50/p95), throughput, memori, ukuran bundle, biaya.
- Target terukur.
- Data dan beban representatif.
- Hasil profiling.
- Batasan: keterbacaan, kompatibilitas, infrastruktur.

## Langkah
1. Ukur baseline.
2. Profiling untuk menemukan bottleneck.
3. Perbaiki dengan urutan: hapus kerja tak perlu, algoritma/struktur data, I/O dan query, cache, paralelisme, micro-optimization.
4. Satu perubahan per pengukuran.
5. Pastikan hasil tetap benar (test).
6. Berhenti saat target tercapai; tambahkan benchmark atau monitoring.

## Contoh
```python
# O(n*m)
found = [o for o in orders if o.user_id in [u.id for u in users]]
# O(n+m)
ids = {u.id for u in users}
found = [o for o in orders if o.user_id in ids]
```

## Contoh prompt
```
Query laporan ini p95 = 4 detik, target < 500 ms. PostgreSQL.
Terlampir: query, schema, index, dan output EXPLAIN (ANALYZE, BUFFERS).
Identifikasi bottleneck dari plan, usulkan perubahan berurutan menurut
dampak, sertakan trade-off dan cara mengukurnya.
```

## Alat
- CPU/memori: py-spy, pprof, perf, async-profiler, Instruments.
- Web: Lighthouse, DevTools Performance, bundle analyzer.
- Load test: k6.

## Checklist
- [ ] Ada angka sebelum dan sesudah
- [ ] Diukur di kondisi mirip production
- [ ] Test tetap lulus
- [ ] Cache punya strategi invalidation
- [ ] Trade-off dicatat

## Kesalahan umum
- Optimasi tanpa mengukur.
- Mengukur data kecil yang tidak representatif.
- Menambah index atau cache tanpa melihat biaya tulis dan konsistensi.
