# Roadmap eksperimen: dataset dan semua yang dijalankan

Keputusan dasar (DECISIONS W1):
- **Pemilihan usulan tanpa split.** Semua strategi dijalankan di **seluruh tugas** setiap dataset.
  Setelah hasil keluar, pengguna memilih satu usulan sebagai novelty. Semua usulan lain tetap
  dilaporkan (tabel eksplorasi atau lampiran), dan pemilihan pasca-hasil disebut terbuka.
- **Hyperparameter tetap disetel di split dev**, sebisa mungkin dengan metrik murah tanpa LLM.
  Angka utama dilaporkan di split test (bagian 5).
- **Novelty = satu usulan saja (DECISIONS W2).** Dataset di paper = dataset tempat usulan itu
  **berlaku** (kolom bukan "–" di tabel 2). Kalau usulan terbaik hanya berlaku di 3 dataset, paper
  ditulis dengan 3 dataset itu sejak awal. Ini pembatasan karena *tidak berlaku*, bukan karena
  hasilnya jelek; dataset tempat usulan berlaku tapi kalah tetap dilaporkan.

Anggaran utama 2K token (tokenizer CodeLlama). Model penjawab `qwen2.5-coder:7b-instruct`.

---

## Tabel 1. Dataset

| # | Dataset | Aspek | Kueri | Metrik | Status |
|---|---|---|---|---|---|
| 1 | RepoQA SNF | mencari fungsi dari deskripsi | deskripsi (kata banyak cocok) | pass@1 (BLEU ≥ 0,8) | hampir selesai |
| 2 | RepoBench-P | melanjutkan kode lintas file | prefix kode | Edit Similarity, EM | dicek D1 |
| 3 | LongCodeU (8–32K) | relasi antar-fungsi | pertanyaan | metrik resmi (dicek D1) | dicek D1 |
| 4 | LCA bug localization | mencari file dari laporan bug | teks issue (kata sering tidak cocok) | recall file dalam anggaran | dicek D1 |

D1 = cek format, lisensi, ukuran, distribusi panjang, dan metrik resmi (`docs/migrasi/KONTEKS.md`
bagian 7).

---

## Tabel 2. Semua yang dijalankan (2K, seluruh tugas)

✔ = sudah ada dari run RepoQA, ✓ = dijalankan, – = tidak berlaku (alasan di kolom terakhir)

| Kelompok | Konfigurasi | RepoQA | RepoBench-P | LongCodeU | BugLoc | Catatan |
|---|---|---|---|---|---|---|
| **Baseline** | full | ✔ | ✓ | ✓ | – | BugLoc menilai pemilihan file |
| | no_context | ✔ | ✓ | ✓ | – | |
| | pemotongan (simpan B token terdekat ke kursor / awal konteks) | ✓ | ✓ | ✓ | – | baseline murah yang wajib ada, terutama untuk completion |
| | random (`random_line`, `random_token`) | ✔ | – | – | – | pembanding kewajaran, cukup di RepoQA |
| | BM25 fungsi (`rag_fn_bm25_plus`) | ✔ | ✓ | ✓ | ✓ | |
| | RAG UniXcoder | ✔ | ✓ | ✓ | ✓ | |
| | RAG embedding modern (CodeRankEmbed) | ✓ | ✓ | ✓ | ✓ | pembanding adil untuk S9/S10 (model sama) |
| | BM25 + reranker siap pakai (tanpa gerbang) | ✓ | ✓ | ✓ | ✓ | bentuk asli S17, pembanding wajibnya |
| | LongCodeZip 1.5B | ✔ | ✓ | ✓ | ✓ | RepoBench-P: pengaturan completion dari paper (R_fine 0,8) atau rank-only, diputuskan saat D1 |
| | LongLLMLingua | ✔ | ✓ | ✓ | – | |
| | LLMLingua-2 | ✔ | ✓ | ✓ | – | |
| | RepoCoder (asli) | – | ✓ | – | – | bentuk asli S18, pembanding wajibnya |
| **Usulan fase 1** | S1 BM25 terstruktur | ✔ | ✓ | ✓ | ✓ | bobot [3,1,1,3] tetap, tidak disetel ulang |
| | S2 LLM memilih dari indeks | ✔ | ✓ | ✓ | ✓ | |
| | S3 S1 → LLM memilih | ✔ | ✓ | ✓ | ✓ | |
| | S4 jumlah fungsi adaptif | ✔ | ✓ | ✓ | ✓ | |
| | S5 HyDE (tebakan kode sebagai kueri) | ✔ | – | ✓ | ✓ | kueri RepoBench sudah berupa kode |
| | S6 LLM memilih A/B | ✔ | – | – | ✓ | butuh tepat satu jawaban |
| | S7 tetangga graf | ✔ | ✓ | ✓ | ✓ | |
| | S8 pointer | ✔ | – | – | – | hanya berlaku saat jawaban = salinan fungsi |
| **Usulan fase 2** | S9 kata + makna (BM25 + embedding, RRF) | ✓ | ✓ | ✓ | ✓ | |
| | S10 makna per bidang | ✓ | ✓ | ✓ | ✓ | |
| | S11 pandangan bahasa alami dari kode | ✓ | ✓ | ✓ | ✓ | |
| | S12 jembatan kosakata dari repo | ✓ | – | ✓ | ✓ | butuh kueri bahasa alami |
| | S13 umpan balik semu (PRF) | ✓ | ✓ | ✓ | ✓ | |
| | S14 resolusi definisi | – | ✓ | ✓ | – | butuh kueri berupa kode atau relasi |
| | S15 graf + PageRank terpersonalisasi | ✓ | ✓ | ✓ | ✓ | |
| | S16 fokus + peta tanda tangan + knapsack | ✓ | ✓ | ✓ | ✓ | |
| | S17 reranker kecil (0,6B), hanya saat ragu, biaya dihitung dalam anggaran | ✓ | ✓ | ✓ | ✓ | pembeda dari reranker biasa: gerbang + akuntansi anggaran |
| | S18 RepoCoder + pengisian anggaran per unit fungsi (S16) | – | ✓ | – | – | pembeda dari RepoCoder asli: seleksi per unit di bawah anggaran |
| | S19 eskalasi: LLM (S5/S17) hanya saat ragu | ✓ | ✓ | ✓ | ✓ | |
| | **S20 gabungan** | ✓ | ✓ | ✓ | ✓ | lihat definisi di bawah |

**Definisi S20, ditetapkan sekarang sebelum ada hasil:** S9 sebagai skor, ditambah S11, ditambah
S12 (kalau kuerinya bahasa alami) atau S14 (kalau kuerinya kode), lalu S16 untuk mengisi anggaran,
dan S19 untuk LLM saat ragu.

Penjelasan teknik S1–S19 ada di `docs/PLAN.md` (S1–S8) dan `docs/EKSPLORASI_IDE.md` (ide A1–C3,
yang di sini diberi nomor S9–S19).

---

## Usulan yang berlaku di keempat dataset

Kalau novelty harus berlaku di semua 4 dataset (W2), kandidatnya: **S1, S2, S3, S4, S7, S9, S10,
S11, S13, S15, S16, S17, S19, S20**. S12 (butuh kueri bahasa alami) dan S5 tidak berlaku di
RepoBench-P; S14 dan S18 tidak berlaku di RepoQA; S6 dan S8 hanya di sebagian dataset.

**Pembeda usulan yang berasal dari metode yang sudah ada:**

| Usulan | Asal | Pembeda (perumusan kita) | Pembanding wajib |
|---|---|---|---|
| S9 | hybrid retrieval (IR) | seleksi per unit fungsi di bawah anggaran token tetap, fusi per bidang kode | BM25 dan RAG embedding sendiri-sendiri |
| S17 | reranker siap pakai | dipanggil hanya saat ragu; biayanya masuk anggaran token | BM25 + reranker tanpa gerbang |
| S18 | RepoCoder (EMNLP 2023) | masalahnya sama, jadi pembedanya di cara: pengisian anggaran per unit (S16) | RepoCoder asli |
| S5 | HyDE (ACL 2023) | tebakan berupa kode untuk mencari di konteks kode panjang | S1 tanpa HyDE |

---

## Tabel 3. Tren anggaran (1K dan 4K, subset 120 tugas)

| Konfigurasi | RepoQA | RepoBench-P | LongCodeU | BugLoc |
|---|---|---|---|---|
| BM25 fungsi, LongCodeZip 1.5B, S1, S3 | ✔ | ✓ | ✓ | ✓ |
| 5 usulan dengan skor 2K tertinggi | ✓ | ✓ | ✓ | ✓ |

---

## Tabel 4. Ablasi (setelah novelty dipilih)

- Kalau pilihannya **S20**: S20 dikurangi satu komponen (tanpa S9-makna, tanpa S11, tanpa
  S12/S14, tanpa S16, tanpa S19), di keempat dataset.
- Kalau pilihannya **satu teknik tunggal**: bagian-bagian di dalam teknik itu.
- Sebagian ablasi sudah terwakili oleh run komponen tunggal S9–S16 di tabel 2.

---

## 5. Teknik, sisi NLP, dan hyperparameter setiap usulan

Cara setel:
- **standar/paper:** nilai baku atau dari paper asli, tidak disetel.
- **a priori:** ditetapkan sebelum run, tidak disetel.
- **dev-murah:** beberapa kandidat ditetapkan dulu, lalu dipilih di split dev dengan metrik
  retensi/recall tanpa model penjawab.

Parameter yang menyangkut panggilan LLM tidak disetel (a priori), supaya waktu lab hemat.

| No | Teknik | NLP? | Teknik NLP/IR yang dipakai | Hyperparameter | Cara setel |
|---|---|---|---|---|---|
| S1 | BM25 per bidang fungsi (nama, tanda tangan, komentar, isi), digabung RRF | ya | tokenisasi + pemecahan identifier, stopword, BM25 (model probabilistik IR), rank fusion | k1, b | standar (1,5 / 0,75) |
| | | | | k RRF | paper RRF (60) |
| | | | | bobot 4 bidang | dev-murah (sudah: [3,1,1,3]) |
| S2 | LLM memilih fungsi dari indeks | ya | LLM sebagai pemilih/pemeringkat zero-shot (prompting) | k maks (10), panjang jawaban (128), jenis indeks | a priori; jenis indeks = varian |
| X1 | S2 dengan ringkasan LLM per fungsi | ya | ringkasan kode → bahasa alami (summarization) | panjang ringkasan | a priori |
| S3 | S1 menyaring, LLM memilih | ya | retrieve-then-rerank | m kandidat (20) | dev-murah (recall top-m) |
| S4 | jumlah fungsi adaptif | sebagian | margin skor; varian llm: estimasi keyakinan LLM | ambang margin, tingkat k, unit per k | dev-murah (retensi vs token); varian llm a priori |
| S5 | HyDE: LLM menebak kode, tebakan jadi kueri | ya | HyDE (Gao dkk., ACL 2023): ekspansi kueri dengan generasi | panjang tebakan (256), lanjutan s1/s3 | a priori; lanjutan = varian |
| S6 | LLM membandingkan dua kandidat | ya | perbandingan berpasangan oleh LLM | ambang "berdekatan" (0,2), dua urutan, buang yang kalah | ambang dev-murah; sisanya varian |
| S7 | tetangga graf panggilan | tidak | analisis program (graf panggil) | jumlah benih (3) | dev-murah |
| S8 | LLM menjawab ID, sistem menyalin fungsi | tidak | trik sistem (LLM hanya memilih ID) | m kandidat (20) | sama dengan S3 |
| S9 | BM25 + embedding kode, digabung RRF | ya | dense retrieval (encoder kontrastif), hybrid retrieval | model embedding | a priori (CodeRankEmbed) |
| | | | | bobot kata vs makna | dev-murah |
| S10 | embedding per bidang | ya | dense retrieval multi-bidang | bobot bidang | dev-murah |
| S11 | pandangan bahasa alami dari kode | ya | normalisasi teks: pemecahan identifier, ekstraksi komentar dan nama parameter; pencarian teks | bagian yang dimasukkan | a priori |
| | | | | model teks | a priori |
| S12 | jembatan kosakata dari repo | ya | model terjemahan untuk IR (Berger & Lafferty 1999), ko-okurensi/PMI, ekspansi kueri | jumlah kata ekspansi, ambang PMI, bobot kata ekspansi | dev-murah |
| S13 | umpan balik semu (PRF) | ya | relevance model / RM3 | jumlah dokumen umpan balik, jumlah kata, bobot kueri asli | nilai umum (TODO: cek sumber), atau dev-murah |
| S14 | resolusi definisi dari kueri kode | tidak | analisis program (resolusi simbol) | kedalaman (1) | a priori |
| S15 | graf + PageRank terpersonalisasi | tidak | algoritma graf (PageRank) | damping | standar (0,85) |
| | | | | jumlah benih | dev-murah |
| S16 | fokus utuh + peta tanda tangan + knapsack | tidak | optimasi anggaran | porsi anggaran fokus vs peta | dev-murah |
| S17 | reranker kecil | ya | cross-encoder reranking | model (Qwen3-Reranker-0.6B), jumlah kandidat | a priori; kandidat dev-murah (recall top-n) |
| S18 | ambil berulang dengan draf jawaban | ya | generation-augmented retrieval (RepoCoder) | jumlah iterasi | paper RepoCoder (TODO: cek nilainya) |
| S19 | LLM (S5/S17) hanya saat ragu | ya | estimasi ketidakpastian, komputasi selektif | ambang ragu | dev-murah (kurva recall vs biaya) |
| S20 | gabungan S9 + S11 + S12/S14 + S16 + S19 | ya | gabungan di atas | mewarisi komponennya | tidak ada parameter baru |

**Ringkasan sisi NLP:**
- **Kuat:** S9–S13, S17 (temu kembali dan pemrosesan bahasa).
- **Berbasis LLM:** S2, S3, S5, S6, S18, S19.
- **Bukan NLP** (analisis program atau optimasi, sebagai pendukung): S7, S8, S14, S15, S16.

---

## Perkiraan beban lab (kasar)

| Dataset | Konfigurasi di 2K |
|---|---|
| RepoQA | ±13 baru (baseline dan S1–S8 sudah ada) |
| Setiap dataset baru | ±25–28 |
| **Total** | **±90**, ditambah tren anggaran dan ablasi |

Dengan ±1–2 jam per konfigurasi (500–600 tugas), totalnya sekitar **4–8 hari lab** non-stop.
Setiap usulan baru tetap dicoba dulu dengan preliminary 30 tugas per dataset. Tujuannya hanya
menangkap error sebelum run panjang, bukan untuk penyetelan.

---

## Urutan

1. Selesaikan RepoQA: ulang LongCodeZip, laporan, analisis tumpang-tindih kata, tag `repoqa-final`.
2. Cek dataset (D1), lalu migrasi ke repo baru (`docs/migrasi/PANDUAN.md`).
3. Buat adaptor dataset dan implementasi S9–S20 (dengan tes), lalu preliminary.
4. Run tabel 2 per dataset, lalu tabel 3.
5. Pilih novelty, lalu run ablasi (tabel 4).
