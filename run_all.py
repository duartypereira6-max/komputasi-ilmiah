"""Jalankan semua soal dan tulis laporan dari hasil aktual."""
from pathlib import Path
import soal1_numerik
import soal2_ftcs_panas
import soal3_monte_carlo

AKAR=Path(__file__).resolve().parent

def markdown(tabel: object) -> str:
    """Format tabel pandas menjadi Markdown tanpa dependensi tambahan."""
    kolom=list(tabel.columns)
    baris=['| '+' | '.join(map(str,kolom))+' |','| '+' | '.join(['---']*len(kolom))+' |']
    for row in tabel.itertuples(index=False,name=None):
        baris.append('| '+' | '.join(f'{v:.8g}' if isinstance(v,float) else str(v) for v in row)+' |')
    return '\n'.join(baris)

def jalankan() -> None:
    """Eksekusi soal dan rangkum hasil aktual untuk laporan kelompok."""
    satu=soal1_numerik.jalankan(); dua=soal2_ftcs_panas.jalankan(); tiga=soal3_monte_carlo.jalankan()
    isi='''# Hasil Komputasi Ilmiah & Metode Numerik

## Diferensiasi, integrasi, dan energi

'''+markdown(satu)+'''

Simpson 1/3 dan Gauss–Legendre dua titik eksak untuk polinomial sampai derajat tiga. Gaya berderajat dua. Trapesium memakai interpolasi linear; galat global berorde h² dan terkait F″. Selisih maju/mundur memiliki galat pemotongan O(h), pusat O(h²). Operasi titik mengambang dapat menyisakan galat pembulatan.

## FTCS panas

'''+markdown(dua)+'''

Untuk N=8: Δx=0,1 m, Δt maksimum=41,666667 s dan Δt manual=33,333333 s. Dua langkah manual tersedia pada `hasil/soal2_manual.csv`.
Diskriminan B²−AC=0 menunjukkan PDP parabolik. Untuk N=20, Δx=0,04 m. Langkah terakhir dipendekkan agar tepat 1500 s. FTCS memiliki galat diskretisasi O(Δt + Δx²). Solusi tunak linear merupakan batas jangka panjang, sehingga selisih pada 1500 s juga memuat transien fisik, bukan semata galat numerik. Nilai awal 25°C berlaku di interior; batas 120°C dan 30°C langsung diterapkan pada t=0.
Faktor penguatan G=1−4r sin²(kΔx/2). Ketika r>0,5, sebagian mode mempunyai |G|>1, sehingga gangguan frekuensi tinggi dan galat pembulatan tumbuh eksponensial dan membentuk zig-zag.

## Monte Carlo

'''+markdown(tiga['konvergensi'])+'\n\n'+markdown(tiga['empiris'])+'''

Urutan LCG adalah 4, 9, 22, 11, 8, menghasilkan estimasi 1,448828125 untuk integral eksak 2. Sampel kecil dan periode pendek menghasilkan penyimpangan besar pada realisasi ini; penyimpangan tunggal tidak membuktikan bias statistik. Galat sampling tidak harus turun monoton. SE sebanding 1/√N; daftar utama naik 10× (rasio SE sekitar √10), sehingga eksperimen tambahan memakai kenaikan 4× (rasio sekitar 2). Simpangan estimasi empiris dihitung dari 200 replikasi, terpisah dari rata-rata SE di dalam sampel.

## Peluruhan radioaktif

'''+markdown(tiga['peluruhan'])+'''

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
'''
    (AKAR/'laporan').mkdir(exist_ok=True)
    (AKAR/'laporan'/'ringkasan_perhitungan.md').write_text(isi,encoding='utf-8')
    print('\nSeluruh perhitungan selesai; laporan/ringkasan_perhitungan.md diperbarui.')

if __name__=='__main__':
    jalankan()
