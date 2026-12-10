# Leaderboard sementara (susunan USULAN.md §8)

Dibuat oleh `python -m repoqa_ctx.leaderboard`. Split: **test**. Skor dari `compute_score` asli RepoQA, `ignore_comments=True`. Setiap anggaran dibandingkan pada tugas yang dimiliki **semua** run selesai di anggaran itu. Run tanpa anggaran (full, no_context) ikut di setiap anggaran.

Run selesai: 35. Run belum selesai: 0.

Peran: proposal = usulan, ablation = ablasi, competitor = pesaing, baseline = acuan.

## Anggaran 2048 (540 tugas bersama, 23 run)

### Peringkat utama (pass@1, BLEU ≥ 0,8)

| # | run | peran | pass@1 | Δ vs B5 | p vs B5 (Holm) | Δ vs full | p vs full (Holm) | Δ vs HLCS | p vs HLCS (Holm) | token input | retensi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LM_only@2048 | ablation | 88.5 | +5.4 | 0.00159* | +3.9 | 0.176 | +0.6 | 1 | 2208 | 97.0 |
| 2 | HLCS_3_1@2048 | ablation | 88.3 | +5.2 | 0.000136* | +3.7 | 0.206 | +0.4 | 1 | 2215 | 95.6 |
| 3 | HLCS_intersection@2048 | ablation | 88.1 | +5.0 | 0.00139* | +3.5 | 0.206 | +0.2 | 1 | 2213 | 95.7 |
| 4 | HLCS@2048 | proposal | 88.0 | +4.8 | 0.00125* | +3.3 | 0.252 | - | - | 2215 | 96.7 |
| 5 | HLCS_1_3@2048 | ablation | 87.8 | +4.6 | 0.00235* | +3.1 | 0.256 | -0.2 | 1 | 2212 | 97.0 |
| 6 | full | baseline | 84.6 | +1.5 | 0.987 | - | - | -3.3 | 0.252 | 15374 | 100.0 |
| 7 | rag_fn_bm25_plus@2048 | competitor | 83.1 | - | - | -1.5 | 0.466 | -4.8 | 0.00109* | 2216 | 90.0 |
| 8 | longcodezip_0.5b@2048 | competitor | 81.1 | -2.0 | 0.987 | -3.5 | 0.256 | -6.9 | 0.00153* | 2004 | 82.6 |
| 8 | longcodezip_1.5b@2048 | competitor | 81.1 | -2.0 | 0.987 | -3.5 | 0.256 | -6.9 | 0.000879* | 1972 | 85.6 |
| 10 | B5_all_chunks@2048 | ablation | 79.8 | -3.3 | 0.142 | -4.8 | 0.0859 | -8.1 | 4.44e-05* | 2261 | 86.3 |
| 11 | B5_no_stopwords@2048 | ablation | 71.5 | -11.7 | 1.29e-11* | -13.1 | 9.31e-09* | -16.5 | 2.69e-17* | 2220 | 77.6 |
| 12 | rag_sw_bm25_256@2048 | baseline | 64.6 | -18.5 | 1.95e-15* | -20.0 | 6.03e-17* | -23.3 | 5.86e-25* | 2177 | 66.5 |
| 13 | rag_sw_bm25_512@2048 | baseline | 62.2 | -20.9 | 9.53e-19* | -22.4 | 4.64e-20* | -25.7 | 3.38e-28* | 2052 | 65.2 |
| 14 | longllmlingua@2048 | competitor | 61.5 | -21.7 | 1.84e-15* | -23.1 | 3.21e-21* | -26.5 | 1.77e-26* | 2161 | 8.5 |
| 15 | rag_fn_bm25@2048 | baseline | 60.2 | -23.0 | 9.82e-25* | -24.4 | 4.31e-24* | -27.8 | 5.29e-31* | 2265 | 63.9 |
| 16 | rag_sw_unixcoder@2048 | competitor | 56.9 | -26.3 | 5.78e-24* | -27.8 | 8.68e-26* | -31.1 | 1.12e-35* | 2248 | 45.9 |
| 17 | rag_paper_unixcoder | competitor | 47.4 | -35.7 | 2.81e-39* | -37.2 | 2.52e-42* | -40.6 | 7.98e-52* | 1315 | 38.1 |
| 18 | rag_fn_unixcoder@2048 | competitor | 45.7 | -37.4 | 1.18e-38* | -38.9 | 9.51e-43* | -42.2 | 2.55e-52* | 2233 | 45.2 |
| 19 | random_line@2048 | baseline | 4.1 | -79.1 | 2.2e-122* | -80.6 | 9.06e-125* | -83.9 | 1.76e-133* | 2217 | 0.6 |
| 20 | llmlingua2_no_newline@2048 | baseline | 1.7 | -81.5 | 1.48e-129* | -83.0 | 5.89e-132* | -86.3 | 2.34e-137* | 2139 | 0.2 |
| 21 | llmlingua2@2048 | baseline | 0.9 | -82.2 | 8.81e-133* | -83.7 | 3.91e-133* | -87.0 | 1.31e-140* | 2201 | 0.0 |
| 22 | random_token@2048 | baseline | 0.2 | -83.0 | 5.78e-134* | -84.4 | 2.26e-136* | -87.8 | 8.61e-142* | 2242 | 0.0 |
| 23 | no_context | baseline | 0.0 | -83.1 | 3.03e-134* | -84.6 | 1.18e-136* | -88.0 | 4.51e-142* | 237 | 0.0 |

`*` = p (Holm) < 0,05. Δ dalam poin persen.

### Per ambang BLEU

| run | ≥0.5 | ≥0.6 | ≥0.7 | ≥0.8 | ≥0.9 | ≥1.0 | rata-rata 0,0–1,0 |
|---|---|---|---|---|---|---|---|
| LM_only@2048 | **91.1** | **89.4** | **88.9** | **88.5** | **87.0** | 79.6 | 89.9 |
| HLCS_3_1@2048 | 90.4 | 89.1 | **88.9** | 88.3 | 86.9 | **79.8** | 89.3 |
| HLCS_intersection@2048 | 90.4 | **89.4** | **88.9** | 88.1 | **87.0** | 78.7 | 89.3 |
| HLCS@2048 | 90.4 | 88.9 | 88.7 | 88.0 | 86.3 | 79.1 | 89.3 |
| HLCS_1_3@2048 | 90.7 | 88.9 | 88.3 | 87.8 | 86.1 | 79.3 | 89.3 |
| full | 86.9 | 85.4 | 84.8 | 84.6 | 83.5 | 75.9 | 85.9 |
| rag_fn_bm25_plus@2048 | 85.7 | 84.4 | 84.3 | 83.1 | 81.5 | 74.8 | 85.1 |
| longcodezip_0.5b@2048 | 85.2 | 83.5 | 82.6 | 81.1 | 79.6 | 74.4 | 84.1 |
| longcodezip_1.5b@2048 | 84.4 | 82.8 | 81.9 | 81.1 | 78.9 | 73.9 | 83.9 |
| B5_all_chunks@2048 | 83.1 | 81.5 | 80.7 | 79.8 | 78.5 | 71.9 | 82.3 |
| B5_no_stopwords@2048 | 74.4 | 73.0 | 72.4 | 71.5 | 70.0 | 63.3 | 74.3 |
| rag_sw_bm25_256@2048 | 71.1 | 68.5 | 66.5 | 64.6 | 62.6 | 56.1 | 70.6 |
| rag_sw_bm25_512@2048 | 67.8 | 66.3 | 64.1 | 62.2 | 60.0 | 54.4 | 68.4 |
| longllmlingua@2048 | 81.3 | 77.2 | 70.9 | 61.5 | 48.0 | 33.3 | 74.3 |
| rag_fn_bm25@2048 | 63.3 | 62.2 | 61.5 | 60.2 | 59.4 | 54.1 | 65.0 |
| rag_sw_unixcoder@2048 | 65.0 | 62.2 | 59.1 | 56.9 | 54.3 | 48.1 | 66.0 |
| rag_paper_unixcoder | 55.6 | 52.0 | 49.6 | 47.4 | 45.2 | 40.6 | 57.6 |
| rag_fn_unixcoder@2048 | 50.6 | 49.1 | 46.9 | 45.7 | 43.9 | 40.9 | 53.9 |
| random_line@2048 | 11.3 | 8.3 | 6.1 | 4.1 | 3.0 | 2.4 | 21.9 |
| llmlingua2_no_newline@2048 | 5.4 | 3.7 | 2.6 | 1.7 | 1.3 | 0.9 | 14.8 |
| llmlingua2@2048 | 4.4 | 2.6 | 2.0 | 0.9 | 0.7 | 0.6 | 13.1 |
| random_token@2048 | 2.8 | 1.7 | 0.7 | 0.2 | 0.0 | 0.0 | 11.4 |
| no_context | 1.7 | 0.6 | 0.2 | 0.0 | 0.0 | 0.0 | 8.4 |

Tebal = terbaik di ambang itu.

### Per bahasa

| run | cpp | go | java | python | rust | typescript | menang di |
|---|---|---|---|---|---|---|---|
| LM_only@2048 | 75.6 | 92.2 | 90.0 | **91.1** | 90.0 | 92.2 | 1/6 |
| HLCS_3_1@2048 | **76.7** | 91.1 | 91.1 | 90.0 | 87.8 | **93.3** | 2/6 |
| HLCS_intersection@2048 | 73.3 | 90.0 | **93.3** | **91.1** | 87.8 | **93.3** | 3/6 |
| HLCS@2048 | 74.4 | 87.8 | 91.1 | **91.1** | **91.1** | 92.2 | 2/6 |
| HLCS_1_3@2048 | 74.4 | 90.0 | 90.0 | 90.0 | 90.0 | 92.2 | 0/6 |
| full | 73.3 | 87.8 | 88.9 | 84.4 | 82.2 | 91.1 | 0/6 |
| rag_fn_bm25_plus@2048 | 72.2 | 85.6 | 84.4 | 86.7 | 81.1 | 88.9 | 0/6 |
| longcodezip_0.5b@2048 | 65.6 | 92.2 | 85.6 | 87.8 | 82.2 | 73.3 | 0/6 |
| longcodezip_1.5b@2048 | 71.1 | **94.4** | 88.9 | 84.4 | 81.1 | 66.7 | 1/6 |
| B5_all_chunks@2048 | 71.1 | 86.7 | 72.2 | 84.4 | 73.3 | 91.1 | 0/6 |
| B5_no_stopwords@2048 | 62.2 | 74.4 | 73.3 | 73.3 | 61.1 | 84.4 | 0/6 |
| rag_sw_bm25_256@2048 | 42.2 | 63.3 | 71.1 | 72.2 | 56.7 | 82.2 | 0/6 |
| rag_sw_bm25_512@2048 | 38.9 | 67.8 | 63.3 | 73.3 | 54.4 | 75.6 | 0/6 |
| longllmlingua@2048 | 51.1 | 71.1 | 60.0 | 48.9 | 72.2 | 65.6 | 0/6 |
| rag_fn_bm25@2048 | 44.4 | 73.3 | 56.7 | 74.4 | 36.7 | 75.6 | 0/6 |
| rag_sw_unixcoder@2048 | 50.0 | 60.0 | 70.0 | 51.1 | 46.7 | 63.3 | 0/6 |
| rag_paper_unixcoder | 47.8 | 52.2 | 56.7 | 43.3 | 37.8 | 46.7 | 0/6 |
| rag_fn_unixcoder@2048 | 34.4 | 70.0 | 18.9 | 58.9 | 51.1 | 41.1 | 0/6 |
| random_line@2048 | 2.2 | 3.3 | 7.8 | 3.3 | 4.4 | 3.3 | 0/6 |
| llmlingua2_no_newline@2048 | 3.3 | 3.3 | 3.3 | 0.0 | 0.0 | 0.0 | 0/6 |
| llmlingua2@2048 | 0.0 | 2.2 | 2.2 | 1.1 | 0.0 | 0.0 | 0/6 |
| random_token@2048 | 0.0 | 0.0 | 0.0 | 0.0 | 1.1 | 0.0 | 0/6 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0/6 |

Menang = skor tertinggi di bahasa itu (seri dihitung menang).

### Per kelompok tumpang-tindih kata

| run | low (n=174) | medium (n=180) | high (n=186) | terburuk |
|---|---|---|---|---|
| LM_only@2048 | 81.6 | 90.0 | 93.5 | 81.6 |
| HLCS_3_1@2048 | 81.6 | 88.3 | 94.6 | 81.6 |
| HLCS_intersection@2048 | 80.5 | 88.9 | 94.6 | 80.5 |
| HLCS@2048 | 82.8 | 88.3 | 92.5 | 82.8 |
| HLCS_1_3@2048 | 81.6 | 88.9 | 92.5 | 81.6 |
| full | 73.6 | 89.4 | 90.3 | 73.6 |
| rag_fn_bm25_plus@2048 | 66.1 | 90.0 | 92.5 | 66.1 |
| longcodezip_0.5b@2048 | 72.4 | 81.7 | 88.7 | 72.4 |
| longcodezip_1.5b@2048 | 74.1 | 85.0 | 83.9 | 74.1 |
| B5_all_chunks@2048 | 58.6 | 85.6 | 94.1 | 58.6 |
| B5_no_stopwords@2048 | 47.7 | 77.8 | 87.6 | 47.7 |
| rag_sw_bm25_256@2048 | 50.0 | 66.7 | 76.3 | 50.0 |
| rag_sw_bm25_512@2048 | 41.4 | 65.6 | 78.5 | 41.4 |
| longllmlingua@2048 | 58.0 | 61.1 | 65.1 | 58.0 |
| rag_fn_bm25@2048 | 32.2 | 63.9 | 82.8 | 32.2 |
| rag_sw_unixcoder@2048 | 52.3 | 60.0 | 58.1 | 52.3 |
| rag_paper_unixcoder | 46.6 | 48.9 | 46.8 | 46.6 |
| rag_fn_unixcoder@2048 | 39.7 | 50.0 | 47.3 | 39.7 |
| random_line@2048 | 5.7 | 4.4 | 2.2 | 2.2 |
| llmlingua2_no_newline@2048 | 2.3 | 2.2 | 0.5 | 0.5 |
| llmlingua2@2048 | 0.6 | 1.1 | 1.1 | 0.6 |
| random_token@2048 | 0.6 | 0.0 | 0.0 | 0.0 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 |

### Biaya per tugas (rata-rata)

| run | token input penjawab | token LLM tambahan | token kompresor/penilai | detik |
|---|---|---|---|---|
| no_context | 237 | 0 | 0 | 4.78 |
| rag_paper_unixcoder | 1315 | 0 | 27739 | 6.85 |
| longcodezip_1.5b@2048 | 1972 | 0 | 25832 | 13.39 |
| longcodezip_0.5b@2048 | 2004 | 0 | 25832 | 12.02 |
| rag_sw_bm25_512@2048 | 2052 | 0 | 0 | 5.99 |
| llmlingua2_no_newline@2048 | 2139 | 0 | 14900 | 9.99 |
| longllmlingua@2048 | 2161 | 0 | 11537 | 51.97 |
| rag_sw_bm25_256@2048 | 2177 | 0 | 0 | 5.79 |
| llmlingua2@2048 | 2201 | 0 | 14900 | 10.78 |
| LM_only@2048 | 2208 | 0 | 16896 | 10.35 |
| HLCS_1_3@2048 | 2212 | 0 | 16896 | 10.36 |
| HLCS_intersection@2048 | 2213 | 0 | 16896 | 10.34 |
| HLCS@2048 | 2215 | 0 | 16896 | 10.32 |
| HLCS_3_1@2048 | 2215 | 0 | 16896 | 10.35 |
| rag_fn_bm25_plus@2048 | 2216 | 0 | 0 | 5.52 |
| random_line@2048 | 2217 | 0 | 0 | 6.22 |
| B5_no_stopwords@2048 | 2220 | 0 | 0 | 5.69 |
| rag_fn_unixcoder@2048 | 2233 | 0 | 10187 | 6.69 |
| random_token@2048 | 2242 | 0 | 0 | 6.39 |
| rag_sw_unixcoder@2048 | 2248 | 0 | 27739 | 7.51 |
| B5_all_chunks@2048 | 2261 | 0 | 0 | 5.84 |
| rag_fn_bm25@2048 | 2265 | 0 | 0 | 6.16 |
| full | 15374 | 0 | 0 | 12.10 |

Token kompresor/penilai memakai tokenizer model kompresor itu sendiri (dicatat terpisah). Detik = bangun konteks + panggilan LLM + tahap kompresi.

### Peringkat per metrik

| run | pass@1 | rata-rata BLEU | menang bahasa | kelompok terburuk | token input | token tambahan | detik | rata-rata peringkat |
|---|---|---|---|---|---|---|---|---|
| rag_fn_bm25_plus@2048 | 7 | 7 | 6 | 9 | 15 | 1 | 2 | 6.7 |
| LM_only@2048 | 1 | 1 | 4 | 2 | 10 | 15 | 17 | 7.1 |
| HLCS@2048 | 4 | 3 | 2 | 1 | 13 | 15 | 14 | 7.4 |
| HLCS_3_1@2048 | 2 | 2 | 2 | 2 | 14 | 15 | 16 | 7.6 |
| HLCS_intersection@2048 | 3 | 5 | 1 | 5 | 12 | 15 | 15 | 8.0 |
| rag_sw_bm25_256@2048 | 12 | 13 | 6 | 13 | 8 | 1 | 4 | 8.1 |
| HLCS_1_3@2048 | 5 | 4 | 6 | 2 | 11 | 15 | 18 | 8.7 |
| rag_sw_bm25_512@2048 | 13 | 14 | 6 | 16 | 5 | 1 | 6 | 8.7 |
| B5_all_chunks@2048 | 10 | 10 | 6 | 10 | 21 | 1 | 5 | 9.0 |
| B5_no_stopwords@2048 | 11 | 11 | 6 | 14 | 17 | 1 | 3 | 9.0 |
| full | 6 | 6 | 6 | 7 | 23 | 1 | 21 | 10.0 |
| longcodezip_1.5b@2048 | 8 | 9 | 4 | 6 | 3 | 20 | 22 | 10.3 |
| longcodezip_0.5b@2048 | 8 | 8 | 6 | 8 | 4 | 20 | 20 | 10.6 |
| no_context | 23 | 23 | 6 | 22 | 1 | 1 | 1 | 11.0 |
| longllmlingua@2048 | 14 | 12 | 6 | 11 | 7 | 12 | 23 | 12.1 |
| rag_fn_bm25@2048 | 15 | 16 | 6 | 18 | 22 | 1 | 7 | 12.1 |
| random_line@2048 | 19 | 19 | 6 | 19 | 16 | 1 | 8 | 12.6 |
| rag_paper_unixcoder | 17 | 17 | 6 | 15 | 2 | 22 | 11 | 12.9 |
| rag_fn_unixcoder@2048 | 18 | 18 | 6 | 17 | 18 | 11 | 10 | 14.0 |
| llmlingua2_no_newline@2048 | 20 | 20 | 6 | 21 | 6 | 13 | 13 | 14.1 |
| random_token@2048 | 22 | 22 | 6 | 22 | 19 | 1 | 9 | 14.4 |
| rag_sw_unixcoder@2048 | 16 | 15 | 6 | 12 | 20 | 22 | 12 | 14.7 |
| llmlingua2@2048 | 21 | 21 | 6 | 20 | 9 | 13 | 19 | 15.6 |

1 = terbaik. Akurasi: makin tinggi makin baik; biaya: makin rendah makin baik. Rata-rata peringkat hanya gambaran, bukan uji statistik.

## Anggaran 1024 (540 tugas bersama, 7 run)

### Peringkat utama (pass@1, BLEU ≥ 0,8)

| # | run | peran | pass@1 | Δ vs B5 | p vs B5 (Holm) | Δ vs full | p vs full (Holm) | Δ vs HLCS | p vs HLCS (Holm) | token input | retensi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LM_only@1024 | ablation | 88.7 | +11.7 | 2.18e-11* | +4.1 | 0.0309* | +3.0 | 0.0277* | 1227 | 96.1 |
| 2 | HLCS@1024 | proposal | 85.7 | +8.7 | 1.21e-08* | +1.1 | 0.614 | - | - | 1229 | 92.6 |
| 3 | full | baseline | 84.6 | +7.6 | 0.000215* | - | - | -1.1 | 0.614 | 15374 | 100.0 |
| 4 | rag_fn_bm25_plus@1024 | competitor | 77.0 | - | - | -7.6 | 0.000646* | -8.7 | 1.21e-08* | 1230 | 83.5 |
| 5 | longcodezip_1.5b@1024 | competitor | 64.4 | -12.6 | 2.37e-06* | -20.2 | 1.68e-16* | -21.3 | 3.26e-18* | 1032 | 64.8 |
| 6 | rag_paper_unixcoder | competitor | 47.4 | -29.6 | 2.66e-28* | -37.2 | 7.86e-43* | -38.3 | 9.87e-48* | 1315 | 38.1 |
| 7 | no_context | baseline | 0.0 | -77.0 | 7.09e-125* | -84.6 | 3.22e-137* | -85.7 | 5.04e-139* | 237 | 0.0 |

`*` = p (Holm) < 0,05. Δ dalam poin persen.

### Per ambang BLEU

| run | ≥0.5 | ≥0.6 | ≥0.7 | ≥0.8 | ≥0.9 | ≥1.0 | rata-rata 0,0–1,0 |
|---|---|---|---|---|---|---|---|
| LM_only@1024 | **91.7** | **89.8** | **89.6** | **88.7** | **87.2** | **79.3** | 90.3 |
| HLCS@1024 | 88.3 | 87.0 | 86.7 | 85.7 | 84.3 | 76.9 | 87.3 |
| full | 86.9 | 85.4 | 84.8 | 84.6 | 83.5 | 75.9 | 85.9 |
| rag_fn_bm25_plus@1024 | 80.4 | 78.7 | 78.0 | 77.0 | 75.4 | 68.5 | 79.6 |
| longcodezip_1.5b@1024 | 69.3 | 67.2 | 65.6 | 64.4 | 62.8 | 59.3 | 69.7 |
| rag_paper_unixcoder | 55.6 | 52.0 | 49.6 | 47.4 | 45.2 | 40.6 | 57.6 |
| no_context | 1.7 | 0.6 | 0.2 | 0.0 | 0.0 | 0.0 | 8.4 |

Tebal = terbaik di ambang itu.

### Per bahasa

| run | cpp | go | java | python | rust | typescript | menang di |
|---|---|---|---|---|---|---|---|
| LM_only@1024 | **77.8** | **91.1** | 87.8 | **92.2** | **91.1** | **92.2** | 5/6 |
| HLCS@1024 | 74.4 | 85.6 | **90.0** | 90.0 | 83.3 | 91.1 | 1/6 |
| full | 73.3 | 87.8 | 88.9 | 84.4 | 82.2 | 91.1 | 0/6 |
| rag_fn_bm25_plus@1024 | 66.7 | 81.1 | 78.9 | 84.4 | 67.8 | 83.3 | 0/6 |
| longcodezip_1.5b@1024 | 45.6 | 82.2 | 68.9 | 78.9 | 67.8 | 43.3 | 0/6 |
| rag_paper_unixcoder | 47.8 | 52.2 | 56.7 | 43.3 | 37.8 | 46.7 | 0/6 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0/6 |

Menang = skor tertinggi di bahasa itu (seri dihitung menang).

### Per kelompok tumpang-tindih kata

| run | low (n=174) | medium (n=180) | high (n=186) | terburuk |
|---|---|---|---|---|
| LM_only@1024 | 82.8 | 88.3 | 94.6 | 82.8 |
| HLCS@1024 | 79.3 | 86.1 | 91.4 | 79.3 |
| full | 73.6 | 89.4 | 90.3 | 73.6 |
| rag_fn_bm25_plus@1024 | 59.2 | 81.7 | 89.2 | 59.2 |
| longcodezip_1.5b@1024 | 54.6 | 68.3 | 69.9 | 54.6 |
| rag_paper_unixcoder | 46.6 | 48.9 | 46.8 | 46.6 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 |

### Biaya per tugas (rata-rata)

| run | token input penjawab | token LLM tambahan | token kompresor/penilai | detik |
|---|---|---|---|---|
| no_context | 237 | 0 | 0 | 4.78 |
| longcodezip_1.5b@1024 | 1032 | 0 | 25832 | 20.65 |
| LM_only@1024 | 1227 | 0 | 16896 | 9.90 |
| HLCS@1024 | 1229 | 0 | 16896 | 10.04 |
| rag_fn_bm25_plus@1024 | 1230 | 0 | 0 | 5.20 |
| rag_paper_unixcoder | 1315 | 0 | 27739 | 6.85 |
| full | 15374 | 0 | 0 | 12.10 |

Token kompresor/penilai memakai tokenizer model kompresor itu sendiri (dicatat terpisah). Detik = bangun konteks + panggilan LLM + tahap kompresi.

### Peringkat per metrik

| run | pass@1 | rata-rata BLEU | menang bahasa | kelompok terburuk | token input | token tambahan | detik | rata-rata peringkat |
|---|---|---|---|---|---|---|---|---|
| LM_only@1024 | 1 | 1 | 1 | 1 | 3 | 4 | 4 | 2.1 |
| HLCS@1024 | 2 | 2 | 2 | 2 | 4 | 4 | 5 | 3.0 |
| rag_fn_bm25_plus@1024 | 4 | 4 | 3 | 4 | 5 | 1 | 2 | 3.3 |
| full | 3 | 3 | 3 | 3 | 7 | 1 | 6 | 3.7 |
| no_context | 7 | 7 | 3 | 7 | 1 | 1 | 1 | 3.9 |
| longcodezip_1.5b@1024 | 5 | 5 | 3 | 5 | 2 | 6 | 7 | 4.7 |
| rag_paper_unixcoder | 6 | 6 | 3 | 6 | 6 | 7 | 3 | 5.3 |

1 = terbaik. Akurasi: makin tinggi makin baik; biaya: makin rendah makin baik. Rata-rata peringkat hanya gambaran, bukan uji statistik.

Tidak ikut di anggaran 1024 karena tugasnya lebih sedikit: rag_fn_bm25@1024 (120 tugas), rag_fn_unixcoder@1024 (120 tugas)

## Anggaran 4096 (540 tugas bersama, 7 run)

### Peringkat utama (pass@1, BLEU ≥ 0,8)

| # | run | peran | pass@1 | Δ vs B5 | p vs B5 (Holm) | Δ vs full | p vs full (Holm) | Δ vs HLCS | p vs HLCS (Holm) | token input | retensi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LM_only@4096 | ablation | 86.5 | +0.2 | 1 | +1.9 | 1 | +0.2 | 1 | 4099 | 97.6 |
| 2 | HLCS@4096 | proposal | 86.3 | +0.0 | 1 | +1.7 | 1 | - | - | 4114 | 97.6 |
| 2 | rag_fn_bm25_plus@4096 | competitor | 86.3 | - | - | +1.7 | 1 | +0.0 | 1 | 4118 | 94.3 |
| 4 | full | baseline | 84.6 | -1.7 | 1 | - | - | -1.7 | 1 | 15374 | 100.0 |
| 5 | longcodezip_1.5b@4096 | competitor | 84.3 | -2.0 | 1 | -0.4 | 1 | -2.0 | 1 | 3930 | 92.4 |
| 6 | rag_paper_unixcoder | competitor | 47.4 | -38.9 | 6.06e-48* | -37.2 | 7.86e-43* | -38.9 | 2.34e-47* | 1315 | 38.1 |
| 7 | no_context | baseline | 0.0 | -86.3 | 6.3e-140* | -84.6 | 3.22e-137* | -86.3 | 6.3e-140* | 237 | 0.0 |

`*` = p (Holm) < 0,05. Δ dalam poin persen.

### Per ambang BLEU

| run | ≥0.5 | ≥0.6 | ≥0.7 | ≥0.8 | ≥0.9 | ≥1.0 | rata-rata 0,0–1,0 |
|---|---|---|---|---|---|---|---|
| LM_only@4096 | **89.3** | **87.8** | **87.4** | **86.5** | **85.0** | **77.0** | 88.1 |
| HLCS@4096 | 89.1 | 87.6 | 87.2 | 86.3 | 84.4 | 76.1 | 87.8 |
| rag_fn_bm25_plus@4096 | 88.5 | 87.4 | 86.9 | 86.3 | 84.3 | 75.9 | 87.4 |
| full | 86.9 | 85.4 | 84.8 | 84.6 | 83.5 | 75.9 | 85.9 |
| longcodezip_1.5b@4096 | 87.6 | 85.7 | 85.0 | 84.3 | 82.2 | 75.9 | 86.5 |
| rag_paper_unixcoder | 55.6 | 52.0 | 49.6 | 47.4 | 45.2 | 40.6 | 57.6 |
| no_context | 1.7 | 0.6 | 0.2 | 0.0 | 0.0 | 0.0 | 8.4 |

Tebal = terbaik di ambang itu.

### Per bahasa

| run | cpp | go | java | python | rust | typescript | menang di |
|---|---|---|---|---|---|---|---|
| LM_only@4096 | 74.4 | 85.6 | **90.0** | **92.2** | 86.7 | 90.0 | 2/6 |
| HLCS@4096 | **75.6** | 83.3 | 85.6 | 91.1 | **87.8** | **94.4** | 3/6 |
| rag_fn_bm25_plus@4096 | 73.3 | 87.8 | 87.8 | 90.0 | 84.4 | **94.4** | 1/6 |
| full | 73.3 | 87.8 | 88.9 | 84.4 | 82.2 | 91.1 | 0/6 |
| longcodezip_1.5b@4096 | 73.3 | **91.1** | 86.7 | 87.8 | 85.6 | 81.1 | 1/6 |
| rag_paper_unixcoder | 47.8 | 52.2 | 56.7 | 43.3 | 37.8 | 46.7 | 0/6 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0/6 |

Menang = skor tertinggi di bahasa itu (seri dihitung menang).

### Per kelompok tumpang-tindih kata

| run | low (n=174) | medium (n=180) | high (n=186) | terburuk |
|---|---|---|---|---|
| LM_only@4096 | 79.3 | 87.8 | 91.9 | 79.3 |
| HLCS@4096 | 79.3 | 86.1 | 93.0 | 79.3 |
| rag_fn_bm25_plus@4096 | 75.9 | 88.3 | 94.1 | 75.9 |
| full | 73.6 | 89.4 | 90.3 | 73.6 |
| longcodezip_1.5b@4096 | 74.1 | 85.6 | 92.5 | 74.1 |
| rag_paper_unixcoder | 46.6 | 48.9 | 46.8 | 46.6 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 |

### Biaya per tugas (rata-rata)

| run | token input penjawab | token LLM tambahan | token kompresor/penilai | detik |
|---|---|---|---|---|
| no_context | 237 | 0 | 0 | 4.78 |
| rag_paper_unixcoder | 1315 | 0 | 27739 | 6.85 |
| longcodezip_1.5b@4096 | 3930 | 0 | 25832 | 15.05 |
| LM_only@4096 | 4099 | 0 | 16896 | 11.08 |
| HLCS@4096 | 4114 | 0 | 16896 | 11.05 |
| rag_fn_bm25_plus@4096 | 4118 | 0 | 0 | 6.09 |
| full | 15374 | 0 | 0 | 12.10 |

Token kompresor/penilai memakai tokenizer model kompresor itu sendiri (dicatat terpisah). Detik = bangun konteks + panggilan LLM + tahap kompresi.

### Peringkat per metrik

| run | pass@1 | rata-rata BLEU | menang bahasa | kelompok terburuk | token input | token tambahan | detik | rata-rata peringkat |
|---|---|---|---|---|---|---|---|---|
| LM_only@4096 | 1 | 1 | 2 | 1 | 4 | 4 | 5 | 2.6 |
| HLCS@4096 | 2 | 2 | 1 | 1 | 5 | 4 | 4 | 2.7 |
| rag_fn_bm25_plus@4096 | 2 | 3 | 3 | 3 | 6 | 1 | 2 | 2.9 |
| no_context | 7 | 7 | 5 | 7 | 1 | 1 | 1 | 4.1 |
| longcodezip_1.5b@4096 | 5 | 4 | 3 | 4 | 3 | 6 | 7 | 4.6 |
| full | 4 | 5 | 5 | 5 | 7 | 1 | 6 | 4.7 |
| rag_paper_unixcoder | 6 | 6 | 5 | 6 | 2 | 7 | 3 | 5.0 |

1 = terbaik. Akurasi: makin tinggi makin baik; biaya: makin rendah makin baik. Rata-rata peringkat hanya gambaran, bukan uji statistik.

Tidak ikut di anggaran 4096 karena tugasnya lebih sedikit: rag_fn_bm25@4096 (120 tugas), rag_fn_unixcoder@4096 (120 tugas)
