"""Bahan perhitungan manual yang digunakan pada dokumen akhir."""
from pathlib import Path
import numpy as np
import pandas as pd
from utilitas_laporan import tabel, gambar, halaman, angka

AKAR = Path(__file__).resolve().parent

def manual() -> list[str]:
    """Tuliskan penurunan dan substitusi hitungan secara sistematis."""
    bagian=[halaman('Manual 1','Lembar kerja manual: diferensiasi','''
    <p class="muted">M. Fitrah Aidil Harahap (52250031)<br>Paskalis Farelnata Zamasi (52250043)<br>Carol Dupino Pereira (52250051)</p><p>Kelas: ........................</p>
    <h2>1. Penurunan rumus beda hingga</h2><p>Dari deret Taylor: s(t±h) = s(t) ± hs′(t) + h²s″(t)/2 ± h³s‴(t)/6 + ⋯. Menyelesaikan untuk s′(t) memberi beda maju [s(t+h)−s(t)]/h + O(h), beda mundur [s(t)−s(t−h)]/h + O(h), dan beda pusat [s(t+h)−s(t−h)]/(2h) + O(h²).</p>
    <h2>2. Substitusi nilai posisi</h2><div class="rumus">s(t) = 0,5t³ + 2t²; &nbsp; t = 2 s; &nbsp; h = 0,2 s<br>
    s(2,2) = 0,5(2,2)³ + 2(2,2)² = 5,324 + 9,68 = 15,004 m<br>
    s(2) = 0,5(2)³ + 2(2)² = 4 + 8 = 12 m<br>
    s(1,8) = 0,5(1,8)³ + 2(1,8)² = 2,916 + 6,48 = 9,396 m</div>
    <h2>3. Perhitungan turunan</h2><div class="rumus">Maju: (15,004−12)/0,2 = 15,02 m/s<br>
    Mundur: (12−9,396)/0,2 = 13,02 m/s<br>Pusat: (15,004−9,396)/(2×0,2) = 14,02 m/s<br>
    Analitik: s′(2) = 1,5(2)² + 4(2) = 6 + 8 = 14 m/s</div>
    <h2>4. Galat dan interpretasi</h2><div class="rumus">Galat absolut: |numerik−analitik|<br>Galat relatif (%): 100 × |numerik−analitik|/|analitik|<br>
    Maju: |15,02−14| = 1,02; &nbsp; 100(1,02/14) = 7,285714%<br>
    Mundur: |13,02−14| = 0,98; &nbsp; 100(0,98/14) = 7%<br>
    Pusat: |14,02−14| = 0,02; &nbsp; 100(0,02/14) = 0,142857%</div>
    <p>Galat absolut bersatuan m/s. Untuk s(t) ini, s″(2)=10 dan s‴=3. Galat maju tepat h s″/2 + h²s‴/6 = 1 + 0,02; galat mundur bertanda −1 + 0,02; galat pusat h²s‴/6 = 0,02. Ini menjelaskan arah serta besarnya penyimpangan.</p>''')]
    bagian.append(halaman('Manual 2','Lembar kerja manual: integrasi','''
    <h2>1. Tabel gaya dan lebar interval</h2><p>Δx = (6−0)/6 = 1 m; F(x) = 120 + 15x − 1,5x² N.</p>
    <table><tr><th>x (m)</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td></tr><tr><th>F(x) (N)</th><td>120</td><td>133,5</td><td>144</td><td>151,5</td><td>156</td><td>157,5</td><td>156</td></tr></table>
    <p>Contoh substitusi: F(3) = 120 + 15(3) − 1,5(3²) = 151,5 N. Titik lain diperoleh dengan mengganti x pada rumus yang sama.</p>
    <h2>2. Trapesium komposit</h2><p>Integrasi interpolan linear tiap sel menghasilkan Δx(Fᵢ+Fᵢ₊₁)/2. Penjumlahan semua sel memberi:</p>
    <div class="rumus">Wₜ = Δx[(F₀+F₆)/2 + F₁+F₂+F₃+F₄+F₅]<br>
    = 1[(120+156)/2 + 133,5+144+151,5+156+157,5]<br>= 138 + 742,5 = 880,5 J</div>
    <h2>3. Simpson 1/3 komposit</h2><p>Integrasi interpolan kuadratik per dua sel memberi bobot 1, 4, 1. Dengan enam sel:</p>
    <div class="rumus">Wₛ = (Δx/3)[F₀+F₆ + 4(F₁+F₃+F₅) + 2(F₂+F₄)]<br>
    = (1/3)[120+156+4(133,5+151,5+157,5)+2(144+156)]<br>
    = (1/3)[276+1770+600] = 882 J</div>
    <h2>4. Gauss–Legendre dua titik dan analitik</h2><div class="rumus">x = (0+6)/2 + (6−0)ξ/2 = 3+3ξ; &nbsp; dx = 3dξ<br>
    ξ₁,₂ = ±1/√3 ⇒ x₁,₂ = 3±√3<br>F(3±√3) = 147 ± 6√3 N<br>Wɢ = 3[(147−6√3)+(147+6√3)] = 882 J<br>
    Weksak = [120x + (15/2)x² − (1,5/3)x³]₀⁶<br>= 720 + 270 − 108 = 882 J</div>
    <p>Trapesium: galat 1,5 J atau 100×1,5/882 = 0,170068%. Simpson dan Gauss: galat nol secara analitik, dengan kemungkinan sisa pembulatan pada komputer.</p>
    <h2>5. Kerja–energi</h2><div class="rumus">W = ½m(v₂²−v₁²); v₁=0 ⇒ v₂ = √(2W/m)<br>
    v₂,eksak = √(2×882/250) = 2,656313 m/s<br>v₂,trapesium = √(2×880,5/250) = 2,6540535 m/s</div>'''))
    awal=np.full(9,25.0); awal[0]=120; awal[-1]=30
    langkah1=awal.copy(); langkah1[1:-1]=awal[1:-1]+.4*(awal[2:]-2*awal[1:-1]+awal[:-2])
    rows=[]
    for urut,sebelum in [(1,awal),(2,langkah1)]:
        for i in range(1,8):
            kiri,tengah,kanan=sebelum[i-1:i+2]
            hasil=tengah+.4*(kanan-2*tengah+kiri)
            rows.append(f'<tr><td>{urut}</td><td>{i}</td><td>{angka(tengah)} + 0,4({angka(kanan)} − 2×{angka(tengah)} + {angka(kiri)})</td><td>{angka(hasil)}</td></tr>')
    bagian.append(halaman('Manual 3','Lembar kerja manual: FTCS','''
    <h2>1. Klasifikasi dan penurunan pembaruan</h2><p>Persamaan uₜ = αuₓₓ memiliki koefisien orde dua A = α = 0,00012; B = C = 0. Maka D = B²−AC = 0²−0,00012(0) = 0, sehingga parabolik.</p>
    <div class="rumus">uₜ ≈ (uᵢⁿ⁺¹−uᵢⁿ)/Δt; &nbsp; uₓₓ ≈ (uᵢ₊₁ⁿ−2uᵢⁿ+uᵢ₋₁ⁿ)/Δx²<br>
    ⇒ uᵢⁿ⁺¹ = uᵢⁿ + r(uᵢ₊₁ⁿ−2uᵢⁿ+uᵢ₋₁ⁿ), r = αΔt/Δx²</div>
    <h2>2. Parameter manual</h2><div class="rumus">Δx = L/N = 0,8/8 = 0,1 m<br>
    Δt maksimum = 0,5(0,1²)/(1,2×10⁻⁴) = 41,666667 s<br>Δt = 0,4(0,1²)/(1,2×10⁻⁴) = 33,333333 s</div>
    <p>Awal: [120; 25; 25; 25; 25; 25; 25; 25; 30]°C. Batas tetap 120°C dan 30°C. Setiap langkah memakai seluruh nilai dari waktu sebelumnya, bukan nilai yang baru diperbarui.</p>
    <h2>3. Substitusi seluruh titik interior, dua langkah</h2><table><thead><tr><th>n baru</th><th>i</th><th>Substitusi (°C)</th><th>Hasil (°C)</th></tr></thead><tbody>'''+''.join(rows)+'''</tbody></table>
    <h2>4. Parameter simulasi dan pembanding analitik</h2><p>N = 20 ⇒ Δx = 0,04 m. Untuk r=0,4: Δt = 5,333333 s; ceil(1500/Δt)=282 langkah; langkah terakhir 1500−281Δt=1,333333 s. Untuk r=0,55: Δt = 7,333333 s, 205 langkah, langkah terakhir 4 s.</p>
    <p>Keadaan tunak: u″=0 ⇒ u=ax+b. Dari u(0)=120 dan u(0,8)=30, b=120 dan a=(30−120)/0,8=−112,5, sehingga u∞(x)=120−112,5x. Ini pembanding jangka panjang, bukan solusi transien pada semua waktu.</p>'''))
    lcgrows=[]; x=7
    for k in range(1,6):
        lama=x; x=(9*x+5)%32; u=x/32
        lcgrows.append(f'<tr><td>{k}</td><td>(9×{lama}+5) mod 32 = {x}</td><td>{x}/32 = {angka(u)}</td><td>{angka(3*u*u+1)}</td></tr>')
    nilai=np.exp(-np.random.default_rng(42).uniform(0,2,100)**2)
    jumlah=nilai.sum(); kuadrat=(nilai**2).sum(); rata=nilai.mean(); s=nilai.std(ddof=1)
    bagian.append(halaman('Manual 4','Lembar kerja manual: Monte Carlo','''
    <h2>1. Iterasi LCG manual</h2><p>Xₙ₊₁=(9Xₙ+5) mod 32; X₀=7; U=X/32; f(U)=3U²+1.</p>
    <table><thead><tr><th>Langkah</th><th>Substitusi generator</th><th>Normalisasi U</th><th>f(U)</th></tr></thead><tbody>'''+''.join(lcgrows)+'''</tbody></table>
    <div class="rumus">Σf(U) = 1,046875+1,2373046875+2,41796875+1,3544921875+1,1875<br>= 7,244140625<br>Î = (1−0)Σf(U)/5 = 1,448828125<br>
    Ieksak = [x³+x]₀¹ = 2<br>Galat = |1,448828125−2| = 0,551171875<br>Galat relatif = 100×0,551171875/2 = 27,55859375%</div>
    <h2>2. Penurunan estimator integral Gaussian</h2><p>Untuk X seragam pada [a,b], E[f(X)] = ∫ₐᵇ f(x)dx/(b−a). Karena itu estimator integral adalah (b−a) × rata-rata f(X). Variansi rata-rata adalah σ²/N; mengganti σ dengan simpangan sampel s memberi SE=(b−a)s/√N.</p>
    <div class="rumus">I = ∫₀² exp(−x²) dx = (√π/2)erf(2) = 0,882081391<br>
    s² = [Σf² − (Σf)²/N]/(N−1)</div>
    <h2>3. Substitusi hasil sampel N=100, seed 42</h2>'''+f'''
    <div class="rumus">Σf = {jumlah:.10f}; &nbsp; Σf² = {kuadrat:.10f}<br>
    Rata-rata f = {jumlah:.10f}/100 = {rata:.10f}<br>
    s = √[({kuadrat:.10f} − {jumlah:.10f}²/100)/99] = {s:.10f}<br>
    Î = 2×{rata:.10f} = {2*rata:.10f}<br>
    SE = 2×{s:.10f}/√100 = {2*s/10:.10f}<br>
    Galat absolut = |{2*rata:.10f}−0,8820813908| = {abs(2*rata-.8820813907624215):.10f}</div>'''+'''
    <p>Nilai agregat sampel di atas berasal dari generator yang sama dengan kode, bukan hasil acak yang dikarang. Untuk N berikutnya, langkah estimator dan SE sama; tabel lengkap tersedia pada laporan analisis.</p>
    <h2>4. Penurunan rasio SE</h2><p>SE(4N)/SE(N) ≈ [σ/√(4N)]/[σ/√N] = 1/2. Hasil rata-rata 200 replikasi memberi rasio SE(N)/SE(4N) sebesar 1,9822; 2,0043; 2,0012. Rasio tidak tepat 2 karena s juga diperkirakan dari sampel.</p>'''))
    pel=pd.read_csv(AKAR/'hasil/soal3_peluruhan_500.csv')
    t0,t1,t2=pel.iloc[:3]['Sisa simulasi'].astype(int)
    bagian.append(halaman('Manual 5','Lembar kerja manual: peluruhan','''
    <h2>1. Penurunan solusi dan peluang peluruhan</h2><p>Dari dN/dt=−λN, integrasi dN/N=−λdt menghasilkan ln(N/N₀)=−λt dan N(t)=N₀exp(−λt). Pada waktu paruh, N(T½)/N₀=1/2, sehingga λ=ln(2)/T½.</p>
    <div class="rumus">λ = ln(2)/6,5 = 0,1066380278 jam⁻¹<br>
    Peluang bertahan selama Δt: qΔt=exp(−λΔt)<br>p=1−qΔt = 1−exp(−0,1066380278×0,2)<br>= 0,0211017805</div>
    <h2>2. Dua langkah stokastik dan pembanding</h2><p>Setiap langkah menggunakan Dₙ ∼ Binomial(Nₙ,p) dan Nₙ₊₁=Nₙ−Dₙ. Nilai D adalah realisasi acak; λ dan p tidak menentukan satu nilai D secara deterministik. Angka berikut diambil dari lintasan N₀=500 yang tersimpan pada CSV, dengan aliran seed yang sama seperti kode.</p>'''+f'''
    <div class="rumus">Langkah 1, t=0,2 jam:<br>D₀ ∼ Binomial(500; 0,0211017805), realisasi D₀={t0-t1}<br>N₁=500−{t0-t1}={t1}<br>
    Teori: 500 exp(−0,1066380278×0,2) = {pel.iloc[1]['Sisa teori']:.6f}<br><br>
    Langkah 2, t=0,4 jam:<br>D₁ ∼ Binomial({t1}; 0,0211017805), realisasi D₁={t1-t2}<br>N₂={t1}−{t1-t2}={t2}<br>
    Teori: 500 exp(−0,1066380278×0,4) = {pel.iloc[2]['Sisa teori']:.6f}</div>'''+'''
    <h2>3. Nilai teori pada 26 jam</h2><div class="rumus">26/6,5 = 4 waktu paruh ⇒ q = (1/2)⁴ = 1/16<br>
    E[N(26)] untuk 500 inti = 500/16 = 31,25 inti<br>E[N(26)] untuk 20.000 inti = 20.000/16 = 1250 inti</div>
    <p>Nilai 31,25 boleh tidak bulat karena merupakan harapan. Hasil simulasi akhir adalah 30 dan 1276 inti. Deviasi rata-rata waktu masing-masing sekitar 3,4780% dan 0,8904%; hitung sebagai rata-rata |Nsim−Nteori|/Nteori, bukan hanya galat pada waktu akhir.</p>
    <h2>4. Penurunan skala fluktuasi</h2><div class="rumus">N(t) ∼ Binomial(N₀,q) ⇒ Var[N(t)] = N₀q(1−q)<br>
    CV = √Var / E[N] = √((1−q)/(N₀q))<br>
    CV₅₀₀ = √(15/500) = 0,173205; &nbsp; CV₂₀₀₀₀ = √(15/20000) = 0,027386<br>
    Rasio CV = √(20000/500) = √40 = 6,324555</div>
    <p>Perhitungan ini menunjukkan skala relatif 1/√N₀. Perbandingan satu lintasan dapat berbeda karena sampling, sehingga kode juga menjalankan 200 replikasi.</p>'''))
    return bagian


if __name__ == "__main__":
    print(f"Bahan perhitungan tersedia: {len(manual())} bagian.")
