# Leaderboard sementara (susunan USULAN.md §8)

Dibuat oleh `python -m repoqa_ctx.leaderboard`. Split: **all**. Skor dari `compute_score` asli RepoQA, `ignore_comments=True`. Setiap anggaran dibandingkan pada tugas yang dimiliki **semua** run selesai di anggaran itu. Run tanpa anggaran (full, no_context) ikut di setiap anggaran.

Run selesai: 35. Run belum selesai: 0.

Peran: proposal = usulan, ablation = ablasi, competitor = pesaing, baseline = acuan.

## Anggaran 2048 (600 tugas bersama, 23 run)

### Peringkat utama (pass@1, BLEU ≥ 0,8)

| # | run | peran | pass@1 | Δ vs B5 | p vs B5 (Holm) | Δ vs full | p vs full (Holm) | Δ vs HLCS | p vs HLCS (Holm) | token input | retensi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | HLCS_3_1@2048 | ablation | 88.2 | +4.8 | 8.07e-05* | +3.7 | 0.21 | +0.3 | 1 | 2210 | 95.0 |
| 2 | LM_only@2048 | ablation | 88.0 | +4.7 | 0.00378* | +3.5 | 0.231 | +0.2 | 1 | 2204 | 96.3 |
| 3 | HLCS@2048 | proposal | 87.8 | +4.5 | 0.000788* | +3.3 | 0.231 | - | - | 2210 | 95.8 |
| 3 | HLCS_intersection@2048 | ablation | 87.8 | +4.5 | 0.00188* | +3.3 | 0.231 | +0.0 | 1 | 2207 | 94.8 |
| 5 | HLCS_1_3@2048 | ablation | 87.7 | +4.3 | 0.00188* | +3.2 | 0.231 | -0.2 | 1 | 2207 | 96.2 |
| 6 | full | baseline | 84.5 | +1.2 | 0.663 | - | - | -3.3 | 0.199 | 15370 | 100.0 |
| 7 | rag_fn_bm25_plus@2048 | competitor | 83.3 | - | - | -1.2 | 0.555 | -4.5 | 0.000718* | 2211 | 89.8 |
| 8 | longcodezip_1.5b@2048 | competitor | 81.3 | -2.0 | 0.663 | -3.2 | 0.231 | -6.5 | 0.000919* | 1970 | 85.5 |
| 9 | longcodezip_0.5b@2048 | competitor | 80.8 | -2.5 | 0.663 | -3.7 | 0.231 | -7.0 | 0.000718* | 2009 | 82.3 |
| 10 | B5_all_chunks@2048 | ablation | 79.7 | -3.7 | 0.0563 | -4.8 | 0.0634 | -8.2 | 7.66e-06* | 2259 | 86.0 |
| 11 | B5_no_stopwords@2048 | ablation | 72.0 | -11.3 | 7.77e-13* | -12.5 | 1.02e-08* | -15.8 | 8.37e-19* | 2215 | 77.8 |
| 12 | rag_sw_bm25_256@2048 | baseline | 63.8 | -19.5 | 5.59e-18* | -20.7 | 9.64e-20* | -24.0 | 1.72e-27* | 2177 | 65.3 |
| 13 | rag_sw_bm25_512@2048 | baseline | 61.3 | -22.0 | 5.51e-22* | -23.2 | 6.45e-24* | -26.5 | 1.41e-31* | 2052 | 64.3 |
| 14 | longllmlingua@2048 | competitor | 61.0 | -22.3 | 3.97e-18* | -23.5 | 2.39e-24* | -26.8 | 8.39e-30* | 2162 | 8.8 |
| 15 | rag_fn_bm25@2048 | baseline | 60.7 | -22.7 | 6.11e-27* | -23.8 | 2.09e-25* | -27.2 | 6.55e-34* | 2262 | 64.2 |
| 16 | rag_sw_unixcoder@2048 | competitor | 57.2 | -26.2 | 2.79e-26* | -27.3 | 9.14e-29* | -30.7 | 6.34e-38* | 2245 | 46.5 |
| 17 | rag_paper_unixcoder | competitor | 48.5 | -34.8 | 3.24e-41* | -36.0 | 8.63e-45* | -39.3 | 2.65e-53* | 1336 | 38.5 |
| 18 | rag_fn_unixcoder@2048 | competitor | 45.7 | -37.7 | 4.79e-43* | -38.8 | 9.13e-48* | -42.2 | 1.06e-56* | 2231 | 45.2 |
| 19 | random_line@2048 | baseline | 4.5 | -78.8 | 4.22e-136* | -80.0 | 1.06e-136* | -83.3 | 1.38e-147* | 2219 | 0.7 |
| 20 | llmlingua2_no_newline@2048 | baseline | 1.7 | -81.7 | 9.08e-143* | -82.8 | 1.16e-146* | -86.2 | 1.15e-152* | 2138 | 0.2 |
| 21 | llmlingua2@2048 | baseline | 0.8 | -82.5 | 3.91e-148* | -83.7 | 3.86e-148* | -87.0 | 2.91e-156* | 2200 | 0.0 |
| 22 | random_token@2048 | baseline | 0.2 | -83.2 | 2.57e-149* | -84.3 | 2e-151* | -87.7 | 1.91e-157* | 2240 | 0.0 |
| 23 | no_context | baseline | 0.0 | -83.3 | 1.34e-149* | -84.5 | 1.05e-151* | -87.8 | 1e-157* | 237 | 0.0 |

`*` = p (Holm) < 0,05. Δ dalam poin persen.

### Per ambang BLEU

| run | ≥0.5 | ≥0.6 | ≥0.7 | ≥0.8 | ≥0.9 | ≥1.0 | rata-rata 0,0–1,0 |
|---|---|---|---|---|---|---|---|
| HLCS_3_1@2048 | 90.2 | 88.8 | **88.7** | **88.2** | **86.5** | **79.7** | 89.3 |
| LM_only@2048 | **90.5** | 88.8 | 88.3 | 88.0 | 86.3 | 79.2 | 89.5 |
| HLCS@2048 | 90.2 | 88.7 | 88.5 | 87.8 | 85.8 | 78.8 | 89.2 |
| HLCS_intersection@2048 | 90.0 | **89.0** | 88.5 | 87.8 | 86.3 | 78.3 | 89.1 |
| HLCS_1_3@2048 | **90.5** | 88.7 | 88.2 | 87.7 | 85.7 | 79.0 | 89.2 |
| full | 86.7 | 85.3 | 84.7 | 84.5 | 83.2 | 75.5 | 85.9 |
| rag_fn_bm25_plus@2048 | 85.8 | 84.5 | 84.3 | 83.3 | 81.5 | 75.0 | 85.3 |
| longcodezip_1.5b@2048 | 84.7 | 82.8 | 82.0 | 81.3 | 78.7 | 74.0 | 84.0 |
| longcodezip_0.5b@2048 | 84.8 | 83.0 | 82.2 | 80.8 | 79.0 | 74.0 | 83.9 |
| B5_all_chunks@2048 | 83.5 | 81.3 | 80.5 | 79.7 | 78.2 | 71.5 | 82.4 |
| B5_no_stopwords@2048 | 74.8 | 73.3 | 72.8 | 72.0 | 70.5 | 64.0 | 74.9 |
| rag_sw_bm25_256@2048 | 70.3 | 67.3 | 65.5 | 63.8 | 61.2 | 55.2 | 69.9 |
| rag_sw_bm25_512@2048 | 66.5 | 65.0 | 63.0 | 61.3 | 59.0 | 53.7 | 67.4 |
| longllmlingua@2048 | 81.5 | 77.2 | 70.5 | 61.0 | 48.0 | 33.7 | 74.2 |
| rag_fn_bm25@2048 | 64.5 | 62.7 | 61.8 | 60.7 | 59.8 | 54.5 | 65.8 |
| rag_sw_unixcoder@2048 | 65.2 | 62.3 | 59.2 | 57.2 | 54.7 | 48.8 | 66.2 |
| rag_paper_unixcoder | 56.7 | 53.3 | 50.7 | 48.5 | 46.0 | 41.3 | 58.5 |
| rag_fn_unixcoder@2048 | 50.2 | 48.8 | 46.7 | 45.7 | 43.3 | 40.5 | 53.8 |
| random_line@2048 | 12.3 | 9.0 | 6.3 | 4.5 | 3.0 | 2.5 | 22.4 |
| llmlingua2_no_newline@2048 | 5.8 | 4.2 | 2.7 | 1.7 | 1.3 | 1.0 | 15.3 |
| llmlingua2@2048 | 4.3 | 2.5 | 1.8 | 0.8 | 0.7 | 0.5 | 13.2 |
| random_token@2048 | 3.0 | 1.5 | 0.7 | 0.2 | 0.0 | 0.0 | 11.6 |
| no_context | 1.5 | 0.5 | 0.2 | 0.0 | 0.0 | 0.0 | 8.5 |

Tebal = terbaik di ambang itu.

### Per bahasa

| run | cpp | go | java | python | rust | typescript | menang di |
|---|---|---|---|---|---|---|---|
| HLCS_3_1@2048 | **76.0** | 92.0 | 90.0 | 89.0 | 88.0 | **94.0** | 2/6 |
| LM_only@2048 | 74.0 | 93.0 | 88.0 | **90.0** | 90.0 | 93.0 | 1/6 |
| HLCS@2048 | 74.0 | 89.0 | 90.0 | **90.0** | **91.0** | 93.0 | 2/6 |
| HLCS_intersection@2048 | 73.0 | 91.0 | **92.0** | 89.0 | 88.0 | **94.0** | 2/6 |
| HLCS_1_3@2048 | 74.0 | 91.0 | 89.0 | 89.0 | 90.0 | 93.0 | 0/6 |
| full | **76.0** | 88.0 | 88.0 | 82.0 | 81.0 | 92.0 | 1/6 |
| rag_fn_bm25_plus@2048 | 72.0 | 87.0 | 83.0 | 86.0 | 82.0 | 90.0 | 0/6 |
| longcodezip_1.5b@2048 | 74.0 | **94.0** | 89.0 | 86.0 | 79.0 | 66.0 | 1/6 |
| longcodezip_0.5b@2048 | 69.0 | 92.0 | 86.0 | 85.0 | 80.0 | 73.0 | 0/6 |
| B5_all_chunks@2048 | 71.0 | 87.0 | 72.0 | 83.0 | 73.0 | 92.0 | 0/6 |
| B5_no_stopwords@2048 | 62.0 | 77.0 | 72.0 | 72.0 | 63.0 | 86.0 | 0/6 |
| rag_sw_bm25_256@2048 | 45.0 | 64.0 | 69.0 | 68.0 | 55.0 | 82.0 | 0/6 |
| rag_sw_bm25_512@2048 | 43.0 | 66.0 | 62.0 | 68.0 | 52.0 | 77.0 | 0/6 |
| longllmlingua@2048 | 49.0 | 72.0 | 62.0 | 45.0 | 71.0 | 67.0 | 0/6 |
| rag_fn_bm25@2048 | 46.0 | 74.0 | 56.0 | 72.0 | 38.0 | 78.0 | 0/6 |
| rag_sw_unixcoder@2048 | 55.0 | 63.0 | 68.0 | 47.0 | 48.0 | 62.0 | 0/6 |
| rag_paper_unixcoder | 52.0 | 55.0 | 57.0 | 41.0 | 40.0 | 46.0 | 0/6 |
| rag_fn_unixcoder@2048 | 39.0 | 72.0 | 17.0 | 56.0 | 51.0 | 39.0 | 0/6 |
| random_line@2048 | 2.0 | 3.0 | 9.0 | 3.0 | 6.0 | 4.0 | 0/6 |
| llmlingua2_no_newline@2048 | 3.0 | 3.0 | 4.0 | 0.0 | 0.0 | 0.0 | 0/6 |
| llmlingua2@2048 | 0.0 | 2.0 | 2.0 | 1.0 | 0.0 | 0.0 | 0/6 |
| random_token@2048 | 0.0 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 0/6 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0/6 |

Menang = skor tertinggi di bahasa itu (seri dihitung menang).

### Per kelompok tumpang-tindih kata

| run | low (n=201) | medium (n=203) | high (n=196) | terburuk |
|---|---|---|---|---|
| HLCS_3_1@2048 | 81.6 | 88.7 | 94.4 | 81.6 |
| LM_only@2048 | 80.1 | 90.6 | 93.4 | 80.1 |
| HLCS@2048 | 82.6 | 88.7 | 92.3 | 82.6 |
| HLCS_intersection@2048 | 80.6 | 88.7 | 94.4 | 80.6 |
| HLCS_1_3@2048 | 81.6 | 89.2 | 92.3 | 81.6 |
| full | 74.1 | 88.7 | 90.8 | 74.1 |
| rag_fn_bm25_plus@2048 | 67.7 | 90.1 | 92.3 | 67.7 |
| longcodezip_1.5b@2048 | 75.6 | 84.2 | 84.2 | 75.6 |
| longcodezip_0.5b@2048 | 73.6 | 79.8 | 89.3 | 73.6 |
| B5_all_chunks@2048 | 60.7 | 84.7 | 93.9 | 60.7 |
| B5_no_stopwords@2048 | 50.7 | 78.3 | 87.2 | 50.7 |
| rag_sw_bm25_256@2048 | 47.8 | 67.0 | 77.0 | 47.8 |
| rag_sw_bm25_512@2048 | 40.3 | 65.0 | 79.1 | 40.3 |
| longllmlingua@2048 | 57.7 | 59.6 | 65.8 | 57.7 |
| rag_fn_bm25@2048 | 35.3 | 64.5 | 82.7 | 35.3 |
| rag_sw_unixcoder@2048 | 52.2 | 60.6 | 58.7 | 52.2 |
| rag_paper_unixcoder | 46.8 | 50.7 | 48.0 | 46.8 |
| rag_fn_unixcoder@2048 | 40.8 | 50.2 | 45.9 | 40.8 |
| random_line@2048 | 6.5 | 4.9 | 2.0 | 2.0 |
| llmlingua2_no_newline@2048 | 2.5 | 2.0 | 0.5 | 0.5 |
| llmlingua2@2048 | 0.5 | 1.0 | 1.0 | 0.5 |
| random_token@2048 | 0.5 | 0.0 | 0.0 | 0.0 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 |

### Biaya per tugas (rata-rata)

| run | token input penjawab | token LLM tambahan | token kompresor/penilai | detik |
|---|---|---|---|---|
| no_context | 237 | 0 | 0 | 4.75 |
| rag_paper_unixcoder | 1336 | 0 | 27654 | 6.94 |
| longcodezip_1.5b@2048 | 1970 | 0 | 25729 | 13.44 |
| longcodezip_0.5b@2048 | 2009 | 0 | 25729 | 12.11 |
| rag_sw_bm25_512@2048 | 2052 | 0 | 0 | 6.03 |
| llmlingua2_no_newline@2048 | 2138 | 0 | 14888 | 9.94 |
| longllmlingua@2048 | 2162 | 0 | 11525 | 51.83 |
| rag_sw_bm25_256@2048 | 2177 | 0 | 0 | 5.83 |
| llmlingua2@2048 | 2200 | 0 | 14888 | 10.68 |
| LM_only@2048 | 2204 | 0 | 16663 | 10.37 |
| HLCS_1_3@2048 | 2207 | 0 | 16663 | 10.38 |
| HLCS_intersection@2048 | 2207 | 0 | 16663 | 10.39 |
| HLCS@2048 | 2210 | 0 | 16663 | 10.33 |
| HLCS_3_1@2048 | 2210 | 0 | 16663 | 10.37 |
| rag_fn_bm25_plus@2048 | 2211 | 0 | 0 | 5.56 |
| B5_no_stopwords@2048 | 2215 | 0 | 0 | 5.74 |
| random_line@2048 | 2219 | 0 | 0 | 6.26 |
| rag_fn_unixcoder@2048 | 2231 | 0 | 10120 | 6.69 |
| random_token@2048 | 2240 | 0 | 0 | 6.34 |
| rag_sw_unixcoder@2048 | 2245 | 0 | 27654 | 7.56 |
| B5_all_chunks@2048 | 2259 | 0 | 0 | 5.88 |
| rag_fn_bm25@2048 | 2262 | 0 | 0 | 6.21 |
| full | 15370 | 0 | 0 | 12.12 |

Token kompresor/penilai memakai tokenizer model kompresor itu sendiri (dicatat terpisah). Detik = bangun konteks + panggilan LLM + tahap kompresi.

### Peringkat per metrik

| run | pass@1 | rata-rata BLEU | menang bahasa | kelompok terburuk | token input | token tambahan | detik | rata-rata peringkat |
|---|---|---|---|---|---|---|---|---|
| rag_fn_bm25_plus@2048 | 7 | 7 | 7 | 9 | 15 | 1 | 2 | 6.9 |
| HLCS_3_1@2048 | 1 | 2 | 1 | 2 | 14 | 15 | 15 | 7.1 |
| HLCS@2048 | 3 | 3 | 1 | 1 | 13 | 15 | 14 | 7.1 |
| LM_only@2048 | 2 | 1 | 4 | 5 | 10 | 15 | 16 | 7.6 |
| HLCS_intersection@2048 | 3 | 5 | 1 | 4 | 12 | 15 | 18 | 8.3 |
| rag_sw_bm25_256@2048 | 12 | 13 | 7 | 14 | 8 | 1 | 4 | 8.4 |
| HLCS_1_3@2048 | 5 | 4 | 7 | 2 | 11 | 15 | 17 | 8.7 |
| B5_no_stopwords@2048 | 11 | 11 | 7 | 13 | 16 | 1 | 3 | 8.9 |
| rag_sw_bm25_512@2048 | 13 | 14 | 7 | 17 | 5 | 1 | 6 | 9.0 |
| B5_all_chunks@2048 | 10 | 10 | 7 | 10 | 21 | 1 | 5 | 9.1 |
| full | 6 | 6 | 4 | 7 | 23 | 1 | 21 | 9.7 |
| longcodezip_1.5b@2048 | 8 | 8 | 4 | 6 | 3 | 20 | 22 | 10.1 |
| longcodezip_0.5b@2048 | 9 | 9 | 7 | 8 | 4 | 20 | 20 | 11.0 |
| no_context | 23 | 23 | 7 | 22 | 1 | 1 | 1 | 11.1 |
| longllmlingua@2048 | 14 | 12 | 7 | 11 | 7 | 12 | 23 | 12.3 |
| rag_fn_bm25@2048 | 15 | 16 | 7 | 18 | 22 | 1 | 7 | 12.3 |
| random_line@2048 | 19 | 19 | 7 | 19 | 17 | 1 | 8 | 12.9 |
| rag_paper_unixcoder | 17 | 17 | 7 | 15 | 2 | 22 | 11 | 13.0 |
| rag_fn_unixcoder@2048 | 18 | 18 | 7 | 16 | 18 | 11 | 10 | 14.0 |
| llmlingua2_no_newline@2048 | 20 | 20 | 7 | 20 | 6 | 13 | 13 | 14.1 |
| random_token@2048 | 22 | 22 | 7 | 22 | 19 | 1 | 9 | 14.6 |
| rag_sw_unixcoder@2048 | 16 | 15 | 7 | 12 | 20 | 22 | 12 | 14.9 |
| llmlingua2@2048 | 21 | 21 | 7 | 21 | 9 | 13 | 19 | 15.9 |

1 = terbaik. Akurasi: makin tinggi makin baik; biaya: makin rendah makin baik. Rata-rata peringkat hanya gambaran, bukan uji statistik.

## Anggaran 1024 (600 tugas bersama, 7 run)

### Peringkat utama (pass@1, BLEU ≥ 0,8)

| # | run | peran | pass@1 | Δ vs B5 | p vs B5 (Holm) | Δ vs full | p vs full (Holm) | Δ vs HLCS | p vs HLCS (Holm) | token input | retensi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LM_only@1024 | ablation | 88.5 | +10.7 | 4.6e-11* | +4.0 | 0.0297* | +3.0 | 0.0158* | 1225 | 95.0 |
| 2 | HLCS@1024 | proposal | 85.5 | +7.7 | 6.75e-08* | +1.0 | 0.637 | - | - | 1227 | 91.7 |
| 3 | full | baseline | 84.5 | +6.7 | 0.000695* | - | - | -1.0 | 0.637 | 15370 | 100.0 |
| 4 | rag_fn_bm25_plus@1024 | competitor | 77.8 | - | - | -6.7 | 0.00209* | -7.7 | 6.75e-08* | 1229 | 83.7 |
| 5 | longcodezip_1.5b@1024 | competitor | 64.8 | -13.0 | 2.06e-07* | -19.7 | 1.43e-17* | -20.7 | 4.88e-19* | 1035 | 64.2 |
| 6 | rag_paper_unixcoder | competitor | 48.5 | -29.3 | 1.55e-30* | -36.0 | 2.7e-45* | -37.0 | 7.51e-48* | 1336 | 38.5 |
| 7 | no_context | baseline | 0.0 | -77.8 | 3.15e-140* | -84.5 | 2.86e-152* | -85.5 | 4.48e-154* | 237 | 0.0 |

`*` = p (Holm) < 0,05. Δ dalam poin persen.

### Per ambang BLEU

| run | ≥0.5 | ≥0.6 | ≥0.7 | ≥0.8 | ≥0.9 | ≥1.0 | rata-rata 0,0–1,0 |
|---|---|---|---|---|---|---|---|
| LM_only@1024 | **91.3** | **89.7** | **89.3** | **88.5** | **86.8** | **79.0** | 90.0 |
| HLCS@1024 | 88.0 | 86.8 | 86.3 | 85.5 | 83.8 | 76.5 | 87.1 |
| full | 86.7 | 85.3 | 84.7 | 84.5 | 83.2 | 75.5 | 85.9 |
| rag_fn_bm25_plus@1024 | 80.8 | 79.3 | 78.7 | 77.8 | 75.8 | 69.0 | 80.3 |
| longcodezip_1.5b@1024 | 69.5 | 67.7 | 66.0 | 64.8 | 62.5 | 59.3 | 70.0 |
| rag_paper_unixcoder | 56.7 | 53.3 | 50.7 | 48.5 | 46.0 | 41.3 | 58.5 |
| no_context | 1.5 | 0.5 | 0.2 | 0.0 | 0.0 | 0.0 | 8.5 |

Tebal = terbaik di ambang itu.

### Per bahasa

| run | cpp | go | java | python | rust | typescript | menang di |
|---|---|---|---|---|---|---|---|
| LM_only@1024 | **76.0** | **92.0** | 86.0 | **92.0** | **92.0** | **93.0** | 5/6 |
| HLCS@1024 | 74.0 | 87.0 | 87.0 | 88.0 | 85.0 | 92.0 | 0/6 |
| full | **76.0** | 88.0 | **88.0** | 82.0 | 81.0 | 92.0 | 2/6 |
| rag_fn_bm25_plus@1024 | 67.0 | 83.0 | 77.0 | 84.0 | 71.0 | 85.0 | 0/6 |
| longcodezip_1.5b@1024 | 47.0 | 83.0 | 71.0 | 79.0 | 68.0 | 41.0 | 0/6 |
| rag_paper_unixcoder | 52.0 | 55.0 | 57.0 | 41.0 | 40.0 | 46.0 | 0/6 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0/6 |

Menang = skor tertinggi di bahasa itu (seri dihitung menang).

### Per kelompok tumpang-tindih kata

| run | low (n=201) | medium (n=203) | high (n=196) | terburuk |
|---|---|---|---|---|
| LM_only@1024 | 83.1 | 88.2 | 94.4 | 83.1 |
| HLCS@1024 | 79.6 | 85.7 | 91.3 | 79.6 |
| full | 74.1 | 88.7 | 90.8 | 74.1 |
| rag_fn_bm25_plus@1024 | 62.2 | 82.3 | 89.3 | 62.2 |
| longcodezip_1.5b@1024 | 56.7 | 68.5 | 69.4 | 56.7 |
| rag_paper_unixcoder | 46.8 | 50.7 | 48.0 | 46.8 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 |

### Biaya per tugas (rata-rata)

| run | token input penjawab | token LLM tambahan | token kompresor/penilai | detik |
|---|---|---|---|---|
| no_context | 237 | 0 | 0 | 4.75 |
| longcodezip_1.5b@1024 | 1035 | 0 | 25729 | 21.02 |
| LM_only@1024 | 1225 | 0 | 16663 | 9.92 |
| HLCS@1024 | 1227 | 0 | 16663 | 10.04 |
| rag_fn_bm25_plus@1024 | 1229 | 0 | 0 | 5.22 |
| rag_paper_unixcoder | 1336 | 0 | 27654 | 6.94 |
| full | 15370 | 0 | 0 | 12.12 |

Token kompresor/penilai memakai tokenizer model kompresor itu sendiri (dicatat terpisah). Detik = bangun konteks + panggilan LLM + tahap kompresi.

### Peringkat per metrik

| run | pass@1 | rata-rata BLEU | menang bahasa | kelompok terburuk | token input | token tambahan | detik | rata-rata peringkat |
|---|---|---|---|---|---|---|---|---|
| LM_only@1024 | 1 | 1 | 1 | 1 | 3 | 4 | 4 | 2.1 |
| HLCS@1024 | 2 | 2 | 3 | 2 | 4 | 4 | 5 | 3.1 |
| rag_fn_bm25_plus@1024 | 4 | 4 | 3 | 4 | 5 | 1 | 2 | 3.3 |
| full | 3 | 3 | 2 | 3 | 7 | 1 | 6 | 3.6 |
| no_context | 7 | 7 | 3 | 7 | 1 | 1 | 1 | 3.9 |
| longcodezip_1.5b@1024 | 5 | 5 | 3 | 5 | 2 | 6 | 7 | 4.7 |
| rag_paper_unixcoder | 6 | 6 | 3 | 6 | 6 | 7 | 3 | 5.3 |

1 = terbaik. Akurasi: makin tinggi makin baik; biaya: makin rendah makin baik. Rata-rata peringkat hanya gambaran, bukan uji statistik.

Tidak ikut di anggaran 1024 karena tugasnya lebih sedikit: rag_fn_bm25@1024 (120 tugas), rag_fn_unixcoder@1024 (120 tugas)

## Anggaran 4096 (600 tugas bersama, 7 run)

### Peringkat utama (pass@1, BLEU ≥ 0,8)

| # | run | peran | pass@1 | Δ vs B5 | p vs B5 (Holm) | Δ vs full | p vs full (Holm) | Δ vs HLCS | p vs HLCS (Holm) | token input | retensi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | HLCS@4096 | proposal | 87.0 | +0.7 | 1 | +2.5 | 0.457 | - | - | 4102 | 97.3 |
| 2 | LM_only@4096 | ablation | 86.8 | +0.5 | 1 | +2.3 | 0.457 | -0.2 | 1 | 4087 | 97.5 |
| 3 | rag_fn_bm25_plus@4096 | competitor | 86.3 | - | - | +1.8 | 0.589 | -0.7 | 1 | 4108 | 94.0 |
| 4 | full | baseline | 84.5 | -1.8 | 0.948 | - | - | -2.5 | 0.372 | 15370 | 100.0 |
| 5 | longcodezip_1.5b@4096 | competitor | 84.2 | -2.2 | 0.948 | -0.3 | 0.914 | -2.8 | 0.372 | 3923 | 92.2 |
| 6 | rag_paper_unixcoder | competitor | 48.5 | -37.8 | 8.54e-51* | -36.0 | 2.7e-45* | -38.5 | 7.15e-52* | 1336 | 38.5 |
| 7 | no_context | baseline | 0.0 | -86.3 | 1.4e-155* | -84.5 | 2.86e-152* | -87.0 | 8.74e-157* | 237 | 0.0 |

`*` = p (Holm) < 0,05. Δ dalam poin persen.

### Per ambang BLEU

| run | ≥0.5 | ≥0.6 | ≥0.7 | ≥0.8 | ≥0.9 | ≥1.0 | rata-rata 0,0–1,0 |
|---|---|---|---|---|---|---|---|
| HLCS@4096 | **89.7** | **88.3** | **87.8** | **87.0** | **85.0** | 77.0 | 88.5 |
| LM_only@4096 | 89.5 | 88.2 | 87.7 | 86.8 | **85.0** | **77.3** | 88.4 |
| rag_fn_bm25_plus@4096 | 88.8 | 87.5 | 86.8 | 86.3 | 84.2 | 76.2 | 87.7 |
| full | 86.7 | 85.3 | 84.7 | 84.5 | 83.2 | 75.5 | 85.9 |
| longcodezip_1.5b@4096 | 87.3 | 85.7 | 84.8 | 84.2 | 81.8 | 75.8 | 86.3 |
| rag_paper_unixcoder | 56.7 | 53.3 | 50.7 | 48.5 | 46.0 | 41.3 | 58.5 |
| no_context | 1.5 | 0.5 | 0.2 | 0.0 | 0.0 | 0.0 | 8.5 |

Tebal = terbaik di ambang itu.

### Per bahasa

| run | cpp | go | java | python | rust | typescript | menang di |
|---|---|---|---|---|---|---|---|
| HLCS@4096 | **77.0** | 85.0 | 86.0 | **90.0** | **89.0** | **95.0** | 4/6 |
| LM_only@4096 | 76.0 | 86.0 | **90.0** | **90.0** | 88.0 | 91.0 | 2/6 |
| rag_fn_bm25_plus@4096 | 75.0 | 88.0 | 87.0 | 87.0 | 86.0 | **95.0** | 1/6 |
| full | 76.0 | 88.0 | 88.0 | 82.0 | 81.0 | 92.0 | 0/6 |
| longcodezip_1.5b@4096 | 76.0 | **91.0** | 87.0 | 87.0 | 84.0 | 80.0 | 1/6 |
| rag_paper_unixcoder | 52.0 | 55.0 | 57.0 | 41.0 | 40.0 | 46.0 | 0/6 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0/6 |

Menang = skor tertinggi di bahasa itu (seri dihitung menang).

### Per kelompok tumpang-tindih kata

| run | low (n=201) | medium (n=203) | high (n=196) | terburuk |
|---|---|---|---|---|
| HLCS@4096 | 80.6 | 87.2 | 93.4 | 80.6 |
| LM_only@4096 | 80.1 | 88.2 | 92.3 | 80.1 |
| rag_fn_bm25_plus@4096 | 76.1 | 88.7 | 94.4 | 76.1 |
| full | 74.1 | 88.7 | 90.8 | 74.1 |
| longcodezip_1.5b@4096 | 75.1 | 84.7 | 92.9 | 75.1 |
| rag_paper_unixcoder | 46.8 | 50.7 | 48.0 | 46.8 |
| no_context | 0.0 | 0.0 | 0.0 | 0.0 |

### Biaya per tugas (rata-rata)

| run | token input penjawab | token LLM tambahan | token kompresor/penilai | detik |
|---|---|---|---|---|
| no_context | 237 | 0 | 0 | 4.75 |
| rag_paper_unixcoder | 1336 | 0 | 27654 | 6.94 |
| longcodezip_1.5b@4096 | 3923 | 0 | 25729 | 15.13 |
| LM_only@4096 | 4087 | 0 | 16663 | 11.10 |
| HLCS@4096 | 4102 | 0 | 16663 | 11.08 |
| rag_fn_bm25_plus@4096 | 4108 | 0 | 0 | 6.15 |
| full | 15370 | 0 | 0 | 12.12 |

Token kompresor/penilai memakai tokenizer model kompresor itu sendiri (dicatat terpisah). Detik = bangun konteks + panggilan LLM + tahap kompresi.

### Peringkat per metrik

| run | pass@1 | rata-rata BLEU | menang bahasa | kelompok terburuk | token input | token tambahan | detik | rata-rata peringkat |
|---|---|---|---|---|---|---|---|---|
| HLCS@4096 | 1 | 1 | 1 | 1 | 5 | 4 | 4 | 2.4 |
| LM_only@4096 | 2 | 2 | 2 | 2 | 4 | 4 | 5 | 3.0 |
| rag_fn_bm25_plus@4096 | 3 | 3 | 3 | 3 | 6 | 1 | 2 | 3.0 |
| no_context | 7 | 7 | 5 | 7 | 1 | 1 | 1 | 4.1 |
| longcodezip_1.5b@4096 | 5 | 4 | 3 | 4 | 3 | 6 | 7 | 4.6 |
| full | 4 | 5 | 5 | 5 | 7 | 1 | 6 | 4.7 |
| rag_paper_unixcoder | 6 | 6 | 5 | 6 | 2 | 7 | 3 | 5.0 |

1 = terbaik. Akurasi: makin tinggi makin baik; biaya: makin rendah makin baik. Rata-rata peringkat hanya gambaran, bukan uji statistik.

Tidak ikut di anggaran 4096 karena tugasnya lebih sedikit: rag_fn_bm25@4096 (120 tugas), rag_fn_unixcoder@4096 (120 tugas)
