"""Bagian HALAMAN: satu fungsi untuk tiap halaman aplikasi."""
import io
import re
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from sklearn.tree import plot_tree, export_text
from sklearn.metrics import confusion_matrix, classification_report

import tema
from data import NAMA_FITUR, FITUR, KELAS, WARNA


# ------------------------------------------------------------- PREDIKSI
def halaman_prediksi(df, model, kedalaman):
    st.markdown(tema.page_head(
        "Prediksi tingkat kemiskinan",
        "Isi indikator wilayah, lalu lihat kelas yang diprediksi model."), unsafe_allow_html=True)

    kiri, kanan = st.columns([3, 2], gap="large")
    med = df[FITUR].median()
    with kiri:
        with st.container(key="kaca_input"):
            st.markdown('<div class="kartu-judul">Indikator wilayah</div>'
                        '<div class="kartu-sub">Nilai awal adalah median seluruh data.</div>',
                        unsafe_allow_html=True)
            kol = st.columns(2)
            nilai = {}
            for i, f in enumerate(FITUR):
                lo, hi = float(df[f].min()), float(df[f].max())
                batas = 100.0 if f in ("sanitasi", "air") else hi * 1.5
                with kol[i % 2]:
                    nilai[f] = st.number_input(NAMA_FITUR[f], min_value=lo, max_value=batas,
                                               value=float(med[f]), format="%.2f", key=f)
            klik = st.button("Prediksi sekarang", type="primary")

    if klik:  # input -> proses -> output
        data_baru = pd.DataFrame([nilai])
        st.session_state["hasil"] = {
            "kelas": model.predict(data_baru)[0],
            "proba": dict(zip(model.classes_, model.predict_proba(data_baru)[0])),
            "kedalaman": kedalaman,
        }

    with kanan:
        h = st.session_state.get("hasil")
        if h and h["kedalaman"] == kedalaman:
            warna = WARNA[h["kelas"]]
            batang_html = "".join(
                tema.batang(k, h["proba"].get(k, 0), f'{h["proba"].get(k, 0):.0%}', WARNA[k])
                for k in KELAS)
            st.markdown(
                f'<div class="hasil" style="--c:{warna};--glow:{tema.hex_rgba(warna, .4)}">'
                f'<div class="lab">Tingkat kemiskinan diprediksi</div>'
                f'<div class="val">{h["kelas"]}</div>'
                f'<div class="lab">Probabilitas tiap kelas</div>{batang_html}</div>',
                unsafe_allow_html=True)
        else:
            st.markdown('<div class="kosong"><b>Belum ada hasil</b>'
                        'Isi indikator di sebelah kiri, lalu tekan Prediksi sekarang.</div>',
                        unsafe_allow_html=True)


# ----------------------------------------------------------- EKSPLORASI
def halaman_eksplorasi(df):
    st.markdown(tema.page_head(
        "Eksplorasi data",
        f"Gambaran {len(df)} kabupaten/kota dari {df['provinsi'].nunique()} provinsi."),
        unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Jumlah kab/kota", len(df))
    c2.metric("Jumlah provinsi", df["provinsi"].nunique())
    c3.metric("Rata-rata P0", f"{df['p0'].mean():.2f}%")

    st.write("")
    a, b = st.columns([2, 3], gap="large")
    with a:
        with st.container(key="kaca_dist"):
            st.markdown('<div class="kartu-judul">Distribusi kelas</div>'
                        '<div class="kartu-sub">Jumlah kab/kota di tiap kelas.</div>',
                        unsafe_allow_html=True)
            hitung = df["tingkat"].value_counts().reindex(KELAS)
            st.markdown("".join(tema.batang(k, hitung[k] / hitung.max(),
                                            f"{hitung[k]} wilayah", WARNA[k]) for k in KELAS),
                        unsafe_allow_html=True)
    with b:
        with st.container(key="kaca_rata"):
            st.markdown('<div class="kartu-judul">Rata-rata indikator per kelas</div>'
                        '<div class="kartu-sub">Wilayah berkemiskinan tinggi tertinggal di hampir '
                        'semua indikator.</div>', unsafe_allow_html=True)
            rata = df.groupby("tingkat")[FITUR].mean().reindex(KELAS).round(2)
            rata.columns = [NAMA_FITUR[c] for c in rata.columns]
            st.dataframe(rata.T, width="stretch")

    st.write("")
    with st.container(key="kaca_prov"):
        st.markdown('<div class="kartu-judul">Data per provinsi</div>', unsafe_allow_html=True)
        prov = st.selectbox("Pilih provinsi", sorted(df["provinsi"].unique()),
                            label_visibility="collapsed")
        st.dataframe(df[df["provinsi"] == prov][["kabkota", "p0", "tingkat"] + FITUR],
                     hide_index=True, width="stretch")


# -------------------------------------------------------------- EVALUASI
def halaman_evaluasi(model, X_tr, X_te, y_te, y_pred, acc_tr, acc_te):
    st.markdown(tema.page_head(
        "Evaluasi model",
        f"Kinerja pada {len(X_te)} data uji (20% dari seluruh data)."), unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Data latih / uji", f"{len(X_tr)} / {len(X_te)}")
    c2.metric("Akurasi latih", f"{acc_tr:.1%}")
    c3.metric("Akurasi uji", f"{acc_te:.1%}")
    if acc_tr - acc_te > 0.10:
        st.markdown('<div class="note">Selisih akurasi latih dan uji besar, tanda overfitting. '
                    'Kurangi kedalaman pohon di sidebar.</div>', unsafe_allow_html=True)

    st.write("")
    a, b = st.columns(2, gap="large")
    with a:
        with st.container(key="kaca_cm"):
            st.markdown('<div class="kartu-judul">Confusion matrix</div>'
                        '<div class="kartu-sub">Baris = kelas aktual, kolom = kelas prediksi.</div>',
                        unsafe_allow_html=True)
            cm = confusion_matrix(y_te, y_pred, labels=KELAS)
            kepala = "".join(f"<th>{k}</th>" for k in KELAS)
            baris = ""
            for i, k in enumerate(KELAS):
                sel = "".join(
                    f'<td class="v{" diag" if i == j else ""}" '
                    f'style="--a:{0.08 + 0.55 * cm[i, j] / cm.max():.2f}">{cm[i, j]}</td>'
                    for j in range(3))
                baris += f'<tr><td class="r">{k}</td>{sel}</tr>'
            st.markdown(f'<table class="cm"><tr><th></th>{kepala}</tr>{baris}</table>',
                        unsafe_allow_html=True)
    with b:
        with st.container(key="kaca_imp"):
            st.markdown('<div class="kartu-judul">Fitur paling berpengaruh</div>'
                        '<div class="kartu-sub">Seberapa besar tiap fitur dipakai pohon.</div>',
                        unsafe_allow_html=True)
            imp = pd.Series(model.feature_importances_, index=FITUR).sort_values(ascending=False)
            st.markdown("".join(
                tema.batang(NAMA_FITUR[f], v / max(imp.max(), 1e-9), f"{v:.2f}") for f, v in imp.items()),
                unsafe_allow_html=True)

    st.write("")
    with st.container(key="kaca_lap"):
        st.markdown('<div class="kartu-judul">Precision, recall, dan F1</div>',
                    unsafe_allow_html=True)
        lap = classification_report(y_te, y_pred, labels=KELAS, output_dict=True, zero_division=0)
        st.dataframe(pd.DataFrame(lap).T.round(2), width="stretch")


# ----------------------------------------------------------------- POHON
def halaman_pohon(model):
    st.markdown(tema.page_head(
        "Pohon keputusan", "Aturan if-else yang dipelajari model dari data latih."),
        unsafe_allow_html=True)

    with st.container(key="kaca_pohon"):
        fig, ax = plt.subplots(figsize=(16, 7))
        fig.patch.set_alpha(0)
        ax.set_facecolor("none")
        simpul = plot_tree(model, feature_names=FITUR, class_names=list(model.classes_),
                           impurity=False, rounded=True, fontsize=8, ax=ax)
        for a in simpul:  # warnai tiap simpul sesuai kelas mayoritasnya
            cocok = re.search(r"class = (\w+)", a.get_text())
            if cocok:
                kelas = cocok.group(1)
                a.set_bbox(dict(boxstyle="round,pad=0.45", fc=to_rgba(WARNA[kelas], .22),
                                ec=WARNA[kelas], lw=1.4))
            else:  # label True / False pada cabang
                a.set_bbox(dict(boxstyle="round,pad=0.3", fc="none", ec="#8a8780", lw=0.8))
            a.set_color("white")
            if a.arrow_patch is not None:
                a.arrow_patch.set_color("#FF7A1A")
        buf = io.BytesIO()
        fig.savefig(buf, format="png", transparent=True, dpi=200, bbox_inches="tight")
        st.image(buf)
        plt.close(fig)

    st.write("")
    with st.container(key="kaca_aturan"):
        st.markdown('<div class="kartu-judul">Aturan dalam bentuk teks</div>',
                    unsafe_allow_html=True)
        st.code(export_text(model, feature_names=FITUR))
