# Superanalyst · poly 0.1

Eksperimen prapertandingan untuk combo Over sepak bola selama 90 menit termasuk injury time. Aktif atas permintaan seperti “analisis laga ini pakai poly”. Model Utama tetap default. Jalankan dengan Python 3.11+ di akar checkout lengkap.

## Data

Ikuti enam kelompok data, verifikasi jadwal dan konteks di [Superanalyst](../skills/superanalyst/SKILL.md). Simpan sumber dan waktu pengamatan. Gunakan satu batch pertandingan berbeda, satu tim hanya sekali. Contoh berikut seluruhnya sintetis.

```sh
python -m poly.demo > demo.json
python -m poly forecast demo.json --out snapshot.json
echo '{"A":4,"B":3,"C":2,"D":5}' > scores.json
python -m poly grade snapshot.json --results scores.json
python -m poly audit Jeremydoku_Combo_2026-12-18.csv
```

Untuk data nyata, gunakan synthetic=false di tingkat batch dan tim. Gunakan ID laga stabil. Isi home dan away seperti [format riwayat tim](../examples/team-history.synthetic.json). Cutoff as_of batch berlaku untuk semua tim. Ambil lima laga kompetitif terakhir yang sudah tersedia. xG dan xGA wajib lengkap dan seperbandingan dalam tiap laga. Laporkan excluded. Data yang hilang tidak bernilai nol.

## Pola

1. Estimasi laju gol tuan rumah dari rata-rata xG tuan rumah dan xGA lawan. Balik untuk tamu. Jumlah keduanya menjadi parameter Poisson total gol. Ini hipotesis awal tanpa penyesuaian liga, venue, lawan atau XI. Catat risiko konteks di laporan terpisah.
2. Urutkan laju dari terbesar, gunakan ID sebagai pemecah seri. Ambil dua, tiga dan empat laga teratas bila tersedia. Untuk setiap kelompok, gunakan batas seragam Over 2,5, 3,5 dan 4,5. Setiap combo memerlukan semua leg benar. Kalikan probabilitas dengan asumsi independensi antarlaga. Combo yang berbagi laga sangat berkorelasi.
3. Laporkan kelompok laga, laju, probabilitas tiap leg dan combo, harga, EV serta status. Peluang belum terkalibrasi. quotes opsional memakai ID terurut seperti A+B@2.5. all_in adalah biaya efektif satu unit payout termasuk biaya pada cutoff, dari kuotasi combo langsung. Tanpa harga, status observasi. EV simulasi per unit biaya = peluang / all_in − 1. Kandidat hanya bila EV positif. Tidak ada eksekusi atau ukuran posisi uang nyata.

## Keputusan dan pengujian

Bekukan input serta keluaran sebelum kickoff. Gunakan nama file baru untuk revisi dan catat alasan sesuai jurnal repo. Untuk grade, masukkan total gol final 90 menit per ID. Lewati laga belum selesai. Bila satu leg sudah gagal, combo langsung gagal. Tinjau kontrak batal atau void secara terpisah. Brier lebih rendah lebih baik. Pisahkan semua proyeksi dari kandidat dan laporkan per jumlah leg serta batas. Uji maju per matchday, jangan membagi variasi laga yang sama ke latih dan uji.

Untuk studi cash out ketika sebagian laga selesai dan **semua sisanya belum mulai**, bandingkan bid jual neto per unit dengan hold_if_remaining_pregame. Ini estimasi pembayaran jika ditahan dengan peluang awal yang tetap. Catat waktu, bid dan selisihnya. Abaikan saat ada leg live, penundaan atau berita baru. Tidak ada pemantauan otomatis.

Audit CSV lokal menghitung prediksi benar, transaksi profit, dan arus kas per Combo ID, termasuk penjualan. Gunakan satu baris per ID dan format ekspor pada contoh nama file di atas. Audit mengasumsikan baris Benar/Salah sudah ditutup secara ekonomi, tanpa saldo material. Pending dikeluarkan. PnL posisi terjual tidak mengukur keuntungan tambahan dibanding menahan.

## Asal hipotesis

Tinjauan 18 Desember 2026 atas transaksi combo sepak bola satu wallet pada 24 November–18 Desember. Sumber [Data API v2](https://data-api.polymarket.com/v2/docs) melalui activity/combos, positions/combos dan activity, serta [aturan combo](https://help.polymarket.com/en/articles/15458600-what-are-combos). Variasi batas pada laga sama dan penjualan menjadi inspirasi. Formula xG dan batas 2–4 leg adalah pilihan eksperimen. Riwayat pilihan wallet tidak memuat seluruh kandidat prapertandingan atau harga bid sepanjang waktu. Audit tidak membuktikan akurasi poly. Simpan data lokal di luar Git.
