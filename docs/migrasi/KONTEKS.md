# Konteks proyek dan rencana migrasi (untuk Claude di jendela baru)

Dokumen ini ditulis untuk **sesi Claude baru** yang tidak membawa riwayat percakapan. Baca
seluruhnya sebelum bekerja. Panduan versi pengguna ada di [PANDUAN.md](PANDUAN.md).
Ditulis 2026-12-03 di repo `P4/repoqa` (fork RepoQA). Setelah migrasi, salinannya ada di
`P4/docs/migrasi/`.

---

## 1. Riset dalam satu halaman

- **Topik:** manajemen konteks LLM untuk kode panjang (tesis S2, proyek "P4"). Pengguna menulis
  dalam bahasa Indonesia dan ingin semuanya **sederhana**: satu file config, satu perintah.
- **Tugas pertama:** RepoQA Search Needle Function (SNF). Ada 600 tugas (6 bahasa × 10 repo ×
  10 jarum). Jendela kode 16K token (tokenizer CodeLlama) berisi satu fungsi jarum; model diberi
  deskripsi dan harus menulis ulang fungsi itu. Lulus jika BLEU ≥ 0,8 (pass@1).
- **Tujuan:** pass@1 sama atau lebih baik dari konteks penuh, dengan token jauh lebih sedikit.
- **Pertanyaan inti:** apakah seleksi fungsi yang melibatkan LLM mengalahkan seleksi murah tanpa
  LLM (BM25 terstruktur, S1) pada anggaran token yang sama?
- **Rencana lanjutan:** uji di dataset lain supaya klaim tidak terbatas pada pencarian dengan
  tumpang-tindih kata tinggi. Lihat `docs/GENERALISASI.md` dan `docs/EKSPLORASI_IDE.md`.
  **Rencana pasti (dataset, semua run S1–S20, baseline, hyperparameter, aturan novelty W1/W2):
  `docs/ROADMAP.md`.**
- **Perangkat:** laptop (Windows) hanya untuk kode dan tes tanpa LLM/GPU. Lab (Windows,
  PowerShell, tanpa bash; RTX 3060 12 GB, i7-12700K, RAM 32 GB, Ollama) untuk semua run. Model
  penjawab: `qwen2.5-coder:7b-instruct` (kuantisasi Ollama). DeepSeek-Coder 6.7B ditahan karena
  prompt penuhnya terpotong (konteks 16K).

## 2. Status per 2026-12-03

- **Run utama RepoQA sedang berjalan di lab**: 44 konfigurasi, sedang di nomor 19.
  - Grup `inti`: 600 tugas, anggaran 2K, berisi full, no_context, rag_fn_bm25, rag_fn_bm25_plus,
    rag_fn_unixcoder, longcodezip_1.5b, S1, S2, S3.
  - Grup `tambahan`: di lab diubah menjadi 600 tugas. `llmlingua` dilewati (DECISIONS V4/V5) dan
    `X1_sum` sepertinya dihapus.
  - Grup `anggaran_lain`: 120 tugas, anggaran 1K/4K.
  - `lab.toml` di lab berbeda dari yang di-commit; salinannya akan ikut di folder laporan.
- **Preliminary (30 tugas; bukan hasil tesis)**, pass@1 dengan `ignore_comments=True`:

  | Strategi | 1K | 2K | 4K | Lainnya |
  |---|---|---|---|---|
  | full | | | | 73,3 |
  | no_context | | | | 0 |
  | rag_fn_bm25_plus | 73,3 | 70,0 | 80,0 | |
  | S1 (bobot [3,1,1,3]) | 73,3 | 70,0 | 83,3 | |
  | S2 | 70 | 70 | 70 | |
  | S3 | 66,7–70 | | | |
  | LongCodeZip 1.5B | 63,3 | 66,7 | 83,3 | 0.5B di 2K: 73,3 |
  | rag_fn_unixcoder | 33–50 | | | |
  | LLMLingua-2, random | 0–7 | | | |
  | Lainnya (2K) | | | | S4_llm 70 (244 token); S5_s1 76,7; S8_pointer 60; X1_sum 70 tapi ±265 s/tugas |

- **Setelah run selesai:** laporan di `reports/<tanggal>_lab/`, ringkasan `RINGKASAN.md`, lalu
  tag `repoqa-final`. Sejak tag itu repo `repoqa` dibekukan.

## 3. Aturan (berlaku untuk semua dataset)

1. Jangan ubah kode asli pihak ketiga (RepoQA, LongCodeZip, dataset lain). Kode asli hanya dibaca.
2. Baseline `full` setiap dataset harus **identik** dengan evaluasi aslinya, dibuktikan dengan tes.
   Jangan ubah penilaian bawaan.
3. Strategi hanya menerima ID opak, bahasa, kode panjang, dan **kueri**, ditambah config run
   (budget, params, seed). Dilarang memakai info jawaban (nama, path, atau posisi target) atau
   pengetahuan cara benchmark dibuat. Info jawaban hanya boleh dipakai saat **evaluasi**.
4. Anggaran token memakai tokenizer CodeLlama (seperti RepoQA) untuk semua dataset. Semua
   panggilan LLM tambahan dihitung sebagai token.
5. Hyperparameter disetel hanya di split dev (seed tetap, di-commit), sebisa mungkin dengan metrik murah tanpa LLM (retensi/recall); angka utama dilaporkan di split test. Semua usulan dijalankan di seluruh tugas dan semuanya dilaporkan; usulan utama (novelty) dipilih pengguna setelah hasil keluar, dan pemilihan itu disebut terbuka (DECISIONS W1).
6. Jangan mengarang parameter paper. Kalau tidak yakin, tulis TODO di `docs/DECISIONS.md`.
7. Commit kecil dan sering. **Jangan push**; pengguna yang push. Jangan commit `results/`, cache
   dataset, atau PDF. Pesan commit **tanpa** baris `Co-Authored-By: Claude` atau atribusi Claude
   lain; commit harus tampil sebagai milik pengguna.
8. Laptop: tanpa run penuh, tanpa unduhan model atau data besar, tes ringan saja (≤ 12 tugas).
9. Komentar dan nama kode dalam bahasa Inggris; dokumen dalam bahasa Indonesia.
10. Kalau ragu, pilih opsi paling sederhana dan catat di DECISIONS.
11. Python 3.11 (tree-sitter tidak punya wheel untuk 3.13). Di lab: `python` = 3.11.9.

## 4. Repo lama (`P4/repoqa`): peta dan ketergantungan

- Remote: `origin` = evalplus/repoqa (asli); `origin-mine` = repo pengguna `P4_repoqa`.
  Branch kerja: `main`.
- Commit dasar RepoQA asli: **`ae876de`**. Folder `repoqa/` tidak berubah sejak commit itu;
  `scripts/` hanya ditambah `lab_check.py` dan `select_struct_weights.py`.
- Kode kita ada di `repoqa_ctx/`:
  - Umum: `bm25.py`, `codeparse.py`, `selection.py`, `tokens.py`, `llm.py`, `strategies/`,
    `compress_cache.py`, `summary_cache.py`, `compress/`.
  - Khusus RepoQA: `tasks.py`, `split.json`, bagian prompt dan skor di `run.py`, serta
    `summarize.py`.
  - Kontrol: `lab.py`, `models.json`.
- **Ketergantungan pada paket `repoqa`** (diimpor dari folder repo, tidak di-pip-install):

  | File | Impor | Sifat |
  |---|---|---|
  | `codeparse.py:20` | `COMMENT_PREFIX` | konstanta per bahasa; bisa disalin ke `ctx/` + tes kesamaan |
  | `compress/methods.py:16` | `INSTRUCTION` | khusus RepoQA, harus diberikan adaptor |
  | `llm.py:14` | `construct_message_list` | format pesan RepoQA, pindahkan ke adaptor |
  | `run.py:331`, `summarize.py:36` | `compute_score`, `THRESHOLDS` | penilai RepoQA, masuk adaptor |
  | `tasks.py:16-25` | `data`, `search_needle_function`, `utility` | pembangun tugas RepoQA, masuk adaptor |
  | `tests/test_full_identity.py:7` | `search_needle_function` | tes identitas, ikut adaptor |

- `StrategyInput` (`strategies/base.py`) memakai field `description`, yang dirujuk ±41 kali di
  `strategies/`.
- Data: dataset RepoQA dan cache tugas ada di `CACHE_DIR` milik `repoqa.data` (folder cache
  pengguna). Repo baru memakai lokasi yang sama, jadi tidak perlu unduh ulang.
- Dua venv: `.venv` (`requirements-ctx.txt`, tanpa torch) dan `.venv-compress`
  (`requirements-compress.txt`, transformers 4.44.2, llmlingua 0.2.2, torch CUDA).
  `third_party/LongCodeZip` @ `617a30b`.
- Tes `.venv`: 45 lulus, 1 dilewati. `test_compress_smoke.py` dijalankan di `.venv-compress`.
- Keputusan teknis lengkap ada di `docs/DECISIONS.md` (D, F, P, Q, R, V, ditambah TODO T1–T13).

## 5. Struktur target (`P4/` sebagai repo git baru)

```
P4/                        repo git baru (remote pengguna, misalnya P4_ctx)
├── CLAUDE.md              aturan bersama + peta + status dataset (draf di bagian 9)
├── lab.toml, lab.py       satu config dan satu perintah untuk semua dataset
├── models.json
├── ctx/                   METODE, tidak bergantung pada dataset mana pun
│   ├── bm25.py, codeparse.py, selection.py, tokens.py, llm.py
│   ├── strategies/        semua strategi (S1…S8, baseline, nanti SKB)
│   ├── compress/          tahap kompresi (.venv-compress)
│   ├── run.py             runner umum: tugas → strategi → prompt adaptor → LLM → jawaban
│   └── summarize.py       ringkasan umum; skor dari adaptor
├── benchmarks/
│   ├── base.py            antarmuka adaptor
│   ├── repoqa/            tasks.py, split.json, prompt, skor (memakai third_party/repoqa)
│   └── <dataset lain>/
├── tests/                 tests/ctx/ dan tests/benchmarks/<nama>/
├── scripts/               lab_check.py, select_struct_weights.py, …
├── third_party/           diabaikan git; clone asli, hanya dibaca
│   ├── repoqa/            evalplus/repoqa @ ae876de (pip install -e --no-deps)
│   └── LongCodeZip/       @ 617a30b
├── docs/                  salinan docs lama + migrasi/ + DECISIONS lanjutan
├── reports/<dataset>/     reports/repoqa/ = salinan laporan dari tag repoqa-final
└── repoqa/                REPO LAMA: diabaikan git root (.gitignore), jangan diubah
```

**Antarmuka adaptor (usulan, boleh disederhanakan):**

```python
# benchmarks/base.py
@dataclass(frozen=True)
class Task:
    uid: str            # opaque
    language: str
    code_context: str   # long code given to strategies
    query: str          # description / question / issue text / code prefix tail
    gold: dict          # used ONLY by score(), never passed to strategies

class Benchmark(Protocol):
    name: str
    def load_tasks(self, split: str, limit: int | None) -> list[Task]: ...
    def build_messages(self, task: Task, code_context: str) -> list[dict]: ...
    def score(self, run_dir: str) -> dict: ...      # official metric(s)
    instruction: str                                 # for compressors that need one
```

- `StrategyInput.description` diganti menjadi `query`. Adaptor RepoQA mengisi `query` dengan
  string deskripsi yang **persis sama**, sehingga prompt RepoQA tidak berubah satu byte pun.
- `ctx/` tidak boleh mengimpor `benchmarks/`; arah ketergantungan hanya
  `benchmarks → ctx` dan `ctx/run.py → antarmuka Benchmark`.

## 6. Langkah migrasi

Dikerjakan di laptop. Setiap langkah = satu atau beberapa commit kecil. Berhenti setelah M5.

| Langkah | Isi | Selesai jika |
|---|---|---|
| **M0** (prasyarat) | Tag `repoqa-final` ada di repo lama dan laporan run utama sudah di-commit | `git -C repoqa tag` berisi `repoqa-final` |
| **M1** | `git init` di `P4/`; `.gitignore` (abaikan `repoqa/`, `third_party/`, `results/`, `*.pdf`, `referensi/`, `.venv*`, `*.jsonl` kecuali `tests/fixtures/`); salin `docs/` lama, termasuk `migrasi/`; tulis `CLAUDE.md` root dari bagian 9 | `git status` bersih; folder `repoqa/` tidak ikut terlacak |
| **M2** | Clone `evalplus/repoqa` @ `ae876de` ke `third_party/repoqa`; buat `.venv` (Python 3.11) dan `.venv-compress`; `pip install -e third_party/repoqa --no-deps`; salin `requirements-*.txt` | `python -c "import repoqa.compute_score"` jalan dari root |
| **M3** | **Golden hash dari repo lama, sebelum memindah kode**: jalankan dry-run repo lama (venv lama, `--result-dir` di luar `repoqa/`) untuk 12 tugas × semua strategi non-kompresi, B=2048, FakeClient `select_first`; simpan sha256 setiap prompt per (strategi, uid) ke `tests/fixtures/repoqa_golden.json` | file golden ter-commit; folder `repoqa/` tidak berubah (`git -C repoqa status` bersih) |
| **M4** | Pindahkan kode sesuai bagian 5: `repoqa_ctx/*` umum → `ctx/`; bagian RepoQA → `benchmarks/repoqa/`; `description` → `query`; `COMMENT_PREFIX` disalin + tes kesamaan; `lab.py`/`lab.toml` dengan kunci `benchmark` per grup (default `repoqa`); `scripts/` dan `tests/` disesuaikan | semua tes lama lulus di struktur baru |
| **M5** | Tes kesetaraan: (a) `test_full_identity` lulus; (b) dry-run struktur baru menghasilkan hash yang **sama persis** dengan golden; (c) `python lab.py plan` di repo baru menghasilkan daftar run yang sama dengan repo lama untuk `lab.toml` yang sama | ketiganya lulus; laporkan ke pengguna |
| **M6** (lab, oleh pengguna) | Clone repo baru, `setup`, `check`, preliminary RepoQA, lalu jalankan `summarize` baru atas `results/` repo lama | prompt identik (sudah dijamin M5); skor dari `summarize` baru = laporan lama. Skor preliminary boleh berbeda ±1 tugas karena GPU tidak selalu deterministik |

Catatan M3: `results/` di repo lama diabaikan git, tetapi lebih aman menulis output dry-run ke
folder sementara di luar `repoqa/`.

## 7. Menambah dataset

Daftar dataset dan semua run yang direncanakan: `docs/ROADMAP.md`.

**Urutan yang disarankan** (alasan di `docs/EKSPLORASI_IDE.md` bagian 4):

| Urutan | Dataset | Kueri | Metrik | Kenapa |
|---|---|---|---|---|
| 1 | RepoBench-P | prefix kode lintas file | Edit Similarity / EM | kueri berupa kode; format sederhana |
| 2 | LongCodeU, contoh 8–32K | pertanyaan per aspek | TODO per tugas | aspek pemahaman, terutama relasi antar-unit; ACL 2025 |
| 3 | Long Code Arena: bug localization | teks issue buatan manusia | recall file@anggaran | kata tidak cocok; bisa dinilai tanpa model penjawab |

**Langkah per dataset:**

| Langkah | Isi | Di mana |
|---|---|---|
| D1 | Cek sumber resmi: format, lisensi, ukuran unduhan, distribusi panjang (token CodeLlama), metrik dan skrip penilai resmi. Catat di `docs/DECISIONS.md`. Data > ±200 MB tidak diunduh di laptop | laptop (baca) |
| D2 | Tetapkan: definisi `query`, template prompt asli, penilai asli, split dev/test (seed tetap, di-commit), dan subset yang muat di lab (≤ ±24K token supaya `full` tidak terpotong, atau dilaporkan per kelompok panjang) | laptop |
| D3 | Adaptor `benchmarks/<nama>/` + tes: `full` identik dengan evaluasi asli, plus pipeline FakeClient ≤ 12 tugas | laptop |
| D4 | Preliminary 30 tugas di lab (menangkap error); penyetelan hyperparameter hanya di dev | lab |
| D5 | Run utama, laporan di `reports/<nama>/` | lab |

Strategi yang dibawa ke dataset lain: S1, S1_skeleton, S2/S3, S5 (kueri bahasa alami), S7, dan
nanti SKB v2. Strategi khusus RepoQA (S6, S8, S4_llm) tidak dibawa. Lihat
`docs/GENERALISASI.md` bagian 4.

## 8. Keputusan terbuka (tanya pengguna bila perlu; usulan default dalam kurung)

1. `description` → `query` di antarmuka strategi (**ya**, bagian dari migrasi M4).
2. Daftar dataset dan urutan (**bagian 7**).
3. Embedding modern pertama (**CodeRankEmbed**, lalu Qwen3-Embedding-0.6B).
4. DeepSeek: tanpa `full`, ganti model ≥ 32K, atau tetap ditahan (**ditahan**).
5. Analisis tumpang-tindih kata RepoQA (**dikerjakan** setelah run utama, di repo lama sebelum tag,
   atau di repo baru).
6. Butir lama dari Fase 5: ambang S4/S6 disetel di dev, `drop_loser` S6, penyamaan bobot
   S2/S3 (**ditunda**, hanya relevan untuk RepoQA).

## 9. Draf `P4/CLAUDE.md`

```markdown
# Konteks proyek

Riset tesis S2 (P4): manajemen konteks LLM untuk kode panjang. Pertanyaan inti: apakah seleksi
konteks yang melibatkan LLM mengalahkan seleksi murah tanpa LLM pada anggaran token yang sama,
di beberapa aspek pemahaman kode? Rencana: docs/GENERALISASI.md, docs/EKSPLORASI_IDE.md.
Konteks lengkap dan riwayat: docs/migrasi/KONTEKS.md.

# Struktur

- ctx/: metode, tidak bergantung pada dataset. benchmarks/<nama>/: adaptor per dataset.
- third_party/: kode asli, hanya dibaca (repoqa @ ae876de, LongCodeZip @ 617a30b).
- repoqa/: repo lama, DIBEKUKAN di tag repoqa-final, diabaikan git. Jangan diubah.
- Satu config (lab.toml), satu perintah (python lab.py setup|check|plan|run|report).

# Status dataset

| Dataset | Status |
|---|---|
| RepoQA SNF | selesai (repoqa-final), laporan di reports/repoqa/ |
| RepoBench-P | belum |
| LongCodeU | belum |
| LCA bug localization | belum |

# Aturan

- Kode asli pihak ketiga tidak diubah. Baseline full tiap dataset identik dengan evaluasi asli
  (dibuktikan tes). Penilaian bawaan tidak diubah.
- Strategi hanya menerima ID opak, bahasa, kode panjang, dan kueri, ditambah config run (budget,
  params, seed). Dilarang memakai info jawaban atau pengetahuan cara benchmark dibuat; info
  jawaban hanya untuk evaluasi.
- Anggaran token = tokenizer CodeLlama. Semua panggilan LLM tambahan dihitung sebagai token.
- Hyperparameter disetel hanya di split dev (seed tetap, di-commit), sebisa mungkin dengan metrik murah tanpa LLM (retensi/recall); angka utama dilaporkan di split test. Semua usulan dijalankan di seluruh tugas dan semuanya dilaporkan; usulan utama (novelty) dipilih pengguna setelah hasil keluar, dan pemilihan itu disebut terbuka (DECISIONS W1).
- Jangan mengarang parameter paper. Tidak yakin -> TODO di docs/DECISIONS.md.
- Commit kecil dan sering. Jangan push. Jangan commit results/, cache dataset, atau PDF.
- Pesan commit tanpa baris Co-Authored-By Claude atau atribusi Claude lain.
- Ringkasan hasil di reports/<dataset>/ (di-commit). Raw di results/ (diabaikan).
- Kalau ragu, pilih yang paling sederhana dan catat di DECISIONS.

# Lingkungan

- Laptop: hanya kode dan tes ringan (≤ 12 tugas), tanpa LLM/GPU, tanpa unduhan besar.
- Lab: Windows + PowerShell (tanpa bash), RTX 3060 12 GB, i7-12700K, RAM 32 GB, Ollama.
  Generator qwen2.5-coder:7b-instruct terkuantisasi. Jangan asumsikan model 7B fp16 muat di GPU.
- Python 3.11. Dua venv: .venv (tanpa torch) dan .venv-compress (torch, transformers 4.44.2).
- Alur: commit di laptop -> pengguna push -> git pull di lab.

# Bahasa

Komentar dan nama kode dalam bahasa Inggris. Dokumen dan jawaban ke pengguna dalam bahasa
Indonesia yang sederhana.
```

## 10. Dokumen rujukan (di `docs/`)

| Dokumen | Isi |
|---|---|
| `OVERVIEW.md` | gambaran penelitian versi sederhana |
| `PLAN.md` | rencana Fase 1 dan alasan tiap metode (S1–S8) |
| `DECISIONS.md` | semua keputusan teknis, parameter, dan TODO |
| `LAB_RUNBOOK.md` | urutan kerja di lab |
| `GENERALISASI.md` | validitas eksternal, metode yang bisa dibawa, SKB |
| `EKSPLORASI_IDE.md` | ide baru (embedding kode, graf, eskalasi) dan dataset yang disarankan |
| `migrasi/PANDUAN.md` | langkah untuk pengguna |
