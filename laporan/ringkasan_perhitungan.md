# Hasil Komputasi Ilmiah & Metode Numerik

## Diferensiasi, integrasi, dan energi

| Besaran | Satuan | Metode | Hasil | Analitik | Galat absolut | Galat relatif (%) |
| --- | --- | --- | --- | --- | --- | --- |
| Kecepatan turunan | m/s | Maju | 15.02 | 14 | 1.02 | 7.2857143 |
| Kecepatan turunan | m/s | Mundur | 13.02 | 14 | 0.98 | 7 |
| Kecepatan turunan | m/s | Pusat | 14.02 | 14 | 0.02 | 0.14285714 |
| Kerja | J | Trapesium | 880.5 | 882 | 1.5 | 0.17006803 |
| Kerja | J | Simpson 1/3 | 882 | 882 | 0 | 0 |
| Kerja | J | Gauss 2 titik | 882 | 882 | 0 | 0 |
| Kecepatan akhir | m/s | Trapesium | 2.6540535 | 2.6563132 | 0.0022597309 | 0.085070198 |
| Kecepatan akhir | m/s | Simpson 1/3 | 2.6563132 | 2.6563132 | 0 | 0 |
| Kecepatan akhir | m/s | Gauss 2 titik | 2.6563132 | 2.6563132 | 0 | 0 |

Simpson 1/3 dan Gauss–Legendre dua titik eksak untuk polinomial sampai derajat tiga. Gaya berderajat dua. Trapesium memakai interpolasi linear; galat global berorde h² dan terkait F″. Selisih maju/mundur memiliki galat pemotongan O(h), pusat O(h²). Operasi titik mengambang dapat menyisakan galat pembulatan.

## FTCS panas

| Kasus | r | Δx (m) | Δt nominal (s) | Langkah | Waktu akhir (s) | Minimum (°C) | Maksimum (°C) | Selisih maksimum dari tunak (°C) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| stabil | 0.4 | 0.04 | 5.3333333 | 282 | 1500 | 25 | 120 | 3.9262391 |
| tidak_stabil | 0.55 | 0.04 | 7.3333333 | 205 | 1500 | -5.4602109e+14 | 5.5255536e+14 | 1.0642935e+14 |

Untuk N=8: Δx=0,1 m, Δt maksimum=41,666667 s dan Δt manual=33,333333 s. Dua langkah manual tersedia pada `hasil/soal2_manual.csv`.
Diskriminan B²−AC=0 menunjukkan PDP parabolik. Untuk N=20, Δx=0,04 m. Langkah terakhir dipendekkan agar tepat 1500 s. FTCS memiliki galat diskretisasi O(Δt + Δx²). Solusi tunak linear merupakan batas jangka panjang, sehingga selisih pada 1500 s juga memuat transien fisik, bukan semata galat numerik. Nilai awal 25°C berlaku di interior; batas 120°C dan 30°C langsung diterapkan pada t=0.
Faktor penguatan G=1−4r sin²(kΔx/2). Ketika r>0,5, sebagian mode mempunyai |G|>1, sehingga gangguan frekuensi tinggi dan galat pembulatan tumbuh eksponensial dan membentuk zig-zag.

## Monte Carlo

| N | Estimasi | Analitik | Galat absolut | SE | Rasio SE sebelumnya/kini |
| --- | --- | --- | --- | --- | --- |
| 100 | 0.89734266 | 0.88208139 | 0.015261265 | 0.067903255 | nan |
| 1000 | 0.88100321 | 0.88208139 | 0.0010781813 | 0.021980726 | 3.089218 |
| 10000 | 0.88461498 | 0.88208139 | 0.0025335861 | 0.006885865 | 3.1921517 |
| 100000 | 0.87928313 | 0.88208139 | 0.0027982619 | 0.0021779714 | 3.1615958 |

| N | Replikasi | Rata-rata SE | Simpangan estimasi empiris | Rasio SE sebelumnya/kini |
| --- | --- | --- | --- | --- |
| 100 | 200 | 0.06849957 | 0.074557288 | nan |
| 400 | 200 | 0.034557112 | 0.034238635 | 1.9822134 |
| 1600 | 200 | 0.017241435 | 0.017239597 | 2.004306 |
| 6400 | 200 | 0.0086156975 | 0.0093712158 | 2.0011653 |

Urutan LCG adalah 4, 9, 22, 11, 8, menghasilkan estimasi 1,448828125 untuk integral eksak 2. Sampel kecil dan periode pendek menghasilkan penyimpangan besar pada realisasi ini; penyimpangan tunggal tidak membuktikan bias statistik. Galat sampling tidak harus turun monoton. SE sebanding 1/√N; daftar utama naik 10× (rasio SE sekitar √10), sehingga eksperimen tambahan memakai kenaikan 4× (rasio sekitar 2). Simpangan estimasi empiris dihitung dari 200 replikasi, terpisah dari rata-rata SE di dalam sampel.

## Peluruhan radioaktif

| N awal | Deviasi relatif rata-rata | Rata-rata deviasi 200 replikasi | Sisa akhir | Teori akhir | CV teoretis akhir |
| --- | --- | --- | --- | --- | --- |
| 500 | 0.034780406 | 0.071488777 | 30 | 31.25 | 0.17320508 |
| 20000 | 0.0089036758 | 0.010083223 | 1276 | 1250 | 0.027386128 |

Probabilitas peluruhan tepat p=1−exp(−λΔt) sekitar 0,02110; tidak memakai pendekatan λΔt. Pada t=26 jam, fraksi harapan q=1/16 dan CV=√((1−q)/(N₀q)); rasio CV populasi 500 terhadap 20.000 adalah √40≈6,3246. Deviasi satu lintasan bervariasi; rata-rata 200 replikasi membantu memperlihatkan skala fluktuasi 1/√N₀. Nilai teori adalah harapan probabilistik, bukan target yang harus sama dengan satu lintasan acak.

## Perbedaan terhadap pembulatan acuan

Estimasi LCG tepat 1,448828125 membulat menjadi 1,449. Kecepatan akhir analitik √(2×882/250)=2,6563132345 m/s, sesuai acuan pembulatan 2,656. Acuan lain sesuai dalam toleransi titik mengambang. Hasil Monte Carlo berubah dengan urutan pengambilan sampel; seed dan urutan eksperimen pada kode ditetapkan agar reproduktif.

## Matriks kontribusi anggota kelompok

| Nama | NIM | Kontribusi | Persentase |
| --- | --- | --- | --- |
| M. Fitrah Aidil Harahap | 52250031 | Soal 1: diferensiasi, integrasi numerik, dan kerja–energi | ⅓ (33⅓%) |
| Paskalis Farelnata Zamasi | 52250043 | Soal 2: difusi panas 1D dengan FTCS | ⅓ (33⅓%) |
| Carol Dupino Pereira | 52250051 | Soal 3: Monte Carlo dan peluruhan radioaktif | ⅓ (33⅓%) |

Pembagian merata: satu anggota mengerjakan satu soal. Kontribusi masing-masing ⅓ (33⅓%), sehingga total tepat 100%.
