# Ringkasan hasil RepoQA SNF (run utama lab, 2026-12-08)

Sumber angka: [summary.md](summary.md) (split test) dan [summary_all.md](summary_all.md) (600 tugas).
Model penjawab `qwen2.5-coder:7b-instruct` (Ollama), ambang BLEU 0,8, pass@1 dengan
`ignore_comments=True` (angka utama, seperti paper LongCodeZip). Konfigurasi: [lab.toml](lab.toml).

Bagian 1–7 ditulis dari tabel rata-rata. Uji statistik berpasangan dan analisis tumpang-tindih kata
ada di bagian 8 (sumber: [analysis.md](analysis.md) dan [per_task.csv](per_task.csv)).

Kode B dan S mengikuti [docs/KATALOG_METODE.md](../../docs/KATALOG_METODE.md).

---

## 1. Jawaban pertanyaan inti

> Apakah seleksi fungsi yang melibatkan LLM mengalahkan seleksi murah tanpa LLM (S1) pada anggaran
> token yang sama?

**Secara umum tidak.** Pada anggaran 2048 token (split test):

- Dari enam usulan yang memanggil LLM tambahan, hanya **S5 (HyDE)** yang di atas S1, dengan selisih +1,5 dan
  +2,8 poin. Itu pun dengan token input lebih banyak dan waktu 3–4 kali lipat. S2, S3, S4-llm, dan S6
  sama dengan S1 atau di bawahnya.
- **Seleksi murah terbaik justru baseline B5 `rag_fn_bm25_plus`**, yaitu BM25 biasa per fungsi
  dengan stopword. Skornya 83,1%, hanya 1,5 poin di bawah konteks penuh (84,6%), dengan token input
  sekitar 7 kali lebih sedikit (2216 vs 15374). Skor ini juga di atas semua usulan S dan di atas
  LongCodeZip (81,1%).
- **Tujuan "skor setara full dengan token jauh lebih sedikit" hampir tercapai, tetapi oleh baseline
  B5, bukan oleh usulan.** S1 tertinggal 6,8 poin dari B5.

## 2. Tabel utama: anggaran 2048, split test (540 tugas)

`ctx` = rata-rata token konteks kode di prompt jawaban. `input` = rata-rata seluruh token input LLM
per tugas, termasuk panggilan tambahan; ini ukuran biaya yang adil. `retensi` = bagian tugas yang
fungsi jarumnya masih utuh di konteks.

### Baseline (B)

| Kode | Konfigurasi | pass@1 | ctx | input | panggilan | retensi | detik/tugas |
|---|---|---|---|---|---|---|---|
| B1 | `full` | **84,6%** | 15138 | 15374 | 1 | 100% | 12,1 |
| B2 | `no_context` | 0,0% | 0 | 237 | 1 | 0% | 4,8 |
| B3 | `random_line` | 4,1% | 1981 | 2217 | 1 | 0,6% | 6,2 |
| B3 | `random_token` | 0,2% | 2006 | 2242 | 1 | 0% | 6,4 |
| B5 | `rag_fn_bm25` | 60,2% | 2029 | 2265 | 1 | 63,9% | 6,2 |
| B5 | `rag_fn_bm25_plus` | **83,1%** | 1980 | 2216 | 1 | 90,0% | 5,5 |
| B5 | `rag_sw_bm25_256` | 64,6% | 1940 | 2177 | 1 | 66,5% | 5,8 |
| B5 | `rag_sw_bm25_512` | 62,2% | 1816 | 2052 | 1 | 65,2% | 6,0 |
| B6 | `rag_fn_unixcoder` | 45,7% | 1996 | 2233 | 1 | 45,2% | 5,8 |
| B6 | `rag_sw_unixcoder` | 56,9% | 2011 | 2248 | 1 | 45,9% | 5,7 |
| B6 | `rag_paper_unixcoder` (versi paper, tanpa anggaran) | 47,4% | 1079 | 1315 | 1 | 38,1% | 5,4 |
| B9 | `longcodezip_0.5b` | 81,1% | 1768 | 2004 | 1 | 82,6% | 5,6 (+6,5 kompresi) |
| B9 | `longcodezip_1.5b` | 81,1% | 1735 | 1972 | 1 | 85,6% | 5,5 (+7,9 kompresi) |
| B10 | `longllmlingua` | 61,5% | 1925 | 2161 | 1 | 8,5% | 5,7 (+46 kompresi) |
| B11 | `llmlingua2` | 0,9% | 1965 | 2201 | 1 | 0% | 5,3 |
| B11 | `llmlingua2_no_newline` | 1,7% | 1902 | 2139 | 1 | 0,2% | 5,9 |

### Usulan (S)

| Kode | Konfigurasi | Pakai LLM tambahan? | pass@1 | ctx | input | panggilan | retensi | detik/tugas |
|---|---|---|---|---|---|---|---|---|
| S1 | `struct_bm25` bobot [3,1,1,3] | tidak | 76,3% | 1979 | 2215 | 1 | 83,5% | 5,5 |
| S1 | `S1_equal_weights` [1,1,1,1] | tidak | 75,2% | 1979 | 2215 | 1 | 82,8% | 5,6 |
| S1 | `S1_skeleton` | tidak | 77,0% | 1993 | 2229 | 1 | 83,5% | 5,5 |
| S2 | `index_select` | ya | 69,1% | 656 | 3654 | 2 | 72,4% | 12,2 |
| S2 | `S2_doc` | ya | 68,9% | 670 | 4055 | 2 | 72,8% | 12,5 |
| S3 | `cascade` | ya | 73,7% | 503 | 1826 | 2 | 77,6% | 10,8 |
| S4 | `S4_margin` | tidak | 65,6% | 1121 | 1357 | 1 | 69,6% | 5,3 |
| S4 | `S4_units` | tidak | 57,4% | 738 | 974 | 1 | 60,9% | 5,3 |
| S4 | `S4_llm` | ya | 70,4% | 218 | 1546 | 2 | 70,4% | 10,7 |
| S5 | `S5_s1` (HyDE lalu S1) | ya | **79,1%** | 1978 | 2450 | 2 | 86,5% | 16,0 |
| S5 | `S5_s3` (HyDE lalu S3) | ya | 77,8% | 497 | 2052 | 3 | 81,3% | 21,2 |
| S6 | `pair_verify` | ya (saat ragu) | 76,7% | 1976 | 2930 | 1,93 | 83,0% | 10,3 |
| S7 | `graph_neighbors` | tidak | 73,9% | 1977 | 2213 | 1 | 80,0% | 5,6 |
| S8 | `pointer` (jalur dibantu alat, tanpa anggaran) | ya | 67,8% | 227 | 1080 | 1 | 67,8% | 5,6 |

### Semua 600 tugas (dev + test), anggaran 2048

Urutan dan selisihnya sama dengan split test; perbedaannya paling besar sekitar 1 poin.

| Kode | Konfigurasi | pass@1 (600) |
|---|---|---|
| B1 | full | 84,5% |
| B5 | `rag_fn_bm25_plus` | 83,3% |
| B9 | `longcodezip_1.5b` / `0.5b` | 81,3% / 80,8% |
| S5 | `S5_s1` / `S5_s3` | 79,0% / 77,3% |
| S1 | `S1_skeleton` / S1 / `S1_equal_weights` | 76,8% / 76,3% / 74,8% |
| S6 | `pair_verify` | 76,3% |
| S7 | `graph_neighbors` | 73,7% |
| S3 | `cascade` | 73,3% |
| S2 | `index_select` / `S2_doc` | 69,5% / 69,2% |
| S4 | `S4_llm` / `S4_margin` / `S4_units` | 69,8% / 65,5% / 56,7% |
| S8 | `pointer` | 67,2% |
| B5 | `rag_sw_bm25_256` / `512` / `rag_fn_bm25` | 63,8% / 61,3% / 60,7% |
| B10 | `longllmlingua` | 61,0% |
| B6 | `rag_sw_unixcoder` / `rag_paper_unixcoder` / `rag_fn_unixcoder` | 57,2% / 48,5% / 45,7% |
| B3, B11, B2 | acak, LLMLingua-2, tanpa konteks | ≤ 4,5% |

## 3. Anggaran lain (1024 dan 4096, 120 tugas, semuanya split test)

Anggaran 1024 dan 4096 hanya dijalankan pada 120 tugas pertama, jadi tidak bisa dibandingkan
langsung dengan kolom 2048 yang memakai 540 tugas.

| Kode | Konfigurasi | 1024 | 2048 (540 tugas) | 4096 |
|---|---|---|---|---|
| B5 | `rag_fn_bm25` | 53,3% | 60,2% | 69,2% |
| B5 | `rag_fn_bm25_plus` | **73,3%** | **83,1%** | **82,5%** |
| B6 | `rag_fn_unixcoder` | 37,5% | 45,7% | 62,5% |
| B9 | `longcodezip_1.5b` | 63,3% | 81,1% | 80,8% |
| S1 | `struct_bm25` [3,1,1,3] | 70,8% | 76,3% | 80,8% |
| S2 | `index_select` | 67,5% | 69,1% | 70,8% |
| S3 | `cascade` | 70,0% | 73,7% | 71,7% |

- **Pada 1024 token, S1 (70,8%) jauh di atas LongCodeZip (63,3%).** Dari seluruh hasil, ini satu-satunya
  keunggulan S1 yang mencolok atas baseline kuat. Namun S1 tetap di bawah B5 `rag_fn_bm25_plus` (73,3%).
- S2 dan S3 hampir tidak naik saat anggaran ditambah. LLM hanya memilih beberapa fungsi, sehingga
  token konteksnya (500–900) jauh di bawah anggaran.

## 4. S1 vs S1_equal_weights

| | test (540) | 600 tugas | retensi (test) |
|---|---|---|---|
| S1 [3,1,1,3] | 76,3% | 76,3% | 83,5% |
| S1_equal_weights [1,1,1,1] | 75,2% | 74,8% | 82,8% |
| selisih | +1,1 | +1,5 | +0,7 |

Bobot hasil penyetelan di dev hanya menambah sekitar 1 poin. Kemungkinan besar selisih ini tidak
signifikan, tetapi perlu dipastikan dengan uji McNemar.

## 5. Per bahasa (test, anggaran 2048)

| Bahasa | B1 full | B5 bm25 | B5 bm25_plus | B9 LongCodeZip 0.5b | S1 | S1 equal | S5_s1 |
|---|---|---|---|---|---|---|---|
| cpp | 73,3% | 44,4% | 72,2% | 65,6% | 64,4% | 62,2% | 68,9% |
| go | 87,8% | 73,3% | 85,6% | 92,2% | 77,8% | 77,8% | 77,8% |
| java | 88,9% | 56,7% | 84,4% | 85,6% | 75,6% | 73,3% | 78,9% |
| python | 84,4% | 74,4% | 86,7% | 87,8% | 77,8% | 76,7% | 82,2% |
| rust | 82,2% | 36,7% | 81,1% | 82,2% | 78,9% | 77,8% | 81,1% |
| typescript | 91,1% | 75,6% | 88,9% | 73,3% | 83,3% | 83,3% | 85,6% |

S1 kalah dari B5 `rag_fn_bm25_plus` di semua bahasa. Selisih terbesar di cpp, java, dan python
(8–9 poin).

## 6. Temuan penting dan dugaan penyebab

1. **Field fusion di S1 merugikan.** S1 dan B5 `rag_fn_bm25_plus` memakai kandidat yang sama (unit
   fungsi), tokenizer yang sama, stopword yang sama, dan BM25 dengan k1 = 1,5 dan b = 0,75. Satu-satunya
   perbedaan: S1 menambahkan bidang nama, signature, dan doc, lalu menggabungkan peringkat keempat
   bidang dengan RRF. B5 hanya memakai peringkat bidang isi. Artinya, penambahan bidang dan RRF
   **menurunkan** retensi dari 90,0% ke 83,5% dan pass@1 dari 83,1% ke 76,3%.
   - Dugaan: RRF hanya memakai urutan, bukan besar skor. Fungsi yang skor isinya jauh di atas
     fungsi lain tetap bisa tersalip oleh fungsi yang kebetulan unggul di bidang nama atau doc.
   - Bobot dev [3,1,1,3] dipilih dari empat kandidat yang semuanya memakai keempat bidang. Bobot
     [0,0,0,1] (hanya isi, setara B5) tidak ikut diuji, padahal pemeriksaan ini murah dan tidak butuh LLM.
2. **Pemanggilan LLM untuk memilih fungsi belum sebanding dengan biayanya.** S2 dan S3 memangkas
   konteks sampai 500–650 token, tetapi retensinya turun (72–78%). S2 bahkan memakai token input lebih
   banyak (3654) daripada S1 (2215). Satu-satunya usulan LLM yang menaikkan skor adalah S5 (HyDE),
   karena tebakan kode menjembatani deskripsi bahasa alami dan kode.
3. **B5 `rag_fn_bm25` vs `rag_fn_bm25_plus` (60,2% vs 83,1%).** Selisih 23 poin ini datang dari dua
   hal yang sederhana: hanya unit fungsi yang menjadi kandidat, dan stopword dibuang. Rincian
   pengaturan BM25 ini perlu ditulis jelas di paper karena sangat memengaruhi kekuatan baseline.
4. **Kompresi token merusak kode.** LLMLingua-2 (B11) hampir 0%. LongLLMLingua (B10) mendapat 61,5%
   walaupun retensinya hanya 8,5% (retensi = fungsi utuh). Dugaan: sisa token cukup bagi model
   untuk menyusun ulang fungsinya.
   Sebaliknya, metode yang menjaga fungsi tetap utuh (B5, B9, S1) jauh lebih baik.
5. **UniXcoder (B6) lemah**, 45–57%, di bawah BM25 biasa. Embedding kode lama tidak cocok untuk
   deskripsi panjang bahasa alami.

## 7. Dampak untuk keputusan berikutnya

- **S1 dalam bentuk sekarang sulit dijual sebagai kontribusi utama.** S1 kalah dari baseline yang
  lebih sederhana di semua bahasa dan semua anggaran. Langkah
  berikutnya: analisis kegagalan di dev dan rancangan ulang (S1+).
- Pemeriksaan murah di laptop yang bisa langsung dikerjakan (tanpa LLM, metrik retensi, split dev):
  1. bobot [0,0,0,1] dan kombinasi dengan isi dominan, misalnya [1,0,0,3] dan [0,0,1,3];
  2. fusi berbasis skor (skor BM25 dinormalisasi lalu dijumlahkan, BM25F) sebagai pengganti RRF;
  3. jarak retensi S1 vs B5 per tugas: tugas mana yang hilang dan bidang mana yang menyebabkannya.
- Uji statistik dan analisis tumpang-tindih kata tetap dibutuhkan sebelum tag `repoqa-final`.
  Skripnya sudah siap; cara menjalankannya ada di bawah.

### Cara melengkapi

Di lab, setelah `git pull`:

```powershell
python -m repoqa_ctx.analyze results/ctx --out reports/2026-12-08_lab
```

Perintah ini menghasilkan `per_task.csv` dan `analysis.md` (McNemar, Holm, CI bootstrap, pass@1
per kelompok tumpang-tindih kata).

---

## 8. Uji statistik dan tumpang-tindih kata (split test, anggaran 2048)

McNemar eksak dua sisi pada tugas yang sama; "hanya A / hanya B" = tugas yang lulus di satu metode saja.

### 8.1 Perbandingan kunci

| Perbandingan | pass@1 | hanya A | hanya B | p |
|---|---|---|---|---|
| B5 BM25+ vs full | 83,1 vs 84,6 | 42 | 50 | 0,47 (tidak signifikan) |
| LongCodeZip 1.5b vs full | 81,1 vs 84,6 | 42 | 61 | 0,076 (tidak signifikan) |
| B5 vs LongCodeZip 1.5b | 83,1 vs 81,1 | 58 | 47 | 0,33 (tidak signifikan) |
| B5 vs S1 | 83,1 vs 76,3 | 60 | 23 | 6·10⁻⁵ (Holm 0,0008) |
| S5_s1 vs S1 | 79,1 vs 76,3 | 35 | 20 | 0,058 (Holm 0,41) |
| B5 vs S5_s1 | 83,1 vs 79,1 | 49 | 27 | 0,015 |
| S1 vs S1_equal_weights | 76,3 vs 75,2 | 23 | 17 | 0,43 (tidak signifikan) |

- **B5 setara full** secara statistik, dengan token input ~7 kali lebih sedikit. LongCodeZip juga tidak
  berbeda signifikan dari full, dan B5 vs LongCodeZip pun tidak berbeda signifikan.
- **Ada 42 tugas yang lulus dengan B5 tetapi gagal dengan full**: bukti efek penyaringan pengecoh.
- Bobot dev S1 [3,1,1,3] tidak berbeda signifikan dari bobot setara.

### 8.2 Per kelompok tumpang-tindih kata

Kelompok = sepertiga dari 600 tugas menurut proporsi kata deskripsi yang muncul di fungsi jarum
(batas 0,098 dan 0,167). Test: rendah n = 174, sedang n = 180, tinggi n = 186.

| Metode | rendah | sedang | tinggi |
|---|---|---|---|
| full | 73,6% | 89,4% | 90,3% |
| B5 BM25+ | 66,1% | **90,0%** | **92,5%** |
| LongCodeZip 1.5b | **74,1%** | 85,0% | 83,9% |
| LongCodeZip 0.5b | 72,4% | 81,7% | 88,7% |
| S5_s1 (HyDE) | 70,7% | 84,4% | 81,7% |
| S1 | 63,8% | 83,3% | 81,2% |
| BM25 polos | 32,2% | 63,9% | 82,8% |
| RAG UniXcoder (paper) | 46,6% | 48,9% | 46,8% |

| B5 vs … per kelompok | rendah | sedang | tinggi |
|---|---|---|---|
| LongCodeZip 1.5b | −8,0 (p = 0,054) | +5,0 (p = 0,12) | **+8,6 (p = 0,007)** |
| S5_s1 | −4,6 (p = 0,22) | +5,6 (p = 0,041) | **+10,8 (p < 0,001)** |
| full | −7,5 (p = 0,085) | +0,6 (p = 1) | +2,2 (p = 0,48) |

- **BM25 kuat saat kata-katanya cocok dan melemah saat tidak cocok.** Di kelompok tinggi B5 di atas full
  dan LongCodeZip; di kelompok rendah B5 tertinggal dari full, LongCodeZip, dan HyDE.
- **HyDE (C) membantu di kelompok rendah tetapi merusak di kelompok tinggi.** Ini alasan langsung untuk
  gerbang: HyDE hanya dipanggil saat BM25 ragu.
- **Batas atas gabungan (oracle):** tugas yang lulus di B5 **atau** S5_s1 = 88,1% (rendah 77,6%);
  B5 **atau** LongCodeZip = 91,9% (rendah 83,3%). Keduanya di atas full (84,6%). Ini batas atas
  dengan gerbang sempurna, bukan hasil yang bisa dicapai langsung.
- Rata-rata tumpang-tindih per bahasa: cpp 0,097 (terendah), rust 0,112, java 0,143, go 0,161,
  typescript 0,168, python 0,170. Ini cocok dengan B5 yang paling lemah di cpp.
