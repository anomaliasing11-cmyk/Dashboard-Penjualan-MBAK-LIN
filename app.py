import streamlit as st
import pandas as pd
import plotly.express as px

# Konfigurasi halaman web
st.set_page_config(
    page_title="Dashboard Restoran Ayam",
    page_icon="🍗",
    layout="wide"
)

# Suntikkan CSS kustom untuk banner & kartu tema restoran ayam
st.markdown("""
<style>
    .hero-banner {
        background: linear-gradient(135deg, #D9381E 0%, #F59E0B 100%);
        padding: 26px 30px;
        border-radius: 16px;
        color: white;
        margin-bottom: 22px;
        box-shadow: 0 4px 14px rgba(217, 56, 30, 0.2);
    }
    .hero-banner h1 {
        color: white !important;
        margin: 0;
        font-size: 30px;
    }
    .hero-banner p {
        color: #FFF8EB !important;
        margin: 6px 0 0 0;
        font-size: 15px;
    }
    .kpi-card {
        background-color: #FFFFFF;
        border-left: 6px solid #D9381E;
        border-top: 1px solid #FDE68A;
        border-right: 1px solid #FDE68A;
        border-bottom: 1px solid #FDE68A;
        border-radius: 12px;
        padding: 18px 20px;
        box-shadow: 0 2px 8px rgba(45, 27, 20, 0.05);
        margin-bottom: 12px;
    }
    .kpi-title {
        color: #78350F;
        font-size: 14px;
        font-weight: 600;
        margin: 0;
    }
    .kpi-value {
        color: #2D1B14;
        font-size: 26px;
        font-weight: 800;
        margin: 4px 0 0 0;
    }
</style>
""", unsafe_allow_html=True)

# Fungsi load & bersihkan data
@st.cache_data
def load_data():
    df = pd.read_excel("data_transaksi.xlsx", sheet_name="data_transaksi")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["tanggal_transaksi"] = pd.to_datetime(df["tanggal_transaksi"])
    return df

df = load_data()

# Banner Utama Restoran Ayam
st.markdown("""
<div class="hero-banner">
    <h1>🍗 Dashboard Penjualan & Operasional Restoran Ayam</h1>
    <p>Pantau performa penjualan menu, kanal pemesanan, dan estimasi paket katering secara real-time.</p>
</div>
""", unsafe_allow_html=True)

# Navigasi Tab
tab1, tab2 = st.tabs(["📊 Dashboard Penjualan", "🔥 Katalog Menu & Simulasi Paket"])

with tab1:
    # Filter Kanal Transaksi
    opsi_kanal = ["Semua"] + sorted(df["kanal"].dropna().unique().tolist())
    pilihan = st.radio("Pilih Kanal Pemesanan:", opsi_kanal, horizontal=True)

    df_tampil = df if pilihan == "Semua" else df[df["kanal"] == pilihan]

    # Kartu KPI Custom
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #D9381E;">
            <p class="kpi-title">💰 Total Omzet Penjualan</p>
            <p class="kpi-value">Rp {df_tampil['total_penjualan'].sum():,.0f}</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #F59E0B;">
            <p class="kpi-title">📈 Total Laba Bersih</p>
            <p class="kpi-value">Rp {df_tampil['laba'].sum():,.0f}</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #B45309;">
            <p class="kpi-title">🧾 Total Pesanan</p>
            <p class="kpi-value">{len(df_tampil):,} Transaksi</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # Grafik Interaktif dengan Palet Warna Hangat (Merah - Oranye - Kuning Crispy)
    st.subheader("🍗 Performa Laba per Kategori Menu")
    df_kat = df_tampil.groupby("kategori", as_index=False)["laba"].sum()
    fig = px.bar(
        df_kat,
        x="kategori",
        y="laba",
        text_auto=",.0f",
        color="kategori",
        color_discrete_sequence=["#D9381E", "#F59E0B", "#EA580C", "#B45309", "#FBBF24"]
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#2D1B14",
        showlegend=False,
        xaxis_title="Kategori Menu",
        yaxis_title="Total Laba (Rp)"
    )
    st.plotly_chart(fig, use_container_width=True)

    # Tabel Data Transaksi
    st.subheader("📋 Rincian Transaksi")
    st.dataframe(df_tampil, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("🍱 Simulasi Pesanan Paket Acara / Katering")
    col_a, col_b = st.columns([2, 1])
    with col_a:
        paket = st.selectbox(
            "Pilih Paket Menu:",
            [
                "Paket Hemat Ayam Geprek + Es Teh (Rp 18.000)",
                "Paket Komplit Ayam Bakar + Lalapan + Sambal (Rp 28.000)",
                "Paket Sultan Ayam Crispy Utuh + 4 Nasi (Rp 85.000)"
            ]
        )
        jumlah = st.number_input("Jumlah Porsi / Box:", min_value=1, value=25)

    harga = 18000 if "Hemat" in paket else (28000 if "Komplit" in paket else 85000)

    with col_b:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color: #D9381E; margin-top: 10px;">
            <p class="kpi-title">Estimasi Total Tagihan</p>
            <p class="kpi-value">Rp {harga * jumlah:,.0f}</p>
        </div>
        """, unsafe_allow_html=True)
