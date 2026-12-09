"""Bangun luaran akhir dengan sampul ITSB dan daftar isi bernomor halaman."""
from pathlib import Path
from html import escape
import base64
import re
import numpy as np
import pandas as pd
from utilitas_laporan import tabel, gambar, angka

AKAR = Path(__file__).resolve().parent
LAPORAN = AKAR/'laporan'
TAHUN = 2026
REPOSITORI_URL = 'https://github.com/duartypereira6-max/komputasi-ilmiah'
COLAB_URL = 'https://colab.research.google.com/github/duartypereira6-max/komputasi-ilmiah/blob/main/notebook_lengkap.ipynb'
ANGGOTA = (
    ('M. Fitrah Aidil Harahap', '52250031', 'Soal 1: diferensiasi, integrasi, dan kerja–energi'),
    ('Paskalis Farelnata Zamasi', '52250043', 'Soal 2: difusi panas 1D dengan FTCS'),
    ('Carol Dupino Pereira', '52250051', 'Soal 3: Monte Carlo dan peluruhan radioaktif'),
)
LOGO_URL = 'https://github.com/caroldupinopereira-cmyk/Logo_ITSB/blob/main/WhatsApp%20Image%202026-10-08%20at%2011.43.35.jpeg'
GAYA = '''
*{box-sizing:border-box}body{margin:0;background:#e5e7eb;color:#111;font:11pt/1.46 'Times New Roman',serif}
.alat{position:sticky;top:0;z-index:5;background:#172c3c;color:white;font:14px Arial;padding:12px 24px;display:flex;justify-content:space-between;align-items:center}button{padding:9px 18px;cursor:pointer}
.halaman{width:210mm;min-height:297mm;margin:20px auto;background:white;padding:23mm 22mm 22mm 27mm;box-shadow:0 1px 10px #0002}
.akses-kode{margin-top:20px;border-top:1px solid #bbb;padding-top:8px}.tautan-aksi{display:inline-block;border:1px solid #777;padding:7px 9px;margin:3px 3px 3px 0;color:#143e66;text-decoration:underline;font-weight:bold;font-size:10pt}.alamat-web{font:8.5pt/1.5 Arial,sans-serif;overflow-wrap:anywhere}.label-soal{text-align:center;font-weight:bold;font-size:11pt;margin:0 0 7px}.kepala{font:8pt Arial;border-bottom:1px solid #ccc;padding-bottom:7px;margin-bottom:16px;color:#444}
h1{font-size:15pt;text-align:center;margin:0 0 18px;line-height:1.35}h2{font-size:11.5pt;margin:15px 0 7px}h3{font-size:11pt;margin:12px 0 6px}p{margin:7px 0 10px;text-align:justify}li{margin:5px 0}
.rumus{font-family:'Cambria Math','Times New Roman',serif;font-size:10.7pt;line-height:1.68;background:#f7f7f7;border-left:2px solid #777;padding:10px 12px;margin:12px 0;break-inside:avoid}
table{border-collapse:collapse;width:100%;font-size:8.4pt;line-height:1.32;margin:11px 0 14px;font-variant-numeric:tabular-nums}th,td{border:1px solid #bbb;padding:6px 5px;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#eee}thead{display:table-header-group}tr{break-inside:avoid}
figure{margin:12px 0 16px;break-inside:avoid}figure img{display:block;width:100%;height:auto;max-height:88mm;object-fit:contain}figure.sedang img{max-height:90mm}figure.grafik-kecil img{max-height:59mm}figcaption{font-size:9pt;text-align:center;margin-top:6px}
.muted{font-size:9pt;color:#444}.catatan{border:1px solid #ccc;padding:10px;font-size:10pt;margin:12px 0}code{font-size:9pt}.kicker{display:none}h1,h2,h3{break-after:avoid}
.sampul{position:relative;text-align:center;padding-top:24mm;padding-bottom:20mm}.sampul p{text-align:center}.sampul h1{font-size:15pt;margin:0 0 17mm}.sampul .topik{font-size:12pt;font-weight:bold;line-height:1.65}.sampul .subjudul{font-size:10pt;font-weight:bold;margin:3mm 0 15mm}.sampul .tujuan{font-size:10pt;line-height:1.55;margin-bottom:17mm}.sampul .logo{width:43mm;height:auto;margin:0 auto 16mm;display:block}.sampul .disusun{font-size:10pt}.sampul .nama{font-size:10pt;line-height:1.65;text-transform:uppercase}.sampul .kampus{position:absolute;bottom:22mm;left:22mm;right:22mm;font-size:11pt;font-weight:bold;line-height:1.7}.sampul .tahun{margin-top:9mm}
.daftar{list-style:none;padding:0;margin:22px 0}.daftar li a{display:flex;gap:8px;color:inherit;text-decoration:none;align-items:baseline;line-height:1.6;padding:6px 0}.daftar .titik{flex:1;border-bottom:1px dotted #777}.daftar .nomor{width:16px;text-align:right}.daftar .teks{max-width:90%}.label{font-size:9pt;text-align:center!important;margin-top:5px}.ringkas{font-size:9.2pt;line-height:1.32}.ringkas table{font-size:7.2pt;margin:7px 0 10px}.ringkas td,.ringkas th{padding:4px}.ringkas h2{font-size:10.5pt;margin:10px 0 5px}.ringkas p{margin:5px 0 8px}.ringkas .rumus{font-size:9pt;padding:7px;line-height:1.45;margin:8px 0}.ringkas figure{margin:8px 0}.ringkas figcaption{font-size:8pt}.ringkas figure img{max-height:43mm}.ringkas .kolom{display:grid;grid-template-columns:1fr 1fr;gap:10px}.ringkas .kolom img{max-height:43mm}.ringkas .matriks{font-size:6.8pt}
.persamaan{text-align:center;margin:8px 0;break-inside:avoid;line-height:1.55}.persamaan math{font-family:'Cambria Math',serif;font-size:11pt}.langkah{margin:11px 0 15px}.langkah h2{font-size:11.5pt}.hitung-titik{break-inside:avoid;margin:6px 0 10px}.nama-titik{font-style:italic;font-weight:bold;margin:3px 0}.tabel-rumus .persamaan{margin:4px 0}.tabel-rumus math{font-size:10.5pt}.daftar li{margin:0}.daftar li a{padding:3px 0;line-height:1.35;font-size:10pt}.ringkas .persamaan math{font-size:9pt}.ringkas .persamaan{margin:6px 0}
@page{size:A4;margin:14mm 0 16mm}@media print{body{background:white;font-size:10.5pt;line-height:1.32;-webkit-print-color-adjust:exact;print-color-adjust:exact}.alat{display:none}.halaman{width:210mm;min-height:0;margin:0;padding:4mm 22mm 3mm 27mm;box-shadow:none;break-before:page}.halaman:first-child{break-before:auto}h1{font-size:14pt;margin-bottom:14px}h2{margin:12px 0 6px}p{orphans:3;widows:3}.rumus{font-size:10.2pt;line-height:1.5;padding:9px 11px;margin:10px 0}table{font-size:8pt}td,th{padding:5px}.sampul{height:266mm;padding-top:15mm}.sampul .kampus{bottom:10mm}.daftar li a{color:black}a{color:inherit;text-decoration:none}}
@media screen and (max-width:820px){.halaman{width:100%;padding:25px}.sampul{min-height:1000px}}
'''

def matriks() -> str:
    """Susun matriks pembagian kontribusi merata yang disepakati kelompok."""
    isi=''.join(f'<tr><td>{escape(n)}</td><td>{nim}</td><td>{escape(t)}</td><td>33⅓%</td></tr>' for n,nim,t in ANGGOTA)
    return '<table class="matriks"><thead><tr><th>Nama</th><th>NIM</th><th>Kontribusi</th><th>Persentase</th></tr></thead><tbody>'+isi+'</tbody></table><p class="muted">Pembagian merata: satu anggota mengerjakan satu soal; masing-masing ⅓, total 100%.</p>'

def sampul(jenis: str) -> str:
    """Buat sampul akademik mengikuti contoh yang diberikan pengguna."""
    logo=base64.b64encode((AKAR/'aset/logo_itsb.jpeg').read_bytes()).decode('ascii')
    nama=''.join(f'<div>{escape(n)}<br>NIM: {nim}</div>' for n,nim,_ in ANGGOTA)
    return f'''<section class="halaman sampul"><h1>LAPORAN PRAKTIKUM</h1><div class="topik">KOMPUTASI ILMIAH DAN METODE NUMERIK</div><div class="subjudul">{escape(jenis)}</div><p class="tujuan">Laporan ini disusun untuk memenuhi tugas praktikum<br>mata kuliah Sains Komputasi</p><img class="logo" src="data:image/jpeg;base64,{logo}" alt="Logo Institut Teknologi Sains Bandung"><p class="disusun">Disusun oleh:</p><div class="nama">{nama}</div><div class="kampus">PROGRAM STUDI SAINS DATA<br>FAKULTAS DIGITAL, DESAIN DAN BISNIS<br>INSTITUT TEKNOLOGI SAINS BANDUNG<div class="tahun">{TAHUN}</div></div></section>'''

def halaman(judul: str, isi: str, indeks: int, kelas: str = '', soal: str = '') -> str:
    """Buat halaman isi dengan penanda navigasi untuk daftar isi."""
    label=f'<p class="label-soal">{escape(soal)}</p>' if soal else ''
    return f'<section class="halaman {kelas}" id="bagian-{indeks}"><div class="kepala">Komputasi Ilmiah dan Metode Numerik | {escape(judul)}</div>{label}<h1>{judul}</h1>{isi}</section>'

def tulis(nama: str, jenis: str, isi: list[tuple[str,str]], ringkas: bool = False) -> None:
    """Tulis HTML mandiri dengan sampul dan daftar isi tertaut."""
    if ringkas:
        from perhitungan_jelas import rumus
        kelompok=[
            [r's\prime(2)=1{,}5(2)^2+4(2)=14\ \mathrm{m/s}',
             r'W=[120x+7{,}5x^2-0{,}5x^3]_0^6=882\ \mathrm{J}',
             r'v_2=\sqrt{\frac{2W}{250}}=2{,}656313\ \mathrm{m/s}'],
            [r'u_i^{n+1}=u_i^n+r(u_{i+1}^n-2u_i^n+u_{i-1}^n),\quad r=\frac{\alpha\Delta t}{(\Delta x)^2}\le\frac12',
             r'N=8:\ \Delta x=0{,}1\ \mathrm{m},\quad \Delta t_{\max}=41{,}666667\ \mathrm{s},\quad\Delta t=33{,}333333\ \mathrm{s}'],
            [r'I=\int_0^2e^{-x^2}\,dx=\frac{\sqrt\pi}{2}\operatorname{erf}(2)=0{,}882081391',
             r'\widehat I=2\overline f,\qquad\mathrm{SE}=\frac{2s}{\sqrt N}\quad (\mathrm{ddof}=1)']]
        isi=[(j,re.sub(r'<div class="rumus">.*?</div>',lambda _:''.join(rumus(x) for x in eq),k,count=1,flags=re.S))
             for (j,k),eq in zip(isi,kelompok)]
    nama_soal={1:'Soal 1. Diferensiasi, Integrasi, dan Kerja–Energi',2:'Soal 2. Difusi Panas 1D dengan FTCS',3:'Soal 3. Monte Carlo dan Peluruhan Radioaktif'}
    label_soal={}
    if ringkas:
        isi=[(nama_soal[i],k) for i,(_,k) in enumerate(isi,1)]
        daftar_bagian=[(1,nama_soal[1]),(2,nama_soal[2]),(3,nama_soal[3])]
        # Kesimpulan dan kontribusi berada pada halaman Soal 3 pada versi singkat.
        daftar_bagian.append((3,'Kesimpulan dan Kontribusi Anggota'))
    else:
        baru=[]
        for i,(j,k) in enumerate(isi,1):
            if i<=8:
                no,sub=1,i
            elif i<=13:
                no,sub=2,i-8
            elif i<=22:
                no,sub=3,i-13
            else:
                baru.append(('Kesimpulan dan Kontribusi Anggota',k))
                continue
            judul=re.sub(r'^\d+\.\s*','',j)
            baru.append((f'{no}.{sub}. {judul}',k))
            label_soal[i]=nama_soal[no]
        isi=baru
        daftar_bagian=[(1,nama_soal[1]),(9,nama_soal[2]),(14,nama_soal[3]),(23,'Kesimpulan dan Kontribusi Anggota')]
    tautan=''.join(f'<li><a href="#bagian-{i}"><span class="teks">{escape(j)}</span><span class="titik"></span><span class="nomor" data-halaman="bagian-{i}">{i+2}</span></a></li>' for i,j in daftar_bagian)
    akses=f'<div class="akses-kode"><h2>Akses Kode dan Notebook</h2><p><a class="tautan-aksi" href="{REPOSITORI_URL}" target="_blank" rel="noopener">Buka Repositori GitHub</a> <a class="tautan-aksi" href="{COLAB_URL}" target="_blank" rel="noopener">Buka Notebook Lengkap di Google Colab</a></p><p class="alamat-web">Repositori: <a href="{REPOSITORI_URL}">{REPOSITORI_URL}</a><br>Google Colab: <a href="{COLAB_URL}">{COLAB_URL}</a></p><p class="muted">Di Google Colab, pilih Runtime → Run all untuk menjalankan seluruh soal. Notebook memuat kode lengkap dan dapat berjalan tanpa mengunggah berkas Python lain.</p></div>'
    daftar=f'<section class="halaman"><h1>DAFTAR ISI</h1><ul class="daftar">{tautan}</ul><h2>Keterangan dokumen</h2><p>{escape(jenis)}. Data numerik bersumber dari keluaran program Python yang telah dijalankan. Sampul mengikuti contoh yang diberikan, dengan logo ITSB dari tautan pengguna.</p><p class="muted">Nomor halaman pada daftar isi mengikuti halaman fisik PDF, termasuk sampul. Klik judul untuk menuju bagian terkait pada HTML.</p>{akses}</section>'
    bagian=[sampul(jenis),daftar]+[halaman(j,k,i,'ringkas' if ringkas else '',label_soal.get(i,'')) for i,(j,k) in enumerate(isi,1)]
    html='<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+escape(jenis)+'</title><style>'+GAYA+'</style></head><body><nav class="alat"><span>'+escape(jenis)+'</span><button onclick="window.print()">Cetak / Simpan PDF</button></nav><main>'+''.join(bagian)+'</main></body></html>'
    (LAPORAN/f'{nama}.html').write_text(html,encoding='utf-8')

def isi_lama(s: str) -> str:
    """Ambil isi perhitungan dari bahan yang sudah diverifikasi."""
    return re.sub(r'^.*?</h1>','',s,count=1,flags=re.S).removesuffix('</section>')

def lengkap() -> None:
    """Susun semua langkah dengan pecahan, indeks, dan pangkat MathML."""
    from perhitungan_jelas import susun
    tulis('02_lembar_kerja_lengkap','Lembar Kerja Manual dan Pembahasan Lengkap',susun(matriks(),galat()))

def galat() -> str:
    """Uraikan empat sumber galat yang diwajibkan rubrik."""
    return '''<table><tr><th>Sumber galat</th><th>Penjelasan</th></tr><tr><td>Pemotongan</td><td>Beda maju/mundur O(h), pusat O(h²); trapesium mempunyai galat global O(Δx²). Simpson dan Gauss eksak untuk gaya polinomial yang digunakan.</td></tr><tr><td>Pembulatan</td><td>Presisi titik mengambang terbatas. Pengurangan bilangan berdekatan memengaruhi diferensiasi; skema tidak stabil dapat memperbesar gangguan kecil.</td></tr><tr><td>Diskretisasi</td><td>FTCS berorde O(Δt+Δx²). Selisih terhadap keadaan tunak pada waktu berhingga juga memuat transien fisik.</td></tr><tr><td>Sampling</td><td>Galat Monte Carlo dan variasi peluruhan timbul dari sampel terbatas. SE atau replikasi diperlukan untuk menilai skala ketidakpastian.</td></tr></table>'''

def singkat() -> None:
    """Susun lima halaman total: sampul, daftar isi, dan tiga halaman analisis."""
    satu=tabel('soal1_tabel.csv')
    isi=[('1. Diferensiasi, integrasi, dan kerja–energi','''<p>Data: m=250 kg; F(x)=120+15x−1,5x² N pada [0,6] m; s(t)=0,5t³+2t² m. Diferensiasi memakai t=2 s, h=0,2 s. Trapesium dan Simpson memakai n=6, sedangkan Gauss memakai dua titik.</p><div class="rumus">s′(2)=1,5(2)²+4(2)=14 m/s<br>W=[120x+7,5x²−0,5x³]₀⁶=882 J; v₂=√(2W/250)=2,656313 m/s</div>'''+satu+gambar('soal1_gaya.png','Gambar 1. Gaya terhadap posisi dan area kerja.')+'''<p>Selisih pusat memberi galat turunan terkecil, 0,02 m/s. Simpson dan Gauss dua titik eksak hingga derajat tiga; F berderajat dua. Trapesium menghasilkan galat 1,5 J atau 0,170068% akibat aproksimasi linear pada kurva melengkung. Galat kecepatan akhir dari trapesium sekitar 0,002260 m/s.</p><h2>Metode penilaian galat</h2><p>Galat absolut=|numerik−analitik|; galat relatif=100×galat absolut/|analitik|. Maju dan mundur berorde O(h), pusat O(h²). Seluruh angka acuan deterministik sesuai dalam toleransi pembulatan. Perhitungan per langkah terdapat dalam lembar kerja lengkap.</p>'''),
    ('2. Difusi panas FTCS','''<p>L=0,8 m; α=1,2×10⁻⁴ m²/s; suhu awal interior 25°C; batas kiri 120°C, kanan 30°C. A=α, B=C=0 sehingga B²−AC=0: PDP parabolik.</p><div class="rumus">uᵢⁿ⁺¹=uᵢⁿ+r(uᵢ₊₁ⁿ−2uᵢⁿ+uᵢ₋₁ⁿ); r=αΔt/Δx²≤0,5<br>N=8: Δx=0,1 m; Δt maksimum=41,666667 s; Δt(r=0,4)=33,333333 s</div>'''+tabel('soal2_manual.csv')+'''<p>Simulasi N=20 memiliki Δx=0,04 m. Kasus stabil r=0,4 memakai Δt nominal 5,333333 s, 282 langkah. Kasus tidak stabil r=0,55 memakai Δt nominal 7,333333 s, 205 langkah. Langkah terakhir dipendekkan agar tepat 1500 s.</p>'''+gambar('soal2_stabil.png','Gambar 2. Profil dan peta suhu stabil; garis putus-putus adalah keadaan tunak.')+gambar('soal2_tidak_stabil.png','Gambar 3. Osilasi zig-zag pada r=0,55.')+'''<p>Kasus stabil tetap pada 25–120°C, dengan selisih maksimum 3,926239°C terhadap keadaan tunak pada 1500 s. Selisih ini masih memuat transien fisik. Faktor penguatan G=1−4r sin²(kΔx/2). Jika r&gt;0,5, sebagian mode memiliki |G|&gt;1; gangguan tumbuh dan suhu menjadi tidak fisik. FTCS berorde O(Δt+Δx²).</p>'''),
    ('3. Monte Carlo, peluruhan, dan kesimpulan','''<p>LCG (9X+5) mod 32 dengan seed 7 memberi X=[4,9,22,11,8]. Estimasi ∫₀¹(3x²+1)dx=1,448828125, analitik 2, galat 0,551171875. Sampel kecil dan periode pendek menghasilkan penyimpangan besar pada realisasi ini.</p><div class="rumus">I=∫₀²exp(−x²)dx=(√π/2)erf(2)=0,882081391<br>Î=2 rata-rata f(X); SE=2s/√N; s memakai ddof=1; seed=42</div>'''+tabel('soal3_konvergensi.csv',['N','Estimasi','Analitik','Galat absolut','SE'])+'''<p>Untuk N naik 4×, 200 replikasi (seed 2026) memberi rasio SE 1,9822; 2,0043; 2,0012≈2. Daftar utama naik 10×, sehingga rasio harapan √10. Galat satu realisasi tidak wajib turun monoton.</p><div class="kolom">'''+gambar('soal3_konvergensi.png','Gambar 4. SE terhadap N.')+gambar('soal3_peluruhan.png','Gambar 5. Peluruhan kedua populasi.')+'''</div><p>Peluruhan: T½=6,5 jam; λ=ln2/6,5; Δt=0,2 jam; p=1−exp(−λΔt)=0,0211017805; seed dasar=123. D∼Binomial(N,p), N baru=N−D. Pada 26 jam, simulasi menyisakan 30 dan 1276 inti, teori 31,25 dan 1250. Deviasi relatif rata-rata lintasan adalah 3,4780% dan 0,8904%. CV∝1/√N₀; rasio CV populasi 500 terhadap 20.000 adalah √40≈6,3246.</p><h2>Analisis sumber galat dan kesimpulan</h2><p><strong>Pemotongan:</strong> beda hingga dan trapesium. <strong>Pembulatan:</strong> presisi terbatas dan penguatan gangguan. <strong>Diskretisasi:</strong> FTCS pada ruang-waktu. <strong>Sampling:</strong> Monte Carlo dan peluruhan. Simpson/Gauss sesuai analitik; FTCS harus memenuhi r≤0,5; sampling membaik sebagai 1/√N.</p><h2>Matriks kontribusi</h2>'''+matriks())]
    tulis('01_laporan_analisis','Laporan Analisis Singkat',isi,ringkas=True)

def jalankan() -> None:
    """Buat dua luaran akhir tanpa membutuhkan laporan versi lama."""
    LAPORAN.mkdir(exist_ok=True)
    singkat()
    lengkap()
    print('Dua HTML akhir dibuat: laporan analisis dan lembar kerja lengkap.')

if __name__ == '__main__':
    jalankan()
