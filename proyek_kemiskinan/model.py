"""Bagian MODEL: membagi data, melatih Decision Tree, dan menghitung akurasi."""
import streamlit as st
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from data import FITUR, muat_data


@st.cache_resource
def latih_model(kedalaman):
    df = muat_data()
    X, y = df[FITUR], df["tingkat"]
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = DecisionTreeClassifier(max_depth=kedalaman, random_state=42)
    model.fit(X_tr, y_tr)
    return model, X_tr, X_te, y_tr, y_te


def hitung_akurasi(model, X_tr, X_te, y_tr, y_te):
    """Mengembalikan tebakan data uji, akurasi latih, dan akurasi uji."""
    y_pred = model.predict(X_te)
    acc_tr = accuracy_score(y_tr, model.predict(X_tr))
    acc_te = accuracy_score(y_te, y_pred)
    return y_pred, acc_tr, acc_te
