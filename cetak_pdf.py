"""Cetak HTML akhir ke PDF dengan nomor daftar isi yang diperiksa otomatis."""
from pathlib import Path
import re
from pypdf import PdfReader
from playwright.sync_api import sync_playwright

AKAR = Path(__file__).resolve().parent
BERKAS = ('01_laporan_analisis', '02_lembar_kerja_lengkap')

def normal(teks: str) -> str:
    """Samakan spasi untuk mencari judul bagian dalam teks PDF."""
    return re.sub(r'\s+', '', teks)

def cetak(nama: str) -> None:
    """Cetak dan cocokkan daftar isi terhadap halaman hasil browser."""
    sumber=AKAR/'laporan'/f'{nama}.html'
    tujuan=sumber.with_suffix('.pdf')
    with sync_playwright() as p:
        browser=p.chromium.launch(channel='msedge',headless=True)
        page=browser.new_page(viewport={'width':1000,'height':1200})
        page.goto(sumber.as_uri(),wait_until='load')
        page.emulate_media(media='print')
        opsi=dict(path=str(tujuan),format='A4',print_background=True,prefer_css_page_size=True,display_header_footer=True,
            header_template='<span></span>',footer_template='<div style="font:8px Times New Roman;color:#555;width:100%;padding:0 22mm 0 27mm;display:flex;justify-content:space-between"><span>ITSB | Sains Komputasi</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
        page.pdf(**opsi)
        r=PdfReader(tujuan)
        teks=[normal(x.extract_text()) for x in r.pages]
        judul=page.locator('section[id]').evaluate_all('(els)=>els.map(e=>({id:e.id,judul:e.querySelector("h1").textContent}))')
        nomor={}
        for bagian in judul:
            cocok=[i+1 for i,t in enumerate(teks) if i>=2 and normal(bagian['judul']) in t]
            if not cocok:
                raise ValueError(f'Judul tidak ditemukan dalam PDF: {bagian["judul"]}')
            nomor[bagian['id']]=cocok[0]
        page.locator('[data-halaman]').evaluate_all('(els,peta)=>els.forEach(e=>e.textContent=peta[e.dataset.halaman])',nomor)
        sumber.write_text('<!DOCTYPE html>\n'+page.locator('html').evaluate('(e)=>e.outerHTML'),encoding='utf-8')
        page.pdf(**opsi)
        gagal=page.locator('img').evaluate_all('(els)=>els.filter(e=>!e.complete||!e.naturalWidth).length')
        meluap=page.locator('table').evaluate_all('(els)=>els.filter(e=>e.getBoundingClientRect().right>e.closest("section").getBoundingClientRect().right-10).length')
        rumus_meluap=page.locator('.persamaan').evaluate_all('(els)=>els.filter(e=>e.scrollWidth>e.clientWidth+2).length')
        assert gagal==0 and meluap==0 and rumus_meluap==0
        if nama=='01_laporan_analisis':
            assert len(PdfReader(tujuan).pages)==5, 'Laporan singkat harus lima halaman total.'
        print(nama,'halaman:',len(PdfReader(tujuan).pages),'gambar gagal:',gagal,'tabel meluap:',meluap,'rumus meluap:',rumus_meluap,'daftar isi:',nomor)
        browser.close()

def jalankan() -> None:
    """Cetak kedua luaran akhir secara berurutan."""
    for nama in BERKAS:
        cetak(nama)

if __name__ == '__main__':
    jalankan()
