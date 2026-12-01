# Runbook komputer lab (RTX 3060 12 GB)

Langkah persis untuk menjalankan semua eksperimen di lab. Semua perintah memakai skrip yang ada di repo: `scripts/lab_check.py`, `scripts/setup_compress.sh`, `scripts/run_all.sh`, `scripts/make_report.sh`, dan `python -m repoqa_ctx.run` / `repoqa_ctx.compress` / `repoqa_ctx.summarize`.

Contoh perintah memakai Linux. Untuk Windows:

- Jalankan skrip `.sh` di **Git Bash**.
- Ganti `.venv/bin/python` dengan `.venv/Scripts/python.exe`, dan `python3.11` dengan `py -3.11`.

Skrip `.sh` memilih Python dari venv secara otomatis di kedua OS.

## 1. Persiapan

### 1.1 Kode dan venv utama

```bash
git clone <remote-milikmu> repoqa      # BUKAN evalplus/repoqa (itu upstream)
cd repoqa
git checkout p4-phase5                 # atau main, jika sudah digabung
python3.11 -m venv .venv               # Python 3.11: tree-sitter belum ada untuk 3.13
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements-ctx.txt
```

Tugas RepoQA dibangun sekali (±10 menit) dan di-cache di `~/.cache/repoqa/`. Pembangunan ini terjadi otomatis pada run pertama, tetapi lebih rapi jika dikerjakan di depan:

```bash
.venv/bin/python -c "from repoqa_ctx.tasks import load_dataset, build_tasks; print(len(build_tasks(load_dataset())))"   # harus 600
```

### 1.2 Ollama dan model

```bash
ollama --version
ollama pull qwen2.5-coder:7b-instruct
ollama pull deepseek-coder:6.7b-instruct
```

Variabel lingkungan untuk **server** Ollama (bukan untuk shell yang menjalankan skrip):

| Variabel | Nilai | Alasan |
|---|---|---|
| `OLLAMA_NUM_PARALLEL` | `1` | Satu permintaan sekaligus. Slot paralel menggandakan KV cache 24K di VRAM. |
| `OLLAMA_MAX_LOADED_MODELS` | `1` | Qwen dan DeepSeek tidak dimuat bersamaan. |
| `OLLAMA_KEEP_ALIVE` | `30m` | Model tidak dibongkar di antara run yang berurutan. |
| `OLLAMA_CONTEXT_LENGTH` | `24576` | Pengaman saja. Runner kita sudah mengirim `num_ctx` per permintaan dari `repoqa_ctx/models.json` (24.576 untuk kedua model). Variabel ini hanya berlaku untuk klien yang tidak mengirim `num_ctx`, dan tidak semua versi Ollama mengenalnya. |

Cara mengatur:

- **Linux (systemd).** Jalankan `sudo systemctl edit ollama`, tambahkan blok berikut, lalu `sudo systemctl restart ollama`:
  ```
  [Service]
  Environment="OLLAMA_NUM_PARALLEL=1" "OLLAMA_MAX_LOADED_MODELS=1" "OLLAMA_KEEP_ALIVE=30m" "OLLAMA_CONTEXT_LENGTH=24576"
  ```
- **Windows.** Jalankan `setx OLLAMA_NUM_PARALLEL 1` (dan seterusnya untuk variabel lain), keluar dari Ollama lewat tray, lalu buka lagi.

`num_ctx` per model diatur di `repoqa_ctx/models.json`. Jika nilainya perlu diubah, misalnya untuk DeepSeek, **ubah sebelum putaran 1 dan commit perubahannya**. `num_ctx` termasuk identitas run, jadi mengubahnya di tengah jalan memulai folder run baru dari nol.

### 1.3 Tahap kompresi (venv kedua)

```bash
nvidia-smi                              # lihat versi CUDA driver
TORCH_INDEX=cu124 bash scripts/setup_compress.sh     # cu121 / cu124 / cu126 sesuai driver
.venv-compress/bin/python -c "import torch; print(torch.__version__, torch.cuda.is_available())"   # harus True
```

`setup_compress.sh` membuat `.venv-compress` (transformers 4.44.2, llmlingua 0.2.2) dan meng-clone LongCodeZip @ `617a30b` ke `third_party/`. **`.venv` utama tidak boleh dipasangi torch.**

Model yang diunduh otomatis saat pertama dipakai (cache Hugging Face, sekitar 7 GB):

- tokenizer CodeLlama (±2 MB);
- `microsoft/unixcoder-base` (±0,5 GB);
- Qwen2.5-Coder 0.5B (±1 GB) dan 1.5B (±3 GB);
- `microsoft/llmlingua-2-xlm-roberta-large-meetingbank` (±2,2 GB).

## 2. Cek awal

```bash
.venv/bin/python scripts/lab_check.py
```

Untuk setiap model, skrip mengirim empat panggilan: `short`, `long` (prompt `full` asli ±16,6K token CodeLlama), `long_repeat`, dan `long_small_ctx` (`num_ctx` = 2048). Salinan JSON hasilnya ada di `results/lab_check/<waktu>.json`.

| Keluaran | Artinya | Tindakan |
|---|---|---|
| `Ollama <versi> at <url>` | versi server | Catat. |
| `[missing] <model> -> run: ollama pull <model>` | model belum ada | **Berhenti**, jalankan `ollama pull`, ulangi cek. |
| baris `short / long / long_repeat / long_small_ctx` | `ours` = token CodeLlama kita; `prompt_eval_count` = token yang dievaluasi Ollama; `latency` = detik | Latensi `long` adalah perkiraan pertama waktu per tugas `full`. |
| `num_ctx takes effect: True` | `long_small_ctx` terpotong ≤ 2048 dan `long` tidak | Wajib `True`. Jika **`False`, berhenti**: Ollama mengabaikan `num_ctx`, konteks akan terpotong, dan hasilnya tidak sah. Perbarui Ollama atau atur `OLLAMA_CONTEXT_LENGTH`, lalu ulangi. |
| `prompt_eval_count / our count (long prompt)` | rasio tokenizer model terhadap CodeLlama, termasuk template chat | Wajar sekitar 0,7–1,0. Jika `prompt_eval_count` untuk `long` hanya ±2048/4096/8192, atau rasionya < 0,6, **berhenti**: prompt terpotong. |
| `repeat of same prompt: A -> B (lower means prompt caching)` | Ollama memakai ulang cache prefix | Hanya informasi (DECISIONS L2). Hitungan token kita sendiri tetap angka utama (D4). |
| `fits trained context: True/False` | apakah prompt panjang + 1024 token keluaran muat di konteks latih | Qwen harus `True`. DeepSeek kemungkinan `False` (konteks latih 16K, DECISIONS L5). Ini sudah diketahui; lanjut, tetapi catat. |
| `loaded size X GiB, in VRAM Y GiB (Z%)` | porsi model di GPU dengan `num_ctx` 24K | Qwen harus **100%**. Jika kurang, lihat §6 (VRAM) sebelum lanjut. DeepSeek < 100% diterima (offload ke CPU, P11), tetapi lambat. |

Berhenti jika ada model yang hilang, `num_ctx takes effect: False`, prompt `long` terpotong, atau Qwen tidak 100% di VRAM.

## 3. Uji 5 tugas dan perkiraan waktu

Run uji ditaruh di `results/timing/` agar tidak tercampur dengan `results/ctx/`. `--limit 5` mengambil satu tugas pertama dari lima bahasa.

```bash
Q=qwen2.5-coder:7b-instruct; D=deepseek-coder:6.7b-instruct; T=results/timing
.venv/bin/python -m repoqa_ctx.run --strategy full             --model $Q --limit 5 --result-dir $T
.venv/bin/python -m repoqa_ctx.run --strategy rag_fn_bm25_plus --budget 2048 --model $Q --limit 5 --result-dir $T
.venv/bin/python -m repoqa_ctx.run --strategy cascade          --budget 2048 --model $Q --limit 5 --result-dir $T
.venv/bin/python -m repoqa_ctx.run --strategy full             --model $D --limit 5 --result-dir $T
.venv-compress/bin/python -m repoqa_ctx.compress --strategy longcodezip --budget 2048 --limit 5 \
    --strategy-args '{"compressor_model": "Qwen/Qwen2.5-Coder-1.5B-Instruct"}'
.venv-compress/bin/python -m repoqa_ctx.compress --strategy llmlingua --budget 2048 --limit 5
.venv/bin/python -m repoqa_ctx.summarize $T
```

- Ambil `latency_s` dari ringkasan (detik per tugas, termasuk semua panggilan LLM):
  - `t_full_Q` dan `t_full_D` dari baris `full`;
  - `t_2k` dari `rag_fn_bm25_plus`;
  - `t_sel = latency(cascade) − t_2k` (biaya satu panggilan `select`).
- Tahap compress mencetak detik per tugas (`[k/5] <bahasa> <detik>s`), yaitu `c_lcz` dan `c_lingua`. Hasilnya tersimpan di `results/compress_cache/` dan akan dipakai ulang oleh run sungguhan.

Jumlah tugas-run putaran 2 (dari `run_all.sh`; tingkat D memakai ulang cache kompresi tingkat A):

| Tingkat | Panggilan jawaban | Panggilan tambahan | Tugas kompresi |
|---|---|---|---|
| A (Qwen, 600) | 600 `full` + 600 `no_context` + 4.200 dengan B = 2K | 1.200 `select` | 600 UniXcoder + 600 LongCodeZip 1.5B |
| B (Qwen, 120) | 2.640 dengan B ≈ 2K | ±840 (select, confidence, hyde, verify) + 120 select S8 + hingga ±7.500 `index_build` (X1-sum, prompt pendek) | 840 (UniXcoder sw/paper, LLMLingua ×4, LongCodeZip 0.5B) |
| C (Qwen, 120) | 1.680 dengan B 1K/4K | 480 `select` | 480 (UniXcoder + LongCodeZip 1.5B) |
| D (DeepSeek, 600) | 600 `full` + 600 `no_context` + 4.200 dengan B = 2K | 1.200 `select` | 0 (dipakai ulang dari A) |

Perkiraan jam (bulatkan ke atas, tambah ±20% untuk muat model dan perbaikan):

```
A ≈ (600·t_full_Q + 4800·t_2k + 1200·t_sel + 600·c_lcz) / 3600
B ≈ (2640·t_2k + 960·t_sel + 7500·t_sel/3 + 480·c_lingua) / 3600     (index_build ≈ 1/3 select, kasar)
C ≈ (1680·t_2k + 480·t_sel + 240·c_lcz) / 3600
D ≈ (600·t_full_D + 4800·t_2k_D + 1200·t_sel_D) / 3600             (t_2k_D: ulangi uji 2K dengan $D jika perlu)
```

Putaran 1 kira-kira 1/20 dari putaran 2 untuk A/D dan 1/4 untuk B/C. Jika totalnya tidak masuk akal (misalnya D lebih dari beberapa hari karena offload), putuskan dulu sebelum putaran 2. Lihat §6.

## 4. Putaran 1 dan putaran 2

Jalankan di dalam `tmux` atau `screen` supaya proses tidak mati saat koneksi putus:

```bash
tmux new -s repoqa
```

### 4.1 Putaran 1 (cepat, `--limit 30` = 5 tugas per bahasa, semua konfigurasi)

```bash
bash scripts/run_all.sh 1 2>&1 | tee -a results/run_all_round1.log
```

Run yang gagal **tidak** menghentikan skrip. Kegagalan dicetak sebagai `!!! FAILED ...`, ditambahkan ke `results/ctx/run_all_failures.log`, lalu skrip lanjut. Jika tahap kompresi gagal, run strategi itu dilewati. Di akhir skrip mencetak `=== N failed run(s)` dan keluar dengan kode 1, atau `=== all runs finished without errors`.

Setelah selesai:

1. Perbaiki penyebab kegagalan (§6), lalu jalankan ulang perintah yang sama. Run yang sudah selesai dilewati (`Already complete, skipping`), sedangkan yang gagal atau belum selesai dilanjutkan.
2. Cek kewajaran dengan `.venv/bin/python -m repoqa_ctx.summarize results/ctx`:
   - `full` harus punya `pass@1` yang masuk akal (bukan 0%) dan retensi 100%;
   - `no_context` ±0%;
   - `ctx_tokens` tidak pernah melebihi B.

### 4.2 Putaran 2 (per tingkat)

```bash
TIERS=A bash scripts/run_all.sh 2 2>&1 | tee -a results/run_all_round2_A.log   # Qwen, 600 tugas, B=2K
TIERS=B bash scripts/run_all.sh 2 2>&1 | tee -a results/run_all_round2_B.log   # Qwen, 120 tugas, + S8 "dibantu alat"
TIERS=C bash scripts/run_all.sh 2 2>&1 | tee -a results/run_all_round2_C.log   # Qwen, 120 tugas, B=1K dan 4K
TIERS=D bash scripts/run_all.sh 2 2>&1 | tee -a results/run_all_round2_D.log   # DeepSeek, 600 tugas, tingkat A
```

Tanpa `TIERS`, `bash scripts/run_all.sh 2` menjalankan A → B → C → D berurutan.

Variabel opsional:

- `RESULT_DIR` (default `results/ctx`);
- `OLLAMA_URL` (default `http://localhost:11434`);
- `COMPRESS_DEVICE` (`auto` | `cuda` | `cpu`).

### 4.3 Melanjutkan jika terputus

- **Jalankan ulang perintah yang sama persis.** Setiap run memakai `--resume auto`: folder yang belum selesai dilanjutkan dari tugas berikutnya, yang sudah selesai dilewati, dan tidak ada yang ditimpa. Baris yang terpotong di tengah tulis dilewati, dan penulisan berikutnya mulai di baris baru.
- Cache kompresi (`results/compress_cache/`) dan cache ringkasan X1-sum (`results/summary_cache/`) disimpan per tugas atau per unit, jadi pekerjaan yang sudah selesai tidak diulang.
- Untuk melanjutkan satu run tertentu secara manual: `.venv/bin/python -m repoqa_ctx.run --resume results/ctx/<folder>`.
- **Jangan** mengubah `repoqa_ctx/models.json`, argumen strategi, atau bobot di tengah putaran. Identitas run akan berubah dan folder baru dimulai dari nol.
- **Jangan** menghapus atau memindahkan folder di `results/ctx/` selama skrip berjalan.

## 5. Laporan dan apa yang di-push

```bash
bash scripts/make_report.sh
```

Hasilnya ada di `reports/<YYYY-MM-DD>_lab/`:

- `summary.md` / `summary.csv`: split **test** (laporan utama);
- `summary_all.md` / `summary_all.csv`: 600 tugas (pembanding paper).

Kolom `pass@1` = `ignore_comments=True` (angka utama), `pass@1_raw` = `False`. CSV menyimpan semua ambang 0,0–1,0.

Lampirkan juga dua berkas kecil:

```bash
D=reports/$(date +%Y-%m-%d)_lab
cp "$(ls -t results/lab_check/*.json | head -1)" $D/lab_check.json
[ -f results/ctx/run_all_failures.log ] && cp results/ctx/run_all_failures.log $D/
git add $D
git commit -m "reports: lab results $(date +%Y-%m-%d)"
git push <remote-milikmu> <branch>
```

- **Di-commit:** hanya `reports/<tanggal>_lab/`, ditambah `repoqa_ctx/models.json` jika memang diubah (beserta alasannya di pesan commit).
- **Jangan di-commit:** `results/` (semua hasil mentah, log, dan cache), `.venv*/`, `third_party/`, dan cache Hugging Face/dataset. Semuanya sudah diabaikan oleh `.gitignore`; periksa dengan `git status` sebelum commit.

## 6. Masalah yang mungkin muncul

| Gejala | Cek | Cara mengatasi |
|---|---|---|
| **VRAM penuh**: `lab_check` menunjukkan Qwen < 100% di VRAM, atau tahap compress gagal dengan `CUDA out of memory` | `nvidia-smi`, `ollama ps` | (1) Tutup proses GPU lain. (2) Pastikan `OLLAMA_NUM_PARALLEL=1` dan `OLLAMA_MAX_LOADED_MODELS=1`. (3) Sebelum tahap compress yang berat, bongkar model generator dengan `ollama stop qwen2.5-coder:7b-instruct`; model dimuat lagi otomatis pada panggilan berikutnya. (4) Untuk satu strategi saja, `COMPRESS_DEVICE=cpu` (lambat, hasil sama). (5) Opsi terakhir, `OLLAMA_FLASH_ATTENTION=1` + `OLLAMA_KV_CACHE_TYPE=q8_0` di server. Ini **mengubah setelan eksperimen**, jadi catat di DECISIONS dan pakai untuk semua run. |
| **Ollama memotong konteks**: `num_ctx takes effect: False`, atau di `calls.jsonl` `prompt_eval_count` jauh di bawah `prompt_tokens` untuk prompt panjang, atau `full` jauh di bawah ±86% (Qwen) | `lab_check.py`; perintah di bawah tabel ini | Perbarui Ollama, atur `OLLAMA_CONTEXT_LENGTH`, ulangi `lab_check`. Run yang terlanjur terpotong tidak sah: setelah skrip berhenti, **pindahkan** foldernya ke `results/invalid/` (jangan dihapus), lalu jalankan ulang. |
| **Timeout**: `Ollama request failed (...); retrying` lalu run gagal | `run_all_failures.log` | Klien menunggu 900 detik per permintaan dan mencoba ulang 3× (jeda 5/10/15 detik). Jalankan ulang skrip; run dilanjutkan. Jika DeepSeek dengan offload terus melewati 900 detik, laporkan ke laptop: batas timeout saat ini ditanam di kode (`repoqa_ctx/llm.py`). |
| `RuntimeError: no compressed context for task ...` | tahap compress strategi itu gagal sebelumnya | Lihat kegagalan `compress:` di daftar, perbaiki, jalankan ulang skrip. |
| `cached context ... exceeds the budget` | tidak seharusnya terjadi | Jangan diakali; laporkan beserta nama strateginya. |
| `Ollama /api/chat -> 404 ... not found` | `ollama list` | `ollama pull <model>`. |
| Unduhan Hugging Face gagal atau dibatasi | | `export HF_TOKEN=...`, lalu ulangi. Model yang sudah terunduh tidak diunduh lagi. |
| Dataset RepoQA gagal diunduh (GitHub) | `~/.cache/repoqa/repoqa-2024-06-23.json` | Salin berkas itu dari mesin lain ke lokasi yang sama, atau `export REPOQA_DATA_OVERRIDE_PATH=/path/ke/repoqa-2024-06-23.json`. |
| DeepSeek sangat lambat (offload) | `ollama ps`, latensi `full` dari §3 | Sudah diterima (P11). Tingkat D sengaja dijalankan paling akhir; putuskan apakah D tetap 600 tugas berdasarkan perkiraan §3. |
| `Already complete, skipping: ...` | | Normal saat menjalankan ulang. |

Perintah untuk mengecek pemotongan konteks pada run yang sedang atau sudah berjalan:

```bash
.venv/bin/python - <<'EOF'
import glob, json
for path in sorted(glob.glob("results/ctx/*/calls.jsonl")):
    rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    long = [r for r in rows if r.get("ok") and r["prompt_tokens"] > 8000 and r.get("prompt_eval_count")]
    if long:
        low = min(r["prompt_eval_count"] / r["prompt_tokens"] for r in long)
        print(f"{low:.2f}  {path}" + ("   <-- periksa (cache prefix juga bisa menurunkan angka ini)" if low < 0.5 else ""))
EOF
```
