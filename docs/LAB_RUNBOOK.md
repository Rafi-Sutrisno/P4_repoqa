# Urutan kerja di lab

Hanya ada **satu file pengaturan**, `lab.toml`, dan **satu perintah**, `python lab.py ...`. Semua diketik di PowerShell, dari folder repo.

| Perintah | Gunanya |
|---|---|
| `python lab.py setup` | Memasang semuanya (sekali saja) |
| `python lab.py check` | Mengecek Ollama sudah benar |
| `python lab.py plan` | Melihat apa yang akan dijalankan, tanpa menjalankan apa pun |
| `python lab.py run` | Menjalankan semua yang dinyalakan di `lab.toml` |
| `python lab.py report` | Membuat tabel hasil |

Jika `run` terputus (listrik mati, jendela tertutup, Ctrl+C), **jalankan ulang `python lab.py run`**. Yang sudah selesai dilewati, yang belum dilanjutkan, dan tidak ada yang ditimpa.

---

## Langkah 1: Setup (sekali saja)

```powershell
git pull
python lab.py setup
```

Lalu keluar dari Ollama lewat ikon tray dan buka lagi.

## Langkah 2: Cek

```powershell
python lab.py check
```

Lanjut jika untuk Qwen tertulis `num_ctx takes effect: True`, `(100%)` di VRAM, dan **tidak ada baris `STOP`**.

## Langkah 3: Preliminary (bukan hasil tesis)

Tujuannya hanya memastikan semua strategi jalan, dengan 30 tugas per konfigurasi (±5 jam). Hasilnya disimpan terpisah di `results/preliminary`.

1. Di `lab.toml`, pastikan `preliminary = true`. Ini sudah default.
2. Jalankan:
   ```powershell
   python lab.py plan
   python lab.py run
   python lab.py report
   ```
3. Kirim ke laptop tabel dari `report`, beserta daftar `failed` jika ada.

## Langkah 4: Run utama (hasil tesis)

1. Di `lab.toml`, ubah `preliminary = false`.
2. Jalankan:
   ```powershell
   python lab.py plan
   python lab.py run
   ```

Kelompok di `lab.toml` dijalankan berurutan: **inti** (wajib, ±15–16 jam), **tambahan** (±12 jam), lalu **anggaran_lain** (±5 jam). Untuk menjalankan sebagian saja, ubah `on = false` pada kelompok yang ingin dilewati.

## Langkah 5: Laporan dan kirim balik

```powershell
python lab.py report
```

Perintah ini membuat folder `reports/<tanggal>_lab/` dan mencetak tiga perintah `git` (`add`, `commit`, `push`). Jalankan ketiganya. Folder `results/` (hasil mentah) tetap di komputer lab.

---

## Mengubah pilihan

Semua pilihan diatur di `lab.toml`:

- **Model:** daftar `models`. DeepSeek sedang ditahan (prompt penuhnya terpotong di Ollama).
- **Strategi:** daftar `strategies` di tiap kelompok. Nama yang dikenal tercetak jika ada salah ketik.
- **Jumlah tugas:** `tasks`, yaitu `"all"` (600) atau sebuah angka.
- **Anggaran token:** `budgets`.

Setelah mengubah apa pun, jalankan `python lab.py plan` dulu untuk memastikan isinya sesuai.

## Kalau ada masalah

| Gejala | Tindakan |
|---|---|
| Ada daftar `failed` di akhir `run` | Kirim daftarnya ke laptop. Setelah diperbaiki, jalankan `python lab.py run` lagi. |
| `CUDA out of memory` | `ollama stop qwen2.5-coder:7b-instruct`, lalu `python lab.py run` lagi. |
| Error lain | Kirim pesan error lengkapnya ke laptop. |
