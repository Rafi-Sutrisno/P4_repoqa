# Usulan metode: HLCS (catatan pribadi)

**Nama kerja:** *Hybrid Lexical–LM Context Selection* (HLCS). Nama akhir untuk paper kamu yang pilih.
LongCodeZip disebut hanya sebagai asal teknik skor LM dan sebagai pesaing.

## 1. Ide

Memilih unit kode yang relevan dengan kueri di bawah anggaran token tetap, dengan dua penilai yang
saling melengkapi:
- **leksikal (BM25):** kecocokan kata; kuat kalau kueri memakai kata yang sama dengan kode.
- **LM (perplexity bersyarat):** seberapa banyak unit kode membuat kueri lebih mudah ditebak model
  kecil; kuat kalau kata-katanya berbeda.

Kedua peringkat digabung dengan **union bergiliran**, sama sederhananya dengan union di TS-HEFS.

## 2. Cara kerja

```
masukan: kueri + kode panjang + anggaran B token
1. pecah kode jadi unit (parser AST; fungsi / potongan / file tergantung dataset)
2. peringkat leksikal: BM25(kueri, unit)                 k1 = 1,5, b = 0,75, stopword dibuang
   peringkat LM:       PPL(kueri) − PPL(kueri | unit)     Qwen2.5-Coder-1.5B
3. gabung bergiliran: BM25 #1, LM #1, BM25 #2, LM #2, …  (yang sudah terambil dilewati)
4. ambil unit utuh selama muat di B, susun sesuai urutan asli → model penjawab
```

Tidak ada hyperparameter yang disetel: BM25 memakai nilai standar, model penilai memakai default
LongCodeZip, dan rasio 1:1 ditetapkan di awal.

## 3. Susunan eksperimen

| Peran | Isi |
|---|---|
| Usulan | HLCS (union 1:1) |
| Ablasi | LM saja, leksikal saja (BM25+), intersection, rasio 3:1 dan 1:3, varian BM25+ (tanpa stopword, semua potongan); opsional: penilai 0.5B |
| Pesaing | full, LongCodeZip 0.5B/1.5B, LongLLMLingua, RAG UniXcoder |
| Baseline lemah | no_context, random, BM25 polos, BM25 jendela geser, LLMLingua-2 |

Angka utama: semua tugas; split test sebagai lampiran. Uji: McNemar + Holm. Metrik pendukung:
anggaran 1024/4096, skor per kelompok tumpang-tindih kata (terutama kelompok terburuk), ambang BLEU.
Pemakaian split dev untuk keputusan disebut terbuka di paper.

## 4. Hasil RepoQA (600 tugas, pass@1)

| Metode | 1024 | 2048 | 4096 |
|---|---|---|---|
| **HLCS** | 85,5 | 87,8 | **87,0** |
| LM saja (ablasi) | **88,5** | **88,0** | 86,8 |
| BM25+ (leksikal saja) | 77,8 | 83,3 | 86,3 |
| full (15.370 token) | 84,5 | 84,5 | 84,5 |
| LongCodeZip 1.5B | 64,8 | 81,3 | 84,2 |

Laporan: `reports/2026-12-09_final/leaderboard.md` (semua tugas), `reports/2026-12-10_lab/`.

**Klaim yang didukung:**
1. HLCS signifikan lebih baik dari BM25+ dan LongCodeZip di 1024 dan 2048.
2. HLCS setara atau lebih baik dari full dengan token input 4–12x lebih sedikit.
3. Di kueri sulit (tumpang-tindih kata rendah, 2048), HLCS tertinggi dari semua metode (82,6).

**Ditulis jujur:**
- Di RepoQA, LM saja sama kuat dengan HLCS, dan lebih baik di 1024 (signifikan). Deskripsi RepoQA
  dibuat oleh LLM dari fungsi needle, jadi penilai LM diuntungkan. Ini "fitur IP" versi kita: kuat
  di dataset ini, belum tentu di dataset lain.
- BM25 dan LM tetap saling melengkapi: BM25 meluluskan 15–24 tugas yang gagal di LM saja; batas atas
  gabungan ideal ±91%.
- Biaya HLCS = LM saja (seluruh unit dinilai LM), ±2x lebih lambat dari BM25+, lebih cepat dari full
  dan LongCodeZip.
- Kaskade (BM25 menyaring, LM menilai sisanya) gugur: penghematan kecil dan needle hilang di kueri
  sulit (`reports/2026-12-10_cascade_recall.md`).

## 5. Multi-dataset

HLCS dibawa **tanpa diubah dan tanpa disetel ulang**. Yang berubah per dataset hanya adaptor: kueri,
unit, anggaran, metrik. LM saja dan leksikal saja selalu ikut sebagai ablasi.

**Hipotesis:** di dataset dengan kueri buatan manusia (issue, kode), penilai leksikal lebih berguna,
sehingga HLCS ≥ LM saja. Kalau di semua dataset LM saja tetap menang, usulan digeser ke "penilai LM
pada unit AST" dan HLCS menjadi ablasi.

Rencana dan daftar run: `docs/ROADMAP.md`. Langkah kerja: `docs/migrasi/PANDUAN.md`.

## Riwayat singkat

- v1 ESCALATE (BM25+ lalu HyDE saat ragu): gugur di dev; gerbang margin tidak memisahkan kegagalan.
- v2 HLCS (2026-12-08): dipakai. Run RepoQA selesai 2026-12-10.
- Kaskade BM25 → LM (2026-12-10): gugur.
