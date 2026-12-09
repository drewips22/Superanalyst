# betav2

Eksperimen seleksi fokus Superanalyst, dimulai 9 Desember 2026. Model Utama tetap menjadi model default. Versi pembanding dikunci pada [commit 9240724](https://github.com/drewips22/Superanalyst/tree/924072403e5dfd38eead66be67d541be21dd9095/skills/superanalyst). Hasil historis Model Utama dapat ditelusuri di [hasil-analisis](../hasil-analisis/). Eksperimen timnas terdahulu memiliki arsip sendiri di [test-v2](../test-v2/).

## Pertanyaan uji

Apakah penyaringan fokus kemenangan 1X2 membantu memilih Top 1 dan Top 3 pada matchday berikutnya? Hasil lama menjadi dasar hipotesis. Pengukuran betav2 dimulai dari laga baru dengan kedua versi tercatat sebelum kickoff. Sasaran awal adalah 100 laga berurutan yang dianalisis, termasuk laga berstatus observasi.

## Prosedur prapertandingan

1. Jalankan Model Utama seperti biasa. Simpan ID snapshot, urutan fokus, keyakinan dan cutoff. Gunakan urutan fokus yang diterbitkan. Jika peringkat belum tersedia, urutkan berdasarkan keyakinan, kemudian kickoff, lalu ID laga sebagai pemutus seri. Kunci daftar sebelum kickoff pertama dalam sesi.
2. Salin daftar fokus awal untuk betav2. Untuk fokus kemenangan kandang atau tandang, bandingkan rata-rata selisih xG per laga dari sudut pandang tim pilihan dan lawan dalam dua jendela. Jendela pertama memakai lima laga kompetitif terakhir. Jendela kedua memakai musim liga berjalan sesuai venue masing-masing. Catat sumber, penyebut dan cutoff untuk keduanya. Pakai satu penyedia yang konsisten.
3. Dalam uji pertama, pertahankan fokus kemenangan bila tim pilihan unggul pada kedua perbandingan. Catat kekuatan lawan yang dihadapi dan bukti risiko seri sebagai bahan diagnosis. Jika salah satu perbandingan imbang, berlawanan, atau datanya belum lengkap, tandai fokus betav2 sebagai observasi beserta alasannya. Fokus seri, BTTS dan total gol mengikuti pilihan awal. Pertahankan urutan relatif kandidat yang lolos. Aturan ini hipotesis awal yang perlu diuji.
4. Simpan daftar betav2, Top 1, hingga tiga fokus teratas, alasan perubahan, waktu pencatatan, dan rujukan snapshot Model Utama. Jika kandidat aktif kurang dari tiga, gunakan jumlah aktual. Catat revisi setelah XI resmi sebagai snapshot tersendiri.

## Penilaian

Gunakan skor 90 menit termasuk injury time. Untuk tiap versi, hitung benar/dinilai untuk Top 1, Top 3 dan seluruh fokus, serta cakupan fokus per laga yang dianalisis. Laporkan sesi tanpa pilihan, jumlah pilihan awal yang salah dan berhasil disaring, serta pilihan awal yang benar tetapi ikut tersaring. Untuk menilai keyakinan, tampilkan jumlah benar dan penyebut per tingkat. Pertahankan kasus tunda atau belum selesai sebagai tertunda sampai hasil dapat dinilai.

Bandingkan pada laga, target dan cutoff yang sama. Untuk 1X2, gunakan hasil dengan odds desimal terendah dari sumber pasar yang dicatat sebelum cutoff. Untuk BTTS dan Over/Under 2,5, gunakan sisi yang paling sering terjadi di kompetisi dan musim tersebut sebelum cutoff. Jika pembanding seri atau datanya hilang, catat N/A dan laporkan jumlah pasangan yang tersedia.

Simpan evaluasi baru dengan identitas betav2 dan tautan ke evaluasi Model Utama. Setelah 100 laga, tinjau perubahan akurasi bersama cakupan, jumlah pasangan, dan hasil per kompetisi sebelum mengusulkan perubahan versi. Status awal: belum ada laga prospektif yang dinilai.

[Evaluasi UCL 9 Desember](../hasil-analisis/2026-12-09-ucl-md6/) · [Protokol evaluasi](../skills/superanalyst/references/backtesting.md)
