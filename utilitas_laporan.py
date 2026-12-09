"""Fungsi bantu tabel, angka, gambar tertanam, dan bagian laporan."""
from pathlib import Path
from html import escape
import base64
import pandas as pd

AKAR = Path(__file__).resolve().parent
HASIL = AKAR / 'hasil'

def angka(nilai: float) -> str:
    """Format angka ringkas dengan tanda desimal Indonesia."""
    if pd.isna(nilai):
        return '—'
    teks = f'{nilai:.4e}' if abs(nilai) >= 1e8 else f'{nilai:.6f}'.rstrip('0').rstrip('.')
    return teks.replace('.', ',')

def tabel(nama: str, kolom: list[str] | None = None) -> str:
    """Baca hasil CSV dan ubah menjadi tabel aman untuk HTML."""
    data = pd.read_csv(HASIL / nama)
    if kolom is not None:
        data = data[kolom]
    return data.to_html(index=False, border=0, na_rep='—', float_format=angka, classes='data')

def gambar(nama: str, keterangan: str, kelas: str = '') -> str:
    """Tanam gambar agar HTML dapat dibuka tanpa folder pendamping."""
    isi = base64.b64encode((HASIL / nama).read_bytes()).decode('ascii')
    return f'<figure class="{kelas}"><img src="data:image/png;base64,{isi}" alt="{escape(keterangan)}"><figcaption>{escape(keterangan)}</figcaption></figure>'

def halaman(nomor: str, judul: str, isi: str) -> str:
    """Susun satu bagian laporan dengan pemisah halaman cetak."""
    return f'<section class="halaman"><div class="kicker">Laporan komputasi ilmiah · {nomor}</div><h1>{judul}</h1>{isi}</section>'


if __name__ == "__main__":
    print("Fungsi bantu laporan; jalankan buat_dokumen_akhir.py untuk membuat dokumen.")
