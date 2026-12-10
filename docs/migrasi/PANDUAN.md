# Panduan langkah demi langkah (untuk kamu)

Urutan kerja dari sekarang sampai semua hasil multi-dataset. Isi eksperimen (dataset, run) ada di
[../ROADMAP.md](../ROADMAP.md); usulan metode di [../pribadi/USULAN.md](../pribadi/USULAN.md). Detail
teknis untuk Claude ada di [KONTEKS.md](KONTEKS.md); kamu tidak perlu membacanya.

**Kenapa ada dokumen untuk Claude:** jendela Claude yang baru **tidak ingat** percakapan lama. Ia
hanya tahu isi file. Jadi setiap jendela baru cukup disuruh membaca `CLAUDE.md` dan `KONTEKS.md`.

| Bagian | Tahap | Hasil |
|---|---|---|
| A. Tutup RepoQA | 1 | RINGKASAN final, tag `repoqa-final` |
| B. Siapkan multi-dataset | 2–4 | daftar dataset pasti, repo baru `P4` yang setara dengan repo lama |
| C. Satu putaran per dataset | 5–7 | adaptor, run, laporan untuk BugLoc → RepoBench-P → (LongCodeU) |
| D. Rangkum dan tulis | 8–9 | kesimpulan lintas dataset, paper |

**Kebiasaan tetap:**
- Claude hanya commit; **kamu yang push**. Laptop: `git push origin-mine main`. Lab: `git push`.
- Lab mengambil kode dengan `git pull --no-edit` (tanpa editor Vim).
- Kalau commit di lab gagal karena hook `end-of-file`/`trailing-whitespace`, ulangi `git add` dan
  `git commit` yang sama.
- File laporan besar: `$env:SKIP = "check-added-large-files"` sebelum commit, lalu `Remove-Item Env:SKIP`.

---

## A. Tutup RepoQA

### Tahap 1. RINGKASAN final dan tag (laptop, jendela Claude di `P4\repoqa`)

> Perbarui `reports/2026-12-08_lab/RINGKASAN.md` dengan hasil HLCS dari
> `reports/2026-12-09_final/leaderboard.md` (semua 600 tugas) dan `reports/2026-12-09_final_test/`
> (lampiran): tabel tiga anggaran, uji vs BM25+/full/LongCodeZip/LM saja, kelompok tumpang-tindih kata,
> biaya, dan catatan jujur dari `docs/pribadi/USULAN.md` bagian 4. Lalu buat tag `repoqa-final`.
> Jangan push.

Lalu push: `git push origin-mine main` dan `git push origin-mine repoqa-final`.

Sejak tag ini, repo `repoqa` **dibekukan**. Angka bab RepoQA berasal dari tag itu.

---

## B. Siapkan multi-dataset

### Tahap 2. Cek dataset / D1 (laptop, jendela yang sama)

> Baca `docs/ROADMAP.md` dan `docs/migrasi/KONTEKS.md` bagian 7. Kerjakan D1 untuk LCA bug
> localization, RepoBench-P, dan LongCodeU: format, lisensi, ukuran unduhan, distribusi panjang konteks
> dan ukuran target (token CodeLlama, dari dokumentasi atau sampel kecil), metrik dan skrip penilai
> resmi, serta perkiraan biaya penilai LM. Catat di `docs/DECISIONS.md`. Jangan unduh data besar.
> Laporkan dataset mana yang lolos dan penggantinya kalau ada yang gagal.

### Tahap 3. Repo baru (kamu, ±5 menit)

1. Di GitHub, buat repo **kosong** (tanpa README), misalnya `P4_ctx`, private.
2. VS Code: **File → Open Folder →** `C:\Users\mrafi\S2\Thesis\Future\P4`.
3. Buka panel Claude **baru** di jendela itu.

### Tahap 4. Migrasi (laptop, jendela Claude **baru** di folder `P4`)

> Baca `repoqa/docs/migrasi/KONTEKS.md` sampai habis, lalu `repoqa/docs/ROADMAP.md`. Kerjakan migrasi
> langkah M1 sampai M5, dengan commit kecil, tanpa push, dan tanpa mengubah apa pun di folder
> `repoqa/`. Berhenti setelah M5, lalu laporkan hasil tes kesetaraan dengan bahasa sederhana.

Setelah Claude melapor bahwa semua tes setara:

```powershell
git remote add origin https://github.com/<akunmu>/P4_ctx.git
git push -u origin main
```

Di lab, clone ke folder **baru** (folder lama tetap disimpan):

```powershell
git clone https://github.com/<akunmu>/P4_ctx.git
cd P4_ctx
python lab.py setup
python lab.py check
```

Lalu, dengan `preliminary = true` dan hanya grup RepoQA menyala di `lab.toml`: `python lab.py run`,
`python lab.py report`, commit, push. Kirim hasilnya ke Claude (jendela `P4`) untuk dicek setara dengan
repo lama (skor boleh beda ±1 tugas karena GPU).

---

## C. Satu putaran per dataset

Urutan: **BugLoc → RepoBench-P → LongCodeU (opsional)**. Setiap dataset melewati tahap 5–7.

### Tahap 5. Adaptor (laptop, jendela `P4`)

> Baca `CLAUDE.md`, `docs/ROADMAP.md`, dan `docs/migrasi/KONTEKS.md` bagian 7. Kerjakan D2 dan D3
> untuk dataset `<nama>`: definisi kueri dan unit, prompt dan penilai asli, split dev/test (seed tetap),
> batas ukuran yang sama untuk semua pembanding, adaptor `benchmarks/<nama>/` dengan tes (`full`
> identik dengan evaluasi asli bila berlaku, pipeline FakeClient ≤ 12 tugas), dan grup `lab.toml`
> sesuai ROADMAP tabel 2 (semua `on = false` kecuali grup preliminary). HLCS dan pembanding tidak
> diubah. Jangan unduh data besar. Berhenti sebelum ada run di lab.

Lalu push dari laptop.

### Tahap 6. Preliminary lalu run utama (lab)

```powershell
git pull --no-edit
python lab.py setup          # hanya kalau dataset butuh unduhan atau paket baru
python lab.py run            # grup preliminary (30 tugas): menangkap error saja
python lab.py report
git add reports
git commit -m "reports: <nama> preliminary"
git push
```

Kirim hasilnya ke Claude: *"Preliminary `<nama>` sudah di-push, cek dan siapkan run utama."* Claude
menyalakan grup utama di `lab.toml` dan commit; kamu push dari laptop. Lalu di lab:

```powershell
git checkout lab.toml
git pull --no-edit
python lab.py run            # run utama; aman dihentikan dan dilanjutkan
```

Kalau di akhir muncul `failed`, kirim pesannya ke Claude, tunggu perbaikan, `git pull --no-edit`, lalu
`python lab.py run` lagi (yang sudah selesai dilewati).

### Tahap 7. Laporan dataset (lab, lalu laptop)

```powershell
python lab.py report
.venv\Scripts\python -m <paket>.leaderboard results/ctx --out reports/<nama>/<tanggal>_final
git add reports
$env:SKIP = "check-added-large-files"
git commit -m "reports: <nama> final"
Remove-Item Env:SKIP
git pull --no-edit
git push
```

(`<paket>` = nama paket metode di repo baru, misalnya `ctx`; Claude menyebutnya di tahap 5.)

Di laptop: pull, lalu ke Claude:

> Hasil `<nama>` ada di `reports/<nama>/`. Buat `RINGKASAN.md` di folder itu: tabel utama, uji vs
> BM25+/full/LM saja, per kelompok tumpang-tindih kata, biaya, dan apakah hipotesis di
> `docs/pribadi/USULAN.md` bagian 5 terdukung di dataset ini.

Ulangi tahap 5–7 untuk dataset berikutnya.

---

## D. Rangkum dan tulis

### Tahap 8. Kesimpulan lintas dataset (laptop)

> Gabungkan `RINGKASAN.md` semua dataset (RepoQA dari tag `repoqa-final`) jadi satu tabel lintas
> dataset di `reports/LINTAS_DATASET.md`. Terapkan aturan di `docs/pribadi/USULAN.md` bagian 5: apakah
> HLCS tetap usulan atau digeser ke LM saja. Jelaskan dengan bahasa sederhana.

Kalau perlu ablasi tambahan (misalnya penilai 0.5B), Claude menyalakan grupnya dan kamu menjalankan
tahap 6–7 lagi untuk grup itu saja.

### Tahap 9. Tulis

| Bagian | Sumber |
|---|---|
| Latar belakang, masalah | `docs/OVERVIEW.md`, `docs/GENERALISASI.md` |
| Metode | `docs/pribadi/USULAN.md` |
| Pengaturan eksperimen, penyimpangan | `docs/ROADMAP.md`, `docs/DECISIONS.md` |
| Hasil | `reports/` (per dataset + `LINTAS_DATASET.md`) |
| Keterbatasan | `docs/DECISIONS.md`, `docs/pribadi/USULAN.md` bagian 4 ("ditulis jujur") |

---

## Kalau bingung

| Pertanyaan | Jawaban |
|---|---|
| Jendela Claude mana? | Tahap 1–2: jendela di `P4\repoqa`. Mulai tahap 4: jendela di `P4`. |
| Claude baru tidak paham konteks? | Suruh baca `CLAUDE.md`, `docs/migrasi/KONTEKS.md`, `docs/ROADMAP.md`, `docs/pribadi/USULAN.md`. |
| Apa saja yang dijalankan? | `docs/ROADMAP.md` tabel 2. |
| Lab kehabisan memori GPU? | `lab.py run` sudah melepas model Ollama sebelum tahap kompresi. Kalau tetap terjadi, kirim pesannya ke Claude. |
| Di mana hasil RepoQA final? | Repo `repoqa`, tag `repoqa-final`, folder `reports/`. |
| Boleh menghapus folder `repoqa` lama? | Jangan. Itu arsip hasil bab RepoQA. |
