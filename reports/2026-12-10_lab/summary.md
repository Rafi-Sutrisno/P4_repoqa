Split: test. pass@1 = ignore_comments=True (main, as in the LongCodeZip paper); pass@1_raw = ignore_comments=False (RepoQA default). Threshold 0.8.

| strategy | track | params | budget | model | mode | n | pass@1 | pass@1_raw | ctx_tokens | ratio | input_tokens | calls | index_tokens | latency_s | retention | compress_tokens | compress_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| full | - | - | - | qwen2.5-coder:7b-instruct | run | 540 | 84.6% | 84.3% | 15138 | 1.0x | 15374 | 1.00 | - | 12.10 | 100.0% | - | - |
| no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 540 | 0.0% | 0.0% | 0 | - | 237 | 1.00 | - | 4.78 | 0.0% | - | - |
| rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 53.3% | 52.5% | 1010 | 14.7x | 1248 | 1.00 | - | 5.84 | 52.5% | - | - |
| rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 60.2% | 60.0% | 2029 | 7.5x | 2265 | 1.00 | - | 6.16 | 63.9% | - | - |
| rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 69.2% | 68.3% | 4005 | 3.7x | 4243 | 1.00 | - | 7.19 | 74.2% | - | - |
| rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 73.3% | 71.7% | 995 | 14.9x | 1233 | 1.00 | - | 5.38 | 81.7% | - | - |
| rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 540 | 77.0% | 76.9% | 994 | 15.2x | 1230 | 1.00 | - | 5.20 | 83.5% | - | - |
| rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 83.1% | 83.1% | 1980 | 7.6x | 2216 | 1.00 | - | 5.52 | 90.0% | - | - |
| rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 82.5% | 81.7% | 3822 | 3.9x | 4059 | 1.00 | - | 6.31 | 94.2% | - | - |
| rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 540 | 86.3% | 86.3% | 3882 | 3.9x | 4118 | 1.00 | - | 6.09 | 94.3% | - | - |
| struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 75.2% | 75.2% | 1979 | 7.6x | 2215 | 1.00 | - | 5.57 | 82.8% | - | - |
| struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 77.0% | 77.0% | 1993 | 7.6x | 2229 | 1.00 | - | 5.45 | 83.5% | - | - |
| struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 70.8% | 70.8% | 991 | 14.9x | 1229 | 1.00 | - | 5.21 | 72.5% | - | - |
| struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 76.3% | 76.5% | 1979 | 7.7x | 2215 | 1.00 | - | 5.54 | 83.5% | - | - |
| struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 80.8% | 80.8% | 3818 | 3.9x | 4056 | 1.00 | - | 6.37 | 90.0% | - | - |
| index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 67.5% | 66.7% | 502 | 29.5x | 3106 | 2.00 | - | 11.97 | 70.8% | - | - |
| index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 69.1% | 68.9% | 656 | 23.1x | 3654 | 2.00 | - | 12.23 | 72.4% | - | - |
| index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 70.8% | 70.0% | 882 | 16.8x | 3487 | 2.00 | - | 12.13 | 75.0% | - | - |
| index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 68.9% | 68.7% | 670 | 22.6x | 4055 | 2.00 | - | 12.50 | 72.8% | - | - |
| cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 70.0% | 69.2% | 406 | 36.5x | 1690 | 2.00 | - | 10.89 | 74.2% | - | - |
| cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 73.7% | 73.3% | 503 | 30.1x | 1826 | 2.00 | - | 10.84 | 77.6% | - | - |
| cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 71.7% | 70.8% | 738 | 20.1x | 2022 | 2.00 | - | 10.94 | 76.7% | - | - |
| adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 70.4% | 70.4% | 218 | 69.6x | 1546 | 2.00 | - | 10.69 | 70.4% | - | - |
| adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 57.4% | 57.2% | 738 | 20.5x | 974 | 1.00 | - | 5.32 | 60.9% | - | - |
| adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 65.6% | 65.2% | 1121 | 13.5x | 1357 | 1.00 | - | 5.31 | 69.6% | - | - |
| hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 77.8% | 77.6% | 497 | 30.4x | 2052 | 3.00 | - | 21.20 | 81.3% | - | - |
| hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 79.1% | 79.3% | 1978 | 7.7x | 2450 | 2.00 | - | 15.97 | 86.5% | - | - |
| pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 76.7% | 76.9% | 1976 | 7.7x | 2930 | 1.93 | - | 10.30 | 83.0% | - | - |
| graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 73.9% | 73.9% | 1977 | 7.7x | 2213 | 1.00 | - | 5.56 | 80.0% | - | - |
| rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 37.5% | 36.7% | 983 | 15.1x | 1222 | 1.00 | - | 5.27 | 37.5% | 10152 | 0.79 |
| rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 45.7% | 45.2% | 1996 | 7.6x | 2233 | 1.00 | - | 5.81 | 45.2% | 10187 | 0.88 |
| rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 62.5% | 60.0% | 3971 | 3.7x | 4209 | 1.00 | - | 6.87 | 60.8% | 10152 | 0.99 |
| longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 81.1% | 80.6% | 1768 | 8.6x | 2004 | 1.00 | - | 5.57 | 82.6% | 25832 | 6.45 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 120 | 63.3% | 63.3% | 796 | 18.6x | 1034 | 1.00 | - | 5.11 | 66.7% | 24595 | 6.52 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 540 | 64.4% | 64.4% | 796 | 19.0x | 1032 | 1.00 | - | 4.98 | 64.8% | 25832 | 15.67 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 81.1% | 80.6% | 1735 | 8.7x | 1972 | 1.00 | - | 5.47 | 85.6% | 25832 | 7.92 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 120 | 80.8% | 80.0% | 3808 | 3.9x | 4045 | 1.00 | - | 6.88 | 91.7% | 24595 | 6.08 |
| longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 540 | 84.3% | 83.9% | 3694 | 4.1x | 3930 | 1.00 | - | 6.30 | 92.4% | 25832 | 8.75 |
| rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 64.6% | 64.1% | 1940 | 7.8x | 2177 | 1.00 | - | 5.79 | 66.5% | - | - |
| rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 62.2% | 62.4% | 1816 | 8.3x | 2052 | 1.00 | - | 5.99 | 65.2% | - | - |
| rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 56.9% | 56.5% | 2011 | 7.5x | 2248 | 1.00 | - | 5.74 | 45.9% | 27739 | 1.77 |
| llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 0.9% | 0.7% | 1965 | 7.7x | 2201 | 1.00 | - | 5.29 | 0.0% | 14900 | 5.49 |
| llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 1.7% | 1.5% | 1902 | 8.0x | 2139 | 1.00 | - | 5.87 | 0.2% | 14900 | 4.11 |
| longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 61.5% | 59.8% | 1925 | 7.9x | 2161 | 1.00 | - | 5.73 | 8.5% | 11537 | 46.24 |
| random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 4.1% | 3.1% | 1981 | 7.6x | 2217 | 1.00 | - | 6.22 | 0.6% | - | - |
| random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 0.2% | 0.2% | 2006 | 7.5x | 2242 | 1.00 | - | 6.39 | 0.0% | - | - |
| rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 79.8% | 79.6% | 2025 | 7.5x | 2261 | 1.00 | - | 5.84 | 86.3% | - | - |
| rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 71.5% | 71.3% | 1984 | 7.6x | 2220 | 1.00 | - | 5.69 | 77.6% | - | - |
| lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 540 | 88.7% | 88.3% | 991 | 15.3x | 1227 | 1.00 | - | 5.01 | 96.1% | 16896 | 4.89 |
| lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 88.5% | 88.7% | 1972 | 7.7x | 2208 | 1.00 | - | 5.46 | 97.0% | 16896 | 4.89 |
| lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 540 | 86.5% | 86.5% | 3863 | 3.9x | 4099 | 1.00 | - | 6.18 | 97.6% | 16896 | 4.89 |
| hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 540 | 85.7% | 85.7% | 993 | 15.2x | 1229 | 1.00 | - | 5.14 | 92.6% | 16896 | 4.89 |
| hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 88.0% | 88.0% | 1979 | 7.6x | 2215 | 1.00 | - | 5.43 | 96.7% | 16896 | 4.89 |
| hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 540 | 86.3% | 86.3% | 3878 | 3.9x | 4114 | 1.00 | - | 6.15 | 97.6% | 16896 | 4.89 |
| hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 88.1% | 88.3% | 1977 | 7.7x | 2213 | 1.00 | - | 5.45 | 95.7% | 16896 | 4.89 |
| hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 87.8% | 88.0% | 1976 | 7.7x | 2212 | 1.00 | - | 5.47 | 97.0% | 16896 | 4.89 |
| hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 540 | 88.3% | 88.3% | 1979 | 7.6x | 2215 | 1.00 | - | 5.45 | 95.6% | 16896 | 4.89 |
| rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 540 | 47.4% | 47.4% | 1079 | 14.0x | 1315 | 1.00 | - | 5.39 | 38.1% | 27739 | 1.46 |
| pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 540 | 67.8% | 68.0% | 227 | 66.8x | 1080 | 1.00 | - | 5.57 | 67.8% | - | - |

Per language:

| lang | strategy | track | params | budget | model | mode | n | pass@1 | pass@1_raw | ctx_tokens | ratio | input_tokens | calls | index_tokens | latency_s | retention | compress_tokens | compress_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cpp | full | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 73.3% | 15199 | 1.0x | 15436 | 1.00 | - | 12.54 | 100.0% | - | - |
| cpp | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 0 | - | 239 | 1.00 | - | 4.57 | 0.0% | - | - |
| cpp | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 25.0% | 25.0% | 1012 | 14.0x | 1250 | 1.00 | - | 5.66 | 30.0% | - | - |
| cpp | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 44.4% | 44.4% | 2030 | 7.5x | 2268 | 1.00 | - | 5.56 | 50.0% | - | - |
| cpp | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 35.0% | 35.0% | 3924 | 3.6x | 4162 | 1.00 | - | 7.58 | 45.0% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 50.0% | 50.0% | 1007 | 14.1x | 1245 | 1.00 | - | 5.17 | 85.0% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 66.7% | 66.7% | 1011 | 15.0x | 1248 | 1.00 | - | 4.94 | 85.6% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 72.2% | 72.2% | 2006 | 7.6x | 2244 | 1.00 | - | 5.34 | 88.9% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 3695 | 3.8x | 3933 | 1.00 | - | 7.09 | 100.0% | - | - |
| cpp | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 73.3% | 3905 | 3.9x | 4143 | 1.00 | - | 6.03 | 92.2% | - | - |
| cpp | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 62.2% | 61.1% | 2003 | 7.6x | 2241 | 1.00 | - | 5.68 | 82.2% | - | - |
| cpp | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 63.3% | 62.2% | 2019 | 7.5x | 2256 | 1.00 | - | 5.59 | 82.2% | - | - |
| cpp | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 50.0% | 50.0% | 1008 | 14.1x | 1245 | 1.00 | - | 5.15 | 70.0% | - | - |
| cpp | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 64.4% | 64.4% | 2002 | 7.6x | 2240 | 1.00 | - | 5.61 | 82.2% | - | - |
| cpp | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 3692 | 3.8x | 3929 | 1.00 | - | 7.62 | 95.0% | - | - |
| cpp | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 446 | 31.8x | 3541 | 2.00 | - | 12.07 | 65.0% | - | - |
| cpp | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 60.0% | 60.0% | 615 | 24.7x | 4070 | 2.00 | - | 12.64 | 67.8% | - | - |
| cpp | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 616 | 23.0x | 3711 | 2.00 | - | 12.93 | 65.0% | - | - |
| cpp | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 60.0% | 60.0% | 680 | 22.4x | 4389 | 2.00 | - | 12.71 | 68.9% | - | - |
| cpp | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 444 | 31.9x | 1734 | 2.00 | - | 10.77 | 75.0% | - | - |
| cpp | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 61.1% | 61.1% | 484 | 31.4x | 1842 | 2.00 | - | 10.65 | 72.2% | - | - |
| cpp | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 746 | 19.0x | 2036 | 2.00 | - | 10.87 | 80.0% | - | - |
| cpp | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 55.6% | 55.6% | 175 | 86.7x | 1542 | 2.00 | - | 10.24 | 56.7% | - | - |
| cpp | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 47.8% | 46.7% | 694 | 21.9x | 932 | 1.00 | - | 5.51 | 55.6% | - | - |
| cpp | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 51.1% | 50.0% | 960 | 15.8x | 1197 | 1.00 | - | 5.34 | 60.0% | - | - |
| cpp | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 70.0% | 70.0% | 481 | 31.6x | 2085 | 3.00 | - | 21.91 | 77.8% | - | - |
| cpp | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 68.9% | 68.9% | 1997 | 7.6x | 2475 | 2.00 | - | 16.72 | 84.4% | - | - |
| cpp | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 62.2% | 62.2% | 2000 | 7.6x | 2939 | 1.97 | - | 10.11 | 82.2% | - | - |
| cpp | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 55.6% | 55.6% | 2000 | 7.6x | 2238 | 1.00 | - | 5.59 | 71.1% | - | - |
| cpp | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 30.0% | 30.0% | 1019 | 13.9x | 1257 | 1.00 | - | 4.58 | 35.0% | 10690 | 0.74 |
| cpp | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 34.4% | 34.4% | 2033 | 7.5x | 2272 | 1.00 | - | 5.60 | 38.9% | 11232 | 0.98 |
| cpp | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 50.0% | 3942 | 3.6x | 4180 | 1.00 | - | 6.44 | 60.0% | 10690 | 0.91 |
| cpp | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 65.6% | 65.6% | 1893 | 8.0x | 2130 | 1.00 | - | 5.89 | 78.9% | 33837 | 4.50 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 35.0% | 35.0% | 868 | 16.3x | 1105 | 1.00 | - | 4.83 | 55.0% | 28847 | 7.15 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 45.6% | 45.6% | 891 | 17.1x | 1128 | 1.00 | - | 5.11 | 54.4% | 33837 | 7.91 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 71.1% | 71.1% | 1884 | 8.1x | 2122 | 1.00 | - | 5.39 | 88.9% | 33837 | 7.95 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 40.0% | 40.0% | 3815 | 3.7x | 4052 | 1.00 | - | 8.16 | 85.0% | 28847 | 6.92 |
| cpp | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 73.3% | 3851 | 3.9x | 4089 | 1.00 | - | 6.70 | 94.4% | 33837 | 7.89 |
| cpp | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 42.2% | 41.1% | 1944 | 7.8x | 2182 | 1.00 | - | 5.86 | 52.2% | - | - |
| cpp | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 38.9% | 38.9% | 1817 | 8.4x | 2055 | 1.00 | - | 6.20 | 48.9% | - | - |
| cpp | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 50.0% | 48.9% | 2010 | 7.6x | 2248 | 1.00 | - | 5.66 | 51.1% | 27782 | 1.79 |
| cpp | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 1958 | 7.8x | 2196 | 1.00 | - | 5.27 | 0.0% | 15469 | 5.36 |
| cpp | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 3.3% | 3.3% | 1906 | 8.0x | 2145 | 1.00 | - | 6.58 | 1.1% | 15469 | 4.44 |
| cpp | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 51.1% | 51.1% | 1926 | 7.9x | 2164 | 1.00 | - | 5.75 | 10.0% | 11386 | 51.69 |
| cpp | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 2.2% | 2.2% | 1993 | 7.6x | 2231 | 1.00 | - | 5.75 | 1.1% | - | - |
| cpp | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 2005 | 7.6x | 2243 | 1.00 | - | 6.73 | 0.0% | - | - |
| cpp | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 71.1% | 71.1% | 2026 | 7.5x | 2264 | 1.00 | - | 5.94 | 80.0% | - | - |
| cpp | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 62.2% | 61.1% | 2013 | 7.6x | 2251 | 1.00 | - | 5.66 | 75.6% | - | - |
| cpp | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 77.8% | 77.8% | 1002 | 15.2x | 1240 | 1.00 | - | 4.85 | 97.8% | 19466 | 4.72 |
| cpp | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 75.6% | 75.6% | 1983 | 7.7x | 2221 | 1.00 | - | 5.54 | 97.8% | 19466 | 4.72 |
| cpp | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 74.4% | 74.4% | 3875 | 3.9x | 4112 | 1.00 | - | 6.27 | 97.8% | 19466 | 4.72 |
| cpp | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 74.4% | 74.4% | 1008 | 15.1x | 1246 | 1.00 | - | 5.07 | 93.3% | 19466 | 4.72 |
| cpp | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 74.4% | 74.4% | 2001 | 7.6x | 2239 | 1.00 | - | 5.34 | 96.7% | 19466 | 4.72 |
| cpp | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 75.6% | 75.6% | 3896 | 3.9x | 4134 | 1.00 | - | 6.11 | 97.8% | 19466 | 4.72 |
| cpp | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 73.3% | 1999 | 7.6x | 2237 | 1.00 | - | 5.16 | 93.3% | 19466 | 4.72 |
| cpp | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 74.4% | 74.4% | 1992 | 7.6x | 2230 | 1.00 | - | 5.58 | 97.8% | 19466 | 4.72 |
| cpp | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 76.7% | 76.7% | 2002 | 7.6x | 2240 | 1.00 | - | 5.42 | 94.4% | 19466 | 4.72 |
| cpp | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 90 | 47.8% | 47.8% | 1066 | 14.3x | 1304 | 1.00 | - | 4.88 | 42.2% | 27782 | 1.47 |
| cpp | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 90 | 53.3% | 53.3% | 222 | 68.5x | 1117 | 1.00 | - | 5.60 | 54.4% | - | - |
| go | full | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 87.8% | 14271 | 1.0x | 14510 | 1.00 | - | 12.07 | 100.0% | - | - |
| go | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 0 | - | 240 | 1.00 | - | 5.12 | 0.0% | - | - |
| go | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 1008 | 14.7x | 1251 | 1.00 | - | 5.01 | 60.0% | - | - |
| go | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 73.3% | 2026 | 7.0x | 2266 | 1.00 | - | 6.06 | 77.8% | - | - |
| go | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 4066 | 3.6x | 4308 | 1.00 | - | 6.25 | 95.0% | - | - |
| go | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 100.0% | 100.0% | 1009 | 14.6x | 1252 | 1.00 | - | 4.98 | 100.0% | - | - |
| go | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 81.1% | 81.1% | 1009 | 14.1x | 1249 | 1.00 | - | 5.85 | 87.8% | - | - |
| go | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 85.6% | 85.6% | 2030 | 7.0x | 2270 | 1.00 | - | 6.02 | 92.2% | - | - |
| go | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 4069 | 3.6x | 4312 | 1.00 | - | 6.06 | 100.0% | - | - |
| go | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 87.8% | 4020 | 3.5x | 4260 | 1.00 | - | 6.77 | 93.3% | - | - |
| go | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 77.8% | 77.8% | 2027 | 7.0x | 2267 | 1.00 | - | 6.17 | 85.6% | - | - |
| go | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 80.0% | 80.0% | 2043 | 7.0x | 2283 | 1.00 | - | 5.84 | 86.7% | - | - |
| go | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 1009 | 14.6x | 1252 | 1.00 | - | 5.71 | 90.0% | - | - |
| go | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 77.8% | 77.8% | 2027 | 7.0x | 2267 | 1.00 | - | 6.06 | 86.7% | - | - |
| go | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 100.0% | 100.0% | 4069 | 3.6x | 4312 | 1.00 | - | 6.02 | 100.0% | - | - |
| go | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 515 | 28.7x | 2969 | 2.00 | - | 12.42 | 75.0% | - | - |
| go | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 72.2% | 72.2% | 850 | 16.8x | 3169 | 2.00 | - | 12.48 | 76.7% | - | - |
| go | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 85.0% | 1133 | 13.0x | 3588 | 2.00 | - | 12.29 | 85.0% | - | - |
| go | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 75.6% | 75.6% | 765 | 18.7x | 3430 | 2.00 | - | 12.53 | 80.0% | - | - |
| go | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 349 | 42.3x | 1576 | 2.00 | - | 11.25 | 95.0% | - | - |
| go | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 77.8% | 77.8% | 633 | 22.6x | 1850 | 2.00 | - | 11.59 | 80.0% | - | - |
| go | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 752 | 19.7x | 1978 | 2.00 | - | 11.74 | 95.0% | - | - |
| go | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 75.6% | 75.6% | 307 | 46.5x | 1536 | 2.00 | - | 11.47 | 72.2% | - | - |
| go | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 62.2% | 62.2% | 822 | 17.4x | 1062 | 1.00 | - | 5.90 | 67.8% | - | - |
| go | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 67.8% | 67.8% | 1383 | 10.3x | 1623 | 1.00 | - | 6.22 | 74.4% | - | - |
| go | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 82.2% | 634 | 22.5x | 2091 | 3.00 | - | 23.07 | 85.6% | - | - |
| go | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 77.8% | 77.8% | 2020 | 7.1x | 2499 | 2.00 | - | 17.85 | 83.3% | - | - |
| go | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 80.0% | 80.0% | 2029 | 7.0x | 3135 | 1.98 | - | 11.31 | 82.2% | - | - |
| go | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 72.2% | 72.2% | 2021 | 7.1x | 2261 | 1.00 | - | 6.04 | 80.0% | - | - |
| go | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 1019 | 14.5x | 1263 | 1.00 | - | 5.34 | 80.0% | 11120 | 0.79 |
| go | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 70.0% | 70.0% | 2040 | 7.0x | 2281 | 1.00 | - | 5.98 | 74.4% | 10925 | 0.78 |
| go | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 4093 | 3.6x | 4336 | 1.00 | - | 7.20 | 100.0% | 11120 | 1.00 |
| go | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 92.2% | 92.2% | 1693 | 8.4x | 1933 | 1.00 | - | 5.85 | 95.6% | 20713 | 7.17 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 692 | 21.4x | 934 | 1.00 | - | 4.67 | 90.0% | 22690 | 6.02 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 81.1% | 731 | 19.5x | 970 | 1.00 | - | 5.44 | 84.4% | 20713 | 18.35 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 94.4% | 94.4% | 1684 | 8.5x | 1924 | 1.00 | - | 5.67 | 98.9% | 20713 | 7.51 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 100.0% | 100.0% | 3629 | 4.1x | 3871 | 1.00 | - | 5.78 | 100.0% | 22690 | 6.13 |
| go | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 3703 | 3.9x | 3943 | 1.00 | - | 6.56 | 100.0% | 20713 | 8.45 |
| go | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 63.3% | 64.4% | 1941 | 7.4x | 2182 | 1.00 | - | 6.22 | 62.2% | - | - |
| go | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 67.8% | 67.8% | 1809 | 7.9x | 2050 | 1.00 | - | 5.95 | 68.9% | - | - |
| go | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 60.0% | 57.8% | 2009 | 7.1x | 2249 | 1.00 | - | 6.20 | 43.3% | 25892 | 1.58 |
| go | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 2.2% | 2.2% | 1965 | 7.3x | 2205 | 1.00 | - | 6.33 | 0.0% | 13267 | 4.41 |
| go | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 3.3% | 2.2% | 1902 | 7.5x | 2143 | 1.00 | - | 6.56 | 0.0% | 13267 | 3.54 |
| go | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 71.1% | 70.0% | 1924 | 7.4x | 2164 | 1.00 | - | 6.21 | 1.1% | 10452 | 48.72 |
| go | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 3.3% | 2.2% | 1900 | 7.5x | 2140 | 1.00 | - | 6.66 | 0.0% | - | - |
| go | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 2000 | 7.1x | 2240 | 1.00 | - | 6.90 | 0.0% | - | - |
| go | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 86.7% | 86.7% | 2025 | 7.0x | 2265 | 1.00 | - | 5.99 | 92.2% | - | - |
| go | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 74.4% | 74.4% | 2030 | 7.0x | 2270 | 1.00 | - | 6.03 | 81.1% | - | - |
| go | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 1005 | 14.2x | 1244 | 1.00 | - | 5.54 | 96.7% | 16170 | 7.61 |
| go | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 92.2% | 92.2% | 2022 | 7.1x | 2262 | 1.00 | - | 5.89 | 97.8% | 16170 | 7.61 |
| go | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 85.6% | 85.6% | 4003 | 3.6x | 4243 | 1.00 | - | 6.90 | 97.8% | 16170 | 7.61 |
| go | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 85.6% | 85.6% | 1007 | 14.2x | 1246 | 1.00 | - | 5.70 | 93.3% | 16170 | 7.61 |
| go | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 87.8% | 2027 | 7.0x | 2267 | 1.00 | - | 5.97 | 96.7% | 16170 | 7.61 |
| go | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 83.3% | 83.3% | 4016 | 3.6x | 4256 | 1.00 | - | 7.06 | 96.7% | 16170 | 7.61 |
| go | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 2028 | 7.0x | 2268 | 1.00 | - | 6.11 | 96.7% | 16170 | 7.61 |
| go | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 2026 | 7.0x | 2265 | 1.00 | - | 5.95 | 96.7% | 16170 | 7.61 |
| go | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 2029 | 7.0x | 2268 | 1.00 | - | 5.90 | 96.7% | 16170 | 7.61 |
| go | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 90 | 52.2% | 51.1% | 1073 | 13.3x | 1313 | 1.00 | - | 5.59 | 41.1% | 25892 | 1.36 |
| go | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 90 | 72.2% | 72.2% | 289 | 49.4x | 977 | 1.00 | - | 5.54 | 70.0% | - | - |
| java | full | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 88.9% | 88.9% | 15164 | 1.0x | 15393 | 1.00 | - | 10.43 | 100.0% | - | - |
| java | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 0 | - | 229 | 1.00 | - | 4.13 | 0.0% | - | - |
| java | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 1012 | 13.7x | 1241 | 1.00 | - | 6.01 | 50.0% | - | - |
| java | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 56.7% | 56.7% | 2030 | 7.5x | 2258 | 1.00 | - | 5.87 | 57.8% | - | - |
| java | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 4066 | 3.4x | 4295 | 1.00 | - | 6.83 | 80.0% | - | - |
| java | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 1015 | 13.7x | 1244 | 1.00 | - | 4.59 | 75.0% | - | - |
| java | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 78.9% | 78.9% | 1011 | 15.0x | 1240 | 1.00 | - | 4.47 | 84.4% | - | - |
| java | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 84.4% | 84.4% | 2005 | 7.6x | 2234 | 1.00 | - | 4.65 | 91.1% | - | - |
| java | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 3937 | 3.5x | 4167 | 1.00 | - | 5.50 | 100.0% | - | - |
| java | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 87.8% | 3915 | 3.9x | 4144 | 1.00 | - | 5.23 | 98.9% | - | - |
| java | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 73.3% | 2006 | 7.6x | 2235 | 1.00 | - | 4.66 | 83.3% | - | - |
| java | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 78.9% | 78.9% | 2017 | 7.5x | 2245 | 1.00 | - | 4.67 | 84.4% | - | - |
| java | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 95.0% | 1016 | 13.7x | 1245 | 1.00 | - | 4.26 | 85.0% | - | - |
| java | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 75.6% | 75.6% | 2004 | 7.6x | 2233 | 1.00 | - | 4.69 | 84.4% | - | - |
| java | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 3936 | 3.5x | 4165 | 1.00 | - | 5.60 | 95.0% | - | - |
| java | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 590 | 23.6x | 4147 | 2.00 | - | 11.51 | 75.0% | - | - |
| java | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 64.4% | 64.4% | 549 | 27.6x | 4801 | 2.00 | - | 12.15 | 67.8% | - | - |
| java | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 744 | 18.7x | 4300 | 2.00 | - | 11.58 | 75.0% | - | - |
| java | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 60.0% | 60.0% | 628 | 24.2x | 5377 | 2.00 | - | 12.51 | 61.1% | - | - |
| java | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 380 | 36.6x | 1742 | 2.00 | - | 10.12 | 80.0% | - | - |
| java | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 74.4% | 74.4% | 432 | 35.1x | 1823 | 2.00 | - | 9.99 | 80.0% | - | - |
| java | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 418 | 33.3x | 1780 | 2.00 | - | 10.11 | 80.0% | - | - |
| java | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 70.0% | 70.0% | 140 | 108.4x | 1531 | 2.00 | - | 9.80 | 72.2% | - | - |
| java | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 60.0% | 60.0% | 664 | 22.9x | 892 | 1.00 | - | 4.61 | 61.1% | - | - |
| java | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 67.8% | 67.8% | 871 | 17.4x | 1099 | 1.00 | - | 4.23 | 71.1% | - | - |
| java | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 76.7% | 76.7% | 424 | 35.8x | 2035 | 3.00 | - | 20.25 | 82.2% | - | - |
| java | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 78.9% | 78.9% | 2005 | 7.6x | 2462 | 2.00 | - | 15.20 | 86.7% | - | - |
| java | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 74.4% | 74.4% | 2003 | 7.6x | 2819 | 1.98 | - | 9.75 | 82.2% | - | - |
| java | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 78.9% | 78.9% | 2000 | 7.6x | 2229 | 1.00 | - | 4.76 | 84.4% | - | - |
| java | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 5.0% | 5.0% | 806 | 17.3x | 1036 | 1.00 | - | 5.14 | 5.0% | 4287 | 0.26 |
| java | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 18.9% | 18.9% | 1811 | 8.4x | 2041 | 1.00 | - | 5.30 | 17.8% | 4894 | 0.35 |
| java | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 3525 | 3.9x | 3755 | 1.00 | - | 6.40 | 45.0% | 4287 | 0.30 |
| java | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 85.6% | 85.6% | 1814 | 8.4x | 2042 | 1.00 | - | 4.72 | 82.2% | 26179 | 7.07 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 80.0% | 889 | 15.6x | 1118 | 1.00 | - | 4.87 | 75.0% | 24842 | 6.11 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 68.9% | 70.0% | 864 | 17.6x | 1092 | 1.00 | - | 4.17 | 61.1% | 26179 | 18.72 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 88.9% | 88.9% | 1790 | 8.5x | 2018 | 1.00 | - | 4.65 | 86.7% | 26179 | 8.39 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 3919 | 3.5x | 4148 | 1.00 | - | 6.67 | 95.0% | 24842 | 5.85 |
| java | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 86.7% | 86.7% | 3747 | 4.0x | 3975 | 1.00 | - | 5.54 | 93.3% | 26179 | 9.63 |
| java | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 71.1% | 71.1% | 1939 | 7.8x | 2168 | 1.00 | - | 4.94 | 74.4% | - | - |
| java | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 63.3% | 63.3% | 1821 | 8.3x | 2051 | 1.00 | - | 5.05 | 67.8% | - | - |
| java | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 70.0% | 68.9% | 2010 | 7.5x | 2240 | 1.00 | - | 5.01 | 58.9% | 26655 | 1.69 |
| java | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 2.2% | 2.2% | 1959 | 7.7x | 2187 | 1.00 | - | 4.29 | 0.0% | 14973 | 5.55 |
| java | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 3.3% | 3.3% | 1901 | 8.0x | 2130 | 1.00 | - | 5.35 | 0.0% | 14973 | 4.10 |
| java | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 60.0% | 60.0% | 1916 | 7.9x | 2145 | 1.00 | - | 4.90 | 16.7% | 11720 | 50.05 |
| java | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 7.8% | 7.8% | 2001 | 7.6x | 2230 | 1.00 | - | 5.37 | 0.0% | - | - |
| java | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 2016 | 7.5x | 2245 | 1.00 | - | 5.75 | 0.0% | - | - |
| java | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 72.2% | 72.2% | 2027 | 7.5x | 2255 | 1.00 | - | 5.02 | 83.3% | - | - |
| java | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 73.3% | 2013 | 7.5x | 2242 | 1.00 | - | 4.95 | 80.0% | - | - |
| java | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 87.8% | 1008 | 15.1x | 1236 | 1.00 | - | 4.29 | 97.8% | 18974 | 4.77 |
| java | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 1995 | 7.6x | 2224 | 1.00 | - | 4.64 | 97.8% | 18974 | 4.77 |
| java | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 3885 | 3.9x | 4114 | 1.00 | - | 5.40 | 100.0% | 18974 | 4.77 |
| java | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 1011 | 15.0x | 1239 | 1.00 | - | 4.29 | 97.8% | 18974 | 4.77 |
| java | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 2005 | 7.6x | 2233 | 1.00 | - | 4.69 | 97.8% | 18974 | 4.77 |
| java | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 85.6% | 85.6% | 3908 | 3.9x | 4137 | 1.00 | - | 5.42 | 100.0% | 18974 | 4.77 |
| java | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 93.3% | 93.3% | 1997 | 7.6x | 2226 | 1.00 | - | 4.70 | 98.9% | 18974 | 4.77 |
| java | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 2002 | 7.6x | 2231 | 1.00 | - | 4.68 | 97.8% | 18974 | 4.77 |
| java | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 2008 | 7.6x | 2236 | 1.00 | - | 4.62 | 97.8% | 18974 | 4.77 |
| java | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 90 | 56.7% | 55.6% | 1137 | 13.3x | 1366 | 1.00 | - | 5.01 | 45.6% | 26655 | 1.38 |
| java | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 90 | 66.7% | 66.7% | 138 | 109.7x | 1151 | 1.00 | - | 5.60 | 68.9% | - | - |
| python | full | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 84.4% | 84.4% | 15393 | 1.0x | 15631 | 1.00 | - | 12.26 | 100.0% | - | - |
| python | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 0 | - | 238 | 1.00 | - | 4.99 | 0.0% | - | - |
| python | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 70.0% | 1014 | 15.8x | 1250 | 1.00 | - | 6.40 | 75.0% | - | - |
| python | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 74.4% | 74.4% | 2034 | 7.6x | 2272 | 1.00 | - | 6.07 | 80.0% | - | - |
| python | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 75.0% | 4079 | 3.9x | 4315 | 1.00 | - | 7.24 | 90.0% | - | - |
| python | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 80.0% | 1010 | 15.9x | 1246 | 1.00 | - | 6.12 | 90.0% | - | - |
| python | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 84.4% | 84.4% | 1007 | 15.3x | 1245 | 1.00 | - | 5.29 | 86.7% | - | - |
| python | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 86.7% | 86.7% | 2025 | 7.6x | 2263 | 1.00 | - | 5.90 | 92.2% | - | - |
| python | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 85.0% | 4070 | 3.9x | 4307 | 1.00 | - | 7.03 | 95.0% | - | - |
| python | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 4022 | 3.8x | 4259 | 1.00 | - | 6.25 | 93.3% | - | - |
| python | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 76.7% | 77.8% | 2024 | 7.6x | 2262 | 1.00 | - | 5.91 | 78.9% | - | - |
| python | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 78.9% | 80.0% | 2042 | 7.5x | 2280 | 1.00 | - | 5.70 | 81.1% | - | - |
| python | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 1010 | 15.9x | 1246 | 1.00 | - | 5.35 | 70.0% | - | - |
| python | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 77.8% | 78.9% | 2023 | 7.6x | 2261 | 1.00 | - | 5.77 | 81.1% | - | - |
| python | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 4066 | 4.0x | 4303 | 1.00 | - | 7.45 | 85.0% | - | - |
| python | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 65.0% | 613 | 26.2x | 3456 | 2.00 | - | 13.28 | 75.0% | - | - |
| python | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 63.3% | 62.2% | 682 | 22.6x | 3929 | 2.00 | - | 12.73 | 64.4% | - | - |
| python | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 65.0% | 1241 | 12.9x | 4085 | 2.00 | - | 13.84 | 80.0% | - | - |
| python | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 61.1% | 60.0% | 747 | 20.6x | 4434 | 2.00 | - | 13.31 | 66.7% | - | - |
| python | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 65.0% | 469 | 34.3x | 1805 | 2.00 | - | 11.53 | 75.0% | - | - |
| python | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 76.7% | 75.6% | 477 | 32.3x | 1923 | 2.00 | - | 11.05 | 78.9% | - | - |
| python | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 70.0% | 922 | 17.4x | 2257 | 2.00 | - | 11.59 | 80.0% | - | - |
| python | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 74.4% | 74.4% | 242 | 63.5x | 1689 | 2.00 | - | 11.09 | 75.6% | - | - |
| python | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 65.6% | 66.7% | 1028 | 15.0x | 1266 | 1.00 | - | 5.67 | 67.8% | - | - |
| python | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 68.9% | 70.0% | 1367 | 11.3x | 1605 | 1.00 | - | 5.53 | 73.3% | - | - |
| python | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 80.0% | 78.9% | 436 | 35.3x | 2103 | 3.00 | - | 21.06 | 82.2% | - | - |
| python | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 83.3% | 2027 | 7.6x | 2502 | 2.00 | - | 15.88 | 86.7% | - | - |
| python | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 81.1% | 82.2% | 2022 | 7.6x | 3065 | 1.91 | - | 10.44 | 83.3% | - | - |
| python | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 77.8% | 78.9% | 2024 | 7.6x | 2262 | 1.00 | - | 6.04 | 81.1% | - | - |
| python | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 1018 | 15.8x | 1255 | 1.00 | - | 6.14 | 50.0% | 12884 | 0.95 |
| python | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 58.9% | 58.9% | 2034 | 7.6x | 2272 | 1.00 | - | 6.29 | 58.9% | 12368 | 1.07 |
| python | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 4091 | 3.9x | 4327 | 1.00 | - | 7.52 | 70.0% | 12884 | 1.19 |
| python | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 86.7% | 1790 | 8.6x | 2028 | 1.00 | - | 5.50 | 93.3% | 25374 | 3.45 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 85.0% | 814 | 19.7x | 1050 | 1.00 | - | 5.66 | 95.0% | 23487 | 7.66 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 78.9% | 76.7% | 791 | 19.5x | 1029 | 1.00 | - | 4.94 | 82.2% | 25374 | 6.91 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 84.4% | 82.2% | 1763 | 8.7x | 2001 | 1.00 | - | 5.74 | 92.2% | 25374 | 6.28 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 95.0% | 90.0% | 3656 | 4.4x | 3892 | 1.00 | - | 7.19 | 100.0% | 23487 | 6.73 |
| python | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 87.8% | 3652 | 4.2x | 3890 | 1.00 | - | 6.22 | 95.6% | 25374 | 7.21 |
| python | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 72.2% | 72.2% | 1937 | 7.9x | 2175 | 1.00 | - | 5.63 | 71.1% | - | - |
| python | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 75.6% | 1817 | 8.5x | 2055 | 1.00 | - | 5.89 | 75.6% | - | - |
| python | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 51.1% | 55.6% | 2012 | 7.6x | 2250 | 1.00 | - | 5.99 | 40.0% | 28679 | 1.90 |
| python | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 1.1% | 0.0% | 1962 | 7.8x | 2199 | 1.00 | - | 5.46 | 0.0% | 15067 | 5.18 |
| python | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 1908 | 8.1x | 2146 | 1.00 | - | 5.94 | 0.0% | 15067 | 4.10 |
| python | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 48.9% | 48.9% | 1926 | 8.0x | 2163 | 1.00 | - | 5.70 | 6.7% | 11766 | 19.49 |
| python | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 3.3% | 1.1% | 2004 | 7.7x | 2242 | 1.00 | - | 6.73 | 1.1% | - | - |
| python | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 2002 | 7.7x | 2239 | 1.00 | - | 6.81 | 0.0% | - | - |
| python | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 84.4% | 84.4% | 2033 | 7.6x | 2271 | 1.00 | - | 5.68 | 91.1% | - | - |
| python | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 73.3% | 2029 | 7.6x | 2267 | 1.00 | - | 6.09 | 78.9% | - | - |
| python | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 92.2% | 92.2% | 1004 | 15.3x | 1242 | 1.00 | - | 5.11 | 97.8% | 19128 | 4.47 |
| python | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 92.2% | 2019 | 7.6x | 2257 | 1.00 | - | 5.67 | 96.7% | 19128 | 4.47 |
| python | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 92.2% | 92.2% | 4009 | 3.8x | 4247 | 1.00 | - | 6.31 | 97.8% | 19128 | 4.47 |
| python | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 1007 | 15.3x | 1245 | 1.00 | - | 5.14 | 92.2% | 19128 | 4.47 |
| python | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 2027 | 7.6x | 2265 | 1.00 | - | 5.74 | 97.8% | 19128 | 4.47 |
| python | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 4025 | 3.8x | 4263 | 1.00 | - | 6.32 | 97.8% | 19128 | 4.47 |
| python | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 92.2% | 2024 | 7.6x | 2262 | 1.00 | - | 5.57 | 95.6% | 19128 | 4.47 |
| python | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 91.1% | 2022 | 7.6x | 2260 | 1.00 | - | 5.70 | 97.8% | 19128 | 4.47 |
| python | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 2023 | 7.6x | 2261 | 1.00 | - | 5.85 | 94.4% | 19128 | 4.47 |
| python | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 90 | 43.3% | 46.7% | 1110 | 13.9x | 1348 | 1.00 | - | 5.83 | 35.6% | 28679 | 1.49 |
| python | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 90 | 68.9% | 70.0% | 245 | 62.8x | 1197 | 1.00 | - | 5.64 | 68.9% | - | - |
| rust | full | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 80.0% | 15745 | 1.0x | 15975 | 1.00 | - | 12.38 | 100.0% | - | - |
| rust | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 0 | - | 230 | 1.00 | - | 4.79 | 0.0% | - | - |
| rust | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 20.0% | 20.0% | 1011 | 16.0x | 1245 | 1.00 | - | 6.41 | 20.0% | - | - |
| rust | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 36.7% | 35.6% | 2031 | 7.8x | 2261 | 1.00 | - | 6.60 | 38.9% | - | - |
| rust | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 45.0% | 45.0% | 4070 | 4.0x | 4305 | 1.00 | - | 7.60 | 50.0% | - | - |
| rust | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 50.0% | 1004 | 16.1x | 1238 | 1.00 | - | 6.00 | 65.0% | - | - |
| rust | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 67.8% | 66.7% | 1010 | 15.6x | 1240 | 1.00 | - | 5.48 | 72.2% | - | - |
| rust | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 81.1% | 81.1% | 2033 | 7.7x | 2262 | 1.00 | - | 5.71 | 84.4% | - | - |
| rust | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 4068 | 4.0x | 4302 | 1.00 | - | 6.63 | 85.0% | - | - |
| rust | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 84.4% | 84.4% | 4054 | 3.9x | 4284 | 1.00 | - | 6.21 | 93.3% | - | - |
| rust | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 77.8% | 77.8% | 2035 | 7.7x | 2265 | 1.00 | - | 5.41 | 83.3% | - | - |
| rust | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 76.7% | 76.7% | 2044 | 7.7x | 2274 | 1.00 | - | 5.46 | 83.3% | - | - |
| rust | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 1012 | 16.0x | 1246 | 1.00 | - | 5.35 | 55.0% | - | - |
| rust | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 78.9% | 78.9% | 2034 | 7.7x | 2263 | 1.00 | - | 5.43 | 83.3% | - | - |
| rust | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 4069 | 4.0x | 4304 | 1.00 | - | 6.10 | 80.0% | - | - |
| rust | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 527 | 30.7x | 3083 | 2.00 | - | 11.81 | 55.0% | - | - |
| rust | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 70.0% | 70.0% | 729 | 21.6x | 3655 | 2.00 | - | 12.31 | 72.2% | - | - |
| rust | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 65.0% | 65.0% | 844 | 19.2x | 3399 | 2.00 | - | 11.86 | 60.0% | - | - |
| rust | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 76.7% | 76.7% | 746 | 21.1x | 4133 | 2.00 | - | 12.77 | 77.8% | - | - |
| rust | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 50.0% | 50.0% | 480 | 33.7x | 2003 | 2.00 | - | 11.06 | 45.0% | - | - |
| rust | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 70.0% | 68.9% | 574 | 27.4x | 1972 | 2.00 | - | 11.05 | 72.2% | - | - |
| rust | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 50.0% | 50.0% | 836 | 19.4x | 2359 | 2.00 | - | 11.19 | 45.0% | - | - |
| rust | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 64.4% | 64.4% | 205 | 76.8x | 1601 | 2.00 | - | 11.00 | 64.4% | - | - |
| rust | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 53.3% | 52.2% | 786 | 20.0x | 1015 | 1.00 | - | 5.45 | 57.8% | - | - |
| rust | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 64.4% | 63.3% | 1108 | 14.2x | 1338 | 1.00 | - | 5.34 | 67.8% | - | - |
| rust | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 71.1% | 71.1% | 562 | 28.0x | 2177 | 3.00 | - | 20.84 | 74.4% | - | - |
| rust | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 81.1% | 81.1% | 2034 | 7.7x | 2493 | 2.00 | - | 15.15 | 88.9% | - | - |
| rust | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 75.6% | 75.6% | 2034 | 7.7x | 2989 | 1.94 | - | 10.36 | 80.0% | - | - |
| rust | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 76.7% | 75.6% | 2033 | 7.7x | 2262 | 1.00 | - | 5.44 | 82.2% | - | - |
| rust | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 35.0% | 35.0% | 1017 | 15.9x | 1252 | 1.00 | - | 4.94 | 40.0% | 9696 | 0.64 |
| rust | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 51.1% | 50.0% | 2011 | 7.8x | 2241 | 1.00 | - | 5.43 | 56.7% | 9443 | 0.77 |
| rust | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 55.0% | 4081 | 4.0x | 4316 | 1.00 | - | 6.88 | 70.0% | 9696 | 0.81 |
| rust | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 81.1% | 1689 | 9.3x | 1919 | 1.00 | - | 5.48 | 87.8% | 22233 | 7.50 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 60.0% | 60.0% | 732 | 22.1x | 967 | 1.00 | - | 5.35 | 60.0% | 22549 | 5.78 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 67.8% | 67.8% | 767 | 20.5x | 997 | 1.00 | - | 4.95 | 68.9% | 22233 | 20.22 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 81.1% | 80.0% | 1668 | 9.4x | 1898 | 1.00 | - | 5.40 | 87.8% | 22233 | 7.91 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 90.0% | 90.0% | 3840 | 4.2x | 4075 | 1.00 | - | 7.29 | 100.0% | 22549 | 5.09 |
| rust | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 85.6% | 84.4% | 3620 | 4.3x | 3850 | 1.00 | - | 6.28 | 93.3% | 22233 | 8.81 |
| rust | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 56.7% | 54.4% | 1942 | 8.1x | 2172 | 1.00 | - | 5.87 | 57.8% | - | - |
| rust | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 54.4% | 53.3% | 1814 | 8.7x | 2044 | 1.00 | - | 6.42 | 54.4% | - | - |
| rust | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 46.7% | 44.4% | 2009 | 7.8x | 2240 | 1.00 | - | 5.38 | 41.1% | 29504 | 1.82 |
| rust | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 1959 | 8.0x | 2189 | 1.00 | - | 4.96 | 0.0% | 15900 | 5.88 |
| rust | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 1882 | 8.4x | 2112 | 1.00 | - | 5.41 | 0.0% | 15900 | 4.61 |
| rust | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 72.2% | 64.4% | 1937 | 8.1x | 2167 | 1.00 | - | 5.55 | 11.1% | 12178 | 51.93 |
| rust | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 4.4% | 4.4% | 2024 | 7.8x | 2253 | 1.00 | - | 6.31 | 1.1% | - | - |
| rust | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 1.1% | 1.1% | 2011 | 7.8x | 2241 | 1.00 | - | 6.00 | 0.0% | - | - |
| rust | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 72.2% | 2028 | 7.8x | 2258 | 1.00 | - | 5.99 | 76.7% | - | - |
| rust | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 61.1% | 61.1% | 2034 | 7.7x | 2263 | 1.00 | - | 5.79 | 65.6% | - | - |
| rust | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 88.9% | 1011 | 15.6x | 1241 | 1.00 | - | 5.08 | 93.3% | 16376 | 5.15 |
| rust | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 2030 | 7.8x | 2260 | 1.00 | - | 5.44 | 97.8% | 16376 | 5.15 |
| rust | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 86.7% | 86.7% | 4039 | 3.9x | 4269 | 1.00 | - | 6.10 | 97.8% | 16376 | 5.15 |
| rust | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 83.3% | 83.3% | 1011 | 15.6x | 1241 | 1.00 | - | 5.33 | 86.7% | 16376 | 5.15 |
| rust | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 2033 | 7.7x | 2263 | 1.00 | - | 5.37 | 96.7% | 16376 | 5.15 |
| rust | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 87.8% | 4054 | 3.9x | 4284 | 1.00 | - | 6.17 | 97.8% | 16376 | 5.15 |
| rust | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 87.8% | 2031 | 7.8x | 2261 | 1.00 | - | 5.54 | 95.6% | 16376 | 5.15 |
| rust | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 2031 | 7.8x | 2261 | 1.00 | - | 5.38 | 96.7% | 16376 | 5.15 |
| rust | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 87.8% | 87.8% | 2034 | 7.7x | 2263 | 1.00 | - | 5.45 | 95.6% | 16376 | 5.15 |
| rust | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 90 | 37.8% | 36.7% | 1084 | 14.5x | 1314 | 1.00 | - | 5.21 | 33.3% | 29504 | 1.52 |
| rust | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 90 | 63.3% | 63.3% | 258 | 61.1x | 1154 | 1.00 | - | 5.64 | 64.4% | - | - |
| typescript | full | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 15057 | 1.0x | 15300 | 1.00 | - | 12.90 | 100.0% | - | - |
| typescript | no_context | - | - | - | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 0 | - | 244 | 1.00 | - | 5.08 | 0.0% | - | - |
| typescript | rag_fn_bm25 | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 1004 | 13.7x | 1250 | 1.00 | - | 5.56 | 80.0% | - | - |
| typescript | rag_fn_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 75.6% | 75.6% | 2022 | 7.4x | 2265 | 1.00 | - | 6.80 | 78.9% | - | - |
| typescript | rag_fn_bm25 | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 85.0% | 3827 | 3.6x | 4073 | 1.00 | - | 7.63 | 85.0% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 927 | 14.9x | 1173 | 1.00 | - | 5.45 | 75.0% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 83.3% | 83.3% | 918 | 16.4x | 1161 | 1.00 | - | 5.18 | 84.4% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 88.9% | 88.9% | 1783 | 8.4x | 2026 | 1.00 | - | 5.48 | 91.1% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 85.0% | 3090 | 4.5x | 3336 | 1.00 | - | 5.54 | 85.0% | - | - |
| typescript | rag_fn_bm25_plus | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 94.4% | 94.4% | 3377 | 4.5x | 3620 | 1.00 | - | 6.08 | 94.4% | - | - |
| typescript | struct_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 83.3% | 83.3% | 1780 | 8.5x | 2023 | 1.00 | - | 5.58 | 83.3% | - | - |
| typescript | struct_bm25 | - | skeleton=True weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 84.4% | 84.4% | 1794 | 8.4x | 2036 | 1.00 | - | 5.44 | 83.3% | - | - |
| typescript | struct_bm25 | - | weights=[3, 1, 1, 3] | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 65.0% | 65.0% | 892 | 15.4x | 1139 | 1.00 | - | 5.46 | 65.0% | - | - |
| typescript | struct_bm25 | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 83.3% | 83.3% | 1782 | 8.5x | 2024 | 1.00 | - | 5.68 | 83.3% | - | - |
| typescript | struct_bm25 | - | weights=[3, 1, 1, 3] | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 85.0% | 85.0% | 3075 | 4.5x | 3321 | 1.00 | - | 5.43 | 85.0% | - | - |
| typescript | index_select | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 318 | 43.3x | 1440 | 2.00 | - | 10.73 | 80.0% | - | - |
| typescript | index_select | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 84.4% | 84.4% | 512 | 29.4x | 2301 | 2.00 | - | 11.09 | 85.6% | - | - |
| typescript | index_select | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 716 | 19.2x | 1837 | 2.00 | - | 10.27 | 85.0% | - | - |
| typescript | index_select | - | index=doc | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 80.0% | 80.0% | 458 | 32.9x | 2569 | 2.00 | - | 11.18 | 82.2% | - | - |
| typescript | cascade | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 75.0% | 75.0% | 315 | 43.7x | 1280 | 2.00 | - | 10.61 | 75.0% | - | - |
| typescript | cascade | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 82.2% | 415 | 36.2x | 1544 | 2.00 | - | 10.68 | 82.2% | - | - |
| typescript | cascade | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 80.0% | 80.0% | 757 | 18.2x | 1722 | 2.00 | - | 10.12 | 80.0% | - | - |
| typescript | adaptive_k | - | signal=llm weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 82.2% | 236 | 63.7x | 1378 | 2.00 | - | 10.54 | 81.1% | - | - |
| typescript | adaptive_k | - | signal=units weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 55.6% | 55.6% | 435 | 34.6x | 678 | 1.00 | - | 4.77 | 55.6% | - | - |
| typescript | adaptive_k | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 72.2% | 1036 | 14.5x | 1279 | 1.00 | - | 5.19 | 71.1% | - | - |
| typescript | hyde_code | - | then=s3 weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 86.7% | 86.7% | 447 | 33.7x | 1818 | 3.00 | - | 20.05 | 85.6% | - | - |
| typescript | hyde_code | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 85.6% | 85.6% | 1782 | 8.4x | 2268 | 2.00 | - | 15.00 | 88.9% | - | - |
| typescript | pair_verify | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 86.7% | 86.7% | 1770 | 8.5x | 2632 | 1.82 | - | 9.82 | 87.8% | - | - |
| typescript | graph_neighbors | - | weights=[3, 1, 1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 82.2% | 1784 | 8.4x | 2026 | 1.00 | - | 5.48 | 81.1% | - | - |
| typescript | rag_fn_unixcoder | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 30.0% | 25.0% | 1021 | 13.5x | 1268 | 1.00 | - | 5.51 | 15.0% | 12233 | 1.37 |
| typescript | rag_fn_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 41.1% | 38.9% | 2046 | 7.4x | 2289 | 1.00 | - | 6.25 | 24.4% | 12261 | 1.30 |
| typescript | rag_fn_unixcoder | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 55.0% | 45.0% | 4094 | 3.4x | 4341 | 1.00 | - | 6.76 | 20.0% | 12233 | 1.73 |
| typescript | longcodezip | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 73.3% | 72.2% | 1729 | 8.7x | 1973 | 1.00 | - | 6.00 | 57.8% | 26654 | 8.99 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 20 | 25.0% | 30.0% | 783 | 17.6x | 1030 | 1.00 | - | 5.26 | 25.0% | 25154 | 6.42 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 43.3% | 45.6% | 732 | 20.6x | 976 | 1.00 | - | 5.25 | 37.8% | 26654 | 21.89 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 66.7% | 66.7% | 1624 | 9.3x | 1867 | 1.00 | - | 5.94 | 58.9% | 26654 | 9.50 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 20 | 70.0% | 70.0% | 3987 | 3.5x | 4233 | 1.00 | - | 6.20 | 70.0% | 25154 | 5.76 |
| typescript | longcodezip | - | compressor_model=Qwen/Qwen2.5-Coder-1.5B-Instruct | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 81.1% | 80.0% | 3592 | 4.2x | 3836 | 1.00 | - | 6.51 | 77.8% | 26654 | 10.51 |
| typescript | rag_sw_bm25 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 81.1% | 1939 | 7.8x | 2182 | 1.00 | - | 6.22 | 81.1% | - | - |
| typescript | rag_sw_bm25 | - | window=512 | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 75.6% | 75.6% | 1816 | 8.3x | 2059 | 1.00 | - | 6.41 | 75.6% | - | - |
| typescript | rag_sw_unixcoder | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 63.3% | 63.3% | 2017 | 7.5x | 2260 | 1.00 | - | 6.18 | 41.1% | 27920 | 1.84 |
| typescript | llmlingua2 | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 1990 | 7.6x | 2233 | 1.00 | - | 5.41 | 0.0% | 14724 | 6.56 |
| typescript | llmlingua2 | - | force_tokens=['?'] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 1914 | 7.9x | 2158 | 1.00 | - | 5.40 | 0.0% | 14724 | 3.88 |
| typescript | longllmlingua | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 65.6% | 64.4% | 1923 | 7.8x | 2166 | 1.00 | - | 6.24 | 5.6% | 11722 | 55.56 |
| typescript | random_line | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 3.3% | 1.1% | 1965 | 7.7x | 2207 | 1.00 | - | 6.49 | 0.0% | - | - |
| typescript | random_token | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 0.0% | 0.0% | 2001 | 7.5x | 2244 | 1.00 | - | 6.15 | 0.0% | - | - |
| typescript | rag_fn_bm25_ablation | - | functions_only=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 2011 | 7.5x | 2254 | 1.00 | - | 6.44 | 94.4% | - | - |
| typescript | rag_fn_bm25_ablation | - | stopwords=False | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 84.4% | 84.4% | 1787 | 8.4x | 2030 | 1.00 | - | 5.63 | 84.4% | - | - |
| typescript | lm_rank | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 92.2% | 92.2% | 917 | 16.4x | 1159 | 1.00 | - | 5.18 | 93.3% | 11264 | 2.64 |
| typescript | lm_rank | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 92.2% | 92.2% | 1782 | 8.4x | 2025 | 1.00 | - | 5.55 | 94.4% | 11264 | 2.64 |
| typescript | lm_rank | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 90.0% | 90.0% | 3366 | 4.5x | 3609 | 1.00 | - | 6.10 | 94.4% | 11264 | 2.64 |
| typescript | hlcs | - | - | 1024 | qwen2.5-coder:7b-instruct | run | 90 | 91.1% | 91.1% | 916 | 16.4x | 1159 | 1.00 | - | 5.32 | 92.2% | 11264 | 2.64 |
| typescript | hlcs | - | - | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 92.2% | 92.2% | 1783 | 8.4x | 2025 | 1.00 | - | 5.46 | 94.4% | 11264 | 2.64 |
| typescript | hlcs | - | - | 4096 | qwen2.5-coder:7b-instruct | run | 90 | 94.4% | 94.4% | 3371 | 4.5x | 3614 | 1.00 | - | 5.83 | 95.6% | 11264 | 2.64 |
| typescript | hlcs | - | mode=intersection | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 93.3% | 93.3% | 1783 | 8.4x | 2026 | 1.00 | - | 5.62 | 94.4% | 11264 | 2.64 |
| typescript | hlcs | - | ratio=[1, 3] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 92.2% | 92.2% | 1780 | 8.5x | 2023 | 1.00 | - | 5.50 | 95.6% | 11264 | 2.64 |
| typescript | hlcs | - | ratio=[3, 1] | 2048 | qwen2.5-coder:7b-instruct | run | 90 | 93.3% | 93.3% | 1781 | 8.5x | 2024 | 1.00 | - | 5.47 | 94.4% | 11264 | 2.64 |
| typescript | rag_paper_unixcoder | paper | - | - | qwen2.5-coder:7b-instruct | run | 90 | 46.7% | 46.7% | 1004 | 15.0x | 1247 | 1.00 | - | 5.83 | 31.1% | 27920 | 1.53 |
| typescript | pointer | tool-assisted | weights=[3, 1, 1, 3] | - | qwen2.5-coder:7b-instruct | run | 90 | 82.2% | 82.2% | 208 | 72.5x | 887 | 1.00 | - | 5.40 | 80.0% | - | - |
