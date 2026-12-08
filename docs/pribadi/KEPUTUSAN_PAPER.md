# Keputusan paper (catatan pribadi)

Hanya untuk kamu baca. Bukan aturan untuk Claude; kamu sendiri yang menentukan isi paper setelah
melihat hasil akhir.

## Yang kamu tentukan setelah hasil keluar

- **Usulan utama (novelty):** satu usulan saja.
- **Dataset di paper:** dataset tempat usulan itu berlaku. Kalau hanya berlaku di 3, tulis dengan 3
  dataset sejak awal.
- **Baseline di paper:** pilih dari yang sudah dijalankan (ROADMAP tabel 2).

## Pengingat supaya aman di depan penguji

1. Dataset boleh dikeluarkan karena usulan **tidak berlaku** di sana. Dataset tempat usulan berlaku
   tapi kalah sebaiknya tetap dilaporkan.
2. Usulan lain yang sudah dijalankan cukup disebut di tabel eksplorasi atau lampiran.
3. Kalau novelty dipilih setelah melihat hasil, sebut terbuka di paper, misalnya: "dari N varian
   yang dieksplorasi, X dipilih karena ...".
4. Untuk usulan yang berasal dari metode lain (S5 HyDE, S9 hybrid, S17 reranker, S18 RepoCoder),
   sebut asalnya dan tunjukkan pembedanya (ROADMAP bagian "Pembeda usulan dari metode asal").

## Kandidat yang berlaku di keempat dataset (perkiraan, dicek saat D1)

S1, S2, S3, S4, S7, S9, S10, S11, S13, S15, S16, S17, S19, S20.

Tidak di semua dataset: S5 dan S12 (tidak di RepoBench-P), S14 dan S18 (tidak di RepoQA), S6 dan S8.

## Bahan untuk memilih

- Tabel hasil per dataset: `reports/`
- Teknik dan sisi NLP setiap usulan: `docs/ROADMAP.md` bagian 5 dan `docs/KATALOG_METODE.md`
- Contoh abstrak per usulan (angka karangan): [CONTOH_ABSTRAK.md](CONTOH_ABSTRAK.md)
- **Acuan usulan metode yang sedang dikejar: [USULAN.md](USULAN.md)**
- Bentuk tabel hasil yang enak dibaca: tabel utama (semua metode × dataset), ringkasan
  menang/seri/kalah terhadap baseline terbaik, dan skor per tingkat tumpang-tindih kata.

---

## Keputusan 2026-12-08 (setelah run utama RepoQA)

Dasar: [reports/2026-12-08_lab/RINGKASAN.md](../../reports/2026-12-08_lab/RINGKASAN.md). S1 kalah dari
B5 karena RRF atas bidang yang lemah; B5 hampir menyamai full. Patokan tingkat klaim: paper TS-HEFS
(IASC 2026) dan QMQL (IJAIN 2026).

> **Diganti 2026-12-08:** ESCALATE tidak didukung data dev. Acuan usulan sekarang ada di
> [USULAN.md](USULAN.md) (v2, HLCS). Bagian di bawah disimpan sebagai riwayat.

**Usulan utama: ESCALATE** = A + A' + B + C.

| Komponen | Isi |
|---|---|
| A | BM25 per unit fungsi (= B5 `rag_fn_bm25_plus`), selalu |
| A' | nama/doc menambah skor lewat penjumlahan (bukan RRF); dipakai hanya kalau terbukti di dev |
| B | gerbang ragu: selisih skor peringkat 1 vs 2 kecil |
| C | tebakan target oleh LLM (HyDE), hanya saat ragu; tebakan jadi kueri tambahan |

**Baseline (acuan):** B1 full, B2 no_context, B3 random_line/random_token, `rag_fn_bm25` (BM25 polos),
`rag_sw_bm25_256`, B11 LLMLingua-2.

**Pesaing (dijalankan ulang, pengaturan sama):** B9 LongCodeZip, B10 LongLLMLingua, B6 RAG UniXcoder
(versi paper), B5 BM25+ per fungsi. Opsional versi kuat: B7 CodeRankEmbed, B8 BM25 + reranker.

**Ablasi:** A saja (= B5); A + A'; A + A'(RRF) (= S1 lama); A + C selalu (= HyDE tanpa gerbang);
A + B + C (ESCALATE); variasi ambang B (kurva biaya vs skor). Ditambah dua ablasi B5 untuk jalur
cadangan: hanya fungsi tanpa stopword, semua potongan dengan stopword.

**Analisis:** McNemar + Holm (ESCALATE vs B5, vs A + C selalu, vs LongCodeZip, vs full); skor per
kelompok tumpang-tindih kata; biaya (token input, % tugas dieskalasi, detik/tugas); angka paper
LongCodeZip sebagai perbandingan salinan; tabel limitation di kajian pustaka.

**Aturan keputusan (ditetapkan sebelum melihat hasil ESCALATE):**

| ESCALATE vs B5 (McNemar) | Arah paper |
|---|---|
| lebih baik signifikan (keseluruhan atau kelompok tumpang-tindih rendah) | ESCALATE usulan; B5 pesaing + ablasi "A saja" |
| tidak beda signifikan | ESCALATE tetap usulan (tidak kalah, biaya kecil), kecuali biayanya tidak sebanding → jalur cadangan |
| lebih buruk signifikan | **Jalur cadangan:** pipeline B5 (AST per fungsi, hanya fungsi, stopword, urutan asli) sebagai usulan; ESCALATE dan S1–S8 dilaporkan sebagai temuan negatif |

Usulan lain (S2, S3, S6–S20) tidak dikejar untuk paper pertama.
