# Cara run di lab (versi sederhana, Windows PowerShell)

Semua perintah diketik di **PowerShell**, dari folder repo (misalnya `C:\Users\s2\QRef\P4-repoqa\P4_repoqa`). Bash tidak diperlukan.

Jika terputus di tengah jalan, **jalankan ulang perintah yang sama**: yang sudah selesai dilewati, yang belum dilanjutkan, dan tidak ada yang ditimpa. Matikan mode sleep/hibernate di komputer lab supaya run panjang tidak terputus.

---

## 0. Persiapan (sekali saja)

**0.1 Python dan paket.** ±30 menit; perintah terakhir harus mencetak `600`.
```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-ctx.txt
$env:PYTHONIOENCODING = "utf-8"
.venv\Scripts\python.exe -c "from repoqa_ctx.tasks import load_dataset, build_tasks; print(len(build_tasks(load_dataset())))"
```

**0.2 Venv kompresi** (untuk baseline yang butuh GPU). Ganti `cu124` dengan `cu121` jika `nvidia-smi` menunjukkan CUDA 12.1–12.3. Perintah terakhir harus diakhiri `True`.
```powershell
python -m venv .venv-compress
.venv-compress\Scripts\python.exe -m pip install --upgrade pip
.venv-compress\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cu124
.venv-compress\Scripts\python.exe -m pip install -r requirements-compress.txt
git clone https://github.com/YerbaPage/LongCodeZip.git third_party/LongCodeZip
git -C third_party/LongCodeZip checkout 617a30b
.venv-compress\Scripts\python.exe -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```

**0.3 Ollama dan model.** Setelah perintah `setx`, keluar dari Ollama lewat ikon tray, lalu buka lagi.
```powershell
setx OLLAMA_NUM_PARALLEL 1
setx OLLAMA_MAX_LOADED_MODELS 1
setx OLLAMA_KEEP_ALIVE 30m
ollama pull qwen2.5-coder:7b-instruct
ollama pull deepseek-coder:6.7b-instruct
```

---

## 1. Preliminary: BUKAN hasil tesis

Bagian ini hanya untuk tiga hal: (a) memastikan setup benar, (b) memperkirakan lama run utama, dan (c) menangkap error sebelum run panjang. Hasilnya tidak masuk laporan; semuanya ditaruh di `results/preliminary`.

**1.1 Cek Ollama** (±5 menit).
```powershell
.venv\Scripts\python.exe scripts/lab_check.py
```
Lanjut hanya jika untuk **Qwen** ketiga hal ini benar:

- tidak ada baris `[missing]`;
- `num_ctx takes effect: True`;
- `in VRAM ... (100%)`.

Selain itu, **tidak boleh ada baris `STOP`**. Jika ada, kirim keluarannya ke laptop.

> Status 2026-12-01: Qwen lolos. DeepSeek memotong prompt `full` (konteks latihnya 16K), jadi **DeepSeek ditahan** sampai ada keputusan. Untuk sementara, semua perintah di bawah memakai `TIERS = "A B C"`, tanpa DeepSeek.

**1.2 Ukur waktu** (5 tugas; sudah dijalankan pada 2026-12-01: `full` 13,3 detik/tugas, 2K 8,3 detik/tugas).
```powershell
.venv\Scripts\python.exe -m repoqa_ctx.run --strategy full --model qwen2.5-coder:7b-instruct --limit 5 --result-dir results/preliminary
.venv\Scripts\python.exe -m repoqa_ctx.run --strategy rag_fn_bm25_plus --budget 2048 --model qwen2.5-coder:7b-instruct --limit 5 --result-dir results/preliminary
.venv\Scripts\python.exe -m repoqa_ctx.summarize results/preliminary
```

**1.3 Uji semua konfigurasi pada 30 tugas** (±5 jam).
```powershell
$env:RESULT_DIR = "results/preliminary"
$env:TIERS = "A B C"
powershell -ExecutionPolicy Bypass -File scripts\run_all.ps1 1
```
Di akhir, skrip mencetak daftar run yang gagal, kalau ada (juga di `results\preliminary\run_all_failures.log`). Kirim daftar itu dan hasil `.venv\Scripts\python.exe -m repoqa_ctx.summarize results/preliminary` ke laptop.

---

## 2. Run utama (hasil tesis)

### Yang dijalankan

Model utama: **Qwen2.5-Coder-7B**. Anggaran konteks B = 2.048 token, kecuali disebut lain.

| Kelompok | Tugas | Baseline | Usulan |
|---|---|---|---|
| **1. Inti** (`A`) | 600 | `full`, `no_context`, `rag_fn_bm25`, `rag_fn_bm25_plus`, `rag_fn_unixcoder`, `longcodezip` (1.5B) | `struct_bm25` (S1), `index_select` (S2), `cascade` (S3) |
| **2. Tambahan** (`B`) | 120 | `rag_sw_bm25` (256, 512), `rag_sw_unixcoder`, `rag_paper_unixcoder` (versi paper), `llmlingua`, `llmlingua2` (2 varian), `longllmlingua`, `longcodezip` (0.5B), `random_line`, `random_token` | `struct_bm25` (bobot setara, skeleton), S2 dengan doc, X1-sum, S4 (3 varian), S5 (2 varian), S6, S7, dan **S8 pointer (jalur terpisah, "dibantu alat")** |
| **3. Anggaran lain** (`C`) | 120 | baseline kelompok 1, pada B = 1.024 dan 4.096 | usulan kelompok 1, pada B = 1.024 dan 4.096 |
| **4. Inti, DeepSeek** (`D`) | 600 | sama dengan kelompok 1 | sama dengan kelompok 1 |

Kelompok 4 **ditahan** (lihat 1.1).

### Perintah (berurutan; kelompok 1 adalah yang wajib)

Buka PowerShell **baru** untuk run utama, supaya `RESULT_DIR` dari preliminary tidak terbawa.

```powershell
$env:TIERS = "A"; powershell -ExecutionPolicy Bypass -File scripts\run_all.ps1 2    # kelompok 1, ±15–16 jam
$env:TIERS = "B"; powershell -ExecutionPolicy Bypass -File scripts\run_all.ps1 2    # kelompok 2, ±12 jam
$env:TIERS = "C"; powershell -ExecutionPolicy Bypass -File scripts\run_all.ps1 2    # kelompok 3, ±5 jam
```

Jika waktu terbatas, selesaikan kelompok 1 dulu dan kirim laporannya (langkah 3) sebelum lanjut.

---

## 3. Laporan dan kirim balik

```powershell
powershell -ExecutionPolicy Bypass -File scripts\make_report.ps1
$D = "reports/$(Get-Date -Format 'yyyy-MM-dd')_lab"
Copy-Item (Get-ChildItem results\lab_check\*.json | Sort-Object LastWriteTime | Select-Object -Last 1).FullName "$D\lab_check.json"
git add $D
git commit -m "reports: lab results $(Get-Date -Format 'yyyy-MM-dd')"
git push
```

Yang di-commit hanya folder `reports/<tanggal>_lab/`. Folder `results/` (hasil mentah) tetap di komputer lab.

---

## Kalau ada masalah

| Gejala | Tindakan |
|---|---|
| Run terputus (listrik mati, jendela tertutup) | Jalankan ulang perintah yang sama, termasuk baris `$env:...`. |
| `!!! FAILED ...` di akhir run | Kirim daftar kegagalan ke laptop, lalu jalankan ulang perintah yang sama setelah diperbaiki. |
| `... cannot be loaded because running scripts is disabled` | Pastikan perintahnya diawali `powershell -ExecutionPolicy Bypass -File`. |
| `CUDA out of memory` saat tahap kompresi | `ollama stop qwen2.5-coder:7b-instruct`, lalu ulangi perintahnya. |
| `... not found` dari Ollama | `ollama pull <nama model>`. |
| Lainnya | Kirim pesan error lengkapnya ke laptop. |
