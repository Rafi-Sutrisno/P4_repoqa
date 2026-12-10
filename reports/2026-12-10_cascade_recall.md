# Kelayakan kaskade BM25 → penilai LM

Dibuat oleh `python -m repoqa_ctx.cascade_recall` (laptop, tanpa LLM/GPU). Untuk tiap tugas: unit fungsi AST, peringkat BM25+ (sama persis dengan `rag_fn_bm25_plus`), lalu peringkat unit yang memuat needle. Teks needle hanya dipakai untuk evaluasi.

- **recall needle** = needle ada di kandidat yang lolos saringan (syarat agar penilai LM bisa memilihnya).
- **token yang dibaca penilai LM** = token unit kandidat / token semua unit fungsi (tokenizer CodeLlama sebagai pendekatan biaya penilai).
- **pool N token** = kandidat diambil menurut urutan BM25 sampai N token unit.

Peringkat needle di BM25: median 1, rata-rata 4.1, maksimum 80. Needle tidak ditemukan sebagai satu unit utuh: 10 tugas.

### Semua tugas (n = 600)

| saringan | recall needle | token yang dibaca penilai LM | fungsi yang dinilai |
|---|---|---|---|
| tanpa saringan (= LM_only) | 98.3% | 100% | 63 |
| top-5 | 82.5% | 21% | 5 |
| top-10 | 88.5% | 36% | 10 |
| top-20 | 93.7% | 56% | 19 |
| top-30 | 95.8% | 70% | 28 |
| top-40 | 97.2% | 80% | 36 |
| top-60 | 98.0% | 91% | 49 |
| pool 4096 token | 92.0% | 50% | 22 |
| pool 6144 token | 94.7% | 68% | 34 |
| pool 8192 token | 96.2% | 82% | 45 |

### Split dev (n = 60)

| saringan | recall needle | token yang dibaca penilai LM | fungsi yang dinilai |
|---|---|---|---|
| tanpa saringan (= LM_only) | 100.0% | 100% | 50 |
| top-5 | 83.3% | 30% | 5 |
| top-10 | 93.3% | 48% | 10 |
| top-20 | 96.7% | 65% | 18 |
| top-30 | 98.3% | 77% | 25 |
| top-40 | 98.3% | 85% | 32 |
| top-60 | 100.0% | 94% | 42 |
| pool 4096 token | 86.7% | 51% | 20 |
| pool 6144 token | 90.0% | 67% | 30 |
| pool 8192 token | 95.0% | 79% | 36 |

### Split test (n = 540)

| saringan | recall needle | token yang dibaca penilai LM | fungsi yang dinilai |
|---|---|---|---|
| tanpa saringan (= LM_only) | 98.1% | 100% | 65 |
| top-5 | 82.4% | 20% | 5 |
| top-10 | 88.0% | 34% | 10 |
| top-20 | 93.3% | 55% | 19 |
| top-30 | 95.6% | 70% | 28 |
| top-40 | 97.0% | 80% | 37 |
| top-60 | 97.8% | 91% | 49 |
| pool 4096 token | 92.6% | 50% | 22 |
| pool 6144 token | 95.2% | 68% | 34 |
| pool 8192 token | 96.3% | 82% | 46 |

### Tumpang-tindih kata: low (n = 201)

| saringan | recall needle | token yang dibaca penilai LM | fungsi yang dinilai |
|---|---|---|---|
| tanpa saringan (= LM_only) | 98.5% | 100% | 68 |
| top-5 | 60.2% | 20% | 5 |
| top-10 | 72.1% | 34% | 10 |
| top-20 | 84.6% | 53% | 19 |
| top-30 | 91.0% | 67% | 28 |
| top-40 | 95.0% | 78% | 37 |
| top-60 | 97.5% | 90% | 50 |
| pool 4096 token | 82.1% | 53% | 26 |
| pool 6144 token | 89.6% | 71% | 40 |
| pool 8192 token | 93.0% | 83% | 51 |

### Tumpang-tindih kata: medium (n = 203)

| saringan | recall needle | token yang dibaca penilai LM | fungsi yang dinilai |
|---|---|---|---|
| tanpa saringan (= LM_only) | 98.5% | 100% | 62 |
| top-5 | 91.6% | 21% | 5 |
| top-10 | 96.6% | 35% | 10 |
| top-20 | 98.5% | 56% | 19 |
| top-30 | 98.5% | 70% | 28 |
| top-40 | 98.5% | 80% | 35 |
| top-60 | 98.5% | 91% | 48 |
| pool 4096 token | 96.6% | 49% | 22 |
| pool 6144 token | 97.0% | 68% | 33 |
| pool 8192 token | 97.5% | 82% | 44 |

### Tumpang-tindih kata: high (n = 196)

| saringan | recall needle | token yang dibaca penilai LM | fungsi yang dinilai |
|---|---|---|---|
| tanpa saringan (= LM_only) | 98.0% | 100% | 60 |
| top-5 | 95.9% | 22% | 5 |
| top-10 | 96.9% | 38% | 10 |
| top-20 | 98.0% | 59% | 19 |
| top-30 | 98.0% | 74% | 28 |
| top-40 | 98.0% | 83% | 36 |
| top-60 | 98.0% | 93% | 48 |
| pool 4096 token | 97.4% | 47% | 18 |
| pool 6144 token | 97.4% | 65% | 28 |
| pool 8192 token | 98.0% | 80% | 40 |
