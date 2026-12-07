# Keputusan paper (catatan pribadi)

Hanya untuk kamu baca. Bukan aturan untuk Claude; kamu sendiri yang menentukan isi paper setelah
melihat hasil akhir.

## Yang kamu tentukan setelah hasil keluar

- **Usulan utama (novelty):** satu usulan saja.
- **Dataset di paper:** dataset tempat usulan itu berlaku. Kalau hanya berlaku di 3, tulis dengan 3
  dataset sejak awal.
- **Baseline di paper:** pilih dari yang sudah dijalankan (ROADMAP tabel 2).

## Pengingat supaya aman di depan penguji

1. Dataset boleh dikeluarkan karena usulan **tidak berlaku** di sana. Dataset tempat usulan berlaku
   tapi kalah sebaiknya tetap dilaporkan.
2. Usulan lain yang sudah dijalankan cukup disebut di tabel eksplorasi atau lampiran.
3. Kalau novelty dipilih setelah melihat hasil, sebut terbuka di paper, misalnya: "dari N varian
   yang dieksplorasi, X dipilih karena ...".
4. Untuk usulan yang berasal dari metode lain (S5 HyDE, S9 hybrid, S17 reranker, S18 RepoCoder),
   sebut asalnya dan tunjukkan pembedanya (ROADMAP bagian "Pembeda usulan dari metode asal").

## Kandidat yang berlaku di keempat dataset (perkiraan, dicek saat D1)

S1, S2, S3, S4, S7, S9, S10, S11, S13, S15, S16, S17, S19, S20.

Tidak di semua dataset: S5 dan S12 (tidak di RepoBench-P), S14 dan S18 (tidak di RepoQA), S6 dan S8.

## Bahan untuk memilih

- Tabel hasil per dataset: `reports/`
- Teknik dan sisi NLP setiap usulan: `docs/ROADMAP.md` bagian 5 dan `docs/KATALOG_METODE.md`
- Contoh abstrak per usulan (angka karangan): [CONTOH_ABSTRAK.md](CONTOH_ABSTRAK.md)
- Bentuk tabel hasil yang enak dibaca: tabel utama (semua metode × dataset), ringkasan
  menang/seri/kalah terhadap baseline terbaik, dan skor per tingkat tumpang-tindih kata.
