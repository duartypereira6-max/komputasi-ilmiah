"""Bilangan acak, integrasi Monte Carlo, dan peluruhan binomial."""
from pathlib import Path
from math import erf, sqrt, pi
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

LCG_A, LCG_C, LCG_M, LCG_SEED, LCG_JUMLAH = 9, 5, 32, 7, 5
SEED_INTEGRASI, SEED_REPLIKASI, SEED_PELURUHAN = 42, 2026, 123
UKURAN = (100,1000,10000,100000)
UKURAN_EMPIRIS = (100,400,1600,6400)
REPLIKASI = 200
BATAS_A, BATAS_B = 0.0, 2.0
PARUH, DT, T_AKHIR = 6.5, 0.2, 26.0
POPULASI = (500,20000)
DPI = 200
HASIL = Path(__file__).resolve().parent/'hasil'

def lcg() -> pd.DataFrame:
    """Bangkitkan urutan LCG manual dan nilai integrannya."""
    x=LCG_SEED; baris=[]
    for k in range(LCG_JUMLAH):
        x=(LCG_A*x+LCG_C)%LCG_M; u=x/LCG_M
        baris.append([k+1,x,u,3*u*u+1])
    return pd.DataFrame(baris,columns=['Langkah','X','U','f(U)'])

def estimasi(n: int,rng: np.random.Generator) -> tuple[float,float]:
    """Kembalikan estimasi integral dan galat baku sampel."""
    nilai=np.exp(-rng.uniform(BATAS_A,BATAS_B,n)**2)
    panjang=BATAS_B-BATAS_A
    return panjang*nilai.mean(),panjang*nilai.std(ddof=1)/np.sqrt(n)

def peluruhan(n0: int,rng: np.random.Generator) -> tuple[np.ndarray,np.ndarray,np.ndarray]:
    """Simulasikan inti tersisa dengan probabilitas tepat tiap langkah."""
    jumlah=int(np.ceil(T_AKHIR/DT))
    t=np.minimum(np.arange(jumlah+1)*DT,T_AKHIR)
    laju=np.log(2)/PARUH
    sisa=np.empty(len(t),dtype=int); sisa[0]=n0
    for k,selang in enumerate(np.diff(t)):
        peluang=-np.expm1(-laju*selang)
        sisa[k+1]=sisa[k]-rng.binomial(sisa[k],peluang)
    return t,sisa,n0*np.exp(-laju*t)

def simpan(nama: str) -> None:
    """Simpan dan tampilkan grafik aktif."""
    plt.tight_layout(); plt.savefig(HASIL/nama,dpi=DPI); plt.show(); plt.close()

def jalankan() -> dict[str,pd.DataFrame]:
    """Jalankan eksperimen stokastik dengan seed tetap."""
    HASIL.mkdir(exist_ok=True)
    tabel=lcg(); nilai=tabel['f(U)'].mean()
    np.testing.assert_array_equal(tabel['X'],[4,9,22,11,8])
    tabel.to_csv(HASIL/'soal3_lcg.csv',index=False)
    print('\nSOAL 3: LCG\n',tabel.to_string(index=False))
    print(f'Estimasi LCG = {nilai:.10f}; analitik = 2; galat = {abs(nilai-2):.10f}')
    # Sampel kecil dan periode LCG pendek dapat memberi penyimpangan besar.
    # Satu realisasi yang meleset bukan bukti bahwa estimator acak selalu bias.
    rng=np.random.default_rng(SEED_INTEGRASI)
    eksak=sqrt(pi)/2*(erf(BATAS_B)-erf(BATAS_A))
    baris=[]; sebelumnya=None
    for n in UKURAN:
        hasil,se=estimasi(n,rng)
        baris.append([n,hasil,eksak,abs(hasil-eksak),se,np.nan if sebelumnya is None else sebelumnya/se])
        sebelumnya=se
    konvergensi=pd.DataFrame(baris,columns=['N','Estimasi','Analitik','Galat absolut','SE','Rasio SE sebelumnya/kini'])
    konvergensi.to_csv(HASIL/'soal3_konvergensi.csv',index=False)
    print('\nKonvergensi (N naik 10×; rasio harapan √10):\n',konvergensi.to_string(index=False))
    rng=np.random.default_rng(SEED_REPLIKASI)
    baris=[]; rincian=[]; sebelumnya=None
    for n in UKURAN_EMPIRIS:
        percobaan=np.array([estimasi(n,rng) for _ in range(REPLIKASI)])
        se=percobaan[:,1].mean(); simpangan=percobaan[:,0].std(ddof=1)
        baris.append([n,REPLIKASI,se,simpangan,np.nan if sebelumnya is None else sebelumnya/se])
        sebelumnya=se
        rincian.extend([[n,k+1,*v] for k,v in enumerate(percobaan)])
    empiris=pd.DataFrame(baris,columns=['N','Replikasi','Rata-rata SE','Simpangan estimasi empiris','Rasio SE sebelumnya/kini'])
    empiris.to_csv(HASIL/'soal3_replikasi.csv',index=False)
    pd.DataFrame(rincian,columns=['N','Replikasi','Estimasi','SE']).to_csv(HASIL/'soal3_replikasi_rinci.csv',index=False)
    print('\nN naik 4×; rasio SE harapan 2:\n',empiris.to_string(index=False))
    plt.figure()
    plt.loglog(konvergensi['N'],konvergensi['SE'],'o-',label='SE satu eksperimen')
    plt.loglog(empiris['N'],empiris['Rata-rata SE'],'s-',label='Rata-rata SE 200 replikasi')
    n_acuan=np.array([min(UKURAN),max(UKURAN)])
    plt.loglog(n_acuan,konvergensi['SE'].iloc[0]*np.sqrt(UKURAN[0]/n_acuan),'--',label='Acuan 1/√N')
    plt.title('Konvergensi galat baku Monte Carlo'); plt.xlabel('Jumlah sampel N (tanpa satuan)'); plt.ylabel('Galat baku SE (tanpa satuan)'); plt.legend(); plt.grid(True,which='both',alpha=.3)
    simpan('soal3_konvergensi.png')
    print(f'λ = {np.log(2)/PARUH:.10f} /jam; p = {-np.expm1(-np.log(2)/PARUH*DT):.10f}')
    fig,axes=plt.subplots(1,2,figsize=(12,4)); baris=[]
    # Aliran acak terpisah dan dapat direproduksi untuk kedua populasi.
    aliran=np.random.SeedSequence(SEED_PELURUHAN).spawn(len(POPULASI))
    rng_replikasi=np.random.default_rng(SEED_REPLIKASI)
    for ax,n0,seed in zip(axes,POPULASI,aliran):
        t,sisa,teori=peluruhan(n0,np.random.default_rng(seed))
        deviasi=np.mean(abs(sisa-teori)/teori)
        deviasi_ulangan=[np.mean(abs(s-te)/te) for _,s,te in (peluruhan(n0,rng_replikasi) for _ in range(REPLIKASI))]
        # Pada waktu tetap: N(t) binomial, CV = √((1−q)/(N₀ q)).
        q=teori[-1]/n0; cv=np.sqrt((1-q)/(n0*q))
        baris.append([n0,deviasi,np.mean(deviasi_ulangan),sisa[-1],teori[-1],cv])
        pd.DataFrame({'Waktu (jam)':t,'Sisa simulasi':sisa,'Sisa teori':teori,'Deviasi relatif':abs(sisa-teori)/teori}).to_csv(HASIL/f'soal3_peluruhan_{n0}.csv',index=False)
        ax.plot(t,sisa,label='Simulasi binomial'); ax.plot(t,teori,'--',label='Teori eksponensial')
        ax.set(title=f'Peluruhan: N₀ = {n0:,}',xlabel='Waktu (jam)',ylabel='Jumlah inti'); ax.legend(); ax.grid(alpha=.3)
        assert np.all(np.diff(sisa)<=0) and np.all(sisa>=0)
    simpan('soal3_peluruhan.png')
    peluruhan_tabel=pd.DataFrame(baris,columns=['N awal','Deviasi relatif rata-rata','Rata-rata deviasi 200 replikasi','Sisa akhir','Teori akhir','CV teoretis akhir'])
    peluruhan_tabel.to_csv(HASIL/'soal3_peluruhan_ringkasan.csv',index=False)
    print(peluruhan_tabel.to_string(index=False))
    print(f'Rasio fluktuasi teoretis = √({POPULASI[1]}/{POPULASI[0]}) = {sqrt(POPULASI[1]/POPULASI[0]):.6f}')
    return {'lcg':tabel,'konvergensi':konvergensi,'empiris':empiris,'peluruhan':peluruhan_tabel}

if __name__=='__main__':
    jalankan()
