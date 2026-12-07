# Katalog metode: semua baseline dan usulan

Satu tempat untuk melihat setiap metode: apa tekniknya, seberapa NLP, status kode dan run, dan
dataset tempat ia berlaku. Rencana run lengkap ada di [ROADMAP.md](ROADMAP.md) tabel 2; hyperparameter
ada di ROADMAP bagian 5.

## Cara membaca

**Tingkat NLP** (seberapa besar inti metodenya berupa pemrosesan bahasa atau temu kembali teks):

| Tingkat | Arti |
|---|---|
| Tinggi | Intinya pemrosesan teks atau model bahasa: tokenisasi, BM25, embedding, reranker, perplexity LM, ekspansi kueri |
| Sedang | LLM dipakai lewat prompting sebagai alat pemilih atau penebak; NLP-nya ada di LLM, bukan di rancangan metode |
| Rendah | Intinya analisis program (graf panggilan, resolusi simbol) atau optimasi; bisa jadi pendukung, bukan klaim NLP |
| – | Batas atas/bawah atau pembanding acak |

**Dataset:** RQ = RepoQA SNF, RB = RepoBench-P, LU = LongCodeU, BL = LCA bug localization.
✔ = sudah dijalankan, ✓ = direncanakan, – = tidak berlaku. Kolom RB, LU, dan BL masih **perkiraan**
dan dicek ulang saat D1/D2.

**Status kode:** "ada" = sudah diimplementasikan dan dites di repo ini; "belum" = dibuat di fase 2.

**Status RepoQA:** run utama 41 dari 44 konfigurasi selesai; tiga konfigurasi LongCodeZip menunggu
diulang di lab (DECISIONS V6).

---

## Tabel A. Baseline (12)

| No | Baseline | Keluarga | Teknik singkat | NLP | Pakai model? | Kode | Konfigurasi di `lab.toml` | RQ | RB | LU | BL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | full | batas atas | seluruh jendela kode, persis RepoQA asli | – | – | ada | `full` | ✔ | ✓ | ✓ | – |
| B2 | no_context | batas bawah | tanpa kode, hanya deskripsi | – | – | ada | `no_context` | ✔ | ✓ | ✓ | – |
| B3 | random | kewajaran | ambil baris/token acak sampai anggaran | – | – | ada | `random_line`, `random_token` | ✔ | – | – | – |
| B4 | pemotongan | murah | simpan B token terdekat ke kursor / awal konteks | – | – | belum | – | ✓ | ✓ | ✓ | – |
| B5 | BM25 | RAG kata | BM25 per fungsi atau per jendela geser | Tinggi | – | ada | `rag_fn_bm25`, `rag_fn_bm25_plus`, `rag_sw_bm25_256/512` | ✔ | ✓ | ✓ | ✓ |
| B6 | RAG UniXcoder (2022) | RAG makna | embedding kode, kemiripan kosinus | Tinggi | encoder 125M | ada | `rag_fn_unixcoder`, `rag_sw_unixcoder`, `rag_paper_unixcoder` | ✔ | ✓ | ✓ | ✓ |
| B7 | RAG CodeRankEmbed (2024) | RAG makna | embedding kode modern | Tinggi | encoder | belum | – | ✓ | ✓ | ✓ | ✓ |
| B8 | BM25 + reranker | RAG + rerank | BM25 lalu cross-encoder, selalu dipanggil | Tinggi | reranker 0,6B | belum | – | ✓ | ✓ | ✓ | ✓ |
| B9 | LongCodeZip (2025) | kompresi LM | peringkat fungsi dengan perplexity LM, kode resmi, rank-only | Tinggi | LM 0,5B / 1,5B | ada | `longcodezip_0.5b`, `longcodezip_1.5b` | ✔* | ✓ | ✓ | ✓ |
| B10 | LongLLMLingua | kompresi LM | buang token dengan perplexity kondisional terhadap kueri | Tinggi | LM kecil | ada | `longllmlingua` | ✔ | ✓ | ✓ | – |
| B11 | LLMLingua-2 | kompresi LM | klasifikasi token simpan/buang | Tinggi | encoder | ada | `llmlingua2`, `llmlingua2_no_newline` | ✔ | ✓ | ✓ | – |
| B12 | RepoCoder (2023) | ambil berulang | ambil, buat draf, ambil lagi dengan draf | Sedang | LLM penjawab | belum | – | – | ✓ | – | – |

\* menunggu ulang di lab (DECISIONS V6).

`llmlingua` (versi pertama) ada kodenya tetapi dilewati: tidak muat di GPU dan terlalu lambat di CPU
(DECISIONS V5).

---

## Tabel B. Usulan (S1–S20)

Kolom **Asal teknik** menyebut dari mana idenya berasal. Ini penting untuk menulis pembeda di paper
(lihat ROADMAP "Pembeda usulan dari metode asal").

| No | Usulan | Teknik singkat | NLP | Teknik NLP/IR | Asal teknik | Panggilan LLM tambahan? | Kode | RQ | RB | LU | BL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | BM25 terstruktur | BM25 per bidang (nama, tanda tangan, komentar, isi), digabung RRF berbobot | Tinggi | tokenisasi, pemecahan identifier, stopword, BM25, rank fusion | BM25, BM25F (2004), RRF (2009) | tidak | ada (`struct_bm25`) | ✔ | ✓ | ✓ | ✓ |
| S2 | LLM memilih dari indeks | LLM melihat daftar fungsi lalu memilih | Sedang | LLM sebagai pemilih zero-shot | LLM-as-ranker | ya | ada (`index_select`) | ✔ | ✓ | ✓ | ✓ |
| X1 | S2 + ringkasan | seperti S2, indeks berisi ringkasan LLM per fungsi | Sedang | ringkasan kode → bahasa alami | code summarization | ya (banyak) | ada (`X1_sum`) | cek laporan lab | – | – | – |
| S3 | kaskade | S1 menyaring 20 kandidat, LLM memilih | Sedang | retrieve-then-rerank | retrieve-then-rerank | ya | ada (`cascade`) | ✔ | ✓ | ✓ | ✓ |
| S4 | jumlah fungsi adaptif | jumlah fungsi ditentukan margin skor (varian: keyakinan LLM) | Rendah (varian llm: Sedang) | margin skor, estimasi keyakinan | adaptive-k retrieval | varian llm saja | ada (`adaptive_k`) | ✔ | ✓ | ✓ | ✓ |
| S5 | HyDE kode | LLM menebak kode, tebakan jadi kueri BM25 | Sedang | ekspansi kueri dengan generasi | HyDE (ACL 2023) | ya | ada (`hyde_code`) | ✔ | – | ✓ | ✓ |
| S6 | LLM memilih A/B | dua kandidat teratas yang berdekatan dibandingkan LLM | Sedang | perbandingan berpasangan oleh LLM | pairwise ranking prompting | ya (saat berdekatan) | ada (`pair_verify`) | ✔ | – | – | ✓ |
| S7 | tetangga graf | tambah fungsi yang dipanggil/memanggil kandidat teratas | Rendah | analisis program (graf panggilan) | RAG kode berbasis graf | tidak | ada (`graph_neighbors`) | ✔ | ✓ | ✓ | ✓ |
| S8 | pointer | LLM menjawab ID, sistem menyalin fungsinya | Rendah | trik sistem | – | ya | ada (`pointer`) | ✔ | – | – | – |
| S9 | kata + makna | BM25 + embedding kode, digabung RRF | Tinggi | dense retrieval, hybrid retrieval | hybrid retrieval | tidak | belum | ✓ | ✓ | ✓ | ✓ |
| S10 | makna per bidang | embedding terpisah per bidang fungsi | Tinggi | dense retrieval multi-bidang | multi-field dense retrieval | tidak | belum | ✓ | ✓ | ✓ | ✓ |
| S11 | pandangan bahasa alami | ubah kode jadi teks (identifier dipecah, komentar, nama parameter) lalu cari | Tinggi | normalisasi teks, pencarian teks | code-to-text normalization | tidak | belum | ✓ | ✓ | ✓ | ✓ |
| S12 | jembatan kosakata repo | pelajari padanan kata deskripsi ↔ kata kode dari repo itu sendiri, lalu ekspansi kueri | Tinggi | translation model IR, PMI, ekspansi kueri | Berger & Lafferty (SIGIR 1999) | tidak | belum | ✓ | – | ✓ | ✓ |
| S13 | umpan balik semu | ambil kata dari kandidat teratas untuk memperluas kueri | Tinggi | relevance model / RM3 | RM3 | tidak | belum | ✓ | ✓ | ✓ | ✓ |
| S14 | resolusi definisi | ikuti simbol di kueri kode ke definisinya | Rendah | analisis program (resolusi simbol) | – | tidak | belum | – | ✓ | ✓ | – |
| S15 | graf + PageRank | sebar skor ke graf panggilan dengan PageRank terpersonalisasi | Rendah | algoritma graf | PageRank terpersonalisasi | tidak | belum | ✓ | ✓ | ✓ | ✓ |
| S16 | fokus + peta + knapsack | fungsi teratas utuh, sisanya hanya tanda tangan, diisi dengan knapsack | Rendah | optimasi anggaran | knapsack | tidak | belum | ✓ | ✓ | ✓ | ✓ |
| S17 | reranker saat ragu | reranker 0,6B hanya dipanggil saat skor ragu, biayanya masuk anggaran | Tinggi | cross-encoder reranking | reranker siap pakai | reranker (bukan LLM penjawab) | belum | ✓ | ✓ | ✓ | ✓ |
| S18 | RepoCoder + anggaran per unit | ambil berulang dengan draf, isi anggaran per fungsi (S16) | Sedang | generation-augmented retrieval | RepoCoder (EMNLP 2023) | ya | belum | – | ✓ | – | – |
| S19 | eskalasi saat ragu | jalur murah dulu; LLM (S5/S17) hanya saat ragu | Sedang | estimasi ketidakpastian, komputasi selektif | selective/adaptive computation | ya (sebagian tugas) | belum | ✓ | ✓ | ✓ | ✓ |
| S20 | gabungan | S9 + S11 + S12/S14 + S16 + S19 | Tinggi | gabungan di atas | kombinasi | ya (sebagian tugas) | belum | ✓ | ✓ | ✓ | ✓ |

Varian yang juga sudah dijalankan di RepoQA (grup `tambahan`): `S1_equal_weights`, `S1_skeleton`,
`S2_doc`, `S4_margin`, `S4_units`, `S4_llm`, `S5_s1`, `S5_s3`.

---

## Ringkasan

| Kelompok | Baseline | Usulan |
|---|---|---|
| NLP tinggi | B5–B11 | S1, S9–S13, S17, S20 |
| NLP sedang (LLM sebagai alat) | B12 | S2, X1, S3, S5, S6, S18, S19 |
| NLP rendah (pendukung) | – | S4, S7, S8, S14, S15, S16 |
| Kode sudah ada | B1–B3, B5, B6, B9–B11 | S1–S8, X1 |
| Belum dibuat (fase 2) | B4, B7, B8, B12 | S9–S20 |
| Berlaku di keempat dataset (perkiraan) | B5–B9 | S1–S4, S7, S9–S11, S13, S15–S17, S19, S20 |
