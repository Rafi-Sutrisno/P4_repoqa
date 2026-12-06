# Roadmap eksperimen: dataset dan semua yang dijalankan

Keputusan dasar (DECISIONS W1): **tanpa split dev/test dan tanpa penyetelan**. Semua strategi
dijalankan langsung di **seluruh tugas** setiap dataset dengan parameter tetap. Setelah hasil
keluar, pengguna memilih satu usulan sebagai novelty. Semua usulan lain tetap dilaporkan (tabel
eksplorasi atau lampiran), dan pemilihan pasca-hasil disebut terbuka.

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
| | BM25 fungsi (`rag_fn_bm25_plus`) | ✔ | ✓ | ✓ | ✓ | |
| | RAG UniXcoder | ✔ | ✓ | ✓ | ✓ | |
| | RAG embedding modern (CodeRankEmbed) | ✓ | ✓ | ✓ | ✓ | pembanding adil untuk S9/S10 (model sama) |
| | LongCodeZip 1.5B | ✔ | ✓ | ✓ | ✓ | |
| | LongLLMLingua | ✔ | ✓ | ✓ | – | |
| | LLMLingua-2 | ✔ | ✓ | ✓ | – | |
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
| | S17 reranker kecil (0,6B) | ✓ | ✓ | ✓ | ✓ | |
| | S18 ambil berulang (gaya RepoCoder) | – | ✓ | – | – | khusus completion |
| | S19 eskalasi: LLM (S5/S17) hanya saat ragu | ✓ | ✓ | ✓ | ✓ | |
| | **S20 gabungan** | ✓ | ✓ | ✓ | ✓ | lihat definisi di bawah |

**Definisi S20, ditetapkan sekarang sebelum ada hasil:** S9 sebagai skor, ditambah S11, ditambah
S12 (kalau kuerinya bahasa alami) atau S14 (kalau kuerinya kode), lalu S16 untuk mengisi anggaran,
dan S19 untuk LLM saat ragu.

Penjelasan teknik S1–S19 ada di `docs/PLAN.md` (S1–S8) dan `docs/EKSPLORASI_IDE.md` (ide A1–C3,
yang di sini diberi nomor S9–S19).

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
