Split: all. pass@1 = ignore_comments=True (main, as in the LongCodeZip paper); pass@1_raw = ignore_comments=False (RepoQA default). Threshold 0.8.

| strategy | track | params | budget | model | mode | n | pass@1 | pass@1_raw | ctx_tokens | ratio | input_tokens | calls | index_tokens | latency_s | retention | compress_tokens | compress_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| full | - | - | - | qwen2.5-coder:7b-instruct | run | 600 | 84.5% | 84.0% | 15134 | 1.0x | 15370 | 1.00 | - | 12.12 | 100.0% | - | - |
| no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 600 | 0.0% | 0.0% | 0 | - | 237 | 1.00 | - | 4.75 | 0.0% | - | - |
| rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 53.3% | 52.5% | 1010 | 14.7x | 1248 | 1.00 | - | 5.84 | 52.5% | - | - |
| rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 60.7% | 60.5% | 2026 | 7.5x | 2262 | 1.00 | - | 6.21 | 64.2% | - | - |
| rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 69.2% | 68.3% | 4005 | 3.7x | 4243 | 1.00 | - | 7.19 | 74.2% | - | - |
| rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 73.3% | 71.7% | 995 | 14.9x | 1233 | 1.00 | - | 5.38 | 81.7% | - | - |
| rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 600 | 77.8% | 77.5% | 993 | 15.2x | 1229 | 1.00 | - | 5.22 | 83.7% | - | - |
| rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 83.3% | 83.2% | 1975 | 7.7x | 2211 | 1.00 | - | 5.56 | 89.8% | - | - |
| rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 82.5% | 81.7% | 3822 | 3.9x | 4059 | 1.00 | - | 6.31 | 94.2% | - | - |
| rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 600 | 86.3% | 86.2% | 3872 | 3.9x | 4108 | 1.00 | - | 6.15 | 94.0% | - | - |
| struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 74.8% | 74.8% | 1974 | 7.7x | 2210 | 1.00 | - | 5.64 | 82.0% | - | - |
| struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 76.8% | 76.7% | 1991 | 7.6x | 2227 | 1.00 | - | 5.51 | 83.0% | - | - |
| struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 70.8% | 70.8% | 991 | 14.9x | 1229 | 1.00 | - | 5.21 | 72.5% | - | - |
| struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 76.3% | 76.5% | 1973 | 7.7x | 2209 | 1.00 | - | 5.59 | 83.0% | - | - |
| struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 80.8% | 80.8% | 3818 | 3.9x | 4056 | 1.00 | - | 6.37 | 90.0% | - | - |
| index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 67.5% | 66.7% | 502 | 29.5x | 3106 | 2.00 | - | 11.97 | 70.8% | - | - |
| index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 69.5% | 69.2% | 658 | 23.0x | 3617 | 2.00 | - | 12.22 | 73.0% | - | - |
| index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 70.8% | 70.0% | 882 | 16.8x | 3487 | 2.00 | - | 12.13 | 75.0% | - | - |
| index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 69.2% | 68.8% | 670 | 22.6x | 4006 | 2.00 | - | 12.49 | 73.0% | - | - |
| cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 70.0% | 69.2% | 406 | 36.5x | 1690 | 2.00 | - | 10.89 | 74.2% | - | - |
| cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 73.3% | 73.0% | 512 | 29.6x | 1838 | 2.00 | - | 10.88 | 77.3% | - | - |
| cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 71.7% | 70.8% | 738 | 20.1x | 2022 | 2.00 | - | 10.94 | 76.7% | - | - |
| adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 69.8% | 69.8% | 228 | 66.3x | 1561 | 2.00 | - | 10.74 | 69.8% | - | - |
| adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 56.7% | 56.5% | 724 | 20.9x | 960 | 1.00 | - | 5.35 | 59.8% | - | - |
| adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 65.5% | 65.0% | 1112 | 13.6x | 1348 | 1.00 | - | 5.35 | 69.7% | - | - |
| hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 77.3% | 77.0% | 508 | 29.8x | 2066 | 3.00 | - | 21.19 | 81.0% | - | - |
| hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 79.0% | 79.0% | 1972 | 7.7x | 2445 | 2.00 | - | 15.96 | 86.0% | - | - |
| pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 76.3% | 76.5% | 1969 | 7.7x | 2969 | 1.93 | - | 10.38 | 82.3% | - | - |
| graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 73.7% | 73.5% | 1971 | 7.7x | 2207 | 1.00 | - | 5.62 | 79.2% | - | - |
| rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 37.5% | 36.7% | 983 | 15.1x | 1222 | 1.00 | - | 5.27 | 37.5% | 10152 | 0.79 |
| rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 45.7% | 44.8% | 1994 | 7.6x | 2231 | 1.00 | - | 5.83 | 45.2% | 10120 | 0.87 |
| rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 62.5% | 60.0% | 3971 | 3.7x | 4209 | 1.00 | - | 6.87 | 60.8% | 10152 | 0.99 |
| longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 80.8% | 80.2% | 1772 | 8.5x | 2009 | 1.00 | - | 5.62 | 82.3% | 25729 | 6.50 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 63.3% | 63.3% | 796 | 18.6x | 1034 | 1.00 | - | 5.11 | 66.7% | 24595 | 6.52 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 600 | 64.8% | 65.0% | 799 | 19.0x | 1035 | 1.00 | - | 5.02 | 64.2% | 25729 | 16.00 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 81.3% | 80.7% | 1734 | 8.7x | 1970 | 1.00 | - | 5.49 | 85.5% | 25729 | 7.95 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 80.8% | 80.0% | 3808 | 3.9x | 4045 | 1.00 | - | 6.88 | 91.7% | 24595 | 6.08 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 600 | 84.2% | 83.7% | 3687 | 4.1x | 3923 | 1.00 | - | 6.33 | 92.2% | 25729 | 8.80 |
| rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 63.8% | 63.3% | 1940 | 7.8x | 2177 | 1.00 | - | 5.83 | 65.3% | - | - |
| rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 61.3% | 61.5% | 1816 | 8.3x | 2052 | 1.00 | - | 6.03 | 64.3% | - | - |
| rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 57.2% | 56.8% | 2009 | 7.5x | 2245 | 1.00 | - | 5.81 | 46.5% | 27654 | 1.76 |
| llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 0.8% | 0.7% | 1964 | 7.7x | 2200 | 1.00 | - | 5.22 | 0.0% | 14888 | 5.46 |
| llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 1.7% | 1.5% | 1901 | 8.0x | 2138 | 1.00 | - | 5.83 | 0.2% | 14888 | 4.11 |
| longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 61.0% | 59.3% | 1926 | 7.9x | 2162 | 1.00 | - | 5.75 | 8.8% | 11525 | 46.08 |
| random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 4.5% | 3.7% | 1983 | 7.6x | 2219 | 1.00 | - | 6.26 | 0.7% | - | - |
| random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 0.2% | 0.2% | 2004 | 7.6x | 2240 | 1.00 | - | 6.34 | 0.0% | - | - |
| rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 79.7% | 79.3% | 2023 | 7.5x | 2259 | 1.00 | - | 5.88 | 86.0% | - | - |
| rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 72.0% | 71.8% | 1979 | 7.6x | 2215 | 1.00 | - | 5.74 | 77.8% | - | - |
| lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 600 | 88.5% | 88.2% | 989 | 15.3x | 1225 | 1.00 | - | 5.05 | 95.0% | 16663 | 4.87 |
| lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 88.0% | 88.0% | 1968 | 7.7x | 2204 | 1.00 | - | 5.50 | 96.3% | 16663 | 4.87 |
| lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 600 | 86.8% | 86.7% | 3851 | 3.9x | 4087 | 1.00 | - | 6.23 | 97.5% | 16663 | 4.87 |
| hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 600 | 85.5% | 85.3% | 991 | 15.3x | 1227 | 1.00 | - | 5.17 | 91.7% | 16663 | 4.87 |
| hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 87.8% | 87.7% | 1974 | 7.7x | 2210 | 1.00 | - | 5.46 | 95.8% | 16663 | 4.87 |
| hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 600 | 87.0% | 86.8% | 3866 | 3.9x | 4102 | 1.00 | - | 6.21 | 97.3% | 16663 | 4.87 |
| hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 87.8% | 87.8% | 1971 | 7.7x | 2207 | 1.00 | - | 5.52 | 94.8% | 16663 | 4.87 |
| hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 87.7% | 87.7% | 1971 | 7.7x | 2207 | 1.00 | - | 5.51 | 96.2% | 16663 | 4.87 |
| hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 600 | 88.2% | 88.0% | 1974 | 7.7x | 2210 | 1.00 | - | 5.50 | 95.0% | 16663 | 4.87 |
| rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 600 | 48.5% | 48.5% | 1100 | 13.8x | 1336 | 1.00 | - | 5.48 | 38.5% | 27654 | 1.45 |
| pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 600 | 67.2% | 67.3% | 244 | 62.0x | 1084 | 1.00 | - | 5.57 | 67.2% | - | - |

Per language:

| lang | strategy | track | params | budget | model | mode | n | pass@1 | pass@1_raw | ctx_tokens | ratio | input_tokens | calls | index_tokens | latency_s | retention | compress_tokens | compress_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cpp | full | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 76.0% | 75.0% | 15284 | 1.0x | 15518 | 1.00 | - | 12.36 | 100.0% | - | - |
| cpp | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 0 | - | 236 | 1.00 | - | 4.51 | 0.0% | - | - |
| cpp | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 25.0% | 25.0% | 1012 | 14.0x | 1250 | 1.00 | - | 5.66 | 30.0% | - | - |
| cpp | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 46.0% | 46.0% | 2031 | 7.5x | 2265 | 1.00 | - | 5.44 | 51.0% | - | - |
| cpp | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 35.0% | 35.0% | 3924 | 3.6x | 4162 | 1.00 | - | 7.58 | 45.0% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 50.0% | 50.0% | 1007 | 14.1x | 1245 | 1.00 | - | 5.17 | 85.0% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 67.0% | 66.0% | 1011 | 15.1x | 1245 | 1.00 | - | 4.83 | 84.0% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 71.0% | 2009 | 7.6x | 2243 | 1.00 | - | 5.24 | 87.0% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 3695 | 3.8x | 3933 | 1.00 | - | 7.09 | 100.0% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 75.0% | 74.0% | 3922 | 3.9x | 4157 | 1.00 | - | 5.92 | 92.0% | - | - |
| cpp | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 60.0% | 59.0% | 2006 | 7.6x | 2241 | 1.00 | - | 5.54 | 78.0% | - | - |
| cpp | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 61.0% | 59.0% | 2021 | 7.6x | 2256 | 1.00 | - | 5.46 | 78.0% | - | - |
| cpp | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 50.0% | 50.0% | 1008 | 14.1x | 1245 | 1.00 | - | 5.15 | 70.0% | - | - |
| cpp | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 62.0% | 62.0% | 2005 | 7.6x | 2239 | 1.00 | - | 5.47 | 78.0% | - | - |
| cpp | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 3692 | 3.8x | 3929 | 1.00 | - | 7.62 | 95.0% | - | - |
| cpp | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 446 | 31.8x | 3541 | 2.00 | - | 12.07 | 65.0% | - | - |
| cpp | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 58.0% | 57.0% | 669 | 22.8x | 3961 | 2.00 | - | 12.34 | 65.0% | - | - |
| cpp | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 616 | 23.0x | 3711 | 2.00 | - | 12.93 | 65.0% | - | - |
| cpp | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 58.0% | 57.0% | 710 | 21.5x | 4254 | 2.00 | - | 12.42 | 66.0% | - | - |
| cpp | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 444 | 31.9x | 1734 | 2.00 | - | 10.77 | 75.0% | - | - |
| cpp | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 59.0% | 59.0% | 550 | 27.8x | 1887 | 2.00 | - | 10.53 | 69.0% | - | - |
| cpp | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 746 | 19.0x | 2036 | 2.00 | - | 10.87 | 80.0% | - | - |
| cpp | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 54.0% | 54.0% | 221 | 69.1x | 1567 | 2.00 | - | 10.17 | 55.0% | - | - |
| cpp | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 46.0% | 45.0% | 682 | 22.4x | 916 | 1.00 | - | 5.40 | 53.0% | - | - |
| cpp | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 49.0% | 47.0% | 997 | 15.3x | 1231 | 1.00 | - | 5.18 | 57.0% | - | - |
| cpp | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 67.0% | 66.0% | 550 | 27.8x | 2128 | 3.00 | - | 21.78 | 74.0% | - | - |
| cpp | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 66.0% | 65.0% | 2000 | 7.6x | 2471 | 2.00 | - | 16.44 | 80.0% | - | - |
| cpp | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 60.0% | 60.0% | 2003 | 7.6x | 3021 | 1.97 | - | 10.07 | 78.0% | - | - |
| cpp | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 53.0% | 52.0% | 2002 | 7.6x | 2237 | 1.00 | - | 5.44 | 67.0% | - | - |
| cpp | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 30.0% | 30.0% | 1019 | 13.9x | 1257 | 1.00 | - | 4.58 | 35.0% | 10690 | 0.74 |
| cpp | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 39.0% | 38.0% | 2034 | 7.5x | 2270 | 1.00 | - | 5.47 | 41.0% | 11418 | 0.98 |
| cpp | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 50.0% | 3942 | 3.6x | 4180 | 1.00 | - | 6.44 | 60.0% | 10690 | 0.91 |
| cpp | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 69.0% | 68.0% | 1895 | 8.1x | 2130 | 1.00 | - | 5.70 | 81.0% | 33748 | 4.54 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 35.0% | 35.0% | 868 | 16.3x | 1105 | 1.00 | - | 4.83 | 55.0% | 28847 | 7.15 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 47.0% | 47.0% | 889 | 17.2x | 1123 | 1.00 | - | 4.97 | 55.0% | 33748 | 7.91 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 74.0% | 73.0% | 1886 | 8.1x | 2120 | 1.00 | - | 5.26 | 90.0% | 33748 | 7.95 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 40.0% | 40.0% | 3815 | 3.7x | 4052 | 1.00 | - | 8.16 | 85.0% | 28847 | 6.92 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 76.0% | 75.0% | 3867 | 4.0x | 4102 | 1.00 | - | 6.51 | 95.0% | 33748 | 7.91 |
| cpp | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 45.0% | 44.0% | 1943 | 7.9x | 2178 | 1.00 | - | 5.69 | 54.0% | - | - |
| cpp | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 43.0% | 43.0% | 1817 | 8.4x | 2052 | 1.00 | - | 6.08 | 52.0% | - | - |
| cpp | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 55.0% | 54.0% | 2011 | 7.6x | 2246 | 1.00 | - | 5.52 | 56.0% | 27960 | 1.79 |
| cpp | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 1952 | 7.8x | 2187 | 1.00 | - | 5.15 | 0.0% | 15490 | 5.31 |
| cpp | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 3.0% | 3.0% | 1900 | 8.0x | 2136 | 1.00 | - | 6.34 | 1.0% | 15490 | 4.45 |
| cpp | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 49.0% | 49.0% | 1924 | 7.9x | 2159 | 1.00 | - | 5.59 | 9.0% | 11398 | 51.67 |
| cpp | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 2.0% | 2.0% | 1994 | 7.7x | 2228 | 1.00 | - | 5.68 | 1.0% | - | - |
| cpp | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 2002 | 7.6x | 2238 | 1.00 | - | 6.49 | 0.0% | - | - |
| cpp | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 71.0% | 70.0% | 2026 | 7.5x | 2261 | 1.00 | - | 5.79 | 79.0% | - | - |
| cpp | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 62.0% | 61.0% | 2015 | 7.6x | 2250 | 1.00 | - | 5.66 | 74.0% | - | - |
| cpp | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 76.0% | 76.0% | 1003 | 15.2x | 1237 | 1.00 | - | 4.75 | 94.0% | 19109 | 4.70 |
| cpp | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 74.0% | 73.0% | 1987 | 7.7x | 2221 | 1.00 | - | 5.41 | 94.0% | 19109 | 4.70 |
| cpp | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 76.0% | 75.0% | 3893 | 3.9x | 4127 | 1.00 | - | 6.15 | 97.0% | 19109 | 4.70 |
| cpp | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 74.0% | 73.0% | 1008 | 15.2x | 1243 | 1.00 | - | 4.95 | 91.0% | 19109 | 4.70 |
| cpp | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 74.0% | 73.0% | 2004 | 7.6x | 2239 | 1.00 | - | 5.22 | 94.0% | 19109 | 4.70 |
| cpp | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 76.0% | 3913 | 3.9x | 4148 | 1.00 | - | 6.00 | 97.0% | 19109 | 4.70 |
| cpp | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 73.0% | 72.0% | 2002 | 7.6x | 2236 | 1.00 | - | 5.08 | 91.0% | 19109 | 4.70 |
| cpp | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 74.0% | 73.0% | 1995 | 7.7x | 2230 | 1.00 | - | 5.44 | 95.0% | 19109 | 4.70 |
| cpp | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 76.0% | 75.0% | 2004 | 7.6x | 2239 | 1.00 | - | 5.29 | 92.0% | 19109 | 4.70 |
| cpp | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 100 | 52.0% | 52.0% | 1058 | 14.4x | 1294 | 1.00 | - | 4.79 | 46.0% | 27960 | 1.48 |
| cpp | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 100 | 52.0% | 52.0% | 265 | 57.7x | 1098 | 1.00 | - | 5.57 | 53.0% | - | - |
| go | full | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 14070 | 1.0x | 14309 | 1.00 | - | 11.84 | 100.0% | - | - |
| go | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 0 | - | 240 | 1.00 | - | 5.02 | 0.0% | - | - |
| go | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 1008 | 14.7x | 1251 | 1.00 | - | 5.01 | 60.0% | - | - |
| go | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 74.0% | 74.0% | 2025 | 6.9x | 2264 | 1.00 | - | 5.93 | 78.0% | - | - |
| go | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 4066 | 3.6x | 4308 | 1.00 | - | 6.25 | 95.0% | - | - |
| go | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 100.0% | 100.0% | 1009 | 14.6x | 1252 | 1.00 | - | 4.98 | 100.0% | - | - |
| go | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 83.0% | 83.0% | 1009 | 13.9x | 1248 | 1.00 | - | 5.68 | 89.0% | - | - |
| go | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 87.0% | 87.0% | 2029 | 6.9x | 2269 | 1.00 | - | 5.87 | 93.0% | - | - |
| go | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 4069 | 3.6x | 4312 | 1.00 | - | 6.06 | 100.0% | - | - |
| go | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 4018 | 3.5x | 4258 | 1.00 | - | 6.62 | 94.0% | - | - |
| go | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 77.0% | 2026 | 6.9x | 2266 | 1.00 | - | 6.04 | 84.0% | - | - |
| go | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 80.0% | 80.0% | 2043 | 6.9x | 2283 | 1.00 | - | 5.71 | 86.0% | - | - |
| go | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 1009 | 14.6x | 1252 | 1.00 | - | 5.71 | 90.0% | - | - |
| go | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 78.0% | 78.0% | 2026 | 6.9x | 2266 | 1.00 | - | 5.91 | 86.0% | - | - |
| go | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 100.0% | 100.0% | 4069 | 3.6x | 4312 | 1.00 | - | 6.02 | 100.0% | - | - |
| go | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 515 | 28.7x | 2969 | 2.00 | - | 12.42 | 75.0% | - | - |
| go | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 72.0% | 832 | 16.9x | 3226 | 2.00 | - | 12.40 | 76.0% | - | - |
| go | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 85.0% | 1133 | 13.0x | 3588 | 2.00 | - | 12.29 | 85.0% | - | - |
| go | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 75.0% | 75.0% | 743 | 18.9x | 3475 | 2.00 | - | 12.45 | 79.0% | - | - |
| go | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 349 | 42.3x | 1576 | 2.00 | - | 11.25 | 95.0% | - | - |
| go | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 76.0% | 76.0% | 604 | 23.3x | 1821 | 2.00 | - | 11.43 | 78.0% | - | - |
| go | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 752 | 19.7x | 1978 | 2.00 | - | 11.74 | 95.0% | - | - |
| go | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 73.0% | 73.0% | 292 | 48.1x | 1520 | 2.00 | - | 11.30 | 70.0% | - | - |
| go | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 61.0% | 61.0% | 785 | 17.9x | 1025 | 1.00 | - | 5.68 | 66.0% | - | - |
| go | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 68.0% | 68.0% | 1306 | 10.8x | 1545 | 1.00 | - | 6.00 | 74.0% | - | - |
| go | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 81.0% | 81.0% | 621 | 22.6x | 2077 | 3.00 | - | 22.88 | 84.0% | - | - |
| go | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 78.0% | 78.0% | 2019 | 7.0x | 2498 | 2.00 | - | 17.68 | 83.0% | - | - |
| go | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 79.0% | 79.0% | 2028 | 6.9x | 3092 | 1.98 | - | 11.13 | 81.0% | - | - |
| go | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 73.0% | 73.0% | 2020 | 7.0x | 2260 | 1.00 | - | 5.90 | 80.0% | - | - |
| go | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 1019 | 14.5x | 1263 | 1.00 | - | 5.34 | 80.0% | 11120 | 0.79 |
| go | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 72.0% | 2041 | 6.9x | 2281 | 1.00 | - | 5.84 | 76.0% | 10937 | 0.81 |
| go | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 4093 | 3.6x | 4336 | 1.00 | - | 7.20 | 100.0% | 11120 | 1.00 |
| go | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 92.0% | 92.0% | 1722 | 8.2x | 1962 | 1.00 | - | 5.77 | 96.0% | 21027 | 7.29 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 692 | 21.4x | 934 | 1.00 | - | 4.67 | 90.0% | 22690 | 6.02 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 83.0% | 82.0% | 740 | 19.0x | 980 | 1.00 | - | 5.37 | 85.0% | 21027 | 18.66 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 94.0% | 94.0% | 1699 | 8.3x | 1939 | 1.00 | - | 5.56 | 99.0% | 21027 | 7.60 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 100.0% | 100.0% | 3629 | 4.1x | 3871 | 1.00 | - | 5.78 | 100.0% | 22690 | 6.13 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 91.0% | 91.0% | 3720 | 3.8x | 3959 | 1.00 | - | 6.49 | 100.0% | 21027 | 8.60 |
| go | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 64.0% | 65.0% | 1942 | 7.2x | 2182 | 1.00 | - | 6.05 | 61.0% | - | - |
| go | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 66.0% | 66.0% | 1811 | 7.8x | 2051 | 1.00 | - | 5.85 | 67.0% | - | - |
| go | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 63.0% | 61.0% | 2008 | 7.0x | 2248 | 1.00 | - | 6.08 | 45.0% | 25522 | 1.56 |
| go | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 2.0% | 2.0% | 1965 | 7.2x | 2204 | 1.00 | - | 6.14 | 0.0% | 13075 | 4.36 |
| go | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 3.0% | 2.0% | 1905 | 7.4x | 2145 | 1.00 | - | 6.48 | 0.0% | 13075 | 3.49 |
| go | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 71.0% | 1924 | 7.3x | 2163 | 1.00 | - | 6.04 | 1.0% | 10288 | 48.47 |
| go | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 3.0% | 2.0% | 1900 | 7.4x | 2140 | 1.00 | - | 6.44 | 0.0% | - | - |
| go | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 1999 | 7.0x | 2239 | 1.00 | - | 6.72 | 0.0% | - | - |
| go | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 87.0% | 87.0% | 2024 | 7.0x | 2264 | 1.00 | - | 5.87 | 93.0% | - | - |
| go | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 77.0% | 2029 | 6.9x | 2269 | 1.00 | - | 5.88 | 83.0% | - | - |
| go | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 92.0% | 92.0% | 1004 | 14.0x | 1243 | 1.00 | - | 5.41 | 97.0% | 16560 | 7.74 |
| go | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 93.0% | 93.0% | 2020 | 7.0x | 2260 | 1.00 | - | 5.75 | 98.0% | 16560 | 7.74 |
| go | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 86.0% | 4000 | 3.5x | 4240 | 1.00 | - | 6.76 | 98.0% | 16560 | 7.74 |
| go | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 87.0% | 87.0% | 1006 | 14.0x | 1246 | 1.00 | - | 5.55 | 94.0% | 16560 | 7.74 |
| go | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 89.0% | 89.0% | 2026 | 6.9x | 2266 | 1.00 | - | 5.83 | 97.0% | 16560 | 7.74 |
| go | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 85.0% | 85.0% | 4013 | 3.5x | 4253 | 1.00 | - | 6.88 | 97.0% | 16560 | 7.74 |
| go | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 91.0% | 91.0% | 2027 | 6.9x | 2266 | 1.00 | - | 5.96 | 97.0% | 16560 | 7.74 |
| go | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 91.0% | 91.0% | 2023 | 7.0x | 2263 | 1.00 | - | 5.81 | 97.0% | 16560 | 7.74 |
| go | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 92.0% | 92.0% | 2028 | 6.9x | 2267 | 1.00 | - | 5.76 | 97.0% | 16560 | 7.74 |
| go | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 100 | 55.0% | 54.0% | 1064 | 13.2x | 1303 | 1.00 | - | 5.48 | 41.0% | 25522 | 1.34 |
| go | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 100 | 69.0% | 69.0% | 277 | 50.8x | 976 | 1.00 | - | 5.52 | 67.0% | - | - |
| java | full | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 15246 | 1.0x | 15474 | 1.00 | - | 10.62 | 100.0% | - | - |
| java | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 0 | - | 229 | 1.00 | - | 4.18 | 0.0% | - | - |
| java | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 1012 | 13.7x | 1241 | 1.00 | - | 6.01 | 50.0% | - | - |
| java | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 56.0% | 56.0% | 2030 | 7.5x | 2258 | 1.00 | - | 5.98 | 56.0% | - | - |
| java | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 4066 | 3.4x | 4295 | 1.00 | - | 6.83 | 80.0% | - | - |
| java | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 1015 | 13.7x | 1244 | 1.00 | - | 4.59 | 75.0% | - | - |
| java | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 77.0% | 1011 | 15.1x | 1239 | 1.00 | - | 4.48 | 82.0% | - | - |
| java | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 83.0% | 83.0% | 2009 | 7.6x | 2236 | 1.00 | - | 4.69 | 89.0% | - | - |
| java | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 3937 | 3.5x | 4167 | 1.00 | - | 5.50 | 100.0% | - | - |
| java | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 87.0% | 87.0% | 3932 | 3.9x | 4160 | 1.00 | - | 5.29 | 98.0% | - | - |
| java | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 72.0% | 2010 | 7.6x | 2237 | 1.00 | - | 4.81 | 82.0% | - | - |
| java | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 78.0% | 78.0% | 2020 | 7.5x | 2247 | 1.00 | - | 4.69 | 83.0% | - | - |
| java | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 1016 | 13.7x | 1245 | 1.00 | - | 4.26 | 85.0% | - | - |
| java | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 75.0% | 75.0% | 2008 | 7.6x | 2235 | 1.00 | - | 4.72 | 83.0% | - | - |
| java | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 3936 | 3.5x | 4165 | 1.00 | - | 5.60 | 95.0% | - | - |
| java | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 590 | 23.6x | 4147 | 2.00 | - | 11.51 | 75.0% | - | - |
| java | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 64.0% | 64.0% | 548 | 27.8x | 4808 | 2.00 | - | 12.15 | 68.0% | - | - |
| java | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 744 | 18.7x | 4300 | 2.00 | - | 11.58 | 75.0% | - | - |
| java | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 60.0% | 60.0% | 601 | 25.4x | 5376 | 2.00 | - | 12.52 | 61.0% | - | - |
| java | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 380 | 36.6x | 1742 | 2.00 | - | 10.12 | 80.0% | - | - |
| java | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 72.0% | 447 | 34.1x | 1860 | 2.00 | - | 10.03 | 78.0% | - | - |
| java | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 418 | 33.3x | 1780 | 2.00 | - | 10.11 | 80.0% | - | - |
| java | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 68.0% | 68.0% | 145 | 105.0x | 1560 | 2.00 | - | 9.86 | 70.0% | - | - |
| java | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 58.0% | 58.0% | 681 | 22.4x | 909 | 1.00 | - | 4.67 | 59.0% | - | - |
| java | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 66.0% | 66.0% | 894 | 17.1x | 1122 | 1.00 | - | 4.28 | 69.0% | - | - |
| java | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 75.0% | 75.0% | 422 | 36.1x | 2055 | 3.00 | - | 20.18 | 82.0% | - | - |
| java | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 79.0% | 79.0% | 2008 | 7.6x | 2464 | 2.00 | - | 15.11 | 87.0% | - | - |
| java | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 74.0% | 74.0% | 2007 | 7.6x | 2832 | 1.98 | - | 9.79 | 82.0% | - | - |
| java | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 77.0% | 2004 | 7.6x | 2232 | 1.00 | - | 4.88 | 81.0% | - | - |
| java | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 5.0% | 5.0% | 806 | 17.3x | 1036 | 1.00 | - | 5.14 | 5.0% | 4287 | 0.26 |
| java | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 17.0% | 17.0% | 1822 | 8.4x | 2050 | 1.00 | - | 5.27 | 16.0% | 4784 | 0.34 |
| java | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 3525 | 3.9x | 3755 | 1.00 | - | 6.40 | 45.0% | 4287 | 0.30 |
| java | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 86.0% | 1821 | 8.4x | 2048 | 1.00 | - | 4.82 | 81.0% | 26067 | 7.22 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 80.0% | 889 | 15.6x | 1118 | 1.00 | - | 4.87 | 75.0% | 24842 | 6.11 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 71.0% | 72.0% | 862 | 17.7x | 1090 | 1.00 | - | 4.23 | 60.0% | 26067 | 19.15 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 89.0% | 89.0% | 1798 | 8.5x | 2026 | 1.00 | - | 4.76 | 84.0% | 26067 | 8.43 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 3919 | 3.5x | 4148 | 1.00 | - | 6.67 | 95.0% | 24842 | 5.85 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 87.0% | 87.0% | 3772 | 4.0x | 4000 | 1.00 | - | 5.65 | 91.0% | 26067 | 9.74 |
| java | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 69.0% | 69.0% | 1938 | 7.9x | 2167 | 1.00 | - | 5.03 | 73.0% | - | - |
| java | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 62.0% | 62.0% | 1819 | 8.4x | 2048 | 1.00 | - | 5.13 | 67.0% | - | - |
| java | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 68.0% | 67.0% | 2011 | 7.6x | 2239 | 1.00 | - | 5.11 | 57.0% | 26911 | 1.72 |
| java | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 2.0% | 2.0% | 1960 | 7.8x | 2188 | 1.00 | - | 4.38 | 0.0% | 15136 | 5.53 |
| java | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 4.0% | 4.0% | 1897 | 8.0x | 2125 | 1.00 | - | 5.38 | 0.0% | 15136 | 4.13 |
| java | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 62.0% | 62.0% | 1916 | 8.0x | 2145 | 1.00 | - | 4.99 | 18.0% | 11762 | 50.42 |
| java | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 9.0% | 9.0% | 2001 | 7.6x | 2229 | 1.00 | - | 5.36 | 1.0% | - | - |
| java | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 2015 | 7.6x | 2243 | 1.00 | - | 5.89 | 0.0% | - | - |
| java | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 72.0% | 2027 | 7.5x | 2255 | 1.00 | - | 5.04 | 81.0% | - | - |
| java | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 72.0% | 2016 | 7.6x | 2244 | 1.00 | - | 4.98 | 78.0% | - | - |
| java | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 86.0% | 1008 | 15.1x | 1236 | 1.00 | - | 4.35 | 94.0% | 18622 | 4.68 |
| java | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 1998 | 7.6x | 2226 | 1.00 | - | 4.71 | 96.0% | 18622 | 4.68 |
| java | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 90.0% | 3903 | 3.9x | 4131 | 1.00 | - | 5.43 | 99.0% | 18622 | 4.68 |
| java | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 87.0% | 87.0% | 1011 | 15.1x | 1239 | 1.00 | - | 4.31 | 94.0% | 18622 | 4.68 |
| java | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 90.0% | 2007 | 7.6x | 2235 | 1.00 | - | 4.67 | 95.0% | 18622 | 4.68 |
| java | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 86.0% | 3925 | 3.9x | 4152 | 1.00 | - | 5.57 | 99.0% | 18622 | 4.68 |
| java | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 92.0% | 92.0% | 2001 | 7.6x | 2228 | 1.00 | - | 4.80 | 96.0% | 18622 | 4.68 |
| java | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 89.0% | 89.0% | 2005 | 7.6x | 2233 | 1.00 | - | 4.75 | 95.0% | 18622 | 4.68 |
| java | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 90.0% | 2011 | 7.6x | 2238 | 1.00 | - | 4.70 | 96.0% | 18622 | 4.68 |
| java | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 100 | 57.0% | 56.0% | 1126 | 13.5x | 1355 | 1.00 | - | 5.02 | 45.0% | 26911 | 1.40 |
| java | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 100 | 64.0% | 64.0% | 145 | 104.9x | 1175 | 1.00 | - | 5.60 | 66.0% | - | - |
| python | full | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 82.0% | 82.0% | 15444 | 1.0x | 15688 | 1.00 | - | 12.98 | 100.0% | - | - |
| python | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 0 | - | 244 | 1.00 | - | 5.11 | 0.0% | - | - |
| python | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 70.0% | 1014 | 15.8x | 1250 | 1.00 | - | 6.40 | 75.0% | - | - |
| python | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 72.0% | 2020 | 7.6x | 2264 | 1.00 | - | 6.71 | 78.0% | - | - |
| python | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 75.0% | 4079 | 3.9x | 4315 | 1.00 | - | 7.24 | 90.0% | - | - |
| python | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 80.0% | 1010 | 15.9x | 1246 | 1.00 | - | 6.12 | 90.0% | - | - |
| python | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 84.0% | 84.0% | 996 | 15.5x | 1240 | 1.00 | - | 5.83 | 86.0% | - | - |
| python | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 86.0% | 2004 | 7.7x | 2248 | 1.00 | - | 6.48 | 92.0% | - | - |
| python | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 85.0% | 4070 | 3.9x | 4307 | 1.00 | - | 7.03 | 95.0% | - | - |
| python | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 87.0% | 87.0% | 3995 | 3.9x | 4239 | 1.00 | - | 6.94 | 91.0% | - | - |
| python | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 75.0% | 76.0% | 2001 | 7.7x | 2246 | 1.00 | - | 6.58 | 78.0% | - | - |
| python | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 78.0% | 2037 | 7.6x | 2281 | 1.00 | - | 6.40 | 81.0% | - | - |
| python | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 1010 | 15.9x | 1246 | 1.00 | - | 5.35 | 70.0% | - | - |
| python | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 78.0% | 2000 | 7.7x | 2245 | 1.00 | - | 6.45 | 81.0% | - | - |
| python | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 4066 | 4.0x | 4303 | 1.00 | - | 7.45 | 85.0% | - | - |
| python | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 65.0% | 613 | 26.2x | 3456 | 2.00 | - | 13.28 | 75.0% | - | - |
| python | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 65.0% | 64.0% | 727 | 21.2x | 3846 | 2.00 | - | 13.19 | 67.0% | - | - |
| python | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 65.0% | 1241 | 12.9x | 4085 | 2.00 | - | 13.84 | 80.0% | - | - |
| python | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 63.0% | 62.0% | 795 | 19.4x | 4323 | 2.00 | - | 13.79 | 69.0% | - | - |
| python | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 65.0% | 469 | 34.3x | 1805 | 2.00 | - | 11.53 | 75.0% | - | - |
| python | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 76.0% | 534 | 28.9x | 2013 | 2.00 | - | 11.70 | 80.0% | - | - |
| python | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 70.0% | 922 | 17.4x | 2257 | 2.00 | - | 11.59 | 80.0% | - | - |
| python | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 73.0% | 73.0% | 281 | 54.9x | 1763 | 2.00 | - | 11.66 | 74.0% | - | - |
| python | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 62.0% | 63.0% | 1020 | 15.1x | 1264 | 1.00 | - | 6.22 | 64.0% | - | - |
| python | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 69.0% | 70.0% | 1391 | 11.1x | 1635 | 1.00 | - | 6.23 | 74.0% | - | - |
| python | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 80.0% | 79.0% | 499 | 30.9x | 2207 | 3.00 | - | 21.79 | 83.0% | - | - |
| python | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 81.0% | 82.0% | 2005 | 7.7x | 2493 | 2.00 | - | 16.69 | 86.0% | - | - |
| python | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 79.0% | 80.0% | 1990 | 7.8x | 3330 | 1.91 | - | 11.32 | 82.0% | - | - |
| python | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 78.0% | 2001 | 7.7x | 2246 | 1.00 | - | 6.70 | 81.0% | - | - |
| python | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 1018 | 15.8x | 1255 | 1.00 | - | 6.14 | 50.0% | 12884 | 0.95 |
| python | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 56.0% | 56.0% | 2007 | 7.7x | 2251 | 1.00 | - | 6.98 | 57.0% | 11835 | 1.00 |
| python | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 4091 | 3.9x | 4327 | 1.00 | - | 7.52 | 70.0% | 12884 | 1.19 |
| python | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 85.0% | 84.0% | 1754 | 8.8x | 1998 | 1.00 | - | 6.13 | 90.0% | 24500 | 3.40 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 85.0% | 814 | 19.7x | 1050 | 1.00 | - | 5.66 | 95.0% | 23487 | 7.66 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 79.0% | 77.0% | 797 | 19.4x | 1042 | 1.00 | - | 5.49 | 82.0% | 24500 | 7.25 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 84.0% | 1722 | 9.0x | 1967 | 1.00 | - | 6.22 | 93.0% | 24500 | 6.19 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 90.0% | 3656 | 4.4x | 3892 | 1.00 | - | 7.19 | 100.0% | 23487 | 6.73 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 87.0% | 87.0% | 3589 | 4.3x | 3833 | 1.00 | - | 6.77 | 96.0% | 24500 | 6.96 |
| python | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 68.0% | 68.0% | 1937 | 8.0x | 2181 | 1.00 | - | 6.32 | 66.0% | - | - |
| python | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 68.0% | 70.0% | 1817 | 8.5x | 2061 | 1.00 | - | 6.54 | 69.0% | - | - |
| python | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 47.0% | 51.0% | 1998 | 7.7x | 2242 | 1.00 | - | 6.71 | 37.0% | 28169 | 1.83 |
| python | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 1.0% | 0.0% | 1956 | 7.9x | 2200 | 1.00 | - | 5.54 | 0.0% | 14998 | 5.05 |
| python | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 1905 | 8.1x | 2149 | 1.00 | - | 6.08 | 0.0% | 14998 | 4.08 |
| python | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 45.0% | 44.0% | 1924 | 8.0x | 2168 | 1.00 | - | 6.27 | 6.0% | 11795 | 18.46 |
| python | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 3.0% | 1.0% | 2007 | 7.7x | 2251 | 1.00 | - | 7.48 | 1.0% | - | - |
| python | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 1996 | 7.7x | 2240 | 1.00 | - | 6.87 | 0.0% | - | - |
| python | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 83.0% | 83.0% | 2019 | 7.7x | 2263 | 1.00 | - | 6.34 | 90.0% | - | - |
| python | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 72.0% | 2008 | 7.7x | 2253 | 1.00 | - | 6.68 | 78.0% | - | - |
| python | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 92.0% | 92.0% | 991 | 15.6x | 1235 | 1.00 | - | 5.65 | 97.0% | 18637 | 4.46 |
| python | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 91.0% | 2004 | 7.7x | 2248 | 1.00 | - | 6.23 | 97.0% | 18637 | 4.46 |
| python | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 90.0% | 3977 | 3.9x | 4221 | 1.00 | - | 6.92 | 98.0% | 18637 | 4.46 |
| python | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 996 | 15.5x | 1240 | 1.00 | - | 5.70 | 90.0% | 18637 | 4.46 |
| python | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 90.0% | 2006 | 7.7x | 2250 | 1.00 | - | 6.33 | 97.0% | 18637 | 4.46 |
| python | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 90.0% | 3988 | 3.9x | 4233 | 1.00 | - | 6.89 | 97.0% | 18637 | 4.46 |
| python | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 89.0% | 90.0% | 1996 | 7.7x | 2240 | 1.00 | - | 6.22 | 94.0% | 18637 | 4.46 |
| python | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 89.0% | 90.0% | 2002 | 7.7x | 2246 | 1.00 | - | 6.29 | 97.0% | 18637 | 4.46 |
| python | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 89.0% | 89.0% | 2002 | 7.7x | 2247 | 1.00 | - | 6.43 | 94.0% | 18637 | 4.46 |
| python | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 100 | 41.0% | 44.0% | 1271 | 12.2x | 1515 | 1.00 | - | 6.65 | 34.0% | 28169 | 1.45 |
| python | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 100 | 68.0% | 69.0% | 325 | 47.5x | 1225 | 1.00 | - | 5.66 | 68.0% | - | - |
| rust | full | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 81.0% | 79.0% | 15714 | 1.0x | 15941 | 1.00 | - | 12.13 | 100.0% | - | - |
| rust | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 0 | - | 228 | 1.00 | - | 4.70 | 0.0% | - | - |
| rust | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 20.0% | 20.0% | 1011 | 16.0x | 1245 | 1.00 | - | 6.41 | 20.0% | - | - |
| rust | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 38.0% | 37.0% | 2030 | 7.7x | 2258 | 1.00 | - | 6.45 | 41.0% | - | - |
| rust | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 4070 | 4.0x | 4305 | 1.00 | - | 7.60 | 50.0% | - | - |
| rust | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 50.0% | 1004 | 16.1x | 1238 | 1.00 | - | 6.00 | 65.0% | - | - |
| rust | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 71.0% | 70.0% | 1001 | 15.7x | 1229 | 1.00 | - | 5.33 | 75.0% | - | - |
| rust | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 82.0% | 82.0% | 1994 | 7.9x | 2222 | 1.00 | - | 5.55 | 86.0% | - | - |
| rust | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 4068 | 4.0x | 4302 | 1.00 | - | 6.63 | 85.0% | - | - |
| rust | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 86.0% | 3935 | 4.0x | 4163 | 1.00 | - | 6.04 | 94.0% | - | - |
| rust | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 80.0% | 80.0% | 1997 | 7.9x | 2225 | 1.00 | - | 5.29 | 85.0% | - | - |
| rust | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 79.0% | 79.0% | 2005 | 7.8x | 2233 | 1.00 | - | 5.33 | 85.0% | - | - |
| rust | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 1012 | 16.0x | 1246 | 1.00 | - | 5.35 | 55.0% | - | - |
| rust | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 81.0% | 81.0% | 1995 | 7.9x | 2222 | 1.00 | - | 5.30 | 85.0% | - | - |
| rust | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 4069 | 4.0x | 4304 | 1.00 | - | 6.10 | 80.0% | - | - |
| rust | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 527 | 30.7x | 3083 | 2.00 | - | 11.81 | 55.0% | - | - |
| rust | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 72.0% | 72.0% | 673 | 23.4x | 3539 | 2.00 | - | 12.10 | 75.0% | - | - |
| rust | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 65.0% | 65.0% | 844 | 19.2x | 3399 | 2.00 | - | 11.86 | 60.0% | - | - |
| rust | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 77.0% | 686 | 22.9x | 3979 | 2.00 | - | 12.49 | 79.0% | - | - |
| rust | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 50.0% | 50.0% | 480 | 33.7x | 2003 | 2.00 | - | 11.06 | 45.0% | - | - |
| rust | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 73.0% | 72.0% | 530 | 29.6x | 1908 | 2.00 | - | 10.88 | 75.0% | - | - |
| rust | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 50.0% | 50.0% | 836 | 19.4x | 2359 | 2.00 | - | 11.19 | 45.0% | - | - |
| rust | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 68.0% | 68.0% | 194 | 81.2x | 1570 | 2.00 | - | 10.84 | 68.0% | - | - |
| rust | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 58.0% | 57.0% | 730 | 21.5x | 958 | 1.00 | - | 5.27 | 61.0% | - | - |
| rust | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 67.0% | 66.0% | 1045 | 15.0x | 1273 | 1.00 | - | 5.18 | 71.0% | - | - |
| rust | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 73.0% | 73.0% | 519 | 30.3x | 2113 | 3.00 | - | 20.51 | 76.0% | - | - |
| rust | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 83.0% | 83.0% | 1995 | 7.9x | 2450 | 2.00 | - | 14.88 | 90.0% | - | - |
| rust | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 78.0% | 78.0% | 1993 | 7.9x | 2901 | 1.93 | - | 10.12 | 82.0% | - | - |
| rust | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 79.0% | 78.0% | 1995 | 7.9x | 2222 | 1.00 | - | 5.31 | 84.0% | - | - |
| rust | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 35.0% | 35.0% | 1017 | 15.9x | 1252 | 1.00 | - | 4.94 | 40.0% | 9696 | 0.64 |
| rust | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 51.0% | 50.0% | 2014 | 7.8x | 2242 | 1.00 | - | 5.26 | 58.0% | 9703 | 0.80 |
| rust | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 4081 | 4.0x | 4316 | 1.00 | - | 6.88 | 70.0% | 9696 | 0.81 |
| rust | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 80.0% | 79.0% | 1713 | 9.2x | 1941 | 1.00 | - | 5.33 | 89.0% | 22179 | 7.49 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 732 | 22.1x | 967 | 1.00 | - | 5.35 | 60.0% | 22549 | 5.78 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 68.0% | 68.0% | 770 | 20.4x | 998 | 1.00 | - | 4.81 | 68.0% | 22179 | 20.50 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 79.0% | 78.0% | 1692 | 9.3x | 1920 | 1.00 | - | 5.25 | 89.0% | 22179 | 7.90 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 3840 | 4.2x | 4075 | 1.00 | - | 7.29 | 100.0% | 22549 | 5.09 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 84.0% | 83.0% | 3609 | 4.4x | 3837 | 1.00 | - | 6.12 | 94.0% | 22179 | 8.86 |
| rust | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 55.0% | 53.0% | 1941 | 8.1x | 2170 | 1.00 | - | 5.70 | 58.0% | - | - |
| rust | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 52.0% | 51.0% | 1813 | 8.7x | 2041 | 1.00 | - | 6.18 | 54.0% | - | - |
| rust | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 48.0% | 46.0% | 2009 | 7.8x | 2237 | 1.00 | - | 5.25 | 45.0% | 29406 | 1.82 |
| rust | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 1960 | 8.0x | 2188 | 1.00 | - | 4.83 | 0.0% | 15851 | 5.91 |
| rust | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 1885 | 8.3x | 2113 | 1.00 | - | 5.32 | 0.0% | 15851 | 4.60 |
| rust | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 71.0% | 64.0% | 1938 | 8.1x | 2167 | 1.00 | - | 5.42 | 11.0% | 12176 | 51.87 |
| rust | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 6.0% | 6.0% | 2023 | 7.8x | 2251 | 1.00 | - | 6.14 | 1.0% | - | - |
| rust | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 1.0% | 1.0% | 2012 | 7.8x | 2240 | 1.00 | - | 5.98 | 0.0% | - | - |
| rust | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 73.0% | 72.0% | 2028 | 7.7x | 2256 | 1.00 | - | 5.82 | 78.0% | - | - |
| rust | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 63.0% | 63.0% | 1995 | 7.9x | 2223 | 1.00 | - | 5.63 | 68.0% | - | - |
| rust | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 92.0% | 90.0% | 1002 | 15.7x | 1230 | 1.00 | - | 4.96 | 94.0% | 15575 | 4.97 |
| rust | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 90.0% | 1992 | 7.9x | 2219 | 1.00 | - | 5.31 | 98.0% | 15575 | 4.97 |
| rust | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 3922 | 4.0x | 4149 | 1.00 | - | 5.95 | 98.0% | 15575 | 4.97 |
| rust | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 85.0% | 85.0% | 1002 | 15.7x | 1230 | 1.00 | - | 5.19 | 88.0% | 15575 | 4.97 |
| rust | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 91.0% | 91.0% | 1995 | 7.9x | 2223 | 1.00 | - | 5.24 | 97.0% | 15575 | 4.97 |
| rust | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 89.0% | 89.0% | 3935 | 4.0x | 4163 | 1.00 | - | 6.01 | 98.0% | 15575 | 4.97 |
| rust | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 1993 | 7.9x | 2221 | 1.00 | - | 5.40 | 96.0% | 15575 | 4.97 |
| rust | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 90.0% | 1993 | 7.9x | 2221 | 1.00 | - | 5.26 | 97.0% | 15575 | 4.97 |
| rust | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 1995 | 7.9x | 2223 | 1.00 | - | 5.32 | 96.0% | 15575 | 4.97 |
| rust | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 100 | 40.0% | 39.0% | 1080 | 14.6x | 1308 | 1.00 | - | 5.16 | 36.0% | 29406 | 1.52 |
| rust | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 100 | 67.0% | 67.0% | 241 | 65.2x | 1137 | 1.00 | - | 5.63 | 68.0% | - | - |
| typescript | full | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 92.0% | 92.0% | 15046 | 1.0x | 15288 | 1.00 | - | 12.81 | 100.0% | - | - |
| typescript | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 0 | - | 243 | 1.00 | - | 5.00 | 0.0% | - | - |
| typescript | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 1004 | 13.7x | 1250 | 1.00 | - | 5.56 | 80.0% | - | - |
| typescript | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 78.0% | 78.0% | 2023 | 7.4x | 2265 | 1.00 | - | 6.73 | 81.0% | - | - |
| typescript | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 85.0% | 3827 | 3.6x | 4073 | 1.00 | - | 7.63 | 85.0% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 927 | 14.9x | 1173 | 1.00 | - | 5.45 | 75.0% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 85.0% | 85.0% | 927 | 16.2x | 1169 | 1.00 | - | 5.20 | 86.0% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 90.0% | 90.0% | 1807 | 8.3x | 2049 | 1.00 | - | 5.51 | 92.0% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 85.0% | 3090 | 4.5x | 3336 | 1.00 | - | 5.54 | 85.0% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 95.0% | 95.0% | 3429 | 4.4x | 3672 | 1.00 | - | 6.11 | 95.0% | - | - |
| typescript | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 85.0% | 85.0% | 1804 | 8.3x | 2047 | 1.00 | - | 5.60 | 85.0% | - | - |
| typescript | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 86.0% | 1818 | 8.3x | 2060 | 1.00 | - | 5.47 | 85.0% | - | - |
| typescript | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 65.0% | 65.0% | 892 | 15.4x | 1139 | 1.00 | - | 5.46 | 65.0% | - | - |
| typescript | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 85.0% | 85.0% | 1805 | 8.3x | 2047 | 1.00 | - | 5.69 | 85.0% | - | - |
| typescript | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 85.0% | 3075 | 4.5x | 3321 | 1.00 | - | 5.43 | 85.0% | - | - |
| typescript | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 318 | 43.3x | 1440 | 2.00 | - | 10.73 | 80.0% | - | - |
| typescript | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 86.0% | 502 | 30.0x | 2321 | 2.00 | - | 11.13 | 87.0% | - | - |
| typescript | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 716 | 19.2x | 1837 | 2.00 | - | 10.27 | 85.0% | - | - |
| typescript | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 82.0% | 82.0% | 482 | 31.2x | 2627 | 2.00 | - | 11.27 | 84.0% | - | - |
| typescript | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 315 | 43.7x | 1280 | 2.00 | - | 10.61 | 75.0% | - | - |
| typescript | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 83.0% | 83.0% | 403 | 37.3x | 1541 | 2.00 | - | 10.69 | 84.0% | - | - |
| typescript | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 757 | 18.2x | 1722 | 2.00 | - | 10.12 | 80.0% | - | - |
| typescript | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 83.0% | 83.0% | 236 | 63.6x | 1386 | 2.00 | - | 10.60 | 82.0% | - | - |
| typescript | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 55.0% | 55.0% | 448 | 33.6x | 690 | 1.00 | - | 4.84 | 56.0% | - | - |
| typescript | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 74.0% | 73.0% | 1040 | 14.5x | 1282 | 1.00 | - | 5.23 | 73.0% | - | - |
| typescript | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 436 | 34.5x | 1814 | 3.00 | - | 20.00 | 87.0% | - | - |
| typescript | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 87.0% | 87.0% | 1806 | 8.3x | 2290 | 2.00 | - | 14.96 | 90.0% | - | - |
| typescript | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 88.0% | 88.0% | 1795 | 8.4x | 2638 | 1.82 | - | 9.81 | 89.0% | - | - |
| typescript | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 83.0% | 83.0% | 1807 | 8.3x | 2049 | 1.00 | - | 5.51 | 82.0% | - | - |
| typescript | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 30.0% | 25.0% | 1021 | 13.5x | 1268 | 1.00 | - | 5.51 | 15.0% | 12233 | 1.37 |
| typescript | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 39.0% | 36.0% | 2046 | 7.4x | 2289 | 1.00 | - | 6.12 | 23.0% | 12041 | 1.27 |
| typescript | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 45.0% | 4094 | 3.4x | 4341 | 1.00 | - | 6.76 | 20.0% | 12233 | 1.73 |
| typescript | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 73.0% | 72.0% | 1730 | 8.7x | 1973 | 1.00 | - | 5.94 | 57.0% | 26852 | 9.06 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 25.0% | 30.0% | 783 | 17.6x | 1030 | 1.00 | - | 5.26 | 25.0% | 25154 | 6.42 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 41.0% | 44.0% | 733 | 20.5x | 976 | 1.00 | - | 5.26 | 35.0% | 26852 | 22.54 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 66.0% | 66.0% | 1606 | 9.4x | 1849 | 1.00 | - | 5.88 | 58.0% | 26852 | 9.60 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 3987 | 3.5x | 4233 | 1.00 | - | 6.20 | 70.0% | 25154 | 5.76 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 80.0% | 79.0% | 3564 | 4.2x | 3807 | 1.00 | - | 6.45 | 77.0% | 26852 | 10.74 |
| typescript | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 82.0% | 81.0% | 1940 | 7.8x | 2183 | 1.00 | - | 6.19 | 80.0% | - | - |
| typescript | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 77.0% | 77.0% | 1818 | 8.3x | 2061 | 1.00 | - | 6.39 | 77.0% | - | - |
| typescript | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 62.0% | 62.0% | 2017 | 7.5x | 2259 | 1.00 | - | 6.16 | 39.0% | 27954 | 1.84 |
| typescript | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 1989 | 7.6x | 2231 | 1.00 | - | 5.27 | 0.0% | 14778 | 6.63 |
| typescript | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 1914 | 7.9x | 2157 | 1.00 | - | 5.38 | 0.0% | 14778 | 3.91 |
| typescript | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 67.0% | 66.0% | 1928 | 7.8x | 2171 | 1.00 | - | 6.20 | 8.0% | 11728 | 55.56 |
| typescript | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 4.0% | 2.0% | 1969 | 7.6x | 2211 | 1.00 | - | 6.46 | 0.0% | - | - |
| typescript | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 0.0% | 0.0% | 2000 | 7.5x | 2243 | 1.00 | - | 6.08 | 0.0% | - | - |
| typescript | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 92.0% | 92.0% | 2013 | 7.5x | 2255 | 1.00 | - | 6.39 | 95.0% | - | - |
| typescript | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 86.0% | 86.0% | 1812 | 8.3x | 2054 | 1.00 | - | 5.64 | 86.0% | - | - |
| typescript | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 93.0% | 93.0% | 926 | 16.3x | 1168 | 1.00 | - | 5.20 | 94.0% | 11477 | 2.68 |
| typescript | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 93.0% | 93.0% | 1806 | 8.3x | 2049 | 1.00 | - | 5.57 | 95.0% | 11477 | 2.68 |
| typescript | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 91.0% | 91.0% | 3410 | 4.4x | 3652 | 1.00 | - | 6.13 | 95.0% | 11477 | 2.68 |
| typescript | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 100 | 92.0% | 92.0% | 925 | 16.3x | 1168 | 1.00 | - | 5.33 | 93.0% | 11477 | 2.68 |
| typescript | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 93.0% | 93.0% | 1806 | 8.3x | 2048 | 1.00 | - | 5.49 | 95.0% | 11477 | 2.68 |
| typescript | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 100 | 95.0% | 95.0% | 3420 | 4.4x | 3662 | 1.00 | - | 5.89 | 96.0% | 11477 | 2.68 |
| typescript | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 94.0% | 94.0% | 1808 | 8.3x | 2050 | 1.00 | - | 5.64 | 95.0% | 11477 | 2.68 |
| typescript | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 93.0% | 93.0% | 1805 | 8.3x | 2048 | 1.00 | - | 5.53 | 96.0% | 11477 | 2.68 |
| typescript | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 100 | 94.0% | 94.0% | 1806 | 8.3x | 2048 | 1.00 | - | 5.50 | 95.0% | 11477 | 2.68 |
| typescript | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 100 | 46.0% | 46.0% | 999 | 15.1x | 1241 | 1.00 | - | 5.80 | 29.0% | 27954 | 1.53 |
| typescript | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 100 | 83.0% | 83.0% | 211 | 71.4x | 896 | 1.00 | - | 5.40 | 81.0% | - | - |
