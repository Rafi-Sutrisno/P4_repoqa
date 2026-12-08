# Cek gerbang ESCALATE di split dev (tanpa run LLM baru)

Tanggal: 2026-12-08. Split dev = 60 tugas (`repoqa_ctx/split.json`). Pass/gagal per tugas diambil dari
run utama ([2026-12-08_lab/per_task.csv](2026-12-08_lab/per_task.csv)); skor BM25 dihitung ulang di
laptop dengan peringkat B5 (`rag_fn_bm25_plus`, anggaran 2048). Simulasi: tugas yang lolos gerbang
memakai hasil B5, tugas yang dieskalasi memakai hasil penyelamat. Penyelamat HyDE diwakili S5_s1
(HyDE di atas peringkat S1, bukan di atas B5), jadi angkanya hanya perkiraan.

Dev: B5 lulus 51/60, S5_s1 47/60, LongCodeZip 1.5b 50/60. Dari 9 kegagalan B5, 7 karena jarum tidak
masuk konteks (kegagalan peringkat), 2 karena model penjawab.

## Gerbang margin (s1 − s2) / s1 < τ

| τ | dieskalasi | B5 + HyDE | B5 + LongCodeZip |
|---|---|---|---|
| 0 (= B5) | 0 | 51 | 51 |
| 0,05 | 14 | 50 | 50 |
| 0,10 | 20 | 48 | 48 |
| 0,20 | 33 | 46 | 49 |
| 0,30 | 40 | 46 | 49 |
| 0,50 | 53 | 46 | 49 |

Rata-rata margin: tugas B5 lulus 0,22; tugas B5 gagal 0,33; jarum tidak masuk konteks 0,38.
**Kegagalan B5 adalah kesalahan yang yakin**: fungsi lain menang dengan selisih besar. Margin tidak bisa
dipakai sebagai gerbang. Sinyal lain dari daftar BM25 sendiri (cakupan kata kueri di peringkat 1, skor
peringkat 1 per panjang kueri) berpola sama.

## Gerbang ketidaksepakatan (peringkat 1 B5 ≠ peringkat 1 peringkat lain)

| Peringkat pembanding | dieskalasi | kegagalan B5 tertangkap | B5 + HyDE | B5 + LongCodeZip |
|---|---|---|---|---|
| S1 [3,1,1,3] | 35 | 4/9 | 45 | 50 |
| nama saja | 48 | 8/9 | 46 | 54 |
| signature saja | 33 | 5/9 | 47 | 52 |
| nama + signature | 40 | 7/9 | 46 | 53 |

Gerbang ini menangkap kegagalan, tetapi mengeskalasi 55–80% tugas, sehingga tidak lagi "murah".

## Penyelamat

Dari 9 kegagalan B5 di dev, LongCodeZip menyelamatkan 8, HyDE (S5_s1) hanya 2.

## Penyebab kegagalan peringkat

Pada 30 tugas dev yang jarumnya tidak di peringkat 1 B5, jarum sering berupa fungsi kecil
(13–100 token, misalnya getter/setter) dengan deskripsi panjang; peringkatnya bisa 14–42. Mengubah urutan
pengisian anggaran menurut kepadatan skor (skor / token^α, dengan atau tanpa mempertahankan 1–2 teratas)
tidak menaikkan retensi dev (85,0–88,3% vs 88,3% untuk B5). Masalahnya di peringkat, bukan di pengisian.

## Kesimpulan

Rancangan ESCALATE dengan gerbang murah dari skor BM25 + HyDE **tidak didukung** data dev. Sinyal yang
menjanjikan adalah saling melengkapinya B5 (kuat saat kata cocok) dan LongCodeZip (menyelamatkan
kegagalan B5). Catatan: dev hanya 60 tugas dengan 9 kegagalan B5, jadi semua angka di sini kasar.
