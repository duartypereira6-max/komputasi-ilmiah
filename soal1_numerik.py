"""Diferensiasi, kuadratur, dan teorema kerja–energi."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

MASSA = 250.0
BATAS_A, BATAS_B = 0.0, 6.0
WAKTU, H, N = 2.0, 0.2, 6
KOEF_GAYA = (120.0, 15.0, -1.5)
KOEF_POSISI = (0.5, 2.0)
DPI = 200
HASIL = Path(__file__).resolve().parent / 'hasil'

def posisi(t: float) -> float:
    """Hitung posisi dalam meter."""
    a, b = KOEF_POSISI
    return a*t**3 + b*t**2

def gaya(x: np.ndarray | float) -> np.ndarray | float:
    """Hitung gaya dalam newton."""
    a, b, c = KOEF_GAYA
    return a+b*x+c*x*x

def primitif(x: float) -> float:
    """Integral manual F: a*x + b*x²/2 + c*x³/3."""
    a, b, c = KOEF_GAYA
    return a*x+b*x*x/2+c*x**3/3

def simpan_gambar(nama: str) -> None:
    """Simpan gambar aktif dan tampilkan."""
    HASIL.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(HASIL/nama, dpi=DPI)
    plt.show()
    plt.close()

def jalankan() -> pd.DataFrame:
    """Jalankan seluruh perbandingan soal pertama."""
    if N <= 0 or N % 2 or H <= 0 or BATAS_B <= BATAS_A:
        raise ValueError('Interval, h, dan jumlah subinterval Simpson harus valid.')
    HASIL.mkdir(exist_ok=True)
    a, b = KOEF_POSISI
    eksak_v = 3*a*WAKTU**2+2*b*WAKTU
    turunan = [(posisi(WAKTU+H)-posisi(WAKTU))/H,
               (posisi(WAKTU)-posisi(WAKTU-H))/H,
               (posisi(WAKTU+H)-posisi(WAKTU-H))/(2*H)]
    x = np.linspace(BATAS_A, BATAS_B, N+1)
    y = gaya(x)
    dx = (BATAS_B-BATAS_A)/N
    trapesium = dx*(y[0]/2+y[-1]/2+y[1:-1].sum())
    simpson = dx/3*(y[0]+y[-1]+4*y[1:-1:2].sum()+2*y[2:-1:2].sum())
    tengah, skala = (BATAS_A+BATAS_B)/2, (BATAS_B-BATAS_A)/2
    titik = np.array([-1, 1])/np.sqrt(3)
    gauss = skala*np.sum(gaya(tengah+skala*titik))
    eksak_w = primitif(BATAS_B)-primitif(BATAS_A)
    baris = []
    for besaran, satuan, metode, nilai, eksak in [
        *[('Kecepatan turunan', 'm/s', m, v, eksak_v) for m,v in zip(['Maju','Mundur','Pusat'],turunan)],
        *[('Kerja', 'J', m, v, eksak_w) for m,v in zip(['Trapesium','Simpson 1/3','Gauss 2 titik'],[trapesium,simpson,gauss])],
        *[('Kecepatan akhir', 'm/s', m, np.sqrt(2*v/MASSA),np.sqrt(2*eksak_w/MASSA)) for m,v in zip(['Trapesium','Simpson 1/3','Gauss 2 titik'],[trapesium,simpson,gauss])]]:
        galat = abs(nilai-eksak)
        baris.append([besaran,satuan,metode,nilai,eksak,galat,100*galat/abs(eksak)])
    tabel = pd.DataFrame(baris, columns=['Besaran','Satuan','Metode','Hasil','Analitik','Galat absolut','Galat relatif (%)'])
    tabel.to_csv(HASIL/'soal1_tabel.csv', index=False)
    print('\nSOAL 1\n', tabel.to_string(index=False))
    # Simpson dan Gauss dua titik eksak hingga derajat tiga; F berderajat dua.
    # Trapesium memakai interpolasi linear, dengan galat global sebanding F'' h².
    rapat = np.linspace(BATAS_A,BATAS_B,301)
    plt.figure()
    plt.plot(rapat,gaya(rapat),label='Gaya F(x)')
    plt.fill_between(rapat,gaya(rapat),alpha=.15,label='Area kerja')
    for i in range(N):
        plt.fill([x[i],x[i],x[i+1],x[i+1]],[0,y[i],y[i+1],0],alpha=.2,edgecolor='black',label='Trapesium' if i==0 else None)
    plt.title('Integrasi gaya terhadap perpindahan'); plt.xlabel('Posisi x (m)'); plt.ylabel('Gaya (N)'); plt.legend(); plt.grid(alpha=.3)
    simpan_gambar('soal1_gaya.png')
    fig, axes = plt.subplots(1,2,figsize=(11,4))
    for ax, awal, judul, satuan in zip(axes,[0,3],['Galat diferensiasi','Galat integrasi'],['m/s','J']):
        bagian=tabel.iloc[awal:awal+3]
        batas_plot=1e-14  # Nol eksak hanya dinaikkan untuk visualisasi logaritmik.
        ax.bar(bagian['Metode'],np.maximum(bagian['Galat absolut'],batas_plot),label='Galat (nol ditampilkan pada 10⁻¹⁴)')
        ax.set_yscale('log'); ax.set_title(judul); ax.set_xlabel('Metode'); ax.set_ylabel(f'Galat absolut ({satuan})'); ax.grid(alpha=.3); ax.legend(fontsize=7)
    simpan_gambar('soal1_galat.png')
    np.testing.assert_allclose(turunan,[15.02,13.02,14.02],atol=1e-12)
    np.testing.assert_allclose([trapesium,simpson,gauss],[880.5,882,882],atol=1e-10)
    return tabel

if __name__ == '__main__':
    jalankan()
