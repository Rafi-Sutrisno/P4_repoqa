# Panduan langkah demi langkah (untuk kamu)

Tujuan: menyelesaikan RepoQA, lalu pindah ke **satu repo baru di folder `P4/`** yang bisa
menampung banyak dataset. Ikuti urutannya. Detail teknis untuk Claude ada di
[KONTEKS.md](KONTEKS.md); kamu tidak perlu membacanya.

**Kenapa ada dua dokumen:** jendela Claude yang baru **tidak ingat** percakapan lama. Ia hanya tahu
isi file. Jadi semua rencana ditulis di [KONTEKS.md](KONTEKS.md), dan setiap jendela baru cukup
disuruh membacanya.

---

## Tahap 0. Selesaikan run RepoQA (lab)

Run utama sudah jalan: 41 dari 44 konfigurasi selesai. Tiga konfigurasi LongCodeZip gagal karena
bug di kode resmi LongCodeZip (DECISIONS V6). Perbaikannya sudah ada di laptop.

1. Di laptop, pastikan perbaikannya sudah di-push: `git push`.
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

## Tahap 1. Run selesai: buat laporan (lab, PowerShell, folder repo lama)

```powershell
python lab.py report
```

Perintah itu mencetak nama folder laporan, misalnya `reports/2026-12-05_lab`. Salin juga
`lab.toml` yang dipakai ke folder itu supaya pengaturannya tercatat, lalu kirim:

```powershell
Copy-Item lab.toml reports\2026-12-05_lab\lab.toml      # ganti tanggalnya
git add reports\2026-12-05_lab
git commit -m "reports: lab results (main run)"
git push
```

## Tahap 2. Analisis hasil RepoQA (laptop, jendela Claude yang **sekarang**)

Di laptop, VS Code di folder `P4\repoqa`, jalankan `git pull`, lalu kirim prompt ini ke Claude:

> Hasil run utama RepoQA sudah ada di `reports/<tanggal>_lab/`. Baca `docs/migrasi/KONTEKS.md`
> bagian 2 dulu. Lalu buat ringkasan hasil dalam bahasa Indonesia di
> `reports/<tanggal>_lab/RINGKASAN.md`: jawaban pertanyaan inti, tabel utama, perbandingan
> berpasangan, dan uji statistik. Setelah itu buat tag git `repoqa-final`. Jangan push.

Lalu push sendiri: `git push` dan `git push origin-mine repoqa-final`.

Sejak tag `repoqa-final`, repo `repoqa` **dibekukan**: jangan diubah lagi. Semua angka bab RepoQA
di tesis berasal dari tag itu.

## Tahap 3. Siapkan repo baru (kamu, ±5 menit)

1. Di GitHub, buat repo **kosong** (tanpa README), misalnya `P4_ctx`, private.
2. Di VS Code: **File → Open Folder →** `C:\Users\mrafi\S2\Thesis\Future\P4` (satu tingkat di atas
   `repoqa`).
3. Buka panel Claude **baru** di jendela itu.

## Tahap 4. Migrasi (laptop, jendela Claude **baru** di folder `P4`)

Kirim prompt ini:

> Baca `repoqa/docs/migrasi/KONTEKS.md` sampai habis. Itu konteks proyek dan rencana migrasi.
> Kerjakan migrasi langkah M1 sampai M5 sesuai dokumen itu, dengan commit kecil, tanpa push,
> dan tanpa mengubah apa pun di folder `repoqa/`. Berhenti setelah M5, lalu laporkan hasil tes
> kesetaraan dengan bahasa sederhana.

Setelah Claude melapor bahwa semua tes setara, sambungkan ke GitHub dan push sendiri:

```powershell
git remote add origin https://github.com/<akunmu>/P4_ctx.git
git push -u origin main
```

## Tahap 5. Cek repo baru di lab

Clone ke folder **baru**; folder repo lama tetap disimpan.

```powershell
git clone https://github.com/<akunmu>/P4_ctx.git
cd P4_ctx
python lab.py setup
python lab.py check
python lab.py plan
python lab.py run          # preliminary (lab.toml: preliminary = true)
python lab.py report
```

Kirim tabel hasilnya ke Claude di jendela `P4`. Prompt di repo baru sudah dijamin sama persis
dengan repo lama oleh tes di Tahap 4. Skor preliminary boleh berbeda paling banyak ±1 tugas,
karena GPU tidak selalu menghasilkan jawaban yang persis sama.

## Tahap 6. Tambah dataset, satu per satu (jendela Claude di `P4`)

Urutan yang disarankan ada di KONTEKS.md bagian 7. Untuk setiap dataset, kirim:

> Baca `CLAUDE.md` dan `docs/migrasi/KONTEKS.md` bagian 7. Mulai dataset `<nama>`: kerjakan
> langkah D1–D3 (cek data, catat di DECISIONS, buat adaptor dan tes). Jangan unduh data besar
> di laptop. Berhenti dan laporkan sebelum ada run di lab.

Lalu di lab: `git pull`, nyalakan grup dataset itu di `lab.toml` (mulai dengan
`preliminary = true`), lalu `python lab.py run`.

---

## Kalau bingung

| Pertanyaan | Jawaban |
|---|---|
| Jendela Claude mana yang dipakai? | Sampai Tahap 2: jendela di `P4\repoqa` (yang sekarang). Mulai Tahap 4: jendela di `P4`. |
| Claude baru tidak paham konteks? | Suruh baca `CLAUDE.md` dan `docs/migrasi/KONTEKS.md`. |
| Di mana hasil RepoQA final? | Repo `repoqa`, tag `repoqa-final`, folder `reports/`. |
| Boleh menghapus folder `repoqa` lama? | Jangan. Itu arsip hasil bab RepoQA. |
| Siapa yang push? | Selalu kamu. Claude hanya commit. |
