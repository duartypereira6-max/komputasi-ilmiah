"""Difusi panas eksplisit FTCS, stabilitas, dan keadaan tunak."""
from pathlib import Path
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

L, ALFA = 0.8, 1.2e-4
SUHU_AWAL, KIRI, KANAN = 25.0, 120.0, 30.0
N_MANUAL, N_SIMULASI = 8, 20
R_STABIL, R_TIDAK_STABIL = 0.4, 0.55
T_AKHIR, BATAS_R, DPI = 1500.0, 0.5, 200
HASIL = Path(__file__).resolve().parent/'hasil'

def klasifikasi() -> str:
    """Tampilkan diskriminan bagian turunan orde dua."""
    a,b,c=ALFA,0.0,0.0
    d=b*b-a*c
    print(f'A = α = {a}; B = {b}; C = {c}\nD = B² − AC = {d}; PDP parabolik.')
    return 'parabolik'

def simulasi(n: int, r: float, akhir: float) -> tuple[np.ndarray,np.ndarray,np.ndarray]:
    """Integrasikan hingga waktu akhir dengan langkah terakhir disesuaikan."""
    if n<2 or r<=0 or akhir<=0:
        raise ValueError('N ≥ 2, r > 0, dan waktu akhir > 0 diperlukan.')
    if r>BATAS_R:
        warnings.warn('r > 0,5: FTCS tidak stabil; osilasi non-fisik dapat membesar.',RuntimeWarning)
    dx=L/n
    dt=r*dx**2/ALFA
    jumlah=int(np.ceil(akhir/dt))
    waktu=np.minimum(np.arange(jumlah+1)*dt,akhir)
    u=np.full((jumlah+1,n+1),SUHU_AWAL)
    u[:,0],u[:,-1]=KIRI,KANAN
    for k in range(jumlah):
        r_aktual=ALFA*(waktu[k+1]-waktu[k])/dx**2
        u[k+1,1:-1]=u[k,1:-1]+r_aktual*(u[k,2:]-2*u[k,1:-1]+u[k,:-2])
    return np.linspace(0,L,n+1),waktu,u

def gambar(x: np.ndarray,t: np.ndarray,u: np.ndarray,nama: str) -> None:
    """Buat profil dan heatmap ruang–waktu."""
    fig,axes=plt.subplots(1,2,figsize=(12,4))
    for k in [0,len(t)//2,len(t)-1]:
        axes[0].plot(x,u[k],marker='.',label=f't = {t[k]:.2f} s')
    axes[0].plot(x,KIRI+(KANAN-KIRI)*x/L,'--',label='Keadaan tunak linear')
    axes[0].set(xlabel='Posisi x (m)',ylabel='Suhu (°C)',title=f'Profil suhu: {nama}')
    axes[0].legend(); axes[0].grid(alpha=.3)
    # Interpolasi waktu hanya untuk gambar: langkah terakhir mungkin lebih pendek.
    t_rata=np.linspace(t[0],t[-1],len(t))
    u_rata=np.column_stack([np.interp(t_rata,t,u[:,j]) for j in range(len(x))])
    im=axes[1].imshow(u_rata,origin='lower',aspect='auto',extent=[0,L,t[0],t[-1]],cmap='inferno')
    axes[1].set(xlabel='Posisi x (m)',ylabel='Waktu (s)',title=f'Peta suhu: {nama}')
    axes[1].grid(alpha=.15); fig.colorbar(im,ax=axes[1],label='Suhu (°C)')
    plt.tight_layout(); plt.savefig(HASIL/f'soal2_{nama}.png',dpi=DPI); plt.show(); plt.close()

def jalankan() -> pd.DataFrame:
    """Jalankan hitungan manual dan eksperimen stabilitas."""
    HASIL.mkdir(exist_ok=True)
    klasifikasi()
    dx=L/N_MANUAL; dt=R_STABIL*dx**2/ALFA
    print(f'Δx manual = {dx:.6f} m; Δt maksimum = {BATAS_R*dx**2/ALFA:.6f} s; Δt manual = {dt:.6f} s')
    _,_,manual=simulasi(N_MANUAL,R_STABIL,2*dt)
    tabel=pd.DataFrame({'i':np.arange(1,N_MANUAL),'n = 1 (°C)':manual[1,1:-1],'n = 2 (°C)':manual[2,1:-1]})
    print(tabel.to_string(index=False)); tabel.to_csv(HASIL/'soal2_manual.csv',index=False)
    np.testing.assert_allclose(manual[1,1:-1],[63,25,25,25,25,25,27])
    np.testing.assert_allclose(manual[2,1:-1],[70.6,40.2,25,25,25,25.8,27.4])
    baris=[]
    for nama,r in [('stabil',R_STABIL),('tidak_stabil',R_TIDAK_STABIL)]:
        x,t,u=simulasi(N_SIMULASI,r,T_AKHIR)
        tunak=KIRI+(KANAN-KIRI)*x/L
        galat=np.max(abs(u[-1]-tunak))
        baris.append([nama,r,L/N_SIMULASI,r*(L/N_SIMULASI)**2/ALFA,len(t)-1,t[-1],u.min(),u.max(),galat])
        pd.DataFrame(u,index=pd.Index(t,name='Waktu (s)'),columns=[f'x={v:.4f} m' for v in x]).to_csv(HASIL/f'soal2_{nama}.csv')
        pd.DataFrame({'Posisi (m)':x,'FTCS akhir (°C)':u[-1],'Tunak (°C)':tunak,'Selisih (°C)':u[-1]-tunak}).to_csv(HASIL/f'soal2_perbandingan_{nama}.csv',index=False)
        gambar(x,t,u,nama)
        assert t[-1]==T_AKHIR and np.isfinite(u).all()
        if r<=BATAS_R:
            assert u.min()>=SUHU_AWAL and u.max()<=KIRI
        else:
            assert u.min()<SUHU_AWAL and u.max()>KIRI
    # Faktor penguatan G=1−4r sin²(k Δx/2); r>0,5 memungkinkan |G|>1.
    # Galat pembulatan serta komponen frekuensi tinggi tumbuh eksponensial.
    ringkas=pd.DataFrame(baris,columns=['Kasus','r','Δx (m)','Δt nominal (s)','Langkah','Waktu akhir (s)','Minimum (°C)','Maksimum (°C)','Selisih maksimum dari tunak (°C)'])
    ringkas.to_csv(HASIL/'soal2_ringkasan.csv',index=False); print(ringkas.to_string(index=False))
    return ringkas

if __name__=='__main__':
    jalankan()
