"""Bagian DATA: konstanta, pelabelan kelas, dan pembacaan + pembersihan CSV."""
from pathlib import Path

import pandas as pd
import streamlit as st

FOLDER = Path(__file__).resolve().parent  # folder tempat berkas ini berada


def cari_csv():
    """Cari berkas dataset di folder yang sama dengan kode.
    Dicari yang namanya diawali 'Klasifikasi' (nama asli dari Kaggle),
    atau 'data_mentah.csv' sebagai cadangan."""
    kandidat = sorted(FOLDER.glob("Klasifikasi*.csv")) + [FOLDER / "data_mentah.csv"]
    for berkas in kandidat:
        if berkas.exists():
            return berkas
    raise FileNotFoundError(
        f"Dataset tidak ditemukan di folder {FOLDER}. Letakkan berkas "
        "'Klasifikasi Tingkat Kemiskinan di Indonesia-selected-columns.csv' di folder ini."
    )


NAMA_FITUR = {
    "rls": "Rata-rata lama sekolah (tahun)",
    "pengeluaran": "Pengeluaran per kapita (ribu Rp/orang/tahun)",
    "ipm": "Indeks Pembangunan Manusia",
    "uhh": "Umur harapan hidup (tahun)",
    "sanitasi": "Rumah tangga sanitasi layak (%)",
    "air": "Rumah tangga air minum layak (%)",
    "tpt": "Tingkat pengangguran terbuka (%)",
}
FITUR = list(NAMA_FITUR)          # ["rls", "pengeluaran", ...] = 7 kolom masukan model
KELAS = ["Rendah", "Sedang", "Tinggi"]
WARNA = {"Rendah": "#4ADE9C", "Sedang": "#FFC24B", "Tinggi": "#FF4D5E"}


def label_kemiskinan(p0):
    """Aturan pelabelan: P0 < 10% -> Rendah, 10-15% -> Sedang, > 15% -> Tinggi."""
    if p0 < 10:
        return "Rendah"
    elif p0 <= 15:
        return "Sedang"
    return "Tinggi"


@st.cache_data
def muat_data():
    # dtype=str karena angka bercampur format koma (18,98) dan titik (8.97)
    df = pd.read_csv(cari_csv(), dtype=str)
    df = df.dropna(how="all")  # ada ±485 baris kosong di berkas asli
    df.columns = ["provinsi", "kabkota", "p0"] + FITUR
    for kolom in ["p0"] + FITUR:
        df[kolom] = pd.to_numeric(df[kolom].str.replace(",", "."))
    df["tingkat"] = df["p0"].apply(label_kemiskinan)
    return df
