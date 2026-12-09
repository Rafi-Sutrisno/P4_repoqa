# Acuan usulan metode (catatan pribadi)

Dokumen ini satu-satunya acuan untuk **usulan metode**. Setiap kali metodenya berubah, dokumen ini
diperbarui dan alasannya dicatat di bagian Riwayat. Keputusan paper lain ada di
[KEPUTUSAN_PAPER.md](KEPUTUSAN_PAPER.md).

**Status:** v2, **draf, menunggu persetujuanmu**. v1 (ESCALATE) ditinggalkan; lihat Riwayat.

**Nama kerja:** *Hybrid Lexical–LM Context Selection* (HLCS). Nama akhir untuk paper kamu yang pilih.
Di paper semua komponen disebut dengan nama umum. "LongCodeZip" hanya disebut sebagai **asal** teknik
skor LM dan sebagai **pesaing**, bukan sebagai bagian nama metode.

---

## 1. Ide dalam tiga kalimat

Untuk memilih bagian kode yang relevan dengan kueri dalam anggaran token tetap, metode ini memakai dua
keluarga penilai yang saling melengkapi: **penilai leksikal** (kecocokan kata) dan **penilai LM**
(seberapa banyak sebuah potongan kode membantu model bahasa kecil "memahami" kueri). Masing-masing
membuat peringkatnya sendiri atas unit yang sama, lalu kedua peringkat digabung dengan **union
bergiliran** sampai anggaran penuh. Penilai leksikal unggul saat kata-kata kueri dan kode cocok;
penilai LM unggul saat tidak cocok.

## 2. Analogi dengan paper patokan (TS-HEFS)

| TS-HEFS | HLCS |
|---|---|
| Objek yang dipilih: fitur | Objek yang dipilih: unit kode (fungsi, potongan, file) |
| Keluarga 1: filter (Chi-square, ANOVA, MI) | Keluarga 1: **leksikal** (BM25) |
| Keluarga 2: embedded (Lasso, LR, RF) | Keluarga 2: **LM** (penurunan perplexity bersyarat) |
| Top-k per keluarga | Peringkat per keluarga |
| Union kedua himpunan | Union bergiliran sampai anggaran penuh |
| Ablasi: filter saja, embedded saja, intersection, union | Ablasi: leksikal saja, LM saja, intersection, union (+ variasi pembagian) |
| Uji: union vs intersection (t-test terkoreksi) | Uji: union vs masing-masing keluarga (McNemar + Holm) |
| Sudut evaluasi: tanpa fitur IP | Sudut evaluasi: per tingkat tumpang-tindih kata |

## 3. Alur umum

```
masukan: kueri q, kode panjang W, anggaran B token

1. Unitisasi      W → unit u1..un  (parser AST; jenis unit tergantung dataset)
2. Penilai leksikal  sL(u) = BM25(q, u)       → peringkat RL
3. Penilai LM        sM(u) = PPL(q) − PPL(q | u)  → peringkat RM
4. Union bergiliran  ambil RL#1, RM#1, RL#2, RM#2, ... (lewati yang sudah terambil)
                     selama unit utuh masih muat dalam B
5. Render           unit terpilih dalam urutan asli + header path + penanda "..."
6. Tugas hilir      prompt asli dataset + konteks ini → model penjawab → metrik resmi
```

### 3.1 Mana yang abstraksi (beda per dataset) dan mana yang tetap

Setiap langkah masuk salah satu dari tiga lapis berikut. Kalau suatu bagian berubah, ia hanya boleh
berubah **per dataset**, dan berlaku sama untuk **semua pembanding** di dataset itu (baseline, pesaing,
ablasi, usulan). Dengan begitu, perbedaan skor hanya datang dari cara mengurutkan unit.

| Lapis | Bagian | Ditentukan oleh | Sama untuk semua pembanding? |
|---|---|---|---|
| **Adapter dataset** (abstraksi) | kueri q (apa yang dipakai sebagai "pertanyaan") | dataset | ya |
| | unit u (fungsi, potongan, file) dan cara memecahnya | dataset + bahasa | ya (pesaing yang punya unitisasi sendiri, misalnya LongCodeZip, tetap memakai unitisasinya sendiri dan dicatat) |
| | anggaran B (nilai utama + uji ketahanan) | dataset (lihat ukuran target, §7.1) | ya |
| | render konteks (urutan asli, header path, penanda "...") | dataset | ya |
| | prompt, model penjawab, metrik | dataset resmi | ya, tidak diubah |
| **Inti usulan** (tetap di semua dataset) | penilai leksikal BM25 (k1 = 1,5, b = 0,75, tokenisasi identifier, stopword) | usulan | — |
| | penilai LM: PPL(q) − PPL(q \| u), model penilai 1.5B | usulan | — |
| | union bergiliran 1:1, pengisian rakus unit utuh | usulan | — |
| **Pengukuran** (tetap di semua dataset) | tokenizer penghitung anggaran, pencatatan biaya penilai, split dev/test, McNemar + Holm, kelompok tumpang-tindih kata | protokol | ya |

Konsekuensinya:

- Pindah dataset = menulis adapter baru (kueri, unit, render, anggaran). **Inti usulan tidak disetel ulang.**
  Kalau ternyata harus disetel, itu dicatat sebagai keterbatasan.
- Hyperparameter inti dikunci dari dev RepoQA. Dataset lain hanya boleh memilih anggaran dari ukuran
  target, bukan dari skor.

## 4. Teknik per komponen (nama umum, asal, dan pemakaian di kita)

| No | Teknik | Penjelasan umum | Asal | Di kita |
|---|---|---|---|---|
| 1 | Unitisasi AST | kode diurai jadi pohon sintaks; batas unit tepat | tree-sitter | unit fungsi + pemulihan parse untuk jendela terpotong (DECISIONS P1) |
| 2 | Tokenisasi sadar identifier | `parseConfigFile` → parse, config, file | praktik IR untuk kode | huruf kecil, token ≥ 2 karakter |
| 3 | Penghapusan stopword | buang kata fungsi | Lucene (33 kata) | TODO: cocokkan daftar dengan sumber Lucene (DECISIONS P3) |
| 4 | **Penilai leksikal: BM25** | IDF + saturasi frekuensi (k1) + normalisasi panjang (b) | Robertson & Zaragoza, 2009 | k1 = 1,5, b = 0,75 (standar, tidak disetel); IDF dihitung dalam satu jendela |
| 5 | **Penilai LM: penurunan perplexity bersyarat** | skor unit = PPL(q) − PPL(q \| u): seberapa besar unit itu menurunkan "kebingungan" LM kecil terhadap kueri (perkiraan *mutual information*) | LongLLMLingua (perplexity bersyarat kueri) dan LongCodeZip (skor AMI untuk potongan kode) | rumus sama dengan kode resmi LongCodeZip (DECISIONS T7): u + `"\n\n"` + q; LM = Qwen2.5-Coder-1.5B-Instruct (sama dengan pesaing LongCodeZip di run kita) |
| 6 | **Union bergiliran** | gabungan dua peringkat dengan mengambil bergantian; tanpa bobot | union seperti TS-HEFS; pengambilan bergiliran = interleaving di IR | tanpa parameter; unit diambil utuh |
| 7 | Pengisian anggaran | unit utuh selama muat (tokenizer CodeLlama) | knapsack serakah | sama dengan semua strategi kita |
| 8 | Render urutan asli | unit terpilih tetap dalam urutan file | praktik umum (LongCodeZip `reorder_context="original"`) | header path + `...` untuk bagian yang dilewati |

**Biaya:** penilai LM membaca semua unit sekali (sekitar sebesar jendela, ±15–25K token di LM 1,5B),
sama seperti LongCodeZip. Penilai leksikal hampir gratis. Jumlah token yang dikirim ke model penjawab
tetap ≤ B. Klaim biaya: **token ke model penjawab ~7 kali lebih sedikit dari full**; biaya LM kecil
dilaporkan terpisah (seperti kolom `compress` untuk LongCodeZip).

## 5. Hyperparameter

| Parameter | Nilai | Cara menentukan |
|---|---|---|
| k1, b BM25 | 1,5 / 0,75 | standar, tidak disetel |
| stopword | Lucene 33 kata | standar |
| LM penilai | Qwen2.5-Coder-1.5B-Instruct | sama dengan pesaing LongCodeZip (adil) |
| Rumus skor LM | PPL(q) − PPL(q \| u) | dari kode resmi, tidak diubah |
| Cara union | bergiliran 1:1 | tanpa parameter (pilihan utama) |
| Variasi pembagian (ablasi) | rasio leksikal:LM 3:1, 1:1, 1:3 | dilaporkan sebagai ablasi; **tidak** disetel di test |

## 6. Contoh di RepoQA (tugas dev nyata)

- **Kata cocok** (Java `jib`, deskripsi menyebut *platform, manifest, base image*): BM25 sudah benar di
  peringkat 1. Union mengambil BM25#1 (jarum), lalu LM#1, BM25#2, ... Jarum masuk.
- **Kata tidak cocok** (fungsi kecil seperti `setConfig`, 20 token, deskripsi panjang): BM25 menaruh
  jarum di peringkat 42 karena fungsi besar lain memuat lebih banyak kata deskripsi. Penilai LM menilai
  dari "seberapa membantu" unit itu terhadap deskripsi, sehingga fungsi kecil yang tepat bisa naik.
  Di dev, LongCodeZip (penilai sejenis) menyelamatkan 8 dari 9 kegagalan BM25.

## 7. Gambaran di multi-dataset

Kerangka (langkah 1–6) tetap. Yang berubah per dataset hanya lapis adapter di §3.1: **kueri**, **unit**,
**anggaran**, **render**, dan **metrik**.

| Dataset | Kueri q | Unit u | Skor LM | Metrik | Pesaing khusus |
|---|---|---|---|---|---|
| RepoQA SNF | deskripsi bahasa alami | fungsi dalam jendela 16K | PPL(deskripsi) − PPL(deskripsi \| fungsi) | pass@1 (BLEU ≥ 0,8) | LongCodeZip |
| RepoBench-P | prefix kode (baris terakhir file saat ini) | potongan/fungsi lintas file | PPL(prefix) − PPL(prefix \| potongan): seberapa potongan membantu menebak kode | EM/ES | RepoCoder |
| LCA bug localization | teks issue | file → dipecah per fungsi; skor file = skor fungsi tertinggi | PPL(issue) − PPL(issue \| fungsi) | recall@k (tanpa model penjawab) | BM25, embedding |
| LongCodeU | pertanyaan | fungsi | PPL(pertanyaan) − PPL(pertanyaan \| fungsi) | metrik resmi | LongCodeZip |

Detail format setiap dataset dipastikan di tahap cek dataset (D1). Hipotesis yang diuji di setiap
dataset: union ≥ masing-masing keluarga, dan keuntungan terbesar ada di tugas dengan tumpang-tindih
kata rendah.

### 7.1 Ukuran target dibanding anggaran

Metode seleksi hanya bisa berhasil kalau target (bagian kode yang wajib ada di konteks) muat dalam
anggaran. Kalau tugasnya menyuruh model **menyalin** kode, unit target harus utuh. Jadi ukuran target
diukur dulu di setiap dataset sebelum anggaran dipilih.

RepoQA SNF, 600 needle, token CodeLlama (diukur 2026-12-08 dari dataset):

| Ukuran | Token |
|---|---|
| median | 112 |
| p90 | 432 |
| p99 | 845 |
| maksimum | 924 |
| needle > 512 token | 33 tugas |
| needle > 1024 token | 0 |

Artinya:

- Di anggaran 2048, **semua needle muat**. Kegagalan seleksi datang dari urutan, bukan ukuran.
- Di 1024, needle besar memakan lebih dari separuh anggaran. Penurunan skor di 1024 sebagian karena ini.
- Di HLCS, fungsi besar yang salah dipilih penilai LM menghabiskan jatah lebih cepat. Ini dicek di
  retensi dev.

Rencana per dataset (diverifikasi saat cek dataset D1):

| Dataset | Target yang harus ada di konteks | Bisa lebih besar dari anggaran? | Penanganan |
|---|---|---|---|
| RepoQA SNF | 1 fungsi (disalin) | tidak (maks 924) | unit = fungsi utuh |
| RepoBench-P | potongan kode lintas file yang membantu baris berikutnya | jarang, potongan pendek | unit = potongan/fungsi; anggaran mungkin lebih kecil |
| LCA bug localization | file yang perlu diubah | ya, banyak file besar | metriknya recall@k atas **peringkat** file, jadi tidak ada pengisian konteks; kalau dipakai varian dengan model penjawab, file dirender sebagai kerangka (signature + docstring) |
| LongCodeU | tergantung sub-tugas | kadang | unit = fungsi; jumlah target yang terlalu besar dilaporkan |

Aturan umum:

1. Ukur ukuran target (median, p99, maks, jumlah di atas anggaran) sebelum run.
2. Target yang lebih besar dari anggaran dilaporkan sebagai **batas atas** semua metode seleksi, bukan
   dibuang diam-diam. Semua pembanding dirugikan sama.
3. Jawaban yang **menyalin** kode butuh unit utuh. Jawaban yang **menunjuk** (nama file/fungsi) boleh
   memakai unit ringkas.

## 8. Susunan eksperimen paper

- **Baseline (acuan):** full, no_context, random_line, random_token, BM25 polos, BM25 jendela geser,
  LLMLingua-2.
- **Pesaing (dijalankan ulang, pengaturan sama):** LongCodeZip, LongLLMLingua, RAG UniXcoder (versi
  paper), BM25+ per fungsi.
- **Usulan:** HLCS (union bergiliran).
- **Ablasi:** leksikal saja (= BM25+), LM saja, intersection (unit yang ada di kedua peringkat teratas
  dulu), union bergiliran, variasi rasio 3:1 / 1:3.
- **Analisis:** McNemar + Holm; skor per kelompok tumpang-tindih kata; biaya (token penjawab, token dan
  detik LM penilai); angka paper LongCodeZip sebagai perbandingan salinan; tabel limitation.

**Split yang dilaporkan** (diputuskan 2026-12-09): angka utama, peringkat, dan uji statistik memakai
**semua 600 tugas**, sehingga bisa dibandingkan langsung dengan paper RepoQA dan LongCodeZip. HLCS tidak
punya hyperparameter yang disetel (BM25 standar, model penilai default LongCodeZip, rasio 1:1 ditetapkan
di awal). Split dev (60 tugas, 1 repo per bahasa, `repoqa_ctx/split.json`) dipakai selama pengembangan
untuk pemeriksaan dan keputusan (retensi, go/no-go). Ini **disebut terbuka** di paper dalam satu kalimat,
dan angka split test (540 tugas) dilaporkan di lampiran sebagai pemeriksaan bahwa kesimpulannya sama.

**Aturan keputusan** (ditetapkan sebelum melihat hasil HLCS):

| HLCS vs BM25+ dan vs LM saja (McNemar) | Arah paper |
|---|---|
| lebih baik signifikan dari keduanya (keseluruhan atau kelompok rendah) | HLCS sebagai usulan |
| setara salah satu, lebih baik dari yang lain | HLCS tetap usulan dengan klaim "menggabungkan kelebihan keduanya" bila per kelompok terlihat jelas; kalau tidak, jalur cadangan |
| setara keduanya (tidak signifikan ke mana pun) | usulan = varian termurah di antara yang setara (BM25+, tanpa model tambahan); HLCS dan LM saja dilaporkan sebagai temuan, plus keunggulan di metrik pendukung kalau ada |
| lebih buruk dari BM25+ | jalur cadangan: pipeline BM25+ sebagai usulan + temuan empiris |

Baris "setara keduanya" dan metrik pendukung di bawah ditambahkan 2026-12-08, **setelah** retensi dev
tetapi **sebelum** hasil run penuh HLCS ada.

**Metrik pendukung** (dideklarasikan sebelum hasil run penuh):

1. **Anggaran 1024 dan 4096** (600 tugas) untuk BM25+, LongCodeZip 1.5B, LM saja, dan HLCS. Uji
   McNemar yang sama, per anggaran.
2. **Skor kelompok terburuk**: skor terendah di antara kelompok tumpang-tindih kata rendah, sedang,
   dan tinggi. Mengukur metode mana yang paling stabil.
3. Ambang BLEU 0,0–1,0 sebagai uji ketahanan (sudah dicatat otomatis).

Klaim utama tetap dari anggaran 2048. Menang di metrik pendukung hanya ditulis sebagai klaim pendukung.

## 9. Risiko

1. **Anggaran dibagi dua.** Batas atas gabungan (91,9%) dihitung dengan masing-masing 2048 token. Dalam
   2048 token bersama, hasilnya bisa jauh lebih rendah. Ini yang pertama diukur di dev.
2. **Biaya LM** sama dengan LongCodeZip, jadi klaimnya bukan "lebih murah dari LongCodeZip", melainkan
   "lebih akurat pada biaya yang sama" dan "jauh lebih murah dari full".
3. **Implementasi penilai LM sendiri** (bukan memanggil LongCodeZip utuh) supaya kedua keluarga menilai
   unit yang sama. Rumus dan model mengikuti kode resmi; perbedaannya hanya pada unitisasi (AST kita vs
   regex LongCodeZip). Perbedaan ini dicatat di DECISIONS saat implementasi.
4. **Dev kecil** (60 tugas, 9 kegagalan BM25+). Karena itu union dibuat tanpa parameter; rasio hanya
   ablasi.

## 10. Rencana kerja sampai run lab

| Langkah | Di mana | Isi | Status |
|---|---|---|---|
| 1 | laptop | penilai LM per unit (`lm_rank`, tahap compress) | selesai (commit `1ea75a8`, DECISIONS H1–H5) |
| 2 | laptop | strategi `hlcs` (union, intersection, rasio) + ablasi BM25+ + tes | selesai (58 tes lulus; penilai LM asli dites di CPU) |
| 3 | lab | `python lab.py retention`: pra-hitung skor LM 600 tugas + retensi dev | selesai ([reports/2026-12-08_retention_dev](../../reports/2026-12-08_retention_dev/summary.md)) |
| 4 | laptop | baca retensi dev → putuskan lanjut atau tidak (go/no-go) | selesai: **lanjut**, tapi tipis (lihat di bawah) |
| 5 | lab | grup `hlcs` (7 run, 2048) + `hlcs_budgets` (8 run, 1024/4096, 600 tugas) → `python lab.py run` → `python lab.py report` | siap jalan |

**Go/no-go di langkah 4** (ditetapkan sebelum melihat hasil): lanjut ke run penuh kalau retensi dev
HLCS (union 1:1) di anggaran 2048 **≥ retensi BM25+** (dev 88,3%). Kalau lebih rendah, lihat dulu
varian rasio dan intersection; kalau semua lebih rendah, kembali ke pilihan lain.

**Hasil retensi dev (2026-12-08, 60 tugas, % needle utuh di konteks):**

| Strategi | 1024 | 2048 | 4096 | rata-rata |
|---|---|---|---|---|
| BM25+ (B5) | 85,0 | 88,3 | 91,7 | 88,3 |
| LM saja | 85,0 | **90,0** | **96,7** | **90,6** |
| HLCS union 1:1 | 83,3 | 88,3 | 95,0 | 88,9 |
| HLCS 3:1 (leksikal lebih banyak) | 81,7 | 90,0 | 93,3 | 88,3 |
| HLCS 1:3 (LM lebih banyak) | 83,3 | 88,3 | 96,7 | 89,4 |
| HLCS intersection | 85,0 | 86,7 | 90,0 | 87,2 |

Biaya penilai LM: rata-rata 14.568 token per tugas lewat model 1.5B, 4,65 detik per tugas di GPU lab.

Bacaan:

- Aturan go terpenuhi secara formal (88,3 ≥ 88,3), jadi run penuh dijalankan. HLCS 1:1 tetap varian
  utama; tidak diganti ke varian lain karena selisih antar varian hanya 1–2 tugas (1 tugas = 1,7 poin).
- **Union belum menambah apa-apa di 2048:** per bahasa, HLCS sama persis dengan BM25+. Needle yang
  hanya ditemukan LM (java, python) tidak kebagian tempat dalam jatah bersama.
- **LM saja ternyata terbaik di retensi dev**, terutama di 4096. Ini temuan penting: kalau di test juga
  begitu, ceritanya bergeser dari "gabungan" ke "penilai LM pada unit AST".
- Retensi belum sama dengan pass@1. BM25+ di test lulus 42 tugas yang gagal di full karena konteksnya
  bersih dari pengecoh; itu baru terlihat di run penuh.
- Keanehan: BM25+ python turun dari 90% (2048) ke 70% (4096). Pengisian rakus tidak monoton: di 4096
  fungsi besar berperingkat atas mulai muat dan menghabiskan jatah. Dicek kalau berpengaruh ke test.

---

## Riwayat perubahan

| Versi | Tanggal | Metode | Alasan berubah |
|---|---|---|---|
| v1 | 2026-12-08 | **ESCALATE**: BM25+ untuk semua tugas; gerbang margin skor; HyDE hanya saat ragu | — |
| v2 | 2026-12-08 | **HLCS**: union bergiliran penilai leksikal (BM25) dan penilai LM (perplexity bersyarat) | Cek dev ([reports/escalate_gate_dev.md](../../reports/escalate_gate_dev.md)): kegagalan BM25+ adalah kesalahan yang **yakin** (margin justru lebih besar), jadi gerbang margin menurunkan skor di setiap ambang; HyDE hanya menyelamatkan 2 dari 9 kegagalan, penilai LM (LongCodeZip) 8 dari 9. Di test, BM25+ unggul di tumpang-tindih tinggi, LongCodeZip di tumpang-tindih rendah. |
| v2.1 | 2026-12-08 | HLCS (metode tidak berubah) | Dokumentasi: pembagian lapis adapter / inti / pengukuran (§3.1) dan ukuran target vs anggaran (§7.1). |
