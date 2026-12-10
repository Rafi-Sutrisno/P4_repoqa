# Ringkasan hasil RepoQA SNF (run utama lab, 2026-12-08)

Sumber angka: [summary.md](summary.md) (split test) dan [summary_all.md](summary_all.md) (600 tugas).
Model penjawab `qwen2.5-coder:7b-instruct` (Ollama), ambang BLEU 0,8, pass@1 dengan
`ignore_comments=True` (angka utama, seperti paper LongCodeZip). Konfigurasi: [lab.toml](lab.toml).

Bagian 1–7 ditulis dari tabel rata-rata. Uji statistik berpasangan dan analisis tumpang-tindih kata
ada di bagian 8 (sumber: [analysis.md](analysis.md) dan [per_task.csv](per_task.csv)).

Kode B dan S mengikuti [docs/KATALOG_METODE.md](../../docs/KATALOG_METODE.md).

> **Pembaruan 2026-12-10 (hasil akhir).** Bagian 1–8 adalah hasil eksplorasi fase 1 (S1–S8, split
> test). Setelah itu dijalankan usulan akhir **HLCS** (union bergiliran penilai leksikal BM25 dan
> penilai LM perplexity bersyarat) beserta ablasinya di tiga anggaran. Hasilnya ada di **bagian 9**,
> dan jawaban pertanyaan inti berubah: **ya**, seleksi yang melibatkan model bahasa (penilai LM)
> mengalahkan seleksi murah BM25+ secara signifikan di anggaran 1024 dan 2048. Angka utama bagian 9
> memakai **semua 600 tugas**; split test (540) sebagai lampiran.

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

---

## 9. Hasil akhir: HLCS dan ablasinya (2026-12-10)

Sumber: [../2026-12-09_final/leaderboard.md](../2026-12-09_final/leaderboard.md) (semua 600 tugas),
lampiran [../2026-12-09_final_test/leaderboard.md](../2026-12-09_final_test/leaderboard.md) (split
test, 540 tugas), data per tugas [../2026-12-10_lab/per_task.csv](../2026-12-10_lab/per_task.csv).
Metode dijelaskan di `docs/pribadi/USULAN.md`. Uji: McNemar eksak dua sisi, koreksi Holm per tabel.

**Metode:**
- **HLCS (usulan):** unit fungsi AST; peringkat leksikal BM25+ (k1 = 1,5, b = 0,75, stopword) dan
  peringkat LM PPL(deskripsi) − PPL(deskripsi | fungsi) dengan Qwen2.5-Coder-1.5B; digabung bergiliran
  1:1; fungsi utuh diambil sampai anggaran penuh. Tanpa hyperparameter yang disetel.
- **LM saja (ablasi):** hanya peringkat LM. **BM25+ (leksikal saja):** B5.

### 9.1 Tiga anggaran (600 tugas, pass@1)

| Metode | 1024 | 2048 | 4096 | Token input (2048) |
|---|---|---|---|---|
| **HLCS** | 85,5 | 87,8 | **87,0** | 2.210 |
| LM saja | **88,5** | **88,0** | 86,8 | 2.204 |
| BM25+ (B5) | 77,8 | 83,3 | 86,3 | 2.211 |
| full | 84,5 | 84,5 | 84,5 | 15.370 |
| LongCodeZip 1.5B | 64,8 | 81,3 | 84,2 | 1.970 |

Varian HLCS di 2048: intersection 87,8; rasio 3:1 88,2; rasio 1:3 87,7. Ablasi BM25+: tanpa stopword
72,0; semua potongan 79,7.

### 9.2 Uji berpasangan terhadap HLCS (600 tugas)

Selisih = pembanding − HLCS (poin persen). `*` = p (Holm) < 0,05.

| Pembanding | 1024 | 2048 | 4096 |
|---|---|---|---|
| BM25+ | −7,7 * (p = 7e-8) | −4,5 * (p = 0,0007) | −0,7 (p = 1) |
| LongCodeZip 1.5B | −20,7 * (p = 5e-19) | −6,5 * (p = 0,0009) | −2,8 (p = 0,37) |
| full | −1,0 (p = 0,64) | −3,3 (p = 0,20) | −2,5 (p = 0,37) |
| LM saja | **+3,0 \* (p = 0,016)** | +0,2 (p = 1) | −0,2 (p = 1) |

- HLCS **signifikan lebih baik dari BM25+ dan LongCodeZip** di 1024 dan 2048; di 4096 semua metode
  seleksi berkumpul dan tidak ada selisih signifikan.
- HLCS **setara dengan full** di semua anggaran (selisih positif, tidak signifikan) dengan token input
  4–12x lebih sedikit.
- Terhadap **LM saja**: setara di 2048 dan 4096; **kalah signifikan di 1024**.
- LM saja adalah satu-satunya metode yang signifikan lebih baik dari full (1024: +4,0, p = 0,03).

### 9.3 Per kelompok tumpang-tindih kata (600 tugas)

Kelompok tersier tumpang-tindih kata deskripsi–needle (rendah n = 201, sedang n = 203, tinggi n = 196).

| Metode | 1024 rendah / sedang / tinggi | 2048 rendah / sedang / tinggi | 4096 rendah / sedang / tinggi |
|---|---|---|---|
| **HLCS** | 79,6 / 85,7 / 91,3 | **82,6** / 88,7 / 92,3 | **80,6** / 87,2 / 93,4 |
| LM saja | **83,1** / 88,2 / 94,4 | 80,1 / 90,6 / 93,4 | 80,1 / 88,2 / 92,3 |
| BM25+ | 62,2 / 82,3 / 89,3 | 67,7 / 90,1 / 92,3 | 76,1 / 88,7 / 94,4 |
| full | 74,1 / 88,7 / 90,8 | 74,1 / 88,7 / 90,8 | 74,1 / 88,7 / 90,8 |
| LongCodeZip 1.5B | 56,7 / 68,5 / 69,4 | 75,6 / 84,2 / 84,2 | 75,1 / 84,7 / 92,9 |

- Di 2048 dan 4096, HLCS punya skor **kelompok terburuk tertinggi** dari semua metode (82,6 dan 80,6).
- Di 1024, LM saja unggul di semua kelompok.
- BM25+ paling lemah di kelompok rendah; selisih itu yang ditutup penilai LM.

### 9.4 Saling melengkapi BM25+ dan LM saja (600 tugas)

| Anggaran | Hanya BM25+ lulus | Hanya LM saja lulus | Batas atas gabungan ideal | HLCS |
|---|---|---|---|---|
| 1024 | 15 | 79 | 91,0 | 85,5 |
| 2048 | 19 | 47 | 91,2 | 87,8 |
| 4096 | 24 | 27 | 90,8 | 87,0 |

BM25+ meluluskan 15–24 tugas yang gagal di LM saja, jadi kedua penilai membawa informasi berbeda.
HLCS merebut sebagian tugas itu (9/15, 14/19, 14/24), tetapi kehilangan sebagian tugas milik LM saja
(24/79, 12/47, 8/27) karena anggaran dibagi dua; kerugian ini paling besar di 1024.

### 9.5 Biaya per tugas (2048, 600 tugas)

| Metode | Token input penjawab | Token penilai/kompresor | Detik |
|---|---|---|---|
| BM25+ | 2.211 | 0 | 5,6 |
| HLCS | 2.210 | 16.663 | 10,3 |
| LM saja | 2.204 | 16.663 | 10,4 |
| full | 15.370 | 0 | 12,1 |
| LongCodeZip 1.5B | 1.970 | 25.729 | 13,4 |

Token penilai memakai tokenizer model penilai (dicatat terpisah). HLCS dan LM saja sama mahal (seluruh
fungsi dinilai LM); keduanya ±2x lebih lambat dari BM25+, tetapi lebih cepat dari full dan LongCodeZip.

### 9.6 Lampiran: split test (540 tugas)

| Metode | 1024 | 2048 | 4096 |
|---|---|---|---|
| HLCS | 85,7 | 88,0 | 86,3 |
| LM saja | 88,7 | 88,5 | 86,5 |
| BM25+ | 77,0 | 83,1 | 86,3 |
| full | 84,6 | 84,6 | 84,6 |
| LongCodeZip 1.5B | 64,4 | 81,1 | 84,3 |

Kesimpulan sama dengan 600 tugas: HLCS signifikan di atas BM25+ dan LongCodeZip di 1024/2048
(2048: −4,8, p = 0,001 dan −6,9, p = 0,0009), setara dengan full, setara dengan LM saja di 2048/4096,
dan kalah dari LM saja di 1024 (+3,0, p = 0,03).

### 9.7 Catatan jujur

- **LM saja sama kuat dengan HLCS**, dan lebih baik di 1024. Deskripsi RepoQA dibuat oleh LLM dari
  fungsi needle, sehingga penilai LM (yang mengukur seberapa mudah deskripsi ditebak dari fungsi)
  diuntungkan oleh cara benchmark dibuat. Di dataset dengan kueri buatan manusia keunggulan ini
  belum tentu ada; itu diuji di tahap multi-dataset.
- **Penilai LM sama dengan LongCodeZip** (rumus dan model resmi), tetapi hasilnya jauh berbeda
  (1024: 88,5 vs 64,8). Pembedanya ada di unit (AST, fungsi utuh) dan cara mengisi anggaran.
- Penilai (Qwen2.5-Coder-1.5B) satu keluarga dengan model penjawab (Qwen2.5-Coder-7B); kemungkinan
  keuntungan keluarga yang sama belum diuji.
- **Kaskade** (BM25 menyaring, LM menilai sisanya) tidak dilanjutkan: penghematan kecil dan needle
  hilang di kueri sulit ([../2026-12-10_cascade_recall.md](../2026-12-10_cascade_recall.md)).
- Split dev (60 tugas) dipakai selama pengembangan untuk cek retensi dan keputusan lanjut; tidak ada
  hyperparameter HLCS yang disetel. Lampiran split test memberi kesimpulan yang sama.
- Penyimpangan teknis LongCodeZip (penanda yang dipadatkan untuk satu tugas di 1024, pelepasan model
  Ollama sebelum kompresi): `docs/DECISIONS.md` L1–L4.
