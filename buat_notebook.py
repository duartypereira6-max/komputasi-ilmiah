"""Susun notebook pengajaran dengan teori, rumus, dan perhitungan bertahap."""
from pathlib import Path
from html import escape
import base64
import re
from bs4 import BeautifulSoup, NavigableString, Tag
import nbformat
import perhitungan_jelas as teori
from buat_dokumen_akhir import matriks, galat, REPOSITORI_URL, COLAB_URL

AKAR = Path(__file__).resolve().parent

def penanda_rumus(latex: str) -> str:
    """Simpan LaTeX selama konversi HTML agar notasi tidak berubah."""
    kode=base64.b64encode(latex.encode('utf-8')).decode('ascii')
    return f'<div data-rumus="{kode}"></div>'

def markdown_html(isi: str) -> str:
    """Konversi uraian dan tabel menjadi Markdown dengan rumus LaTeX."""
    soup=BeautifulSoup(isi,'html.parser')

    def teks(node: Tag) -> str:
        """Ambil teks sel tabel sambil mempertahankan rumus sebaris."""
        for rumus in node.select('[data-rumus]'):
            latex=base64.b64decode(rumus['data-rumus']).decode('utf-8')
            rumus.replace_with(' $'+latex+'$ ')
        return re.sub(r'\s+',' ',node.get_text(' ',strip=True)).replace('|',r'\|')

    def ubah(node: Tag | NavigableString) -> str:
        """Render elemen teks, judul, persamaan, daftar, atau tabel."""
        if isinstance(node,NavigableString):
            return str(node)
        if node.get('data-rumus'):
            return '\n\n$$\n'+base64.b64decode(node['data-rumus']).decode('utf-8')+'\n$$\n\n'
        if node.name in ('h1','h2','h3'):
            return '\n\n#### '+node.get_text(' ',strip=True)+'\n\n'
        if node.name=='table':
            rows=[[teks(c) for c in tr.find_all(['th','td'],recursive=False)] for tr in node.find_all('tr')]
            rows=[r for r in rows if r]
            if not rows:
                return ''
            lignes=['| '+' | '.join(rows[0])+' |','| '+' | '.join(['---']*len(rows[0]))+' |']
            lignes.extend('| '+' | '.join(r)+' |' for r in rows[1:])
            return '\n\n'+'\n'.join(lignes)+'\n\n'
        if node.name=='br':
            return '\n'
        contenu=''.join(ubah(c) for c in node.children)
        if node.name=='p':
            return '\n\n'+contenu.strip()+'\n\n'
        if node.name in ('strong','b'):
            return '**'+contenu+'**'
        if node.name=='code':
            return '`'+contenu+'`'
        return contenu

    hasil=''.join(ubah(c) for c in soup.children)
    return re.sub(r'\n{3,}','\n\n',hasil).strip()

def bahan_teori() -> list[tuple[str,str]]:
    """Gunakan penurunan yang sama dengan laporan lengkap."""
    lama_rumus,lama_gambar=teori.rumus,teori.gambar
    try:
        teori.rumus=penanda_rumus
        teori.gambar=lambda nama,keterangan,kelas='': '<p><em>'+escape(keterangan)+' Grafik dihasilkan pada sel eksekusi soal terkait.</em></p>'
        return [(j,markdown_html(k)) for j,k in teori.susun(matriks(),galat())]
    finally:
        teori.rumus,teori.gambar=lama_rumus,lama_gambar

def kode_modul(nama: str) -> str:
    """Sertakan seluruh fungsi modul tanpa menjalankan main secara langsung."""
    sumber=(AKAR/nama).read_text(encoding='utf-8')
    return re.split(r'\nif __name__\s*==',sumber,maxsplit=1)[0].rstrip()

def kode_tahapan() -> dict[int,str]:
    """Sediakan sel kecil yang menghitung hasil setiap tahap pembelajaran."""
    return {
        1:'''# Evaluasi posisi pada waktu sebelum, tepat, dan sesudah t = 2 s.
s1_waktu = np.array([WAKTU-H, WAKTU, WAKTU+H])
display(pd.DataFrame({'Waktu (s)': s1_waktu, 'Posisi (m)': [posisi(t) for t in s1_waktu]}))''',
        2:'''# Hitung tiga pendekatan turunan dan galat terhadap nilai analitik.
s1_analitik_v = 3*KOEF_POSISI[0]*WAKTU**2 + 2*KOEF_POSISI[1]*WAKTU
s1_v = np.array([(posisi(WAKTU+H)-posisi(WAKTU))/H,
                 (posisi(WAKTU)-posisi(WAKTU-H))/H,
                 (posisi(WAKTU+H)-posisi(WAKTU-H))/(2*H)])
display(pd.DataFrame({'Metode': ['Maju', 'Mundur', 'Pusat'], 'Kecepatan (m/s)': s1_v,
                      'Analitik (m/s)': s1_analitik_v, 'Galat absolut (m/s)': abs(s1_v-s1_analitik_v),
                      'Galat relatif (%)': 100*abs(s1_v-s1_analitik_v)/abs(s1_analitik_v)}))''',
        3:'''# Bentuk titik pembagi dan evaluasi gaya pada setiap titik.
s1_x = np.linspace(BATAS_A, BATAS_B, N+1)
s1_f = gaya(s1_x)
s1_dx = (BATAS_B-BATAS_A)/N
print(f'Lebar subinterval = {s1_dx:g} m')
display(pd.DataFrame({'i': np.arange(N+1), 'Posisi (m)': s1_x, 'Gaya (N)': s1_f}))''',
        4:'''# Hitung luas setiap trapesium, lalu jumlahkan.
s1_kerja_sel = s1_dx*(s1_f[:-1]+s1_f[1:])/2
s1_trapesium = s1_kerja_sel.sum()
display(pd.DataFrame({'x kiri (m)': s1_x[:-1], 'x kanan (m)': s1_x[1:],
                      'F kiri (N)': s1_f[:-1], 'F kanan (N)': s1_f[1:], 'Kerja sel (J)': s1_kerja_sel}))
print(f'Total kerja trapesium = {s1_trapesium:.6f} J')''',
        5:'''# Tampilkan bobot Simpson dan kontribusi setiap titik.
s1_bobot = np.full(N+1, 2)
s1_bobot[1:-1:2] = 4
s1_bobot[[0, -1]] = 1
s1_simpson = s1_dx*np.dot(s1_bobot, s1_f)/3
display(pd.DataFrame({'i': np.arange(N+1), 'Gaya (N)': s1_f, 'Bobot': s1_bobot,
                      'Bobot × gaya (N)': s1_bobot*s1_f}))
print(f'Kerja Simpson = {s1_simpson:.6f} J')''',
        6:'''# Transformasikan titik Gauss ke interval fisik dan sertakan faktor dx/dξ.
s1_xi = np.array([-1, 1])/np.sqrt(3)
s1_skala = (BATAS_B-BATAS_A)/2
s1_tengah = (BATAS_A+BATAS_B)/2
s1_titik_gauss = s1_tengah+s1_skala*s1_xi
s1_gauss = s1_skala*gaya(s1_titik_gauss).sum()
display(pd.DataFrame({'Titik ξ': s1_xi, 'Posisi x (m)': s1_titik_gauss,
                      'Bobot': np.ones(2), 'Gaya (N)': gaya(s1_titik_gauss)}))
print(f'Faktor transformasi = {s1_skala:g}; kerja Gauss = {s1_gauss:.6f} J')''',
        7:'''# Bandingkan kerja dan kecepatan akhir dengan solusi analitik.
s1_kerja_eksak = primitif(BATAS_B)-primitif(BATAS_A)
s1_semua_kerja = np.array([s1_trapesium, s1_simpson, s1_gauss, s1_kerja_eksak])
display(pd.DataFrame({'Metode': ['Trapesium', 'Simpson', 'Gauss', 'Analitik'],
                      'Kerja (J)': s1_semua_kerja, 'Kecepatan akhir (m/s)': np.sqrt(2*s1_semua_kerja/MASSA)}))''',
        8:'''# Jalankan fungsi utama Soal 1: pemeriksaan acuan, CSV, dan dua grafik.
hasil_soal1 = jalankan()''',
        9:'''# Hitung parameter manual dari konfigurasi dan tampilkan klasifikasi PDP.
klasifikasi()
s2_dx_manual = L/N_MANUAL
s2_dt_manual = R_STABIL*s2_dx_manual**2/ALFA
print(f'Δx = {s2_dx_manual:.6f} m')
print(f'Δt maksimum = {BATAS_R*s2_dx_manual**2/ALFA:.6f} s')
print(f'Δt manual = {s2_dt_manual:.6f} s')
s2_x_manual, s2_t_manual, s2_u_manual = simulasi(N_MANUAL, R_STABIL, 2*s2_dt_manual)''',
        10:'''# Rinci kontribusi kiri, tengah, dan kanan pada langkah pertama.
s2_n = 0
display(pd.DataFrame({'i': np.arange(1, N_MANUAL),
    'Suhu kiri lama (°C)': s2_u_manual[s2_n, :-2],
    'Suhu tengah lama (°C)': s2_u_manual[s2_n, 1:-1],
    'Suhu kanan lama (°C)': s2_u_manual[s2_n, 2:],
    '0,4 × kiri (°C)': R_STABIL*s2_u_manual[s2_n, :-2],
    '0,2 × tengah (°C)': (1-2*R_STABIL)*s2_u_manual[s2_n, 1:-1],
    '0,4 × kanan (°C)': R_STABIL*s2_u_manual[s2_n, 2:],
    'Suhu baru (°C)': s2_u_manual[s2_n+1, 1:-1]}))
print(f'Waktu langkah pertama = {s2_t_manual[1]:.6f} s')''',
        11:'''# Semua ruas kanan menggunakan hasil langkah pertama, bukan hasil parsial langkah kedua.
s2_n = 1
display(pd.DataFrame({'i': np.arange(1, N_MANUAL),
    'Suhu kiri lama (°C)': s2_u_manual[s2_n, :-2],
    'Suhu tengah lama (°C)': s2_u_manual[s2_n, 1:-1],
    'Suhu kanan lama (°C)': s2_u_manual[s2_n, 2:],
    '0,4 × kiri (°C)': R_STABIL*s2_u_manual[s2_n, :-2],
    '0,2 × tengah (°C)': (1-2*R_STABIL)*s2_u_manual[s2_n, 1:-1],
    '0,4 × kanan (°C)': R_STABIL*s2_u_manual[s2_n, 2:],
    'Suhu baru (°C)': s2_u_manual[s2_n+1, 1:-1]}))
print(f'Waktu langkah kedua = {s2_t_manual[2]:.6f} s')''',
        12:'''# Periksa langkah terakhir dan selisih terhadap keadaan tunak pada simulasi stabil.
s2_x, s2_t, s2_u = simulasi(N_SIMULASI, R_STABIL, T_AKHIR)
s2_tunak = KIRI+(KANAN-KIRI)*s2_x/L
print(f'Jumlah langkah = {len(s2_t)-1}; waktu akhir = {s2_t[-1]:.6f} s')
print(f'Langkah terakhir = {s2_t[-1]-s2_t[-2]:.6f} s')
print(f'Selisih maksimum dari tunak = {np.max(abs(s2_u[-1]-s2_tunak)):.6f} °C')
display(pd.DataFrame({'Posisi (m)': s2_x, 'Suhu akhir (°C)': s2_u[-1],
                      'Suhu tunak (°C)': s2_tunak, 'Selisih (°C)': s2_u[-1]-s2_tunak}))''',
        13:'''# Jalankan seluruh Soal 2, termasuk eksperimen r = 0,55 dan grafik otomatis.
# Peringatan ketidakstabilan memang diharapkan untuk eksperimen tersebut.
hasil_soal2 = jalankan()''',
        14:'''# Bangkitkan kelima langkah LCG menggunakan fungsi implementasi.
s3_lcg = lcg()
display(s3_lcg)''',
        15:'''# Hitung rata-rata f(U), nilai analitik, dan galatnya.
s3_estimasi_lcg = s3_lcg['f(U)'].mean()
s3_eksak_lcg = 2.0
print(f'Jumlah f(U) = {s3_lcg["f(U)"].sum():.10f}')
print(f'Estimasi = {s3_estimasi_lcg:.10f}; analitik = {s3_eksak_lcg:g}')
print(f'Galat absolut = {abs(s3_estimasi_lcg-s3_eksak_lcg):.10f}')
print(f'Galat relatif = {100*abs(s3_estimasi_lcg-s3_eksak_lcg)/s3_eksak_lcg:.6f}%')''',
        16:'''# Hitung nilai analitik integral Gaussian melalui erf.
s3_eksak_gauss = sqrt(pi)/2*(erf(BATAS_B)-erf(BATAS_A))
print(f'Integral Gaussian analitik = {s3_eksak_gauss:.10f}')''',
        17:'''# Ulangi urutan sampel yang sama seperti modul: satu generator diteruskan antar-N.
s3_rng = np.random.default_rng(SEED_INTEGRASI)
s3_baris = []
for s3_n in UKURAN:
    s3_x = s3_rng.uniform(BATAS_A, BATAS_B, s3_n)
    s3_f = np.exp(-s3_x**2)
    s3_s = s3_f.std(ddof=1)
    s3_est = (BATAS_B-BATAS_A)*s3_f.mean()
    s3_se = (BATAS_B-BATAS_A)*s3_s/np.sqrt(s3_n)
    s3_baris.append([s3_n, s3_f.sum(), (s3_f**2).sum(), s3_s, s3_est,
                     abs(s3_est-s3_eksak_gauss), s3_se])
display(pd.DataFrame(s3_baris, columns=['N', 'Σf', 'Σf²', 's', 'Estimasi', 'Galat absolut', 'SE']))''',
        18:'''# Rata-rata SE dan simpangan empiris diambil dari 200 replikasi untuk setiap N.
s3_rng_replikasi = np.random.default_rng(SEED_REPLIKASI)
s3_replikasi = []
s3_se_sebelum = None
for s3_n in UKURAN_EMPIRIS:
    s3_hasil = np.array([estimasi(s3_n, s3_rng_replikasi) for _ in range(REPLIKASI)])
    s3_se_rata = s3_hasil[:, 1].mean()
    s3_rasio = np.nan if s3_se_sebelum is None else s3_se_sebelum/s3_se_rata
    s3_replikasi.append([s3_n, REPLIKASI, s3_se_rata, s3_hasil[:, 0].std(ddof=1), s3_rasio])
    s3_se_sebelum = s3_se_rata
display(pd.DataFrame(s3_replikasi, columns=['N', 'Replikasi', 'Rata-rata SE',
                                           'Simpangan estimasi empiris', 'Rasio SE sebelumnya/kini']))''',
        19:'''# Probabilitas peluruhan dihitung dengan eksponensial tepat.
s3_lambda = np.log(2)/PARUH
s3_p = -np.expm1(-s3_lambda*DT)
print(f'λ = {s3_lambda:.10f} jam⁻¹; p = {s3_p:.10f}')
s3_aliran = np.random.SeedSequence(SEED_PELURUHAN).spawn(len(POPULASI))
s3_lintasan = {}''',
        20:'''# Gunakan aliran pertama, identik dengan simulasi populasi 500 dalam modul.
s3_n0 = POPULASI[0]
s3_t, s3_sisa, s3_teori = peluruhan(s3_n0, np.random.default_rng(s3_aliran[0]))
s3_lintasan[s3_n0] = (s3_t, s3_sisa, s3_teori)
display(pd.DataFrame({'Waktu (jam)': s3_t[:3], 'Sisa simulasi': s3_sisa[:3],
                      'Sisa teori': s3_teori[:3]}))
print(f'Jumlah meluruh dua langkah pertama = {-np.diff(s3_sisa[:3])}')
print(f'Sisa akhir simulasi = {s3_sisa[-1]}; teori = {s3_teori[-1]:.6f}')''',
        21:'''# Gunakan aliran kedua untuk populasi 20.000.
s3_n0 = POPULASI[1]
s3_t, s3_sisa, s3_teori = peluruhan(s3_n0, np.random.default_rng(s3_aliran[1]))
s3_lintasan[s3_n0] = (s3_t, s3_sisa, s3_teori)
display(pd.DataFrame({'Waktu (jam)': s3_t[:3], 'Sisa simulasi': s3_sisa[:3],
                      'Sisa teori': s3_teori[:3]}))
print(f'Jumlah meluruh dua langkah pertama = {-np.diff(s3_sisa[:3])}')
print(f'Sisa akhir simulasi = {s3_sisa[-1]}; teori = {s3_teori[-1]:.6f}')''',
        22:'''# Tampilkan semua tabel dan grafik Soal 3 serta simpan berkas keluaran.
# Semua seed dibuat ulang di dalam fungsi, sehingga sel pengajaran tidak mengubah hasil utama.
hasil_soal3 = jalankan()''',
    }

def jalankan() -> None:
    """Bangun notebook lengkap yang dapat dieksekusi mandiri di Colab."""
    bahan=bahan_teori()
    snippets=kode_tahapan()
    md=nbformat.v4.new_markdown_cell
    code=nbformat.v4.new_code_cell
    cells=[md(f'''# Komputasi Ilmiah & Metode Numerik

[![Buka di Google Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB_URL})

[Repositori GitHub]({REPOSITORI_URL})

Notebook ini memuat **penjelasan → rumus → substitusi → kode → interpretasi hasil** untuk ketiga soal. Pilih **Runtime → Run all** di Colab atau **Run All Cells** di Jupyter. Kode sudah disertakan lengkap; tidak perlu mengunggah modul `.py` lain.

## Daftar isi

1. [Soal 1 — Diferensiasi, Integrasi, dan Kerja–Energi](#soal-1)
2. [Soal 2 — Difusi Panas 1D dengan FTCS](#soal-2)
3. [Soal 3 — Monte Carlo dan Peluruhan Radioaktif](#soal-3)
4. [Kesimpulan dan Kontribusi](#kesimpulan)

**Petunjuk:** jalankan sel dari atas ke bawah. Angka pada uraian mengikuti konfigurasi tugas; hasil kode memakai presisi penuh. Semua grafik dan CSV disimpan dalam `hasil/` pada sesi berjalan. Peringatan `r > 0,5` adalah bagian dari eksperimen ketidakstabilan yang disengaja.'''),
    md('## Persiapan lingkungan\n\nNumPy untuk perhitungan, pandas untuk tabel, dan Matplotlib untuk grafik. Sel berikut mendukung direktori proyek maupun sesi Colab kosong.'),
    code('''%matplotlib inline
from pathlib import Path
import os
from IPython.display import display

# Pindah ke direktori proyek jika notebook dibuka dari direktori induk.
if not Path('soal1_numerik.py').exists() and Path('komputasi-ilmiah').is_dir():
    os.chdir('komputasi-ilmiah')
# Lokasi dasar bagi kode modul yang disertakan langsung pada notebook.
__file__ = str(Path('notebook_lengkap.ipynb').resolve())
Path('hasil').mkdir(exist_ok=True)
print('Lingkungan siap. Grafik dan CSV akan disimpan ke folder hasil/.')''')]
    kelompok={1:('soal-1','Soal 1 — Diferensiasi, Integrasi, dan Kerja–Energi','soal1_numerik.py'),
              9:('soal-2','Soal 2 — Difusi Panas 1D dengan FTCS','soal2_ftcs_panas.py'),
              14:('soal-3','Soal 3 — Monte Carlo dan Peluruhan Radioaktif','soal3_monte_carlo.py')}
    for i,(judul,uraian) in enumerate(bahan,1):
        if i in kelompok:
            jangkar,nama,modul=kelompok[i]
            cells.append(md(f'<a id="{jangkar}"></a>\n\n## {nama}\n\nSel implementasi berikut berisi konfigurasi dan fungsi-fungsi soal ini. Definisi fungsi belum menjalankan simulasi; sel-sel berikutnya menghitung setiap tahap secara berurutan.'))
            cells.append(code(kode_modul(modul)))
        if i==23:
            cells.append(md('<a id="kesimpulan"></a>\n\n## Kesimpulan dan Kontribusi\n\n'+uraian))
            continue
        no,sub=(1,i) if i<=8 else ((2,i-8) if i<=13 else (3,i-13))
        judul=re.sub(r'^\d+\.\s*','',judul)
        cells.append(md(f'### {no}.{sub}. {judul}\n\n{uraian}'))
        cells.append(code(snippets[i]))
    cells.append(md('''## Berkas keluaran dan penggunaan ulang

Setelah seluruh sel selesai, folder `hasil/` memuat **6 PNG 200 dpi** dan **14 CSV** dari fungsi utama ketiga soal. Tabel per tahap juga ditampilkan langsung di notebook.

Untuk mengubah eksperimen, ubah konstanta pada sel implementasi soal terkait, lalu jalankan kembali sel-sel dari awal. Rumus umum tetap berlaku, tetapi substitusi angka pada uraian menggambarkan parameter tugas asli. Pemeriksaan acuan pada modul ditujukan untuk konfigurasi asli tersebut.

Pada Google Colab, unduh hasil dari panel **Files** dan gunakan **File → Save a copy in Drive** untuk menyimpan salinan notebook. Hasil sesi Colab bersifat sementara.'''))
    nb=nbformat.v4.new_notebook(cells=cells,metadata={
        'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},
        'language_info':{'name':'python'},'colab':{'name':'notebook_lengkap.ipynb','provenance':[]}})
    nbformat.validate(nb)
    nbformat.write(nb,AKAR/'notebook_lengkap.ipynb')
    print(f'Notebook dibuat: {len(cells)} sel; teori, rumus, dan kode bertahap untuk ketiga soal.')

if __name__=='__main__':
    jalankan()
