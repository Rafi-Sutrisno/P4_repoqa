# Gambaran penelitian (versi sederhana)

Dokumen ini menjelaskan penelitian P4 dari awal: masalahnya, datanya, cara mengukurnya, metode yang dibandingkan, dan posisi pekerjaan sekarang. Rinciannya ada di dokumen lain, yang ditautkan di bagian akhir.

---

## 1. Masalahnya dalam satu paragraf

Model bahasa (LLM) sekarang sering diberi kode yang sangat panjang, misalnya puluhan file dari satu repositori, lalu diminta menjawab sesuatu tentang kode itu. Kode panjang membawa tiga masalah: **mahal** (biaya dihitung per token), **lambat**, dan sering **membingungkan model** (informasi penting tenggelam di tengah). Penelitian ini mencari cara **memilih sebagian kecil kode yang benar-benar perlu**, sehingga jawabannya tetap sama baik atau lebih baik, tetapi tokennya jauh lebih sedikit.

**Pertanyaan inti:** apakah memilih fungsi dengan bantuan LLM lebih baik daripada memilih fungsi dengan cara murah tanpa LLM (pencarian kata kunci terstruktur), jika jumlah tokennya sama?

---

## 2. Tugas yang dipakai: RepoQA "Search Needle Function"

RepoQA adalah benchmark publik (Liu dkk., 2024). Tugasnya seperti mencari jarum di tumpukan jerami.

1. Model diberi **potongan kode panjang**: ±16.000 token dari satu repositori, disusun menurut urutan dependensi file.
2. Model diberi **deskripsi satu fungsi** dalam bahasa Inggris (tujuan, input, output, langkah kerja), **tanpa** menyebut nama fungsinya.
3. Model diminta **menyalin persis** fungsi yang dideskripsikan dari kode tadi.

Contoh deskripsi: *"Purpose: To combine adjacent strings into a single string within a line of code..."*. Jawaban benarnya adalah fungsi `_merge_string_group` dari repo `psf/black`.

### Datasetnya

| | |
|---|---|
| Jumlah tugas | **600** = 6 bahasa × 10 repo × 10 fungsi target |
| Bahasa | Python, C++, Java, TypeScript, Rust, Go |
| Repo | Proyek open-source populer, misalnya psf/black dan gson |
| Panjang konteks | 16.384 token, dihitung dengan tokenizer CodeLlama, sesuai aturan RepoQA |
| Isi satu konteks | rata-rata ±63 fungsi; fungsi target rata-rata hanya ±170 token |
| Deskripsi | dibuat GPT-4 oleh penyusun RepoQA |
| Posisi fungsi target | disebar di 5%, 15%, …, 95% panjang konteks |

Artinya, hanya sekitar **1%** isi konteks yang benar-benar dibutuhkan. Sisanya pengalih perhatian. Di situlah peluang menghemat token.

### Cara menilai jawaban

- Jawaban model dibandingkan dengan fungsi target memakai **BLEU**, yaitu ukuran kemiripan teks.
- Jawaban dianggap **benar** jika paling mirip dengan fungsi target (dibanding fungsi target lain di repo yang sama) dan kemiripannya **≥ 0,8**.
- **pass@1** = persentase tugas yang dijawab benar. Inilah skor utama.
- Skor dihitung dua versi dari jawaban yang sama:
  - **komentar diabaikan**: angka utama, sama dengan cara paper LongCodeZip;
  - **komentar dihitung**: default RepoQA.
- Batas atas skor adalah **98,7%**, bukan 100%. Delapan fungsi target sangat pendek (sekitar 3 token), sehingga salinan yang persis pun tidak bisa mencapai BLEU 0,8.

---

## 3. Apa yang dibandingkan

Setiap metode menerima konteks 16K yang sama, lalu **memangkasnya** sampai paling banyak **B token** (anggaran, misalnya 2.048). Hasil pangkasan itu dimasukkan ke prompt RepoQA asli, lalu model menjawab.

### Baseline (pembanding)

| Metode | Cara kerja sederhana |
|---|---|
| `full` | Tanpa pemangkasan, 16K token utuh (titik acuan) |
| `no_context` | Tanpa kode sama sekali (seharusnya ±0%) |
| `random_line`, `random_token` | Buang baris atau token secara acak (batas bawah) |
| `rag_fn_bm25` | Pecah kode per fungsi, pilih dengan pencarian kata kunci (BM25) |
| `rag_fn_bm25_plus` | Sama, tetapi hanya fungsi yang dipertimbangkan dan kata umum ("the", "of", …) diabaikan |
| `rag_sw_bm25` | Pecah kode per jendela token yang saling tumpang tindih |
| `rag_*_unixcoder`, `rag_paper_unixcoder` | Pencarian dengan model embedding UniXcoder (versi `paper` = persis kode paper) |
| `llmlingua`, `llmlingua2`, `longllmlingua` | Kompresi token oleh model kecil (dirancang untuk teks biasa) |
| `longcodezip` | Metode terbaik saat ini (SOTA, 2025): fungsi diurutkan menurut seberapa membantu fungsi itu bagi model kecil untuk "memahami" deskripsi |

### Usulan (metode kita)

| Kode | Nama | Ide |
|---|---|---|
| S1 | `struct_bm25` | Pencarian kata kunci **per bagian fungsi** (nama, signature, komentar, isi), lalu digabung. Murah, tanpa LLM tambahan. |
| S2 | `index_select` | LLM melihat **daftar isi** (nama + signature semua fungsi), memilih kandidat, lalu hanya kode kandidat yang dikirim. |
| S3 | `cascade` | S1 menyaring 20 kandidat, lalu LLM memilih dari 20 itu (lebih murah dari S2). |
| S4 | `adaptive_k` | Jumlah fungsi yang diambil disesuaikan per tugas (mudah → sedikit, sulit → banyak). |
| S5 | `hyde_code` | LLM menebak dulu wujud kode fungsinya, lalu tebakan itu dipakai sebagai kata kunci pencarian. |
| S6 | `pair_verify` | Jika dua kandidat teratas mirip, LLM diminta memilih satu. |
| S7 | `graph_neighbors` | Tambahkan fungsi "tetangga": yang memanggil, yang dipanggil, dan yang satu class. |
| S8 | `pointer` | LLM hanya menyebut nomor fungsi; sistem yang menyalin kodenya. **Jalur terpisah** ("dibantu alat"), karena yang menyalin bukan model. |
| X1-sum | `index_select` + ringkasan | Daftar isi dilengkapi ringkasan satu kalimat per fungsi (dibuat LLM, disimpan untuk dipakai ulang). |

Semua panggilan LLM tambahan (memilih, menebak, membandingkan, meringkas) **dihitung sebagai biaya token**.

---

## 4. Apa yang diukur

| Ukuran | Arti |
|---|---|
| **pass@1** | Persentase jawaban benar (utama: ambang 0,8, komentar diabaikan) |
| **Token konteks** dan **rasio** | Berapa token kode yang dikirim, dan berapa kali lebih hemat dibanding `full` |
| **Token masuk per tugas** | Total token semua panggilan LLM, termasuk panggilan tambahan |
| **Latensi** | Detik per tugas |
| **Retensi needle** | Apakah fungsi target masih utuh di konteks setelah dipangkas. Bisa dihitung tanpa LLM, dan menjadi batas atas kasar untuk skor. |
| **Biaya kompresi** | Waktu dan token yang dipakai model kompresor (LongCodeZip, LLMLingua, UniXcoder), dicatat terpisah |

Semua token dihitung dengan **satu tokenizer yang sama** (CodeLlama), supaya adil antar-metode.

---

## 5. Model dan perangkat

- **Laptop:** hanya menulis kode dan tes ringan, tanpa menjalankan LLM.
- **Komputer lab:** RTX 3060 12 GB, tempat semua run sungguhan, lewat Ollama.
- **Model penjawab:**
  - **Qwen2.5-Coder-7B** (utama);
  - **DeepSeek-Coder-6.7B** (pembanding). Model ini lebih lambat karena sebagian berjalan di CPU, dan konteks latihnya hanya 16K.
- **Model kompresor** (untuk baseline tertentu): Qwen2.5-Coder 0.5B/1.5B, UniXcoder, dan model LLMLingua-2.

---

## 6. Agar hasilnya jujur

- **Split dev/test.** Satu repo per bahasa (60 tugas) disisihkan untuk menyetel parameter. Laporan utama memakai 540 tugas sisanya. Contoh: bobot S1 dipilih hanya dari 60 tugas dev.
- **Metode tidak boleh "mengintip".** Strategi hanya menerima kode, deskripsi, dan bahasa; tidak pernah menerima nama atau lokasi fungsi target.
- **`full` identik dengan RepoQA asli**, dibuktikan dengan tes otomatis.
- **Parameter tidak dikarang.** Parameter yang tidak disebut paper ditandai TODO, atau diambil dari kode resmi dengan kutipan file dan baris.
- **Kebijakan file hasil:**
  - hasil mentah tidak pernah ditimpa dan tidak di-commit;
  - ringkasan disimpan di `reports/`.

---

## 7. Pembagian run di lab

Menjalankan semua metode di semua tugas akan butuh berminggu-minggu, jadi dibagi menurut kepentingannya:

| Kelompok | Tugas | Isi | Tujuan |
|---|---|---|---|
| 1. Inti, Qwen | 600 | baseline utama + S1, S2, S3 | Menjawab pertanyaan inti (paling presisi, ±3 poin) |
| 2. Tambahan, Qwen | 120 | baseline lain + S4–S8, X1-sum | Indikasi awal (±7 poin) |
| 3. Anggaran lain, Qwen | 120 | kelompok 1 pada B = 1K dan 4K | Melihat tren skor terhadap token |
| 4. Inti, DeepSeek | 600 | sama dengan kelompok 1 | Apakah kesimpulan berlaku di model lain |

Sebelumnya ada tahap **preliminary** (cek setup, ukur waktu, uji 30 tugas). Hasilnya tidak masuk tesis. Langkah persisnya ada di [LAB_RUNBOOK.md](LAB_RUNBOOK.md).

---

## 8. Posisi sekarang

**Sudah selesai dan teruji di laptop:**

- Semua kode metode di atas, ditambah tes otomatis (45 lulus).
- Uji kompresi di CPU untuk keenam baseline berbasis model (6 lulus).
- `full` terbukti identik dengan RepoQA asli. Data tugas paper LongCodeZip juga identik dengan data kita (600/600).
- Skor `full` Qwen dari data resmi paper adalah 86,0%. Angka ini cocok dengan paper, tetapi hanya jika komentar diabaikan; itulah alasan ada dua versi skor.

**Angka awal tanpa LLM** (retensi needle pada B = 1K / 2K / 4K, 600 tugas; bukan skor):

| Metode | Retensi | Rasio token |
|---|---|---|
| `rag_fn_bm25` | 56 / 64 / 74% | ±15× / 7,5× / 3,7× |
| `rag_fn_bm25_plus` | **84 / 90 / 94%** | ±15× / 7,7× / 3,9× |
| S1 `struct_bm25` (bobot terpilih) | 74 / 83 / 92% | ±15× / 7,7× / 3,9× |
| `random_line`, `random_token` | 0–2% | ±15× / 7,6× / 3,8× |

Sebagai gambaran dari paper LongCodeZip (Qwen2.5-Coder-7B): `full` 86,0% dan LongCodeZip 87,2% dengan rasio 4,5×. Target penelitian ini adalah skor setara atau lebih tinggi dengan rasio yang lebih besar.

**Yang belum:** semua skor pass@1 sungguhan. Skor ini baru akan didapat dari run di komputer lab.

---

## 9. Dokumen lain

| Dokumen | Isi |
|---|---|
| [LAB_RUNBOOK.md](LAB_RUNBOOK.md) | Langkah menjalankan di lab |
| [PLAN.md](PLAN.md) | Rencana awal dan alasan tiap metode |
| [DECISIONS.md](DECISIONS.md) | Setiap keputusan teknis, parameter, dan TODO |
| [ROADMAP.md](ROADMAP.md) | **Dataset dan semua run yang direncanakan (baseline, S1–S20, ablasi)** |
| [KATALOG_METODE.md](KATALOG_METODE.md) | Tabel semua baseline dan usulan: teknik, tingkat NLP, status kode/run, dataset |
| [GENERALISASI.md](GENERALISASI.md) | Rencana lanjutan: benchmark lain, metode yang bisa dibawa, metode akhir SKB |
| [EKSPLORASI_IDE.md](EKSPLORASI_IDE.md) | Ide baru (vektor/embedding untuk kode, graf, eskalasi bertahap) dan dataset yang disarankan |
| [migrasi/PANDUAN.md](migrasi/PANDUAN.md) | Langkah pindah ke repo baru multi-dataset (untuk pengguna) |
| [migrasi/KONTEKS.md](migrasi/KONTEKS.md) | Konteks lengkap dan rencana migrasi (untuk sesi Claude baru) |
| `reports/` | Ringkasan hasil (dry-run dan nanti hasil lab) |
| `CLAUDE.md` | Aturan kerja proyek |
