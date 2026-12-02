# Generalisasi: dari "menemukan satu fungsi" ke pemahaman kode yang lebih luas

Status: **rencana**, belum dikerjakan. Run utama RepoQA tetap jalan seperti biasa; dokumen ini
untuk tahap sesudahnya. Bagian yang belum dicek ke sumber aslinya ditandai **TODO**.

---

## 1. Masalahnya

RepoQA "Search Needle Function" (SNF) pada dasarnya tugas **pencarian**: deskripsi = kueri,
fungsi = dokumen, lalu model menyalin fungsi yang ditemukan. Deskripsinya ditulis GPT-4 dari
fungsi itu sendiri, jadi kata-katanya kemungkinan banyak yang sama dengan isi fungsi. Ini
menguntungkan metode pencocokan kata (BM25, S1).

Akibatnya, hasil di RepoQA saja hanya mendukung klaim sempit:

> Pada tugas menemukan fungsi dari deskripsi di konteks kode panjang, seleksi konteks
> terstruktur mencapai skor setara konteks penuh dengan token jauh lebih sedikit.

Supaya klaim bisa diperluas ke "membantu LLM memahami kode panjang", metode harus diuji pada
beberapa **aspek** pemahaman kode, bukan hanya satu tugas pencarian.

**Yang tetap tidak boleh diklaim:** "membuat LLM lebih paham kode". Modelnya tidak berubah.
Yang kita ubah adalah **apa yang dibaca model**. Klaim yang benar: *dengan konteks yang dipilih
dengan baik, model yang sama menyelesaikan tugas pemahaman kode sama baik atau lebih baik, dengan
token jauh lebih sedikit.*

---

## 2. Apakah ini NLP?

Ya, dalam arti **NLP untuk kode**. Masalahnya adalah *query-focused context selection*: diberi
sebuah kueri (bahasa alami atau kode) dan dokumen panjang, pilih bagian yang perlu dibaca model
bahasa. Konsep yang dipakai semuanya dari NLP dan temu kembali informasi (IR):

| Konsep NLP/IR | Dipakai di mana |
|---|---|
| BM25 dan BM25 per-bidang (BM25F) | S1: skor per bidang `name`, `signature`, `doc`, `body` |
| Reciprocal Rank Fusion (RRF) | S1, S5: menggabungkan beberapa peringkat |
| *Vocabulary mismatch* (kata kueri ≠ kata dokumen) | alasan S5 (HyDE) dan seleksi berbasis LLM |
| HyDE (dokumen hipotetis sebagai kueri) | S5: LLM menebak kode, tebakan dipakai mencari |
| Kompresi prompt (LLMLingua, LongLLMLingua, LLMLingua-2) | baseline |
| Retrieval-augmented generation (RAG) | baseline BM25/UniXcoder |

Kode diperlakukan sebagai **teks berstruktur**: ada nama, tanda tangan, komentar, isi, dan
hubungan panggil-memanggil. Benchmark pemahaman kode juga terbit di venue NLP, misalnya
LongCodeU (ACL 2025), LocAgent/LocBench (ACL 2025), dan SWE-QA (Findings ACL 2026).

**Pertanyaan NLP yang bisa dijawab tesis:** *kapan pencocokan kata cukup, dan kapan seleksi
butuh pemahaman makna (embedding atau LLM)?* Jawabannya diukur dengan memisahkan tugas berdasarkan
tingkat tumpang-tindih kata antara kueri dan kode jawabannya (bagian 6).

---

## 3. Aspek pemahaman kode dan benchmark kandidat

Tujuannya bukan memakai benchmark yang sama dengan LongCodeZip, tetapi menutup aspek yang
**berbeda** dari RepoQA, terutama kueri yang kata-katanya **tidak** disalin dari kode.

| Aspek | Benchmark | Bentuk kueri | Jawaban dan metrik | Kecocokan dengan lab | Catatan |
|---|---|---|---|---|---|
| Menemukan fungsi dari deskripsi | **RepoQA SNF** (sudah) | deskripsi ditulis dari fungsinya | salin fungsi; BLEU ≥ 0,8 | cocok | tumpang-tindih kata tinggi |
| Persepsi unit, isi satu unit, **relasi antar-unit**, dokumentasi panjang | **LongCodeU** (Li dkk., ACL 2025) | pertanyaan per aspek | 8 tugas, 4 aspek; TODO metrik per tugas | ambil kelompok panjang ≤ 32K saja | dirancang khusus mengukur aspek pemahaman; panjang 0–128K (rata-rata 54,8K); ±500 contoh per tugas |
| Melanjutkan kode | **Long Code Completion / LCC** (Guo dkk., ICML 2023) | **kode** (prefix) | baris berikutnya; EM dan Edit Similarity | cocok | Python, Java, C#; dipakai LongCodeZip; TODO: versi panjang yang dipakai LongCodeZip |
| Melanjutkan kode lintas file | RepoBench-P (Liu dkk., ICLR 2024) / CrossCodeEval (Ding dkk., NeurIPS 2023) | kode | baris berikutnya; EM/ES | cocok | alternatif LCC bila butuh konteks lintas file |
| Lokalisasi bug dari issue | **Long Code Arena: bug localization** (JetBrains, 2024) / LocBench (ACL 2025) | **teks issue** buatan manusia | file yang harus diubah; recall@k | sangat murah: bisa dinilai **tanpa** model penjawab | kueri bahasa alami yang tidak ditulis dari kode, jadi tumpang-tindih kata rendah |
| QA repositori | LongCodeQA (Rando dkk., COLM 2025) | pertanyaan dari issue | pilihan ganda; akurasi | berat: konteks 32K–1M | pakai hanya kelompok terpendek bila diambil |
| QA repositori (jawaban bebas) | SWE-QA (Peng dkk., 2025) | pertanyaan What/Why/Where/How | jawaban bebas; perlu LLM penilai | mahal | tunda |
| Ringkasan modul | Long Code Arena: module summarization | instruksi dokumentasi | CompScore (LLM penilai) | mahal | tunda |
| Perbaikan bug | LongSWE-Bench | issue | patch harus lulus tes | terlalu berat | di luar jangkauan |

**Rekomendasi: tambah dua, maksimal tiga benchmark.**

1. **LongCodeU, subset ≤ 32K.** Paling langsung menjawab "aspek pemahaman kode", terbit di ACL.
   Fokus pada tugas relasi antar-unit (dependency dan semantic relation), yang menurut paper
   LongCodeU paling sulit bagi model.
2. **Long Code Completion (LCC).** Kuerinya kode, bukan deskripsi, jadi langsung menguji kritik
   tumpang-tindih kata. Bisa dibandingkan dengan LongCodeZip.
   *Pembaruan:* LCC versi LongBench rata-rata hanya ±1,2K kata, terlalu pendek untuk anggaran 2K;
   [EKSPLORASI_IDE.md](EKSPLORASI_IDE.md) bagian 4 menyarankan RepoBench-P sebagai gantinya.
3. **Opsional, paling murah: bug localization (Long Code Arena).** Kuerinya teks issue
   buatan manusia. Kualitas seleksi bisa dinilai langsung (apakah file yang benar ikut terpilih
   dalam anggaran), jadi strategi tanpa LLM bisa dinilai **tanpa** GPU.

Sebelum dipakai, setiap benchmark harus dicek: format data, lisensi, ukuran unduhan, distribusi
panjang dalam token CodeLlama, dan metrik resminya. Hasil pengecekan dicatat di
`docs/DECISIONS.md`. Unduhan besar dilakukan di lab, bukan di laptop.

---

## 4. Metode usulan: mana yang bisa dibawa, mana yang khusus RepoQA

| Metode | Ide singkat | Bisa dibawa ke tugas lain? | Alasan |
|---|---|---|---|
| **S1** `struct_bm25` | BM25 per bidang (nama, tanda tangan, komentar, isi) + RRF | **Ya, inti** | Bidang-bidang ini ada di semua kode. Kelemahan: hanya kata. Bobot [3,1,1,3] dipilih di dev RepoQA, jadi harus dipilih ulang di dev tiap benchmark atau memakai bobot sama. |
| **S1_skeleton** | sisa anggaran diisi tanda tangan fungsi lain | **Ya, penting** | Memberi peta seluruh kode. Berguna untuk tugas yang butuh cakupan luas (persepsi unit, relasi, ringkasan). |
| **S2** `index_select` | LLM memilih fungsi dari daftar | Ya | Umum, tidak bergantung pada kata yang sama. Di RepoQA tidak lebih baik dari S1, tetapi justru bisa unggul saat tumpang-tindih kata rendah. Biaya indeks naik seiring jumlah fungsi. |
| **S3** `cascade` | S1 menyaring, LLM memilih | Ya | Versi S2 yang lebih murah. |
| **X1_sum** | ringkasan LLM per fungsi sebagai indeks | Secara konsep ya | Ringkasan bisa dibuat sekali per repositori lalu dipakai ulang. Di RepoQA terlalu mahal (±265 s/tugas) tanpa tambahan skor. Tunda. |
| **S4_margin / S4_units** | jumlah fungsi yang diambil ditentukan otomatis | **Sebagian** | Ide "ambil sesedikit mungkin" umum, tetapi ambangnya dirancang untuk **satu** target. Tugas yang butuh beberapa fungsi sekaligus (relasi, completion) butuh sinyal lain. |
| **S4_llm** | LLM menyatakan yakin/tidak, k = 1/3/6 | **Terbatas** | Mengasumsikan ada satu jawaban. |
| **S5** `hyde_code` | LLM menebak kode dari deskripsi, tebakan dipakai mencari | **Ya, untuk kueri bahasa alami** | Menjembatani bahasa alami dan kode; paling berguna saat tumpang-tindih kata rendah (issue, pertanyaan). Tidak relevan bila kuerinya sudah kode (completion). |
| **S6** `pair_verify` | LLM memilih A atau B dari dua kandidat teratas | **Tidak (khusus SNF)** | Mengasumsikan tepat satu fungsi benar. |
| **S7** `graph_neighbors` | tambahkan fungsi yang memanggil/dipanggil | **Ya, lebih berguna di luar RepoQA** | Di SNF jawabannya satu fungsi, jadi tetangga jarang membantu. Di tugas relasi, completion, dan bug, tetangga sering justru yang dibutuhkan. |
| **S8** `pointer` | LLM menjawab ID, sistem menyalin fungsinya | **Tidak (khusus SNF)** | Hanya mungkin karena jawaban SNF adalah salinan fungsi apa adanya. |

**Ringkasnya:**
- **Dibawa:** S1, S1_skeleton, S2/S3, S5 (kueri bahasa alami), S7.
- **Khusus RepoQA:** S6, S8, S4_llm.
- **Ditunda:** X1_sum, S4_margin/S4_units (perlu sinyal baru).

---

## 5. Rencana metode usulan akhir: Seleksi Konteks Bertingkat (SKB)

Satu metode yang menggabungkan komponen yang bisa dibawa. Namanya di kode nanti `tiered_select`.
Sebagian besar kodenya sudah ada di `repoqa_ctx/`.

```
kueri + kode panjang + anggaran B
        │
  [0] pecah kode menjadi unit (fungsi, kelas, sisa)                   ← codeparse (sudah ada)
        │
  [1] skor relevansi murah, tanpa LLM:
        S1 per bidang + kemiripan embedding kode, digabung RRF         ← S1 + UniXcoder (sudah ada)
        │
  [2] perluasan struktur: tetangga panggil/dipanggil/kelas yang sama  ← S7 (sudah ada)
        │
  [3] anggaran bertingkat:
        unit teratas  → ditulis utuh             ("fokus")
        unit berikut  → tanda tangan saja        ("peta")              ← S1_skeleton (sudah ada)
        sisanya       → dibuang
        │
  [4] opsional, hanya bila ragu: LLM memilih ulang dari kandidat       ← S3/S5 (sudah ada)
        (ragu = skor dua kandidat teratas berdekatan; tidak memakai info jawaban)
        │
  konteks ≤ B token → model penjawab
```

**Kenapa ini bisa menang, per baseline (hipotesis, belum terbukti):**

| Lawan | Di mana SKB diharapkan unggul | Alasan |
|---|---|---|
| full | konteks lebih panjang dari jendela model (LongCodeU 16–32K, LCC panjang) | full harus dipotong; SKB memilih bagian yang relevan |
| BM25 fungsi biasa | tugas relasi dan completion | tetangga graf [2] dan peta [3] tidak dimiliki BM25 biasa |
| BM25 fungsi biasa | kueri dengan tumpang-tindih kata rendah | embedding [1] dan LLM saat ragu [4] |
| LongCodeZip | biaya | LongCodeZip menjalankan model 0,5–1,5B di seluruh konteks; SKB tanpa LLM berjalan di CPU. Target minimal: skor setara dengan biaya jauh lebih kecil |
| LLMLingua dan keluarganya | semua tugas kode | memotong per token merusak sintaks kode (sudah terlihat di preliminary: LLMLingua-2 3–7%) |

**Definisi "menang" (ditetapkan sebelum run):**
1. Skor ≥ baseline pada anggaran yang sama, dengan uji berpasangan (McNemar untuk lulus/gagal,
   bootstrap berpasangan untuk EM/ES), **atau**
2. Skor setara dengan total biaya lebih kecil (token LLM + waktu kompresi), yaitu titik yang
   lebih baik di grafik skor terhadap biaya.

Tidak ada jaminan menang di semua benchmark. Hasil preliminary RepoQA menunjukkan S1 ≈ BM25+ di 2K,
jadi keunggulan harus datang dari komponen [2]–[4]. Karena itu setiap komponen diuji dengan
**ablasi**: SKB lengkap, tanpa graf, tanpa peta, tanpa embedding, tanpa LLM.

**Perubahan aturan yang dibutuhkan** (perlu persetujuanmu, lalu CLAUDE.md diperbarui):
- Antarmuka strategi menerima `query` umum (deskripsi, pertanyaan, teks issue, atau ujung prefix
  kode) sebagai pengganti `description`. Larangan memakai info jawaban tetap berlaku.
- Setiap benchmark punya adaptor sendiri: pemuat data, template prompt, dan penilai resmi.
  Strategi `full` di RepoQA tetap identik (tes yang ada tetap lulus).

---

## 6. Analisis tumpang-tindih kata (bisa dikerjakan sekarang, tanpa LLM)

Analisis ini menjawab kritik langsung dengan data RepoQA dan menjadi bagian NLP tesis.

1. Untuk tiap tugas, hitung tumpang-tindih kata deskripsi dengan fungsi jarum (misalnya proporsi
   kata deskripsi yang muncul di fungsi, setelah pemisahan camelCase/snake_case dan stopword), dan
   peringkat jarum menurut BM25.
2. Bagi 600 tugas menjadi kelompok tumpang-tindih rendah, sedang, dan tinggi.
3. Bandingkan pass@1 S1, BM25+, S2/S3, S5, dan LongCodeZip per kelompok.

Analisis memakai posisi jarum **hanya saat evaluasi**, tidak di dalam strategi, jadi tidak
melanggar aturan. Kalau seleksi berbasis LLM unggul di kelompok rendah, itu bukti bahwa LLM
berguna justru saat kata-kata tidak cocok, dan menjadi alasan kuat untuk benchmark kedua.

---

## 7. Protokol (sama dengan RepoQA)

- Model penjawab sama: Qwen2.5-Coder-7B-Instruct lewat Ollama, suhu 0.
- Split dev/test per benchmark dengan seed tetap, di-commit. Penyetelan hanya di dev.
- Anggaran sama: 1K, 2K, 4K token CodeLlama; semua panggilan LLM tambahan dihitung.
- Laporan per kelompok panjang konteks dan per kelompok tumpang-tindih kata.
- Ukuran subset disesuaikan dengan lab: perkiraan kasar ±8 s per tugas per strategi pada 2K,
  jadi 500 tugas × 8 strategi ≈ 9 jam per benchmark (perkiraan dari kecepatan RepoQA; dicek
  ulang dengan preliminary 30 tugas).

---

## 8. Urutan kerja

| Tahap | Isi | Di mana |
|---|---|---|
| A | Run utama RepoQA (sedang berjalan) | lab |
| B | Skrip analisis tumpang-tindih kata (bagian 6) | laptop |
| C | Cek benchmark: format, lisensi, ukuran, panjang, metrik; catat di DECISIONS | laptop (baca), lab (unduh) |
| D | Antarmuka `query` + adaptor benchmark + SKB + tes (full RepoQA tetap identik) | laptop |
| E | Preliminary 30 tugas per benchmark, lalu penyetelan di dev | lab |
| F | Run utama benchmark baru + laporan + uji statistik | lab |

Tahap D–F baru dimulai setelah hasil run utama RepoQA keluar dan keputusan di bagian 9 diambil.

---

## 9. Keputusan yang perlu darimu

1. Benchmark tambahan mana: LongCodeU, LCC, bug localization (rekomendasi: dua pertama, ketiga
   opsional).
2. Setuju dengan metode akhir SKB dan ablasinya?
3. Setuju mengubah antarmuka `description` menjadi `query` umum (CLAUDE.md diperbarui)?
4. S6, S8, S4_llm tetap dilaporkan di RepoQA saja sebagai varian khusus SNF?

---

## Sumber

- RepoQA: Liu dkk., 2024. arXiv:2406.06025.
- LongCodeZip: arXiv:2510.00446 (dievaluasi pada Long Code Completion, Long Module
  Summarization, RepoQA).
- LongCodeU: Li dkk., ACL 2025. arXiv:2503.04359; https://aclanthology.org/2025.acl-long.1324;
  https://longcodeu.github.io
- LongCoder / LCC: Guo dkk., ICML 2023. arXiv:2306.14893.
- RepoBench: Liu, Xu, McAuley, ICLR 2024. arXiv:2306.03091.
- CrossCodeEval: Ding dkk., NeurIPS 2023 Datasets and Benchmarks. arXiv:2310.11248;
  https://github.com/amazon-science/cceval
- Long Code Arena: JetBrains Research, 2024. arXiv:2406.11612.
- LocAgent / LocBench: ACL 2025. arXiv:2503.09089.
- LongCodeBench (LongCodeQA, LongSWE-Bench): Rando dkk., COLM 2025. arXiv:2505.07897.
- SWE-QA: Peng dkk., Findings ACL 2026. arXiv:2509.14635.
