# Panduan langkah demi langkah (untuk kamu)

Urutan kerja dari sekarang sampai paper. Rencana isi eksperimen (dataset, semua run, hyperparameter)
ada di [../ROADMAP.md](../ROADMAP.md). Detail teknis untuk Claude ada di [KONTEKS.md](KONTEKS.md);
kamu tidak perlu membacanya.

**Kenapa ada dokumen untuk Claude:** jendela Claude yang baru **tidak ingat** percakapan lama. Ia
hanya tahu isi file. Jadi setiap jendela baru cukup disuruh membaca `CLAUDE.md` dan `KONTEKS.md`.

| Bagian | Tahap | Hasil |
|---|---|---|
| A. Selesaikan RepoQA | 0–2 | angka RepoQA final, tag `repoqa-final` |
| B. Siapkan fase 2 | 3–6 | dataset pasti, repo baru, adaptor, S9–S20 |
| C. Eksperimen fase 2 | 7–9 | semua run, pilih novelty, ablasi |
| D. Tulis | 10 | tesis/paper |

---

## A. Selesaikan RepoQA

### Tahap 0. Ulang LongCodeZip (lab)

Run utama sudah jalan: 41 dari 44 konfigurasi selesai. Tiga konfigurasi LongCodeZip gagal karena
bug di kode resmi LongCodeZip (DECISIONS V6). Perbaikannya sudah ada di laptop.

1. Di laptop, pastikan semua commit sudah di-push: `git push`.
2. Di lab, ambil perbaikannya. `lab.toml` di lab sudah kamu ubah, jadi simpan dulu salinannya
   supaya `git pull` tidak bentrok. Perintah ini jalan di UCRT64 maupun PowerShell:
   ```bash
   cp lab.toml lab.toml.bak
   git checkout lab.toml
   git pull
   cp lab.toml.bak lab.toml
   python lab.py run
   ```
   Hanya 3 konfigurasi LongCodeZip yang dikerjakan; yang lain dilewati.
3. Tunggu sampai muncul `all 44 runs finished`. Kalau ada error lain, kirim pesannya ke Claude.
- Jaga PC lab tetap menyala: sleep "Never", Windows Update di-pause.

### Tahap 1. Laporan (lab)

```bash
python lab.py report
```

Perintah itu mencetak nama folder laporan, misalnya `reports/2026-12-07_lab`. Salin `lab.toml`
yang dipakai ke folder itu, lalu kirim:

```bash
cp lab.toml reports/2026-12-07_lab/lab.toml      # ganti tanggalnya
git add reports/2026-12-07_lab
git commit -m "reports: lab results (main run)"
git push
```

### Tahap 2. Analisis RepoQA dan bekukan (laptop, jendela Claude di `P4\repoqa`)

Di laptop: `git pull`, lalu kirim prompt ini ke Claude:

> Hasil run utama RepoQA sudah ada di `reports/<tanggal>_lab/`. Baca `docs/migrasi/KONTEKS.md`
> bagian 2 dan `docs/ROADMAP.md`. Buat ringkasan hasil dalam bahasa Indonesia di
> `reports/<tanggal>_lab/RINGKASAN.md`: jawaban pertanyaan inti, tabel utama (test dan semua 600),
> perbandingan berpasangan dengan uji statistik, S1 vs S1_equal_weights, dan analisis tumpang-tindih
> kata (skor per kelompok tinggi/sedang/rendah). Setelah itu buat tag git `repoqa-final`. Jangan push.

Lalu push sendiri: `git push` dan `git push origin-mine repoqa-final`.

Sejak tag ini, repo `repoqa` **dibekukan**. Angka bab RepoQA berasal dari tag itu. Sampai titik ini
kamu sudah punya **cadangan klaim kecil** (RepoQA saja).

---

## B. Siapkan fase 2

### Tahap 3. Cek dataset / D1 (laptop, jendela yang sama, sebelum migrasi)

> Baca `docs/ROADMAP.md` tabel 1 dan `docs/migrasi/KONTEKS.md` bagian 7. Kerjakan D1 untuk
> RepoBench-P, LongCodeU, dan LCA bug localization: format, lisensi, ukuran unduhan, distribusi
> panjang (token CodeLlama, cukup dari dokumentasi atau sampel kecil), metrik dan baseline resmi.
> Catat di `docs/DECISIONS.md`. Jangan unduh data besar. Laporkan dataset mana yang lolos dan
> penggantinya kalau ada yang gagal.

Hasilnya: **daftar dataset final**. Ini juga menentukan usulan mana yang berlaku di semua dataset
(W2).

### Tahap 4. Siapkan repo baru (kamu, ±5 menit)

1. Di GitHub, buat repo **kosong** (tanpa README), misalnya `P4_ctx`, private.
2. Di VS Code: **File → Open Folder →** `C:\Users\mrafi\S2\Thesis\Future\P4`.
3. Buka panel Claude **baru** di jendela itu.

### Tahap 5. Migrasi (laptop, jendela Claude **baru** di folder `P4`)

> Baca `repoqa/docs/migrasi/KONTEKS.md` sampai habis, lalu `repoqa/docs/ROADMAP.md`. Kerjakan
> migrasi langkah M1 sampai M5, dengan commit kecil, tanpa push, dan tanpa mengubah apa pun di folder
> `repoqa/`. Berhenti setelah M5, lalu laporkan hasil tes kesetaraan dengan bahasa sederhana.

Setelah Claude melapor bahwa semua tes setara:

```powershell
git remote add origin https://github.com/<akunmu>/P4_ctx.git
git push -u origin main
```

Di lab, clone ke folder **baru** (folder lama tetap disimpan), lalu jalankan `python lab.py setup`,
`python lab.py check`, dan preliminary RepoQA untuk memastikan repo baru jalan. Skor boleh berbeda
±1 tugas karena GPU tidak selalu menghasilkan jawaban yang persis sama.

### Tahap 6. Adaptor dataset dan usulan baru (laptop, jendela `P4`)

Satu dataset per putaran, lalu usulan S9–S20:

> Baca `CLAUDE.md`, `docs/ROADMAP.md`, dan `docs/migrasi/KONTEKS.md` bagian 7. Buat adaptor
> dataset `<nama>` (D2–D3): definisi kueri, template dan penilai asli, split dev/test, dan tes.
> Lalu baseline baru (pemotongan, BM25 + reranker, embedding modern, RepoCoder bila berlaku).
> Jangan unduh data besar di laptop. Berhenti dan laporkan sebelum ada run di lab.

> Implementasikan usulan S9–S20 sesuai `docs/ROADMAP.md` bagian 5, dengan tes. Hyperparameter yang
> bertanda dev-murah disetel di split dev dengan metrik retensi. Cek dulu nilai TODO (RM3, RepoCoder)
> dari sumber aslinya.

---

## C. Eksperimen fase 2

### Tahap 7. Preliminary lalu run semua (lab)

1. `git pull`, nyalakan grup dataset di `lab.toml` dengan `preliminary = true`, lalu `python lab.py run`.
   Tujuannya hanya menangkap error.
2. Kirim hasil preliminary ke Claude. Kalau aman, ubah ke `preliminary = false` dan jalankan run
   utama sesuai ROADMAP tabel 2 dan 3. Perkiraan ±4–8 hari lab.
3. `python lab.py report` setelah setiap dataset selesai, lalu commit dan push laporannya.

### Tahap 8. Pilih novelty (kamu, dibantu Claude)

- Pilih **satu** usulan yang paling banyak menang (W2).
- Dataset di paper = dataset tempat usulan itu berlaku.
- Semua usulan lain tetap masuk tabel eksplorasi atau lampiran, dan disebut terbuka bahwa novelty
  dipilih setelah hasil keluar (W1).

### Tahap 9. Ablasi (lab)

Claude menyiapkan konfigurasi ablasi untuk usulan terpilih (ROADMAP tabel 4), lalu dijalankan
seperti tahap 7.

---

## D. Tulis

### Tahap 10. Tesis/paper

Bahan per bagian:

| Bagian | Sumber |
|---|---|
| Latar belakang, masalah | `docs/OVERVIEW.md`, `docs/GENERALISASI.md` |
| Metode (usulan terpilih + baseline) | `docs/PLAN.md`, `docs/EKSPLORASI_IDE.md`, `docs/ROADMAP.md` bagian 5 |
| Pengaturan eksperimen, hyperparameter, penyimpangan | `docs/DECISIONS.md`, `docs/ROADMAP.md` bagian 5 |
| Hasil | `reports/` |
| Keterbatasan | `docs/DECISIONS.md` (V4–V6, W1, W2), `docs/GENERALISASI.md` |

Bab metodologi RepoQA sudah bisa mulai ditulis sekarang, tanpa menunggu angka.

---

## Kalau bingung

| Pertanyaan | Jawaban |
|---|---|
| Jendela Claude mana yang dipakai? | Tahap 0–3: jendela di `P4\repoqa` (yang sekarang). Mulai Tahap 5: jendela di `P4`. |
| Claude baru tidak paham konteks? | Suruh baca `CLAUDE.md`, `docs/migrasi/KONTEKS.md`, dan `docs/ROADMAP.md`. |
| Apa saja yang dijalankan? | `docs/ROADMAP.md` tabel 2–4. |
| Hyperparameter tiap usulan? | `docs/ROADMAP.md` bagian 5. |
| Di mana hasil RepoQA final? | Repo `repoqa`, tag `repoqa-final`, folder `reports/`. |
| Boleh menghapus folder `repoqa` lama? | Jangan. Itu arsip hasil bab RepoQA. |
| Siapa yang push? | Selalu kamu. Claude hanya commit. |
