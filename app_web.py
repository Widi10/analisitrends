"""
app_web.py
Versi WEB (online) Aplikasi Analisis Google Trends, dibuat dengan Streamlit.

Menjalankan di laptop sendiri:
    streamlit run app_web.py
Lalu buka alamat yang muncul (biasanya http://localhost:8501) di browser.

Versi online: unggah folder proyek ke GitHub, lalu deploy di share.streamlit.io
(langkah lengkap ada di PANDUAN_ONLINE.md).

Modul utilitas, analisis, grafik, dan laporan SAMA dengan versi desktop (main.py).
Yang berbeda hanya tampilannya: tkinter diganti Streamlit.
"""
import os
import tempfile

import streamlit as st

from utilitas import baca_trends_teks, daftar_kata_kunci, format_tanggal
from analisis import ringkasan, temuan
from grafik import figure_tren, figure_perbandingan, figure_bulanan, figure_dashboard
from laporan import teks_laporan, simpan_semua

NAMA_APLIKASI = "Analisis Google Trends"
FOLDER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

st.set_page_config(page_title=NAMA_APLIKASI, layout="wide")


# =============================================================================
# FUNGSI BANTU
# =============================================================================
@st.cache_data
def muat_data(teks):
    """Membaca isi file CSV Google Trends. Hasilnya disimpan (cache) agar tidak dihitung ulang."""
    return baca_trends_teks(teks)


def daftar_file_contoh():
    if not os.path.isdir(FOLDER_DATA):
        return []
    return sorted(f for f in os.listdir(FOLDER_DATA) if f.lower().endswith(".csv"))


@st.cache_data
def buat_file_laporan(df, nama_sumber):
    """Membuat laporan TXT, Excel, dan PNG di folder sementara, lalu mengembalikan isinya (bytes)."""
    with tempfile.TemporaryDirectory() as folder:
        hasil = {}
        for path in simpan_semua(df, folder, nama_sumber):
            with open(path, "rb") as f:
                hasil[os.path.basename(path)] = f.read()
    return hasil


# =============================================================================
# SIDEBAR: memilih data
# =============================================================================
with st.sidebar:
    st.header("Data")
    sumber = st.radio("Sumber data", ["Unggah file CSV", "Pakai contoh data"])

    teks, nama_file = None, ""
    if sumber == "Unggah file CSV":
        unggahan = st.file_uploader("File CSV dari Google Trends", type=["csv"])
        if unggahan is not None:
            teks = unggahan.getvalue().decode("utf-8-sig", errors="replace")
            nama_file = unggahan.name
    else:
        contoh = daftar_file_contoh()
        if contoh:
            nama_file = st.selectbox("Pilih contoh", contoh)
            with open(os.path.join(FOLDER_DATA, nama_file), encoding="utf-8-sig") as f:
                teks = f.read()
        else:
            st.warning("Folder data/ tidak berisi file contoh.")

    halus = st.checkbox("Haluskan grafik tren (rata-rata 4 periode)")

    with st.expander("Cara mengambil data"):
        st.markdown(
            "1. Buka **trends.google.com**, isi sampai 5 kata kunci.\n"
            "2. Pilih wilayah dan periode.\n"
            "3. Di kotak **Minat seiring waktu**, klik ikon unduh (CSV).\n"
            "4. Unggah file tersebut di sini.\n\n"
            "Nilai Google Trends bersifat relatif (0-100), bukan jumlah pencarian."
        )


# =============================================================================
# HALAMAN UTAMA
# =============================================================================
st.title(NAMA_APLIKASI)

if teks is None:
    st.info("Unggah file CSV dari Google Trends di panel kiri, atau pilih **Pakai contoh data** "
            "untuk mencoba aplikasi.")
    st.stop()

try:
    df = muat_data(teks)
except ValueError as e:
    st.error(f"File tidak bisa dibaca: {e}")
    st.stop()

kata_kunci = daftar_kata_kunci(df)
ring = ringkasan(df)

st.caption(f"File: {nama_file}  |  {len(df)} periode, {format_tanggal(df['Tanggal'].min())} - "
           f"{format_tanggal(df['Tanggal'].max())}  |  Kata kunci: {', '.join(kata_kunci)}")

# Angka utama
k1, k2, k3, k4 = st.columns(4)
k1.metric("Kata kunci", len(kata_kunci))
k2.metric("Periode", len(df))
k3.metric(f"Paling dicari (rata-rata {ring.iloc[0]['Rata-rata']})", ring.iloc[0]["Kata Kunci"])
naik = ring.sort_values("Kemiringan", ascending=False).iloc[0]
k4.metric("Tren paling naik", naik["Kata Kunci"], f"{naik['Kemiringan']:+.2f} poin/periode")

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    ["Ringkasan", "Grafik Tren", "Perbandingan", "Per Bulan", "Data", "Unduh Laporan"])

with tab1:
    tabel = ring.copy()
    tabel["Tanggal Puncak"] = tabel["Tanggal Puncak"].map(format_tanggal)
    st.dataframe(tabel.drop(columns=["Kemiringan"]), hide_index=True, width="stretch")
    st.subheader("Temuan")
    for kalimat in temuan(df):
        st.markdown(f"- {kalimat}")

with tab2:
    st.pyplot(figure_tren(df, halus))

with tab3:
    st.pyplot(figure_perbandingan(df))

with tab4:
    st.pyplot(figure_bulanan(df))

with tab5:
    data_tampil = df.copy()
    data_tampil["Tanggal"] = data_tampil["Tanggal"].map(format_tanggal)
    st.dataframe(data_tampil, hide_index=True, width="stretch")

with tab6:
    st.write("Unduh hasil analisis untuk laporan.")
    file_laporan = buat_file_laporan(df, nama_file)
    jenis = {".txt": "text/plain",
             ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
             ".png": "image/png"}
    kolom = st.columns(len(file_laporan))
    for (nama, isi), kol in zip(file_laporan.items(), kolom):
        ekstensi = os.path.splitext(nama)[1]
        kol.download_button(f"Unduh {ekstensi.upper()[1:]}", data=isi, file_name=nama,
                            mime=jenis.get(ekstensi, "application/octet-stream"),
                            width="stretch")
    st.subheader("Pratinjau laporan")
    st.code(teks_laporan(df, nama_file), language=None)
    st.subheader("Dashboard")
    st.pyplot(figure_dashboard(df))
