"""Rumus bertata matematis dan langkah perhitungan yang terurai."""
from pathlib import Path
from html import escape
import numpy as np
import pandas as pd
from latex2mathml.converter import convert
from utilitas_laporan import tabel, gambar, angka

AKAR=Path(__file__).resolve().parent

def rumus(latex: str) -> str:
    """Ubah rumus LaTeX menjadi MathML asli yang dapat dicetak browser."""
    return '<div class="persamaan">'+convert(latex,display='block')+'</div>'

def paragraf(teks: str) -> str:
    """Bungkus penjelasan langkah dalam paragraf."""
    return '<p>'+teks+'</p>'

def langkah(judul: str, penjelasan: str, *persamaan: str) -> str:
    """Urutkan tujuan langkah, rumus, substitusi, dan hasil hitung."""
    return '<div class="langkah"><h2>'+judul+'</h2>'+paragraf(penjelasan)+''.join(rumus(s) for s in persamaan)+'</div>'

def desimal(x: float, digit: int = 6) -> str:
    """Format angka Indonesia untuk masukan LaTeX."""
    return f'{x:.{digit}f}'.rstrip('0').rstrip('.').replace('.','{,}')

def susun(matriks: str, galat: str) -> list[tuple[str,str]]:
    """Susun uraian semua soal dengan notasi dan substitusi yang jelas."""
    isi=[]
    isi.append(('1. Diferensiasi: data dan penurunan rumus',
        langkah('a. Menetapkan data dan besaran yang dicari','Kecepatan adalah turunan posisi terhadap waktu. Nilai yang dicari adalah kecepatan pada t=2 s, dengan selang beda hingga h=0,2 s.',
            r's(t)=0{,}5t^3+2t^2\quad (\mathrm{m}),\qquad t=2\ \mathrm{s},\quad h=0{,}2\ \mathrm{s}',
            r'v(t)=s\prime(t)=1{,}5t^2+4t',r'v(2)=1{,}5(2)^2+4(2)=6+8=14\ \mathrm{m/s}')+
        langkah('b. Menurunkan rumus beda hingga','Deret Taylor posisi di sekitar t menjadi dasar pendekatan turunan. Suku lanjutan yang diabaikan menimbulkan galat pemotongan.',
            r's(t+h)=s(t)+hs\prime(t)+\frac{h^2}{2}s^{\prime\prime}(t)+\frac{h^3}{6}s^{\prime\prime\prime}(t)+\cdots',
            r's(t-h)=s(t)-hs\prime(t)+\frac{h^2}{2}s^{\prime\prime}(t)-\frac{h^3}{6}s^{\prime\prime\prime}(t)+\cdots',
            r'v_{\mathrm{maju}}(t)=\frac{s(t+h)-s(t)}{h}\quad [O(h)]',
            r'v_{\mathrm{mundur}}(t)=\frac{s(t)-s(t-h)}{h}\quad [O(h)]',
            r'v_{\mathrm{pusat}}(t)=\frac{s(t+h)-s(t-h)}{2h}\quad [O(h^2)]')+
        langkah('c. Menghitung semua nilai posisi yang diperlukan','Masukkan t+h=2,2; t=2; dan t−h=1,8 ke fungsi posisi. Nilai posisi ini dipakai kembali tanpa pembulatan tambahan.',
            r's(2{,}2)=0{,}5(2{,}2)^3+2(2{,}2)^2=5{,}324+9{,}68=15{,}004\ \mathrm{m}',
            r's(2)=0{,}5(2)^3+2(2)^2=4+8=12\ \mathrm{m}',
            r's(1{,}8)=0{,}5(1{,}8)^3+2(1{,}8)^2=2{,}916+6{,}48=9{,}396\ \mathrm{m}')))
    isi.append(('2. Diferensiasi: substitusi dan galat tiap metode',
        langkah('a. Selisih maju','Gunakan perubahan posisi dari t=2 s ke t=2,2 s, kemudian bagi dengan h.',
            r'v_{\mathrm{maju}}(2)=\frac{s(2{,}2)-s(2)}{0{,}2}',
            r'=\frac{15{,}004-12}{0{,}2}=\frac{3{,}004}{0{,}2}=15{,}02\ \mathrm{m/s}')+
        langkah('b. Selisih mundur','Gunakan perubahan posisi dari t=1,8 s ke t=2 s. Penyebut tetap h karena kedua waktu berjarak 0,2 s.',
            r'v_{\mathrm{mundur}}(2)=\frac{s(2)-s(1{,}8)}{0{,}2}',
            r'=\frac{12-9{,}396}{0{,}2}=\frac{2{,}604}{0{,}2}=13{,}02\ \mathrm{m/s}')+
        langkah('c. Selisih pusat','Gunakan posisi di kedua sisi t=2 s. Jarak waktu total adalah 2h=0,4 s.',
            r'v_{\mathrm{pusat}}(2)=\frac{s(2{,}2)-s(1{,}8)}{2(0{,}2)}',
            r'=\frac{15{,}004-9{,}396}{0{,}4}=\frac{5{,}608}{0{,}4}=14{,}02\ \mathrm{m/s}')+
        langkah('d. Membandingkan dengan turunan analitik','Hitung selisih terhadap 14 m/s. Galat relatif memakai nilai analitik sebagai penyebut.',
            r'E_a=|v_{\mathrm{numerik}}-v_{\mathrm{analitik}}|,\qquad E_r=\frac{E_a}{|v_{\mathrm{analitik}}|}\times100\%',
            r'E_{a,\mathrm{maju}}=1{,}02,\quad E_{a,\mathrm{mundur}}=0{,}98,\quad E_{a,\mathrm{pusat}}=0{,}02\quad (\mathrm{m/s})',
            r'E_{r,\mathrm{maju}}=\frac{1{,}02}{14}\times100\%=7{,}285714\%',
            r'E_{r,\mathrm{mundur}}=7\%,\qquad E_{r,\mathrm{pusat}}=0{,}142857\%')+
        paragraf('Selisih pusat memiliki galat terkecil karena suku galat orde pertama saling menghapus. Hasil ini berlaku untuk fungsi dan selang h yang diberikan.')))
    rows=[]
    for x in range(7):
        rows.append(f'<tr><td>{x}</td><td>'+rumus(fr'F({x})=120+15({x})-1{{,}}5({x})^2={desimal(120+15*x-1.5*x*x)}')+'</td></tr>')
    isi.append(('3. Integrasi: titik pembagi dan nilai gaya',
        langkah('a. Menentukan titik pembagi','Integral kerja dihitung pada interval 0 sampai 6 meter. Enam subinterval seragam menghasilkan tujuh titik evaluasi.',
            r'W=\int_0^6F(x)\,dx,\qquad F(x)=120+15x-1{,}5x^2\quad (\mathrm{N})',
            r'\Delta x=\frac{b-a}{n}=\frac{6-0}{6}=1\ \mathrm{m}',
            r'x_i=a+i\Delta x=0+i(1),\qquad i=0,1,\ldots,6')+
        '<h2>b. Substitusi setiap titik pada fungsi gaya</h2>'+paragraf('Kolom kanan memperlihatkan substitusi penuh, bukan hanya hasil akhir. Setiap nilai gaya bersatuan newton.')+
        '<table class="tabel-rumus"><thead><tr><th>x (m)</th><th>Substitusi dan hasil F(x) (N)</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table>'+
        paragraf('Daftar gaya yang sama dipakai untuk trapesium dan Simpson. Dengan demikian, perbedaan hasil kedua metode berasal dari bobot dan bentuk pendekatan integrasinya, bukan dari data gaya yang berbeda.')))
    eq=[]
    for i in range(6):
        f=120+15*i-1.5*i*i;g=120+15*(i+1)-1.5*(i+1)**2
        eq.append(fr'W_{i}=\frac{{1}}{{2}}\left({desimal(f)}+{desimal(g)}\right)={desimal((f+g)/2)}\ \mathrm{{J}}')
    isi.append(('4. Trapesium: luas setiap sel dan penjumlahan',
        langkah('a. Rumus luas trapesium','Pada satu sel, kurva gaya didekati garis lurus. Kerja pada sel tersebut sama dengan lebar sel dikalikan rata-rata gaya kedua ujung.',
            r'W_i=\frac{\Delta x}{2}\left[F(x_i)+F(x_{i+1})\right]',
            r'W_T=\sum_{i=0}^{n-1}W_i')+
        langkah('b. Menghitung enam sel','Dengan Δx=1 m, hitung luas sel [0,1], [1,2], sampai [5,6] secara berurutan.',*eq)+
        langkah('c. Menjumlahkan dan menilai galat','Jumlahkan seluruh kerja per sel, lalu bandingkan dengan integral analitik 882 J.',
            r'W_T=126{,}75+138{,}75+147{,}75+153{,}75+156{,}75+156{,}75',
            r'W_T=880{,}5\ \mathrm{J}',
            r'E_a=|880{,}5-882|=1{,}5\ \mathrm{J}',
            r'E_r=\frac{1{,}5}{882}\times100\%=0{,}170068\%')))
    isi.append(('5. Simpson 1/3: bobot dan substitusi bertahap',
        langkah('a. Memeriksa syarat dan rumus','Simpson 1/3 mengintegralkan interpolan kuadratik setiap dua sel. Karena n=6 genap, rumus komposit dapat dipakai.',
            r'W_S=\frac{\Delta x}{3}\left[F_0+F_6+4(F_1+F_3+F_5)+2(F_2+F_4)\right]')+
        langkah('b. Memisahkan kelompok bobot','Titik ujung mendapat bobot satu, titik interior berindeks ganjil bobot empat, dan titik interior berindeks genap bobot dua.',
            r'F_0+F_6=120+156=276',
            r'F_1+F_3+F_5=133{,}5+151{,}5+157{,}5=442{,}5',
            r'F_2+F_4=144+156=300')+
        langkah('c. Mengalikan bobot, menjumlahkan, dan membagi','Masukkan kelompok-kelompok tersebut beserta Δx=1 m.',
            r'W_S=\frac{1}{3}\left[276+4(442{,}5)+2(300)\right]',
            r'=\frac{276+1770+600}{3}=\frac{2646}{3}=882\ \mathrm{J}',
            r'E_a=|882-882|=0\ \mathrm{J},\qquad E_r=0\%')+
        paragraf('Simpson eksak untuk polinomial hingga derajat tiga. Fungsi gaya berderajat dua, sehingga hasilnya sama dengan integral analitik, selain kemungkinan galat pembulatan komputer.')))
    isi.append(('6. Gauss–Legendre: transformasi dan evaluasi titik',
        langkah('a. Memindahkan interval fisik ke interval baku','Titik baku Gauss berada pada [−1,1]. Gunakan variabel ξ agar tidak tertukar dengan waktu t.',
            r'x=\frac{a+b}{2}+\frac{b-a}{2}\xi=3+3\xi,\qquad dx=3\,d\xi',
            r'W=3\int_{-1}^{1}F(3+3\xi)\,d\xi')+
        langkah('b. Menentukan titik dan bobot','Untuk Gauss dua titik, kedua bobot bernilai satu. Transformasi menghasilkan dua titik di dalam interval [0,6].',
            r'\xi_1=-\frac{1}{\sqrt3},\quad \xi_2=\frac{1}{\sqrt3},\quad w_1=w_2=1',
            r'x_1=3-\sqrt3,\qquad x_2=3+\sqrt3')+
        langkah('c. Menyederhanakan nilai gaya pada kedua titik','Kembangkan kuadrat terlebih dahulu, lalu gabungkan suku konstan dan suku akar.',
            r'F(3\pm\sqrt3)=120+15(3\pm\sqrt3)-1{,}5(3\pm\sqrt3)^2',
            r'(3\pm\sqrt3)^2=12\pm6\sqrt3',
            r'F(3\pm\sqrt3)=120+45\pm15\sqrt3-18\mp9\sqrt3',
            r'F(3\pm\sqrt3)=147\pm6\sqrt3')+
        langkah('d. Menjumlahkan hasil berbobot','Faktor 3 berasal dari dx=3 dξ dan wajib ikut pada hasil.',
            r'W_G=3\left[w_1F(x_1)+w_2F(x_2)\right]',
            r'=3\left[(147-6\sqrt3)+(147+6\sqrt3)\right]=882\ \mathrm{J}')+
        paragraf('Suku akar saling menghapus. Gauss dua titik eksak hingga derajat tiga, sehingga integral gaya kuadratik ini tepat.')))
    isi.append(('7. Integral analitik dan teorema kerja–energi',
        langkah('a. Mengintegralkan tiap suku gaya','Integral analitik dihitung langsung dari aturan pangkat. Hasil ini menjadi pembanding metode numerik.',
            r'W=\int_0^6(120+15x-1{,}5x^2)\,dx',
            r'=\left[120x+\frac{15}{2}x^2-\frac{1{,}5}{3}x^3\right]_0^6',
            r'=120(6)+7{,}5(6)^2-0{,}5(6)^3',
            r'=720+270-108=882\ \mathrm{J}')+
        langkah('b. Menyelesaikan persamaan energi terhadap kecepatan','Kerja total sama dengan perubahan energi kinetik. Karena kecepatan awal nol, persamaan dapat diselesaikan dengan akar positif.',
            r'W=\frac12m(v_2^2-v_1^2),\qquad v_1=0',
            r'v_2=\sqrt{\frac{2W}{m}}',
            r'v_{2,\mathrm{analitik}}=\sqrt{\frac{2(882)}{250}}=2{,}656313\ \mathrm{m/s}',
            r'v_{2,T}=\sqrt{\frac{2(880{,}5)}{250}}=2{,}654054\ \mathrm{m/s}')+
        paragraf('Simpson dan Gauss memberikan kecepatan akhir yang sama dengan analitik. Galat trapesium pada kerja juga merambat ke kecepatan akhir melalui fungsi akar kuadrat.')+
        tabel('soal1_tabel.csv')))
    isi.append(('8. Grafik dan interpretasi diferensiasi–integrasi',gambar('soal1_gaya.png','Gambar 1. Gaya, area kerja, dan pendekatan trapesium.','sedang')+gambar('soal1_galat.png','Gambar 2. Galat absolut tiap metode pada skala logaritmik.')+paragraf('Trapesium memiliki galat akibat kelengkungan gaya. Galat nol pada integrasi Simpson dan Gauss digambar pada 10⁻¹⁴ hanya agar terlihat pada sumbu logaritmik; nilai tabel tetap nol.')))
    isi.append(('9. FTCS: klasifikasi, penurunan, dan selang waktu',
        langkah('a. Mengklasifikasikan persamaan','Bagian orde dua dari persamaan panas hanya memuat turunan kedua terhadap ruang. Diskriminan mengikuti konvensi A uₓₓ+B uₓₜ+C uₜₜ.',
            r'\frac{\partial u}{\partial t}=\alpha\frac{\partial^2u}{\partial x^2},\quad A=\alpha,\ B=0,\ C=0',
            r'D=B^2-AC=0^2-(1{,}2\times10^{-4})(0)=0\quad\Rightarrow\quad\mathrm{parabolik}')+
        langkah('b. Menurunkan skema FTCS','Gunakan beda maju untuk waktu dan beda pusat untuk ruang, kemudian kalikan dengan Δt dan susun ulang.',
            r'\frac{u_i^{n+1}-u_i^n}{\Delta t}=\alpha\frac{u_{i+1}^n-2u_i^n+u_{i-1}^n}{(\Delta x)^2}',
            r'r=\frac{\alpha\Delta t}{(\Delta x)^2},\qquad u_i^{n+1}=u_i^n+r(u_{i+1}^n-2u_i^n+u_{i-1}^n)',
            r'u_i^{n+1}=r u_{i-1}^n+(1-2r)u_i^n+r u_{i+1}^n')+
        langkah('c. Menghitung Δx dan Δt maksimum untuk N=8','N menyatakan jumlah sel sehingga terdapat sembilan titik, i=0 sampai 8. Syarat kestabilan FTCS adalah r≤0,5.',
            r'\Delta x=\frac{L}{N}=\frac{0{,}8}{8}=0{,}1\ \mathrm{m}',
            r'\Delta t_{\max}=\frac{0{,}5(\Delta x)^2}{\alpha}=\frac{0{,}5(0{,}1)^2}{1{,}2\times10^{-4}}',
            r'=\frac{0{,}005}{1{,}2\times10^{-4}}\approx41{,}67\ \mathrm{s}')+
        langkah('d. Memilih r=0,4 untuk perhitungan manual','Nilai ini memenuhi syarat kestabilan. Δt diperoleh dari r, bukan ditentukan terpisah.',
            r'\Delta t=\frac{0{,}4(0{,}1)^2}{1{,}2\times10^{-4}}=\frac{0{,}004}{1{,}2\times10^{-4}}\approx33{,}33\ \mathrm{s}')))
    awal=np.full(9,25.0);awal[0]=120;awal[-1]=30
    pertama=awal.copy();pertama[1:-1]=.4*awal[:-2]+.2*awal[1:-1]+.4*awal[2:]
    kedua=pertama.copy();kedua[1:-1]=.4*pertama[:-2]+.2*pertama[1:-1]+.4*pertama[2:]
    np.testing.assert_allclose(kedua[1:-1],[70.6,40.2,25,25,25,25.8,27.4])
    for n,data in [(1,awal),(2,pertama)]:
        waktu='33{,}33' if n==1 else '66{,}67'
        intro=langkah('a. Menetapkan bobot dan kondisi yang digunakan',
            'Dengan r=0,4, bobot titik tengah adalah 1−2r=0,2. Semua nilai pada ruas kanan berasal dari langkah waktu sebelumnya. Batas kiri 120°C dan kanan 30°C selalu tetap.',
            r'u_i^{n+1}=0{,}4u_{i-1}^{n}+0{,}2u_i^n+0{,}4u_{i+1}^{n}',
            (r'u_i^0=25^\circ\mathrm{C}\ (i=1,\ldots,7),\quad u_0^n=120^\circ\mathrm{C},\quad u_8^n=30^\circ\mathrm{C}' if n==1 else r'(u_0^1,\ldots,u_8^1)=(120;63;25;25;25;25;25;27;30)^\circ\mathrm{C}'))
        hitung=[]
        for i in range(1,8):
            kiri,tengah,kanan=data[i-1:i+2];a,b,c=.4*kiri,.2*tengah,.4*kanan
            eq=fr'u_{i}^{n}=0{{,}}4({desimal(kiri)})+0{{,}}2({desimal(tengah)})+0{{,}}4({desimal(kanan)})'
            eq2=fr'={desimal(a)}+{desimal(b)}+{desimal(c)}={desimal(a+b+c)}^\circ\mathrm{{C}}'
            hitung.append('<div class="hitung-titik"><p class="nama-titik">Titik i='+str(i)+'</p>'+rumus(eq+' '+eq2)+'</div>')
        isi.append((f'{9+n}. FTCS: langkah waktu '+('pertama' if n==1 else 'kedua'),
            paragraf('Waktu pengamatan:')+rumus(fr't_{n}={n}\Delta t\approx {waktu}\ \mathrm{{s}}')+
            intro+'<h2>b. Substitusi seluruh titik interior</h2>'+''.join(hitung)+
            paragraf('Setiap baris menunjukkan tiga kontribusi tetangga, hasil perkalian masing-masing bobot, lalu suhu baru. Tidak ada nilai baru yang digunakan untuk memperbarui titik lain pada langkah yang sama.')))
    isi.append(('12. FTCS: rekapitulasi dan simulasi hingga 1500 s',
        '<h2>a. Rekapitulasi dua langkah manual</h2>'+tabel('soal2_manual.csv')+
        langkah('b. Menghitung parameter simulasi N=20','Kerapatan grid berubah sehingga Δt harus dihitung ulang dari r. Untuk r=0,4:',
            r'\Delta x=\frac{0{,}8}{20}=0{,}04\ \mathrm{m}',
            r'\Delta t=\frac{0{,}4(0{,}04)^2}{1{,}2\times10^{-4}}=5{,}333333\ \mathrm{s}',
            r'M=\left\lceil\frac{1500}{5{,}333333\ldots}\right\rceil=282\ \mathrm{langkah}',
            r'\Delta t_{\mathrm{akhir}}=1500-281\left(\frac{16}{3}\right)=\frac43\ \mathrm{s}',
            r'r_{\mathrm{akhir}}=\frac{(1{,}2\times10^{-4})(4/3)}{(0{,}04)^2}=0{,}1')+
        langkah('c. Menentukan pembanding keadaan tunak','Saat keadaan tunak, turunan waktu nol. Integrasikan u″=0 dua kali dan gunakan kedua batas.',
            r'u_\infty(x)=ax+b,\quad b=120,\quad a=\frac{30-120}{0{,}8}=-112{,}5',
            r'u_\infty(x)=120-112{,}5x')+
        paragraf('Pada 1500 s, selisih maksimum hasil stabil terhadap keadaan tunak sekitar 3,926239°C. Selisih ini masih mengandung transien fisik, sehingga tidak dapat seluruhnya disebut galat numerik.')))
    isi.append(('13. FTCS: kestabilan dan interpretasi grafik',
        langkah('a. Menilai pertumbuhan gangguan','Substitusikan gangguan Fourier pada skema. Rata-rata gangguan harus tidak diperbesar dari satu langkah ke langkah berikutnya.',
            r'e_i^n=G^n e^{\mathrm{i}kx_i},\qquad G=1-4r\sin^2\left(\frac{k\Delta x}{2}\right)',
            r'|G|\le1\ \mathrm{untuk\ semua\ mode}\quad\Rightarrow\quad 0\le r\le\frac12')+
        gambar('soal2_stabil.png','Gambar 3. Profil dan heatmap FTCS stabil, r=0,4.','grafik-kecil')+
        gambar('soal2_tidak_stabil.png','Gambar 4. Osilasi tidak fisik pada r=0,55.','grafik-kecil')+
        paragraf('Pada r=0,55, mode dengan sin² mendekati satu mempunyai G≈−1,2. Tanda negatif memunculkan pergantian tanda/zig-zag; |G|>1 membuat amplitudo membesar. Galat pembulatan dan komponen frekuensi tinggi ikut diperkuat. Kasus stabil tetap pada rentang 25–120°C.')))
    lcg=[];x=7
    for i in range(1,6):
        lama=x;mentah=9*x+5;x=mentah%32;u=x/32
        lcg.append(langkah(f'Langkah {i}',f'Gunakan X sebelumnya={lama}. Ambil sisa pembagian hasil terhadap 32, lalu normalisasi.',
            fr'X_{i}=(9({lama})+5)\bmod32={mentah}\bmod32={x}',
            fr'U_{i}=\frac{{{x}}}{{32}}={desimal(u,8)},\quad f(U_{i})=3({desimal(u,8)})^2+1={desimal(3*u*u+1,10)}'))
    isi.append(('14. LCG: lima iterasi lengkap','<p>Parameter generator: a=9, c=5, modulus m=32, seed X₀=7. Fungsi integran adalah f(x)=3x²+1.</p>'+''.join(lcg)))
    isi.append(('15. LCG: estimasi integral dan pembanding analitik',
        langkah('a. Menjumlahkan nilai fungsi','Kelima nilai fungsi yang telah dihitung dijumlahkan tanpa pembulatan antara.',
            r'\sum_{i=1}^{5}f(U_i)=1{,}046875+1{,}2373046875+2{,}41796875',
            r'\qquad+1{,}3544921875+1{,}1875=7{,}244140625')+
        langkah('b. Menghitung estimator rata-rata','Panjang interval [0,1] bernilai satu. Oleh karena itu estimasi integral sama dengan rata-rata nilai fungsi.',
            r'\widehat I=(b-a)\frac{1}{N}\sum_{i=1}^Nf(U_i)',
            r'\widehat I=(1-0)\frac{7{,}244140625}{5}=1{,}448828125')+
        langkah('c. Menghitung integral analitik dan galat','Integralkan fungsi polinomial dengan aturan pangkat, lalu bandingkan dengan estimator.',
            r'I=\int_0^1(3x^2+1)\,dx=[x^3+x]_0^1=2',
            r'E_a=|1{,}448828125-2|=0{,}551171875',
            r'E_r=\frac{0{,}551171875}{2}\times100\%=27{,}55859375\%')+
        paragraf('Sampel hanya lima dan modulus generator kecil, sehingga interval tidak terwakili dengan baik. Penyimpangan satu realisasi tidak cukup untuk membuktikan bahwa estimator selalu bias.')))
    rng=np.random.default_rng(42);f=np.exp(-rng.uniform(0,2,100)**2);s=f.std(ddof=1);a=f.sum();b=(f*f).sum()
    isi.append(('16. Monte Carlo: penurunan estimator dan SE',
        langkah('a. Menghubungkan integral dan nilai harapan','Untuk X seragam pada [a,b], rapat peluangnya 1/(b−a). Ganti nilai harapan dengan rata-rata sampel.',
            r'\mathbb E[f(X)]=\frac{1}{b-a}\int_a^bf(x)\,dx',
            r'\widehat I=(b-a)\overline f,\qquad \overline f=\frac{1}{N}\sum_{i=1}^Nf(X_i)')+
        langkah('b. Menghitung simpangan sampel dan galat baku','Penyebut N−1 dipakai pada variansi sampel. Galat baku mengukur skala variasi estimator, bukan galat aktual satu realisasi.',
            r's^2=\frac{\sum_{i=1}^N(f_i-\overline f)^2}{N-1}=\frac{\sum f_i^2-(\sum f_i)^2/N}{N-1}',
            r'\mathrm{SE}=(b-a)\frac{s}{\sqrt N}=\frac{2s}{\sqrt N}')+
        langkah('c. Menetapkan nilai analitik integral Gaussian','Integran tidak memiliki antiturunan elementer. Fungsi erf memberi nilai analitik untuk pembanding.',
            r'I=\int_0^2e^{-x^2}\,dx=\frac{\sqrt\pi}{2}\operatorname{erf}(2)=0{,}8820813908')+
        paragraf('Generator NumPy menggunakan seed 42. Untuk setiap N, sampel seragam pada [0,2] diubah menjadi fᵢ=exp(−xᵢ²), kemudian dihitung jumlah, rata-rata, simpangan, estimasi, dan SE.')))
    isi.append(('17. Monte Carlo: substitusi N=100 dan seluruh ukuran',
        langkah('a. Menjumlahkan data sampel','Untuk 100 sampel pertama dari generator seed 42, diperoleh jumlah berikut. Perhitungan program memakai presisi penuh; angka tampilan dibulatkan.',
            fr'\sum f_i={desimal(a,10)},\qquad \sum f_i^2={desimal(b,10)}',
            fr'\overline f=\frac{{{desimal(a,10)}}}{{100}}={desimal(f.mean(),10)}')+
        langkah('b. Menghitung simpangan, estimasi, dan SE','Masukkan jumlah kuadrat dan kuadrat jumlah pada rumus variansi sampel; kemudian ambil akar.',
            fr's=\sqrt{{\frac{{{desimal(b,10)}-({desimal(a,10)})^2/100}}{{99}}}}={desimal(s,10)}',
            fr'\widehat I=2({desimal(f.mean(),10)})={desimal(2*f.mean(),10)}',
            fr'\mathrm{{SE}}=\frac{{2({desimal(s,10)})}}{{\sqrt{{100}}}}={desimal(2*s/10,10)}',
            fr'E_a=|{desimal(2*f.mean(),10)}-0{{,}}8820813908|={desimal(abs(2*f.mean()-.8820813907624215),10)}')+
        '<h2>c. Mengulangi prosedur untuk setiap N</h2>'+tabel('soal3_konvergensi.csv')+
        paragraf('Untuk N=1000, 10000, dan 100000, prosedur yang sama diulang dengan sampel baru dari generator yang diteruskan. Galat absolut tidak harus menurun monoton karena hasil estimator acak.')))
    isi.append(('18. Monte Carlo: replikasi dan hukum akar sampel',
        langkah('a. Menurunkan rasio SE','Jika simpangan populasi tetap, SE berbanding terbalik dengan akar N. Empat kali sampel memberi sekitar setengah SE.',
            r'\frac{\mathrm{SE}(4N)}{\mathrm{SE}(N)}\approx\frac{\sigma/\sqrt{4N}}{\sigma/\sqrt N}=\frac12')+
        paragraf('Untuk tiap N=100,400,1600,6400, lakukan 200 replikasi dengan seed 2026. Hitung SE setiap replikasi, rata-ratakan SE, hitung simpangan empiris dari 200 estimasi, lalu bagi rata-rata SE ukuran sebelumnya dengan ukuran kini.')+
        tabel('soal3_replikasi.csv')+
        rumus(r'R_1=\frac{0{,}06849957}{0{,}034557112}\approx1{,}9822,\quad R_2\approx2{,}0043,\quad R_3\approx2{,}0012')+
        gambar('soal3_konvergensi.png','Gambar 5. SE dan garis acuan 1/√N.','sedang')+
        paragraf('Rasio mendekati dua sesuai teori. Daftar utama naik 10× sehingga rasio SE yang diharapkan √10≈3,1623, bukan dua.')))
    isi.append(('19. Peluruhan: menurunkan solusi dan probabilitas',
        langkah('a. Menyelesaikan persamaan peluruhan','Jumlah inti berkurang sebanding jumlah inti yang masih ada. Pisahkan variabel lalu integralkan dari N₀ ke N(t).',
            r'\frac{dN}{dt}=-\lambda N\quad\Rightarrow\quad\frac{dN}{N}=-\lambda\,dt',
            r'\int_{N_0}^{N(t)}\frac{dN}{N}=-\lambda\int_0^t dt',
            r'\ln\frac{N(t)}{N_0}=-\lambda t\quad\Rightarrow\quad N(t)=N_0e^{-\lambda t}')+
        langkah('b. Menghitung konstanta dari waktu paruh','Pada satu waktu paruh, jumlah harapan tinggal separuh. Gunakan T½=6,5 jam.',
            r'\frac12=e^{-\lambda T_{1/2}}\quad\Rightarrow\quad\lambda=\frac{\ln2}{T_{1/2}}',
            r'\lambda=\frac{\ln2}{6{,}5}=0{,}1066380278\ \mathrm{jam}^{-1}')+
        langkah('c. Menghitung peluang per langkah','Peluang bertahan selama Δt adalah exp(−λΔt). Peluang meluruh merupakan komplemennya.',
            r'p=1-e^{-\lambda\Delta t}',
            r'p=1-e^{-(0{,}1066380278)(0{,}2)}=0{,}0211017805')+
        paragraf('Probabilitas dihitung dengan eksponensial tepat. Tidak digunakan pendekatan p≈λΔt. Pada setiap langkah, jumlah inti meluruh D diambil dari Binomial(N tersisa,p). Nilai acak D tidak ditentukan hanya oleh nilai harapannya.')))
    for pop in (500,20000):
        d=pd.read_csv(AKAR/f'hasil/soal3_peluruhan_{pop}.csv');bagian=[]
        for k in (1,2):
            sebelum=int(d.iloc[k-1]['Sisa simulasi']);sesudah=int(d.iloc[k]['Sisa simulasi']);meluruh=sebelum-sesudah
            bagian.append(langkah(f'{"a" if k==1 else "b"}. Langkah {k}',
                f'Waktu t={str(k*0.2).replace(".",",")} jam. Mulai dengan {sebelum} inti tersisa. Nilai D berikut diambil dari lintasan hasil program dengan seed yang ditetapkan, bukan diganti dengan rata-rata distribusi.',
                fr'D_{k-1}\sim\operatorname{{Binomial}}({sebelum},0{{,}}0211017805),\quad D_{k-1}={meluruh}',
                fr'N_{k}=N_{k-1}-D_{k-1}={sebelum}-{meluruh}={sesudah}',
                fr'N_{{\mathrm{{teori}}}}({desimal(k*.2)})={pop}e^{{-(0{{,}}1066380278)({desimal(k*.2)})}}',
                fr'\qquad={desimal(d.iloc[k]["Sisa teori"])}\ \mathrm{{inti}}'))
        isi.append((f'{20 if pop==500 else 21}. Peluruhan: dua langkah untuk N₀={pop}',
            paragraf('Setiap inti bertahan atau meluruh secara acak. Distribusi binomial menghitung jumlah yang meluruh sekaligus tanpa melakukan loop per inti.')+''.join(bagian)+
            langkah('c. Pembanding pada waktu akhir 26 jam','Empat waktu paruh telah berlalu, sehingga fraksi harapan yang bertahan adalah 1/16.',
                r'\frac{26}{6{,}5}=4,\qquad q=\left(\frac12\right)^4=\frac1{16}',
                fr'\mathbb E[N(26)]={pop}\left(\frac1{{16}}\right)={desimal(pop/16)}\ \mathrm{{inti}}',
                fr'N_{{\mathrm{{simulasi}}}}(26)={int(d.iloc[-1]["Sisa simulasi"])}\ \mathrm{{inti}}')+
            paragraf('Nilai harapan dapat tidak bulat. Jumlah inti pada satu simulasi selalu bulat dan tidak harus persis sama dengan nilai harapan.')))
    isi.append(('22. Peluruhan: deviasi, fluktuasi, dan grafik',
        langkah('a. Mendefinisikan deviasi rata-rata','Hitung galat relatif pada tiap waktu pengamatan, kemudian rata-ratakan termasuk waktu awal.',
            r'\overline d=\frac1K\sum_{k=1}^K\frac{|N_{\mathrm{sim}}(t_k)-N_{\mathrm{teori}}(t_k)|}{N_{\mathrm{teori}}(t_k)}')+
        tabel('soal3_peluruhan_ringkasan.csv')+
        langkah('b. Menurunkan fluktuasi relatif','Pada waktu tetap, N(t) berdistribusi binomial dengan peluang bertahan q. Koefisien variasi adalah simpangan dibagi nilai harapan.',
            r'\mathbb E[N]=N_0q,\quad\operatorname{Var}(N)=N_0q(1-q)',
            r'\mathrm{CV}=\frac{\sqrt{N_0q(1-q)}}{N_0q}=\sqrt{\frac{1-q}{N_0q}}\propto\frac1{\sqrt{N_0}}',
            r'\mathrm{CV}_{500}=\sqrt{\frac{15}{500}}=0{,}173205,\quad\mathrm{CV}_{20000}=\sqrt{\frac{15}{20000}}=0{,}027386',
            r'\frac{\mathrm{CV}_{500}}{\mathrm{CV}_{20000}}=\sqrt{\frac{20000}{500}}=\sqrt{40}\approx6{,}3246')+
        gambar('soal3_peluruhan.png','Gambar 6. Simulasi binomial dibandingkan dengan kurva harapan.','grafik-kecil')+
        paragraf('Kolom deviasi dan CV pada tabel berupa fraksi. Satu lintasan memberi deviasi rata-rata 3,4780% dan 0,8904%. Rata-rata 200 replikasi sekitar 7,1489% dan 1,0083%; perbedaan ini merupakan variasi sampling.')))
    isi.append(('23. Kesimpulan, sumber galat, dan kontribusi',galat+
        '<h2>Kesimpulan</h2>'+paragraf('Beda pusat paling teliti pada h yang digunakan. Simpson dan Gauss memperoleh kerja analitik 882 J. FTCS membutuhkan r≤0,5; pelanggaran syarat tersebut memperbesar gangguan. SE Monte Carlo mengikuti 1/√N dan fluktuasi relatif peluruhan mengikuti 1/√N₀.')+
        '<h2>Pembagian kontribusi</h2>'+matriks+
        '<h2>Reproduksibilitas</h2>'+paragraf('Jalankan python run_all.py untuk seluruh perhitungan. Seed integrasi 42, replikasi 2026, dan peluruhan 123. Semua riwayat FTCS, tabel replikasi, dan lintasan peluruhan tersedia pada CSV di folder hasil/. Grafik disimpan sebagai PNG 200 dpi.')))
    return isi

if __name__=='__main__':
    print('Bahan rumus siap; jalankan buat_dokumen_akhir.py untuk menyusun laporan.')
