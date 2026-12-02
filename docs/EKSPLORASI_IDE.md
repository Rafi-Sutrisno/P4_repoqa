# Eksplorasi ide: apa lagi yang bisa membuat seleksi konteks kode menang

Status: **eksplorasi**, belum ada yang diimplementasikan. Dokumen ini melanjutkan
[GENERALISASI.md](GENERALISASI.md). Penilaian "peluang menang" di bawah adalah **dugaan
beralasan**, bukan hasil. Fakta dari luar diberi sumber; yang belum dicek ditandai **TODO**.

---

## 1. Vektor (embedding) di dokumen biasa vs di kode

### Di dokumen biasa (cara NLP yang umum)

1. Dokumen dipotong menjadi paragraf.
2. Setiap potongan diubah menjadi **vektor** oleh model embedding: deretan angka yang mewakili
   maknanya.
3. Kueri juga diubah menjadi vektor.
4. Potongan yang vektornya paling dekat (kemiripan kosinus) dianggap paling relevan.

Kelebihannya: "mobil" bisa cocok dengan "kendaraan" walau katanya berbeda. BM25 tidak bisa.

### Bedanya kalau dipakai di kode

| Hal | Dokumen biasa | Kode | Akibatnya |
|---|---|---|---|
| Satuan potongan | paragraf | **fungsi/kelas** (dari pohon sintaks) | potong per fungsi, bukan per jumlah token; ini sudah ada (`codeparse`) |
| "Bahasa" di dalamnya | satu bahasa alami | **dua**: nama dan komentar (mirip bahasa alami) serta sintaks | `getUsrCfg` perlu dipecah menjadi "get user config" supaya cocok dengan kueri |
| Kueri vs isi | sama-sama teks | sering **berbeda bentuk**: kueri bahasa alami, isinya kode | butuh model yang dilatih dengan pasangan (teks, kode); model teks biasa lemah |
| Panjang | paragraf pendek | fungsi bisa ratusan baris | model lama terpotong; UniXcoder kita dibatasi 512 token |
| Struktur | hampir tidak ada | **graf**: fungsi memanggil fungsi, kelas punya metode, file mengimpor file | kode punya informasi tambahan yang tidak dimiliki dokumen biasa |

### Kenapa UniXcoder kita lemah di preliminary (33–50%)

Dugaan, belum dibuktikan:
- Model 2022 dengan batas 512 token, sehingga fungsi panjang terpotong.
- Dilatih terutama untuk pencarian kode bergaya CodeSearchNet.

Model embedding kode yang lebih baru jauh lebih kuat di benchmark pencarian kode:

| Model | Ukuran | Panjang maks | Catatan |
|---|---|---|---|
| CodeRankEmbed (Nomic, ICLR 2025) | 137M | 8192 | CoIR NDCG@10 60,1; kueri wajib diberi awalan instruksi |
| Qwen3-Embedding-0.6B (2025) | 0,6B | 32K | mencakup pencarian kode |
| SFR-Embedding-Code-400M | 400M | TODO | peringkat atas papan CoIR (tidak resmi) |
| UniXcoder (yang kita pakai) | 125M | 512 (kita) | |

Semua model di atas muat di GPU 12 GB dan bisa dijalankan di tahap kompresi (`.venv-compress`),
dengan hasil di-cache seperti UniXcoder sekarang.

---

## 2. Daftar ide

Dikelompokkan berdasarkan biaya. Kolom "Dataset paling untung" merujuk ke dataset di bagian 4.

### A. Tanpa LLM (murah, jalan di CPU atau GPU kecil)

| # | Ide | Cara kerja singkat | Dataset paling untung | Peluang | Risiko |
|---|---|---|---|---|---|
| A1 | **Hibrida kata + vektor** | S1 (BM25 per bidang) dan embedding kode modern (CodeRankEmbed/Qwen3-Embedding) digabung RRF | semua, terutama kueri yang katanya tidak cocok | **tinggi** | biaya encoder; harus dihitung terpisah |
| A2 | **Vektor per bidang** | embedding terpisah untuk nama+tanda tangan, komentar, dan isi, lalu digabung (versi makna dari S1) | RepoQA, bug localization | sedang | 3× biaya encoder |
| A3 | **"Tampilan bahasa alami" kode** | ubah fungsi menjadi teks: pecah nama (`getUsrCfg` → "get usr cfg"), ambil komentar dan nama parameter, lalu embed dengan model teks | kueri bahasa alami | sedang | kualitas bergantung pada komentar |
| A4 | **Jembatan kosakata dari repo sendiri** | pelajari pasangan kata–singkatan (`configuration`↔`cfg`, `message`↔`msg`) dari kemunculan bersama komentar dan nama di repositori yang sama, lalu perluas kueri. Ide NLP klasik (model terjemahan untuk IR), tanpa data luar | kueri bahasa alami, tumpang-tindih rendah | **tidak pasti**, tapi paling "baru" | bisa menambah derau |
| A5 | **Umpan balik semu (PRF)** | ambil fungsi teratas, tambahkan nama-nama di dalamnya ke kueri, cari ulang | bug localization, QA | sedang | kueri melenceng |
| A6 | **Resolusi definisi dari kueri kode** | untuk kueri berupa kode: ambil semua nama yang dipakai di prefix, lalu masukkan **definisi**-nya (fungsi/kelas bernama sama) | completion, relasi | **tinggi** | lihat catatan validitas di bawah |
| A7 | **Graf + PageRank terpersonalisasi** | graf panggil/impor/kelas; mulai dari fungsi teratas, sebar skor ke tetangga (lebih kuat dari S7 yang hanya 1 langkah). Mirip "repo map" Aider | relasi (LongCodeU), completion | sedang–tinggi | graf dari regex kurang akurat |
| A8 | **Peta + fokus** | fungsi teratas ditulis utuh, berikutnya hanya tanda tangan (S1_skeleton) | relasi, persepsi unit, ringkasan | sedang | memakan anggaran |
| A9 | **Knapsack** | pilih fungsi dengan relevansi per token tertinggi, bukan sekadar urutan peringkat, supaya satu fungsi besar tidak menghabiskan anggaran | semua, anggaran kecil (1K) | rendah–sedang | sedikit lebih rumit |
| A10 | **Urutan penyajian** | taruh yang paling relevan di awal atau akhir prompt (efek "lost in the middle"), bukan urutan asli | semua | rendah–sedang | murah diuji (ablasi) |
| A11 | **Bobot gabungan yang dipelajari** | regresi logistik kecil di split dev atas fitur (skor bidang BM25, skor vektor, derajat graf), menggantikan RRF dengan bobot tetap | semua | sedang | **bocor**: fitur seperti panjang atau posisi fungsi bisa mempelajari cara benchmark memilih jarum; fitur itu dilarang |

**Catatan validitas A6:** CrossCodeEval sengaja memilih baris yang **membutuhkan** definisi dari
file lain. Resolusi definisi akan sangat cocok dengan cara benchmark itu dibuat, sama seperti
BM25 cocok dengan RepoQA. Kalau A6 dipakai, laporkan di benchmark yang tidak dibangun dengan
cara itu juga.

### B. Dengan model kecil (0,5–1,5B, sekali jalan)

| # | Ide | Cara kerja | Peluang | Risiko |
|---|---|---|---|---|
| B1 | **Reranker kecil, hanya saat ragu** | 20 kandidat teratas dinilai ulang oleh reranker kecil (misalnya Qwen3-Reranker-0.6B), hanya bila skor dua teratas berdekatan | **tinggi** | biaya per kandidat |
| B2 | **Ringkasan per fungsi oleh model kecil, sekali per repo** | seperti X1_sum, tetapi dengan model 0,5B dan di-cache per repositori; biayanya dihitung sebagai biaya indeks dan diamortisasi | sedang | di RepoQA X1_sum tidak menambah skor |
| B3 | **Late chunking** | embed seluruh file sekaligus, lalu ambil vektor per fungsi, sehingga vektor fungsi tahu konteks filenya | rendah–sedang | butuh model panjang konteks |

### C. Dengan LLM penjawab (mahal, semua token dihitung)

| # | Ide | Cara kerja | Peluang | Risiko |
|---|---|---|---|---|
| C1 | **Pengambilan berulang (gaya RepoCoder)** | model membuat draf jawaban, draf dipakai sebagai kueri baru, lalu ambil ulang. RepoCoder (EMNLP 2023) melaporkan kenaikan > 10% di completion | tinggi untuk completion | 2× panggilan |
| C2 | **HyDE** (sudah ada: S5) | tebakan kode sebagai kueri | sedang, untuk kueri bahasa alami | |
| C3 | **Eskalasi bertahap** | mulai murah (A1); naik ke B1, lalu C1/C2, hanya bila ragu. Biaya rata-rata kecil, kualitas mendekati yang mahal | **tinggi** sebagai klaim biaya-kualitas | sinyal "ragu" harus tanpa info jawaban |

### Ide yang sengaja tidak diambil

- **Agen yang menjelajah repo dengan alat** (grep, lompat ke definisi): kuat, tetapi tokennya
  besar dan sulit dibandingkan pada anggaran yang sama.
- **Melatih ulang model penjawab**: di luar ruang lingkup (tesis ini tentang konteks, bukan model).

---

## 3. Gabungan yang direkomendasikan: SKB v2

Memperbarui SKB di [GENERALISASI.md](GENERALISASI.md) dengan ide berpeluang tinggi:

```
[0] pecah per fungsi                                  (sudah ada)
[1] skor hibrida: S1 + embedding kode modern, RRF     (A1, ganti UniXcoder)
      + kueri kode: definisi nama yang dipakai          (A6)
      + kueri bahasa alami: jembatan kosakata repo      (A4, eksperimen)
[2] sebar ke tetangga graf (PageRank terpersonalisasi) (A7)
[3] isi anggaran: fokus utuh + peta tanda tangan        (A8), knapsack (A9)
[4] hanya bila ragu: reranker kecil (B1), lalu LLM (C1/C2)   (C3)
```

Setiap komponen diuji dengan ablasi (SKB v2 dikurangi satu komponen). Komponen yang tidak
menambah skor di dev **dibuang**, tidak dipertahankan demi cerita.

**Klaim yang dikejar:** pada anggaran yang sama, SKB v2 tanpa LLM (langkah 0–3) ≥ baseline
terbaik di beberapa aspek pemahaman kode, dan langkah 4 menambah skor hanya pada kasus "ragu"
dengan biaya rata-rata kecil. Ini menjawab pertanyaan inti tesis secara lebih tajam:
**kapan** LLM dibutuhkan untuk seleksi, bukan sekadar **apakah**.

---

## 4. Dataset yang disarankan

Prinsip pilihan: setiap dataset menutup sisi yang **berbeda**, dan semuanya muat di lab
(RTX 3060 12 GB, model penjawab 7B dengan jendela ±24K).

| Peran | Dataset | Kueri | Kenapa dipilih | Status |
|---|---|---|---|---|
| **Utama** (sudah) | RepoQA SNF | deskripsi, tumpang-tindih kata tinggi | basis perbandingan, sudah jalan | run utama |
| **Aspek pemahaman** | LongCodeU, kelompok panjang 8–32K | pertanyaan per aspek | 4 aspek / 8 tugas, terutama relasi antar-unit; ACL 2025 | TODO: format, metrik per tugas, lisensi |
| **Kueri berupa kode** | RepoBench-P | prefix kode lintas file | menguji kritik tumpang-tindih kata; konteks lebih panjang dari LCC | TODO: panjang dalam token CodeLlama |
| **Kata tidak cocok** (murah) | Long Code Arena: bug localization | teks issue buatan manusia | kueri tidak ditulis dari kode; seleksi bisa dinilai **tanpa** model penjawab (apakah file yang benar ikut terpilih) | TODO: ukuran subset Python, format |

**Kenapa RepoBench-P, bukan LCC:** di tabel LongBench, LCC rata-rata 1.235 kata dan RepoBench-P
4.206 kata (sama-sama 500 contoh, metrik Edit Similarity). Paper LongCoder melaporkan rata-rata
LCC ±2K token. Dengan anggaran 2K, LCC hampir tidak perlu dikompresi. **TODO:** cek apakah
LongCodeZip memakai versi LCC yang lebih panjang; kalau ya, versi itu bisa dipakai supaya bisa
dibandingkan langsung dengan LongCodeZip.

**Aturan sederhana untuk menerima dataset:** sebagian besar contoh harus ≥ 8K token CodeLlama
(supaya kompresi bermakna) dan ≤ ±24K (supaya baseline `full` tidak terpotong), atau dilaporkan
per kelompok panjang.

**Yang tidak disarankan sekarang:**
- LongCodeQA: konteks 32K–1M, berat.
- SWE-QA dan ringkasan modul: butuh LLM penilai.
- LongSWE-Bench: perlu menjalankan tes.

---

## 5. Cara menyaring ide dengan murah sebelum run lab

Kebanyakan ide di bagian A bisa dinilai **tanpa model penjawab**, memakai metrik yang sudah ada:
**retensi**, yaitu apakah fungsi jawaban ikut masuk konteks dalam anggaran.

| Langkah | Apa | Di mana |
|---|---|---|
| 1 | Ide tanpa model (A4, A5, A6, A7, A8, A9) diukur retensinya di **split dev RepoQA** (60 tugas) | laptop, ringan |
| 2 | Ide dengan encoder (A1, A2, A3, B1) diukur retensinya di dev | lab (unduhan model ±0,5 GB) |
| 3 | Hanya ide yang menaikkan retensi masuk run dengan model penjawab | lab |
| 4 | Ulangi langkah 1–3 di dev dataset baru | lab |

Retensi tinggi belum menjamin skor tinggi, tetapi retensi rendah hampir pasti berarti skor
rendah. Jadi ini penyaring yang murah dan jujur. Untuk bug localization, retensi tingkat file
justru metrik utamanya.

---

## 6. Urutan yang disarankan

1. Tunggu run utama RepoQA selesai (sedang jalan).
2. Analisis tumpang-tindih kata di RepoQA ([GENERALISASI.md](GENERALISASI.md) bagian 6).
3. Saring ide A (tanpa model) di dev RepoQA berdasarkan retensi. Bisa di laptop.
4. Pilih dan cek dataset (bagian 4); catat hasil pengecekan di `docs/DECISIONS.md`.
5. Implementasi SKB v2 dari komponen yang lolos, lalu preliminary di lab.

---

## 7. Keputusan yang perlu darimu

1. Dataset: RepoQA + LongCodeU + RepoBench-P, dengan bug localization sebagai tambahan murah?
2. Embedding modern mana yang dicoba dulu: CodeRankEmbed (kecil, khusus kode) atau
   Qwen3-Embedding-0.6B (lebih besar, konteks panjang)? Saranku: CodeRankEmbed dulu.
3. Boleh mulai langkah 3 bagian 6 (penyaringan ide tanpa model di dev RepoQA) di laptop?

---

## Sumber

- CodeRankEmbed / CoRNStack (ICLR 2025): https://huggingface.co/nomic-ai/CodeRankEmbed ;
  arXiv:2412.01007
- CoIR (ACL 2025): https://aclanthology.org/2025.acl-long.1072 ; papan peringkat tidak resmi:
  https://archersama.github.io/coir
- Qwen3 Embedding: arXiv:2506.05176 ; https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- RepoCoder (EMNLP 2023): https://aclanthology.org/2023.emnlp-main.151
- LongBench (panjang LCC dan RepoBench-P): arXiv:2308.14508
- LongCoder / LCC (ICML 2023): arXiv:2306.14893
- Aider repo map: https://aider.chat/2023/10/22/repomap.html
- CrossCodeEval: arXiv:2310.11248 ; RepoBench: arXiv:2306.03091
- LongCodeU (ACL 2025): arXiv:2503.04359 ; Long Code Arena: arXiv:2406.11612
- Lost in the middle: Liu dkk., TACL 2024 (arXiv:2307.03172)
