# Komputasi Ilmiah & Metode Numerik

Proyek Python untuk diferensiasi, integrasi, difusi panas FTCS, Monte Carlo, dan peluruhan radioaktif.

## Buka repositori dan Google Colab

[![Buka di Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/duartypereira6-max/komputasi-ilmiah/blob/main/notebook_lengkap.ipynb)

[Repositori GitHub](https://github.com/duartypereira6-max/komputasi-ilmiah) · [Notebook lengkap](https://github.com/duartypereira6-max/komputasi-ilmiah/blob/main/notebook_lengkap.ipynb)

Klik **Buka di Google Colab**, lalu pilih **Runtime → Run all**. Notebook memuat kode ketiga soal, sehingga tidak memerlukan unggahan berkas `.py` lain. Untuk menyimpan perubahan pribadi, pilih **File → Save a copy in Drive**. Grafik tampil di dalam notebook dan tabel/gambar ditulis ke folder `hasil/` pada sesi Colab.

Notebook disusun berdasarkan **Soal 1, Soal 2, dan Soal 3**. Setiap bagian memuat penjelasan, rumus LaTeX, substitusi angka, sel kode per tahap, dan interpretasi. Tersedia tabel luas setiap trapesium, bobot Simpson, titik Gauss, kontribusi tiga tetangga pada dua langkah FTCS, iterasi LCG, agregat sampel dan SE, serta dua langkah peluruhan setiap populasi. Notebook terbaru memiliki 29 sel Markdown dan 26 sel kode; seluruh sel kode diuji dari awal sampai akhir tanpa modul pendamping.

## Berkas pengumpulan terbaru

| Komponen rubrik | Berkas | Isi |
| --- | --- | --- |
| Laporan analisis singkat | `laporan/01_laporan_analisis.pdf` | 5 halaman total termasuk sampul dan daftar isi; tabel, grafik, analisis galat, kontribusi |
| Lembar kerja manual | `laporan/02_lembar_kerja_lengkap.pdf` | 25 halaman: sampul, daftar isi, penurunan rumus, substitusi, iterasi, dan pembahasan |
| Kode sumber Python | `notebook_lengkap.ipynb` dan ketiga `soal*.py` | Terstruktur, seed tetap, grafik otomatis |

Kedua PDF memiliki versi HTML bernama sama. Semua gambar dan logo tertanam sehingga HTML dapat dibuka tanpa folder pendamping. Sampul mengikuti contoh pengguna; logo dari tautan GitHub pengguna disimpan dalam `aset/logo_itsb.jpeg`. Nomor praktikum tidak ditambahkan karena belum diberikan. Daftar isi tertaut dan nomor halamannya diperiksa terhadap PDF hasil cetak.

| Nama | NIM | Tugas | Kontribusi |
| --- | --- | --- | --- |
| M. Fitrah Aidil Harahap | 52250031 | Soal 1 | 33⅓% |
| Paskalis Farelnata Zamasi | 52250043 | Soal 2 | 33⅓% |
| Carol Dupino Pereira | 52250051 | Soal 3 | 33⅓% |

Setiap anggota mengerjakan satu soal dan mendapat sepertiga kontribusi; total tepat 100%.

## Menjalankan perhitungan

```powershell
git clone https://github.com/duartypereira6-max/komputasi-ilmiah.git
cd komputasi-ilmiah
python -m pip install -r requirements.txt
python run_all.py
```

Grafik disimpan sebagai PNG 200 dpi dan ditampilkan. Pada backend interaktif, tutup jendela grafik untuk melanjutkan. Untuk eksekusi otomatis tanpa jendela:

```powershell
$env:MPLBACKEND = 'Agg'
python run_all.py
```

Pemberitahuan backend Agg tidak interaktif adalah wajar. Peringatan r>0,5 sengaja ditampilkan pada eksperimen ketidakstabilan. Parameter berada di bagian atas modul masing-masing.

```powershell
python -m jupyter notebook notebook_lengkap.ipynb
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=180 notebook_lengkap.ipynb
```

## Memperbarui laporan

```powershell
python buat_dokumen_akhir.py
```

Perintah ini membaca CSV dan gambar terbaru lalu membuat kedua HTML akhir. Rumus matematika dan langkah perhitungan berada pada `perhitungan_jelas.py`; fungsi format pada `utilitas_laporan.py`. Untuk pencetakan PDF otomatis, gunakan Microsoft Edge yang terpasang:

```powershell
python -m pip install -r requirements-laporan.txt
python cetak_pdf.py
```

Untuk membangun ulang isi notebook dari modul soal dan bahan rumus yang sama dengan laporan, jalankan `python buat_notebook.py` setelah dependensi utama dan `requirements-laporan.txt` terpasang. Perintah ini menulis ulang notebook tanpa keluaran; jalankan seluruh sel atau gunakan perintah `nbconvert --execute` di atas untuk mengisinya kembali.

Alternatif: buka HTML, pilih **Cetak / Simpan PDF**, A4, skala 100%, dan aktifkan grafik latar belakang. Pencetakan manual dari browser lain dapat mengubah pemisah halaman. PDF yang disertakan telah diperiksa. Skrip cetak memeriksa gambar, lebar tabel, nomor daftar isi, dan jumlah halaman laporan singkat.

## Hasil utama

| Perhitungan | Hasil numerik | Acuan analitik |
| --- | --- | --- |
| Turunan maju / mundur / pusat | 15,02 / 13,02 / 14,02 m/s | 14 m/s |
| Kerja trapesium | 880,5 J | 882 J |
| Kerja Simpson dan Gauss | 882 J | 882 J |
| Kecepatan akhir dari kerja eksak | 2,656313 m/s | √(2W/m) |
| FTCS stabil | Δx=0,04 m; Δt nominal=5,333333 s; 282 langkah | Waktu akhir tepat 1500 s |
| Integral LCG | 1,448828125 | 2 |
| Integral Gaussian N=100.000 | 0,879283 | 0,882081391 |

Seluruh nilai deterministik sesuai pembulatan acuan. Untuk N naik 4×, rasio rata-rata SE adalah 1,9822; 2,0043; 2,0012. Daftar utama naik 10×, sehingga rasio SE teori mendekati √10. Galat satu realisasi tidak wajib menurun monoton.

Deviasi relatif rata-rata peluruhan adalah 3,4780% untuk 500 inti dan 0,8904% untuk 20.000 inti. Seed integrasi 42, replikasi 2026, dan peluruhan 123. Aliran peluruhan terpisah memakai `SeedSequence`.

Folder `hasil/` berisi 6 PNG dan 14 CSV. `laporan/ringkasan_perhitungan.md` diperbarui oleh `run_all.py` sebagai ringkasan data. Kedua PDF bernomor adalah luaran pengumpulan. Kode utama dan notebook sudah dieksekusi tanpa error; seluruh halaman PDF terbaru telah dirender dan diperiksa secara visual.

Rumus pada HTML menggunakan MathML asli: pecahan bertingkat, indeks bawah, pangkat, akar, dan integral ditata sebagai persamaan. Dua langkah FTCS diuraikan untuk semua titik i=1 sampai 7 pada halaman 12–13 PDF lengkap. Setiap baris memuat substitusi, hasil perkalian, dan suhu akhir.
