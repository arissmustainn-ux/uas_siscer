# Sistem Prediksi Tingkat Kemiskinan Wilayah Berdasarkan Indikator Pembangunan Manusia (Decision Tree)

Proyek Akhir Individu — Sistem Cerdas Modul 15, Politeknik Negeri Madiun
Nama / NIM: Aris Musta'in / 253307026

## Masalah yang diselesaikan
Pemerintah daerah perlu cepat mengetahui apakah suatu kabupaten/kota berisiko memiliki
tingkat kemiskinan **Rendah, Sedang, atau Tinggi** berdasarkan indikator pembangunan
(pendidikan, kesehatan, pengeluaran, sanitasi, dan pengangguran). Aplikasi ini memprediksi
kelas tersebut dan menampilkan aturan keputusannya secara transparan.

Bahasa sederhananya: kita kasih angka-angka indikator suatu daerah (misalnya lama sekolah dan
pengeluaran per orang), lalu aplikasi menebak daerah itu termasuk miskin tingkat rendah,
sedang, atau tinggi.

## Dataset
Sumber: Kaggle — "Klasifikasi Tingkat Kemiskinan di Indonesia" (setiawanadi223011),
https://www.kaggle.com/code/setiawanadi223011/kemiskinan/input
(data asal: BPS, indikator tingkat kabupaten/kota).
Lisensi: Apache 2.0
Jumlah data: 514 kab/kota (dari 999 baris berkas; 485 baris kosong dibuang), 34 provinsi.

Preprocessing (pembersihan data):
1. Buang baris kosong seluruh kolom (485 baris).
2. Angka berformat campuran koma/titik desimal (`18,98` dan `8.97`) diseragamkan.
3. Buat label dari kolom P0 (persentase penduduk miskin):
   Rendah (< 10%) = 237, Sedang (10–15%) = 150, Tinggi (> 15%) = 127.
4. **Kolom P0 tidak dipakai sebagai fitur** (agar tidak terjadi kebocoran label).

## Metode
Machine Learning — **Decision Tree Classifier** (scikit-learn), `max_depth=3`
(dapat diubah lewat slider di aplikasi).
Fitur (7): rata-rata lama sekolah, pengeluaran per kapita, IPM, umur harapan hidup,
sanitasi layak, air minum layak, tingkat pengangguran terbuka.
Alasan memilih: mudah dijelaskan (berupa aturan if–else), tidak butuh normalisasi,
dan pohonnya dapat divisualisasikan.

**Decision Tree itu apa?** Bayangkan permainan tebak-tebakan "ya/tidak" bertingkat. Contoh:
"Pengeluaran per kapita ≤ 10.409? Kalau ya, lanjut tanya IPM ≤ 63,7?" dan seterusnya sampai
ketemu jawaban akhir (Rendah/Sedang/Tinggi). Pertanyaan-pertanyaan itu dipilih otomatis
oleh komputer dari data latih. `max_depth=3` artinya paling banyak 3 lapis pertanyaan,
supaya model tidak menghafal data (overfitting).

## Hasil & evaluasi
Train/test split 80/20, `random_state=42`, stratifikasi per kelas (411 latih / 103 uji).

| Metrik | Nilai |
|---|---|
| Akurasi latih | 65,2% |
| Akurasi uji | 62,1% |

| Kelas | Precision | Recall | F1 |
|---|---|---|---|
| Rendah | 0,81 | 0,60 | 0,69 |
| Sedang | 0,46 | 0,40 | 0,43 |
| Tinggi | 0,56 | 0,92 | 0,70 |

Confusion matrix (baris = aktual; urutan Rendah, Sedang, Tinggi):
`[[29, 13, 6], [6, 12, 12], [1, 1, 23]]`

Fitur paling berpengaruh: pengeluaran per kapita (0,51), umur harapan hidup (0,21), IPM (0,20).

Cara membaca hasil:
- **Akurasi uji 62,1%**: dari 103 daerah yang tidak pernah dilihat model saat belajar, 64 ditebak benar.
- **Akurasi latih (65,2%) dan uji (62,1%) beda tipis**: artinya model tidak overfitting.
- **Recall Tinggi 0,92**: dari semua daerah yang aslinya miskin tinggi, 92% berhasil ditemukan. Ini bagus karena daerah itulah yang paling perlu perhatian.
- **Kelas Sedang paling lemah (F1 0,43)**: wilayah di dekat batas 10% atau 15% gampang tertukar.

### Tabel uji kasus (input buatan, fitur: rls / pengeluaran / ipm / uhh / sanitasi / air / tpt)
| No | Skenario | Input | Hasil model | Wajar? |
|---|---|---|---|---|
| 1 | Wilayah maju | 10,5 / 15000 / 80 / 73 / 95 / 98 / 7 | Rendah (0,93) | Ya |
| 2 | Wilayah tertinggal | 3,1 / 5300 / 48 / 65,7 / 0,4 / 35 / 1,4 | Tinggi (0,94) | Ya |
| 3 | Sanitasi buruk, pengeluaran tinggi | 9 / 12000 / 72 / 70 / 30 / 60 / 4 | Rendah (0,59) | Sebagian — model mengabaikan sanitasi |
| 4 | Pendidikan rendah, lainnya baik | 5 / 11000 / 70 / 70 / 85 / 90 / 3 | Rendah (0,69) | Sebagian — pengaruh lama sekolah kecil |
| 5 | Wilayah menengah | 8,2 / 10000 / 69 / 69 / 80 / 88 / 5 | Tinggi (0,45) | Meragukan (probabilitas Sedang 0,33) — di dekat batas keputusan |

## Cara menjalankan
```
pip install -r requirements.txt
streamlit run app.py
```
Semua berkas `.py`, `Klasifikasi Tingkat Kemiskinan di Indonesia-selected-columns.csv`, dan folder `.streamlit` harus satu folder dengan `app.py`.
Kode dipisah per tugas: `data.py` (data), `model.py` (model), `halaman.py` (halaman), `app.py` (pengatur), `tema.py` (tampilan/CSS).
Navigasi aplikasi ada di sidebar: Prediksi, Eksplorasi data, Evaluasi model, Pohon keputusan.

---

## Penjelasan kode (untuk presentasi dan tanya jawab)

### Struktur berkas
| Berkas | Isi |
|---|---|
| `app.py` | Pintu masuk: mengatur urutan data, model, sidebar, lalu memanggil halaman |
| `data.py` | Konstanta (fitur, kelas, warna), pelabelan, dan `muat_data()` |
| `model.py` | `latih_model()` (split + Decision Tree) dan `hitung_akurasi()` |
| `halaman.py` | Empat fungsi halaman: prediksi, eksplorasi, evaluasi, pohon |
| `tema.py` | Hanya tampilan: CSS (efek kaca, warna oranye) dan potongan HTML kecil |
| `Klasifikasi Tingkat Kemiskinan di Indonesia-selected-columns.csv` | Dataset asli dari Kaggle |
| `.streamlit/config.toml` | Pengaturan tema gelap dan warna utama oranye |
| `requirements.txt` | Daftar library yang harus di-install |

### Alur besar
```
CSV Kaggle -> muat_data() -> latih_model() -> tampil di 4 halaman
   (CSV kotor)      (dibersihkan     (Decision Tree      (Prediksi, Eksplorasi,
                     + diberi label)  dilatih)            Evaluasi, Pohon)
```

### Bagian 1: Data (`data.py`, fungsi `muat_data`)
- `pd.read_csv(..., dtype=str)`: semua kolom dibaca sebagai teks dulu, karena angkanya campur
  format koma (`18,98`) dan titik (`8.97`). Kalau langsung dibaca angka, pandas bisa salah baca.
- `df.dropna(how="all")`: buang baris yang semua kolomnya kosong (485 baris).
- `str.replace(",", ".")` lalu `pd.to_numeric(...)`: seragamkan koma jadi titik, lalu ubah jadi angka.
- `label_kemiskinan(p0)`: fungsi yang mengubah angka P0 jadi kelas. Di bawah 10 = Rendah,
  10 sampai 15 = Sedang, di atas 15 = Tinggi.
- `@st.cache_data`: hasil fungsi disimpan di memori, jadi CSV tidak dibaca ulang setiap kali
  kita klik sesuatu di aplikasi.

### Bagian 2: Model (`model.py`, fungsi `latih_model`)
- `X = df[FITUR]` adalah 7 kolom indikator (bahan tebakan). `y = df["tingkat"]` adalah kelas (jawaban yang benar).
- `train_test_split(test_size=0.2, random_state=42, stratify=y)`:
  - `test_size=0.2`: 20% data disisihkan untuk ujian, 80% untuk belajar.
  - `random_state=42`: pembagian acak yang sama tiap dijalankan, jadi hasil bisa diulang.
  - `stratify=y`: proporsi Rendah/Sedang/Tinggi di data latih dan uji dijaga sama.
- `DecisionTreeClassifier(max_depth=kedalaman)`: membuat pohon keputusan dengan batas kedalaman.
- `model.fit(X_tr, y_tr)`: proses belajar, pohon dibentuk dari data latih.
- `@st.cache_resource`: model yang sudah dilatih disimpan, tidak dilatih ulang kalau slider tidak berubah.

### Bagian 3: Sidebar (`app.py`)
- `st.radio(...)` dibuat jadi menu navigasi: Prediksi, Eksplorasi data, Evaluasi model, Pohon keputusan.
- `st.slider(...)` mengatur kedalaman pohon (2 sampai 6). Digeser, model otomatis dilatih ulang
  dan akurasi ikut berubah.

### Bagian 4: Halaman-halaman (`halaman.py`)
**Prediksi** (halaman utama, alur input, proses, output)
- Pengguna mengisi 7 kolom `st.number_input`. Nilai awal adalah median seluruh data.
- Klik tombol, nilai dibungkus jadi tabel satu baris: `pd.DataFrame([nilai])`.
- `model.predict(...)` memberi kelas tebakan, `model.predict_proba(...)` memberi probabilitas tiap kelas.
- Hasil disimpan di `st.session_state` supaya tidak hilang saat halaman dijalankan ulang oleh Streamlit.

**Eksplorasi data**: jumlah data, rata-rata P0, distribusi kelas, rata-rata tiap indikator per
kelas (`groupby`), dan tabel per provinsi (`selectbox`).
Temuan: daerah miskin tinggi punya lama sekolah, pengeluaran, dan sanitasi yang lebih rendah.

**Evaluasi model**: akurasi latih vs uji, confusion matrix, dan fitur paling berpengaruh
(`model.feature_importances_`). Kalau akurasi latih lebih tinggi dari uji lebih dari 10 poin,
muncul peringatan overfitting.

**Pohon keputusan**: gambar pohon (`plot_tree`) dan aturannya dalam bentuk teks (`export_text`).
Warna kotak menunjukkan kelas mayoritas: hijau Rendah, kuning Sedang, merah Tinggi.

### Konsep Streamlit yang perlu dipahami
Setiap kali pengguna klik atau geser sesuatu, Streamlit menjalankan ulang `app.py` dari atas
sampai bawah (berlaku untuk `app.py` beserta semua berkas yang diimpornya). Karena itu dipakai `@st.cache_data` dan `@st.cache_resource` (biar tidak lambat) dan `st.session_state` (biar hasil prediksi tidak hilang).

### Istilah penting
| Istilah | Artinya |
|---|---|
| Fitur | Data masukan model (7 indikator) |
| Label / target | Jawaban yang mau ditebak (Rendah/Sedang/Tinggi) |
| Overfitting | Model terlalu hafal data latih, jadi jelek di data baru |
| Precision | Dari yang ditebak kelas X, berapa persen yang benar |
| Recall | Dari yang aslinya kelas X, berapa persen yang berhasil ditemukan |
| Confusion matrix | Tabel tebakan benar dan salah per kelas |

---

## Alur presentasi (±7 menit)

| Menit | Yang dilakukan | Yang dikatakan (inti) |
|---|---|---|
| 0:00 – 0:45 | Buka halaman **Prediksi**, tunjukkan judul | Masalah: pemda perlu cepat tahu tingkat kemiskinan suatu wilayah. Aplikasi ini menebak kelas Rendah/Sedang/Tinggi dari indikator pembangunan. |
| 0:45 – 1:45 | Pindah ke **Eksplorasi data** | Data dari Kaggle (asal BPS), 514 kab/kota, 34 provinsi, lisensi Apache 2.0. Baris kosong dibuang, angka diseragamkan, label dibuat dari P0. |
| 1:45 – 3:00 | Kembali ke **Prediksi**, isi angka, klik tombol | Demo langsung: contoh wilayah maju (hasil Rendah) lalu wilayah tertinggal (hasil Tinggi). Jelaskan probabilitas. |
| 3:00 – 4:15 | Buka **Pohon keputusan** | Metode Decision Tree: pertanyaan ya/tidak bertingkat. Tunjukkan simpul paling atas (pengeluaran per kapita), artinya itu fitur paling menentukan. |
| 4:15 – 5:45 | Buka **Evaluasi model** | Split 80/20. Akurasi uji 62,1%, latih 65,2% (tidak overfitting). Recall Tinggi 92%, kelas Sedang paling lemah. |
| 5:45 – 6:30 | Geser slider kedalaman ke 6 | Akurasi latih naik tapi uji turun, ini overfitting. Karena itu dipilih kedalaman 3. |
| 6:30 – 7:00 | Penutup | Keterbatasan: akurasi hanya ±62% dan data uji kecil. Rencana: coba Random Forest dan tambah fitur. |

Tips: jalankan aplikasi sebelum giliran dan biarkan browser terbuka. Hafalkan alur kodenya
(`muat_data` -> `latih_model` -> halaman), bukan setiap barisnya.

### Perkiraan pertanyaan penguji
- **Kenapa P0 tidak dipakai sebagai fitur?** Karena label dibuat dari P0. Kalau dipakai, model "mencontek" jawabannya.
- **Kenapa Decision Tree?** Sederhana, mudah dijelaskan, tidak perlu normalisasi, dan bisa digambar.
- **Kenapa `random_state=42` dan `stratify=y`?** Supaya hasil bisa diulang dan proporsi kelas seimbang di data latih dan uji.
- **Kenapa `dtype=str` waktu membaca CSV?** Karena angka dalam CSV bercampur koma dan titik.
- **Akurasinya cuma 62%, kenapa?** Kelas dibuat dari batas kaku P0 (10% dan 15%), jadi daerah dekat batas gampang salah. Fitur juga terbatas dan data uji hanya 103.
- **Apa fungsi `@st.cache_data`?** Menyimpan hasil fungsi supaya tidak diproses ulang tiap interaksi.
- **Apa itu overfitting?** Model hafal data latih tapi jelek di data baru. Cirinya akurasi latih jauh di atas uji.

## Refleksi singkat
**Berhasil:** alur input → prediksi → probabilitas berjalan; model sangat baik mengenali kelas
Tinggi (recall 92%) dan wilayah yang ekstrem (maju / tertinggal).
**Keterbatasan:** akurasi uji hanya ±62% dan kelas Sedang paling sulit ditebak, karena kelas
dibuat dengan memotong P0 secara kaku sehingga wilayah di dekat batas mudah salah.
Data uji hanya 103 baris, jadi angka akurasi bisa bergeser bila split diubah. IPM adalah
gabungan dari lama sekolah, umur harapan hidup, dan pengeluaran (fitur saling berkorelasi).
Dataset tidak memuat tahun pengamatan. Model menunjukkan korelasi, bukan sebab-akibat.
**Rencana perbaikan:** coba Random Forest / cross-validation, tuning ambang kelas,
dan tambah fitur (mis. kepadatan penduduk, akses listrik).
