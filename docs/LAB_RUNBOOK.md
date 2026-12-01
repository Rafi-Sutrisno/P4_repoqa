# Cara run di lab (versi sederhana)

Semua perintah diketik di **Git Bash**, dari folder repo. Satu-satunya pengecualian adalah langkah 0.3, yang memakai PowerShell. Jika terputus di tengah jalan, **jalankan ulang perintah yang sama**: yang sudah selesai dilewati, yang belum dilanjutkan, dan tidak ada yang ditimpa.

---

## 0. Persiapan (sekali saja)

**0.1 Python dan paket.** ±30 menit, termasuk membangun 600 tugas; perintah terakhir harus mencetak `600`.
```bash
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements-ctx.txt
.venv/Scripts/python.exe -c "from repoqa_ctx.tasks import load_dataset, build_tasks; print(len(build_tasks(load_dataset())))"
```

**0.2 Venv kompresi** (untuk baseline yang butuh GPU: UniXcoder, LongCodeZip, LLMLingua). Ganti `cu124` sesuai versi CUDA di `nvidia-smi`; perintah terakhir harus mencetak `True`.
```bash
PYTHON_BIN=python TORCH_INDEX=cu124 bash scripts/setup_compress.sh
.venv-compress/Scripts/python.exe -c "import torch; print(torch.cuda.is_available())"
```

**0.3 Ollama dan model.** Di **PowerShell**, lalu keluar dari Ollama lewat ikon tray dan buka lagi:
```powershell
setx OLLAMA_NUM_PARALLEL 1
setx OLLAMA_MAX_LOADED_MODELS 1
setx OLLAMA_KEEP_ALIVE 30m
ollama pull qwen2.5-coder:7b-instruct
ollama pull deepseek-coder:6.7b-instruct
```

Matikan mode sleep/hibernate di komputer lab supaya run panjang tidak terputus.

---

## 1. Preliminary: BUKAN hasil tesis

Bagian ini hanya untuk tiga hal: (a) memastikan setup benar, (b) memperkirakan lama run utama, dan (c) menangkap error sebelum run panjang. Hasilnya tidak masuk laporan; semuanya ditaruh di `results/preliminary`.

**1.1 Cek Ollama** (±5 menit).
```bash
.venv/Scripts/python.exe scripts/lab_check.py
```
Lanjut hanya jika ketiga hal ini benar:

- tidak ada baris `[missing]`;
- `num_ctx takes effect: True`;
- untuk Qwen: `in VRAM ... (100%)`.

Untuk DeepSeek, angka di bawah 100% boleh (sebagian model ada di CPU, jadi lebih lambat). Jika salah satu syarat gagal, berhenti dan kirim keluarannya ke laptop.

**1.2 Ukur waktu** (5 tugas; ±30–60 menit).
```bash
P=results/preliminary
.venv/Scripts/python.exe -m repoqa_ctx.run --strategy full --model qwen2.5-coder:7b-instruct --limit 5 --result-dir $P
.venv/Scripts/python.exe -m repoqa_ctx.run --strategy rag_fn_bm25_plus --budget 2048 --model qwen2.5-coder:7b-instruct --limit 5 --result-dir $P
.venv/Scripts/python.exe -m repoqa_ctx.run --strategy full --model deepseek-coder:6.7b-instruct --limit 5 --result-dir $P
.venv/Scripts/python.exe -m repoqa_ctx.summarize $P
```
Kolom `latency_s` adalah detik per tugas. Kirim tabel ini ke laptop untuk dihitungkan perkiraan total jam run utama.

**1.3 Uji semua konfigurasi pada 30 tugas** (beberapa jam).
```bash
RESULT_DIR=results/preliminary bash scripts/run_all.sh 1
```
Di akhir, skrip mencetak daftar run yang gagal (juga ada di `results/preliminary/run_all_failures.log`). Jika ada yang gagal, kirim daftarnya ke laptop, perbaiki, lalu jalankan ulang perintah yang sama.

---

## 2. Run utama (hasil tesis)

### Yang dijalankan

Model: **Qwen2.5-Coder-7B** (utama) dan **DeepSeek-Coder-6.7B** (pembanding, hanya kelompok Inti). Anggaran konteks B = 2.048 token, kecuali disebut lain.

| Kelompok | Tugas | Baseline | Usulan |
|---|---|---|---|
| **1. Inti, Qwen** | 600 | `full`, `no_context`, `rag_fn_bm25`, `rag_fn_bm25_plus`, `rag_fn_unixcoder`, `longcodezip` (1.5B) | `struct_bm25` (S1), `index_select` (S2), `cascade` (S3) |
| **2. Tambahan, Qwen** | 120 | `rag_sw_bm25` (256, 512), `rag_sw_unixcoder`, `rag_paper_unixcoder` (versi paper), `llmlingua`, `llmlingua2` (2 varian), `longllmlingua`, `longcodezip` (0.5B), `random_line`, `random_token` | `struct_bm25` (bobot setara, skeleton), S2 dengan doc, X1-sum, S4 (3 varian), S5 (2 varian), S6, S7, dan **S8 pointer (jalur terpisah, "dibantu alat")** |
| **3. Anggaran lain, Qwen** | 120 | baseline kelompok 1, pada B = 1.024 dan 4.096 | usulan kelompok 1, pada B = 1.024 dan 4.096 |
| **4. Inti, DeepSeek** | 600 | sama dengan kelompok 1 | sama dengan kelompok 1 |

### Perintah (jalankan berurutan)

```bash
TIERS=A bash scripts/run_all.sh 2     # kelompok 1: Inti, Qwen
TIERS=B bash scripts/run_all.sh 2     # kelompok 2: Tambahan, Qwen
TIERS=C bash scripts/run_all.sh 2     # kelompok 3: Anggaran lain, Qwen
TIERS=D bash scripts/run_all.sh 2     # kelompok 4: Inti, DeepSeek (paling lambat)
```

Kelompok 1 adalah yang paling penting. Jika waktu terbatas, selesaikan kelompok 1 dulu dan kirim laporannya (langkah 3) sebelum lanjut.

---

## 3. Laporan dan kirim balik

```bash
bash scripts/make_report.sh
D=reports/$(date +%Y-%m-%d)_lab
cp "$(ls -t results/lab_check/*.json | head -1)" $D/lab_check.json
git add $D
git commit -m "reports: lab results $(date +%Y-%m-%d)"
git push
```

Yang di-commit hanya folder `reports/<tanggal>_lab/`. Folder `results/` (hasil mentah) tetap di komputer lab.

---

## Kalau ada masalah

| Gejala | Tindakan |
|---|---|
| Run terputus (listrik mati, jendela tertutup) | Jalankan ulang perintah yang sama. |
| `!!! FAILED ...` di akhir run | Kirim daftar kegagalan ke laptop, lalu jalankan ulang perintah yang sama setelah diperbaiki. |
| `CUDA out of memory` saat tahap kompresi | Jalankan `ollama stop qwen2.5-coder:7b-instruct`, lalu ulangi perintahnya. |
| `num_ctx takes effect: False` di 1.1 | Jangan lanjut. Perbarui Ollama, lalu ulangi 1.1. |
| `... not found` dari Ollama | `ollama pull <nama model>`. |
| Lainnya | Kirim pesan error lengkapnya ke laptop. |
