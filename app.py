import streamlit as st
import pandas as pd
import plotly.express as px

# Konfigurasi halaman web
st.set_page_config(page_title="Dashboard Analisis Bisnis", layout="wide")

# Fungsi load & bersihkan data (sesuai kode Colab kamu)
@st.cache_data
def load_data():
    df = pd.read_excel("data_transaksi.xlsx", sheet_name="data_transaksi")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["tanggal_transaksi"] = pd.to_datetime(df["tanggal_transaksi"])
    return df

df = load_data()

# Header Web
st.title("📊 Dashboard Analisis Penjualan & Laba")
st.caption("Aplikasi web interaktif berbasis data transaksi.")

# Navigasi Tab (seperti di video)
tab1, tab2 = st.tabs(["📊 Dashboard & Analisis", "📋 Katalog & Simulasi"])

with tab1:
    # Filter Kanal / Kategori
    opsi_kanal = ["Semua"] + sorted(df["kanal"].dropna().unique().tolist())
    pilihan = st.radio("Filter Kanal Transaksi:", opsi_kanal, horizontal=True)
    
    if pilihan != "Semua":
        df_tampil = df[df["kanal"] == pilihan]
    else:
        df_tampil = df

    # Kartu KPI
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.metric("Total Penjualan", f"Rp {df_tampil['total_penjualan'].sum():,.0f}")
    with col2:
        with st.container(border=True):
            st.metric("Total Laba Bersih", f"Rp {df_tampil['laba'].sum():,.0f}")
    with col3:
        with st.container(border=True):
            st.metric("Jumlah Transaksi", f"{len(df_tampil):,} transaksi")

    # Grafik Interaktif
    st.subheader("Performa Laba per Kategori")
    df_kat = df_tampil.groupby("kategori", as_index=False)["laba"].sum()
    fig = px.bar(df_kat, x="kategori", y="laba", text_auto=True, color="kategori")
    st.plotly_chart(fig, use_container_width=True)

    # Tabel Data
    st.subheader("Rincian Data Transaksi")
    st.dataframe(df_tampil, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Simulasi Perhitungan Paket")
    paket = st.selectbox("Pilih Paket:", ["Paket Reguler (Rp 30.000)", "Paket Lengkap (Rp 90.000)"])
    jumlah = st.number_input("Jumlah Peserta:", min_value=1, value=25)
    harga = 30000 if "Reguler" in paket else 90000
    
    with st.container(border=True):
        st.metric("Estimasi Total Biaya", f"Rp {harga * jumlah:,.0f}")
