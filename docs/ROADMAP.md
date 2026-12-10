# Roadmap eksperimen multi-dataset (versi HLCS, 2026-12-10)

Usulan: **HLCS** (union bergiliran penilai leksikal BM25 dan penilai LM perplexity bersyarat),
dijelaskan di `docs/pribadi/USULAN.md`. Rencana lama S9–S20 diarsipkan (bagian akhir); tidak dijalankan.

Prinsip:
- HLCS dan semua pembanding dibawa **tanpa diubah dan tanpa disetel ulang**. Per dataset hanya adaptor
  yang berubah: kueri, unit, anggaran, metrik, prompt, dan penilai asli.
- Adaptor sama untuk semua pembanding di dataset itu.
- Semua strategi dijalankan di seluruh tugas (DECISIONS W1). Angka utama dari semua tugas; split dev
  hanya untuk preliminary dan pemeriksaan, disebut terbuka di paper.
- Anggaran dihitung dengan tokenizer CodeLlama. Model penjawab `qwen2.5-coder:7b-instruct`.

---

## Tabel 1. Dataset

| Urutan | Dataset | Kueri | Unit (usulan, dipastikan D2) | Metrik | Kenapa |
|---|---|---|---|---|---|
| ✔ | RepoQA SNF | deskripsi buatan LLM | fungsi | pass@1 (BLEU ≥ 0,8) | selesai |
| 1 | LCA bug localization | teks issue buatan manusia | fungsi, skor file = skor fungsi tertinggi | recall file dalam anggaran | kueri manusia; tanpa model penjawab (murah); menguji hipotesis utama |
| 2 | RepoBench-P | prefix kode (baris terakhir file) | potongan kode lintas file | Edit Similarity, EM | kueri berupa kode; identifier banyak cocok |
| 3 (opsional) | LongCodeU (8–32K) | pertanyaan | fungsi | metrik resmi | pertanyaan pemahaman; dikerjakan kalau waktu cukup |

D1 (cek sumber) bisa mengganti dataset kalau lisensi, ukuran, atau format tidak cocok. Penggantinya
dicatat di `docs/DECISIONS.md`.

**Risiko yang dicek di D1/D2:**
- **Biaya penilai LM sebanding dengan ukuran konteks.** Repo utuh di bug localization bisa sangat besar,
  jadi perlu batas ukuran (subset repo atau batas token kandidat) yang sama untuk semua pembanding.
- **Ukuran target vs anggaran:** ukur dulu (median, p99, maks); target yang lebih besar dari anggaran
  dilaporkan sebagai batas atas, bukan dibuang (`USULAN.md` dan RepoQA: maks needle 924 token).

---

## Tabel 2. Yang dijalankan per dataset (anggaran 2048, seluruh tugas)

✓ = dijalankan, – = tidak berlaku (alasan di kolom terakhir). Dicek ulang di D2.

| Peran | Konfigurasi | BugLoc | RepoBench-P | LongCodeU | Catatan |
|---|---|---|---|---|---|
| **Usulan** | HLCS | ✓ | ✓ | ✓ | |
| **Ablasi** | LM saja (`LM_only`) | ✓ | ✓ | ✓ | wajib |
| | leksikal saja (`rag_fn_bm25_plus`) | ✓ | ✓ | ✓ | wajib |
| | HLCS intersection, rasio 3:1, 1:3 | ✓ | ✓ | ✓ | murah: skor LM sama, tanpa hitung ulang |
| | varian BM25+ (tanpa stopword, semua potongan) | ✓ | ✓ | ✓ | |
| | penilai 0.5B | opsional | opsional | opsional | untuk klaim biaya |
| **Pesaing** | full | – | ✓ | ✓ | BugLoc menilai pemilihan file, bukan jawaban |
| | LongCodeZip 1.5B | ✓ | ✓ | ✓ | RepoBench-P: pengaturan dari paper LongCodeZip, dipastikan D1 |
| | LongLLMLingua | – | ✓ | ✓ | kompresor token, tidak memilih file |
| | RAG UniXcoder per fungsi | ✓ | ✓ | ✓ | |
| | RepoCoder | – | ✓ | – | pembanding baku untuk completion |
| **Baseline lemah** | no_context | – | ✓ | ✓ | |
| | pemotongan (B token terdekat ke kursor / awal) | – | ✓ | ✓ | baseline murah wajib untuk completion |
| | random_line | ✓ | ✓ | ✓ | |
| | BM25 polos (`rag_fn_bm25`) | ✓ | ✓ | ✓ | |
| | LLMLingua-2 | – | ✓ | ✓ | |

**Anggaran 1024 dan 4096** (seluruh tugas): HLCS, LM saja, BM25+, LongCodeZip 1.5B.

Untuk BugLoc tanpa model penjawab, anggaran berarti jumlah token unit yang boleh dipilih; skornya recall
file emas di antara file yang terpilih.

---

## Tabel 3. Laporan per dataset

Sama seperti RepoQA, dibuat otomatis:
- `python lab.py report` → `reports/<dataset>/<tanggal>_lab/` (summary, per_task, analysis)
- `python -m <paket>.leaderboard` → peringkat, uji vs BM25+/full/HLCS, per bahasa, per kelompok
  tumpang-tindih kata, biaya

Metrik utama per dataset di tabel 1. Uji: McNemar + Holm untuk metrik lulus/gagal; untuk metrik kontinu
(Edit Similarity, recall) uji berpasangan Wilcoxon + Holm (ditetapkan di D2 dan dicatat di DECISIONS).

---

## Perkiraan beban lab (kasar)

| Dataset | Run | Catatan |
|---|---|---|
| BugLoc | ±12 | tanpa model penjawab: hanya skor LM + seleksi; cepat |
| RepoBench-P | ±18 | dengan model penjawab |
| LongCodeU | ±18 | opsional |

Skor LM dihitung sekali per dataset (±1 jam per 600 tugas di RepoQA) lalu dipakai semua varian HLCS.

---

## Urutan

1. Tutup RepoQA: perbarui `RINGKASAN.md` dengan hasil HLCS, buat tag `repoqa-final`.
2. D1 untuk tiga dataset, lalu migrasi ke repo baru (`docs/migrasi/PANDUAN.md`).
3. Per dataset: D2 → adaptor + tes (D3) → preliminary (D4) → run utama + laporan (D5).
4. Ringkasan lintas dataset: apakah hipotesis (HLCS ≥ LM saja pada kueri buatan manusia) terbukti.
   Aturan keputusan di `docs/pribadi/USULAN.md` bagian 5.

---

## Arsip: rencana lama S9–S20 (tidak dijalankan)

Rencana sebelum HLCS: S9 (BM25 + embedding RRF), S10–S16 (embedding per bidang, pandangan bahasa
alami, jembatan kosakata, PRF, resolusi definisi, PageRank, knapsack), S17 (reranker saat ragu),
S18 (RepoCoder + pengisian anggaran), S19 (eskalasi), S20 (gabungan). Detail ide di
`docs/EKSPLORASI_IDE.md`. S1–S8 sudah dijalankan di RepoQA sebagai eksplorasi fase 1
(`reports/2026-12-08_lab/RINGKASAN.md`) dan tidak dibawa ke dataset lain.
