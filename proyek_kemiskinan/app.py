"""
Sistem Prediksi Tingkat Kemiskinan Wilayah Berdasarkan Indikator Pembangunan Manusia (Decision Tree)
Teknik   : Machine Learning - Decision Tree (P9-P10)
Antarmuka: Streamlit (P14)
Jalankan : streamlit run app.py

Berkas utama (pintu masuk). Isinya hanya mengatur urutan:
  data.py -> model.py -> sidebar -> halaman.py
Tampilan (CSS) ada di tema.py.
"""
import streamlit as st

import tema
from data import WARNA, muat_data
from model import latih_model, hitung_akurasi
from halaman import (halaman_prediksi, halaman_eksplorasi,
                     halaman_evaluasi, halaman_pohon)

st.set_page_config(page_title="Prediksi Kemiskinan Wilayah", layout="wide")
st.markdown(tema.CSS, unsafe_allow_html=True)

# 1. DATA dan MODEL
df = muat_data()

# 2. SIDEBAR: menu dan slider
HALAMAN = ["Prediksi", "Eksplorasi data", "Evaluasi model", "Pohon keputusan"]

with st.sidebar:
    st.markdown(tema.brand(), unsafe_allow_html=True)
    st.markdown('<div class="side-title">Menu</div>', unsafe_allow_html=True)
    halaman = st.radio("Menu", HALAMAN, label_visibility="collapsed")

    st.markdown('<div class="side-title">Pengaturan model</div>', unsafe_allow_html=True)
    kedalaman = st.slider("Kedalaman maksimum pohon", 2, 6, 3)

    st.markdown(
        '<div class="side-note"><b>Pelabelan kelas dari P0</b>'
        + "".join(
            f'<div class="legend" style="--c:{WARNA[k]}"><i></i>{k}: {t}</div>'
            for k, t in [("Rendah", "kurang dari 10%"), ("Sedang", "10 sampai 15%"),
                         ("Tinggi", "lebih dari 15%")]
        )
        + "</div>",
        unsafe_allow_html=True,
    )
    st.markdown('<div class="side-foot">Politeknik Negeri Madiun<br>Ujian Akhir Semester</div>',
                unsafe_allow_html=True)

# 3. Latih model sesuai slider, hitung akurasi
model, X_tr, X_te, y_tr, y_te = latih_model(kedalaman)
y_pred, acc_tr, acc_te = hitung_akurasi(model, X_tr, X_te, y_tr, y_te)

# 4. HERO (header di atas)
st.markdown(
    tema.hero(
        "Sistem Prediksi Tingkat Kemiskinan Wilayah",
        "Berdasarkan Indikator Pembangunan Manusia (Decision Tree)",
        [f"{len(df)} kabupaten/kota", f"{df['provinsi'].nunique()} provinsi",
         f"Akurasi uji {acc_te:.1%}"],
    ),
    unsafe_allow_html=True,
)

# 5. Tampilkan halaman sesuai menu yang dipilih
if halaman == "Prediksi":
    halaman_prediksi(df, model, kedalaman)
elif halaman == "Eksplorasi data":
    halaman_eksplorasi(df)
elif halaman == "Evaluasi model":
    halaman_evaluasi(model, X_tr, X_te, y_te, y_pred, acc_tr, acc_te)
else:
    halaman_pohon(model)
