
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

#============================================================
# KONFIGURASI DASHBOARD
#============================================================

st.set_page_config(
    page_title="Dashboard Analisis Wine Quality",
    layout="wide"
)

st.markdown(
    """
    <style>
    [class*="st-key-bg_kpi"],
    [class*="st-key-bg_box"],
    [class*="st-key-bg_bar"],
    [class*="st-key-bg_pie"],
    [class*="st-key-bg_hist"],
    [class*="st-key-bg_heatmap"] {
        background-color: #D8EAF7;
        border: 2px solid #2878A5;
        border-radius: 12px;
        padding: 16px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

sns.set_theme(style="whitegrid")

#============================================================
# LOAD DATASET
#============================================================

path = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"

df_dashboard = pd.read_csv(path, sep=";")

#============================================================
# PERSIAPAN DATA
#============================================================

# Membuat kategori alkohol
df_dashboard["kategori_alcohol"] = pd.cut(
    df_dashboard["alcohol"],
    bins=[0, 9, 11, 15],
    labels=["Rendah", "Sedang", "Tinggi"]
)

# Membuat kategori kualitas
df_dashboard["kategori_quality"] = pd.cut(
    df_dashboard["quality"],
    bins=[0, 5, 6, 10],
    labels=["Rendah", "Sedang", "Tinggi"]
)

#============================================================
# FITUR FILTER
#============================================================

st.sidebar.header("Filter Dashboard")

quality_value = sorted(
    df_dashboard["quality"].unique()
)

selected_quality = st.sidebar.multiselect(
    label="Kualitas Anggur",
    options=quality_value,
    default=quality_value
)

alcohol_value = (
    df_dashboard["kategori_alcohol"]
    .dropna()
    .unique()
    .tolist()
)

selected_alcohol = st.sidebar.multiselect(
    label="Kategori Alkohol",
    options=alcohol_value,
    default=alcohol_value
)

kategori_value = [
    "Rendah",
    "Sedang",
    "Tinggi"
]

selected_kategori = st.sidebar.multiselect(
    label="Kategori Quality",
    options=kategori_value,
    default=kategori_value
)

df_filtered = df_dashboard[
    (df_dashboard["quality"].isin(selected_quality)) &
    (df_dashboard["kategori_alcohol"].isin(selected_alcohol)) &
    (df_dashboard["kategori_quality"].isin(selected_kategori))
]

if df_filtered.empty:
    st.warning("Tidak ada data yang sesuai dengan filter.")
    st.stop()

#============================================================
# JUDUL DASHBOARD
#============================================================

st.title("DASHBOARD ANALISIS WINE QUALITY")

st.caption(
    "Dashboard Analisis Dataset Kualitas Anggur Merah - "
    "Praktikum Sains Data (NIM Genap)"
)

#============================================================
# KPI CARD
#============================================================

with st.container(border=True, key="bg_kpi"):

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Data Anggur",
            f"{len(df_filtered):,}"
        )

    with col2:
        st.metric(
            "Rata-Rata Quality",
            f"{df_filtered['quality'].mean():.2f}"
        )

    with col3:
        st.metric(
            "Rata-Rata Alkohol",
            f"{df_filtered['alcohol'].mean():.2f}%"
        )

    with col4:
        st.metric(
            "Alkohol Tertinggi",
            f"{df_filtered['alcohol'].max():.2f}%"
        )

#============================================================
# PERSIAPAN DATA VISUALISASI
#============================================================

rata_alcohol_quality = (
    df_filtered.groupby("quality", observed=True)["alcohol"]
    .mean()
    .reset_index()
)

jumlah_quality = (
    df_filtered["quality"]
    .value_counts()
    .sort_index()
)

#============================================================
# FUNGSI PENGATUR GRAFIK
#============================================================

def atur_grafik(fig, ax, label_x, label_y):

    warna_kartu = "#EDF6FC"
    warna_teks = "#173B57"
    warna_grid = "#9CC7E2"

    fig.patch.set_facecolor(warna_kartu)
    ax.set_facecolor(warna_kartu)

    ax.set_xlabel(
        label_x,
        color=warna_teks,
        fontweight="bold"
    )

    ax.set_ylabel(
        label_y,
        color=warna_teks,
        fontweight="bold"
    )

    ax.tick_params(colors=warna_teks)

    ax.grid(color=warna_grid, alpha=0.5)
    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_color(warna_grid)

#============================================================
# VISUALISASI BOXPLOT DAN BARPLOT
#============================================================

col1, col2 = st.columns(2)

#------------------------------------------------------------
# BOXPLOT
#------------------------------------------------------------

with col1:

    with st.container(border=True, key="bg_box"):

        st.markdown(
            "**Distribusi Alkohol Berdasarkan Quality**"
        )

        fig1, ax1 = plt.subplots()

        sns.boxplot(
            data=df_filtered,
            x="quality",
            y="alcohol",
            color="#2878A5",
            ax=ax1
        )

        atur_grafik(
            fig1,
            ax1,
            "Kualitas Anggur (Quality)",
            "Kadar Alkohol (%)"
        )

        st.pyplot(fig1)
        plt.close(fig1)

#------------------------------------------------------------
# BARPLOT
#------------------------------------------------------------

with col2:

    with st.container(border=True, key="bg_bar"):

        st.markdown(
            "**Rata-Rata Alkohol Berdasarkan Quality**"
        )

        fig2, ax2 = plt.subplots()

        sns.barplot(
            data=rata_alcohol_quality,
            x="quality",
            y="alcohol",
            color="#2878A5",
            ax=ax2
        )

        atur_grafik(
            fig2,
            ax2,
            "Kualitas Anggur (Quality)",
            "Rata-Rata Alkohol (%)"
        )

        for container in ax2.containers:
            ax2.bar_label(
                container,
                fmt="%.2f",
                fontsize=9,
                color="#173B57"
            )

        st.pyplot(fig2)
        plt.close(fig2)

#============================================================
# VISUALISASI PIE CHART DAN HISTOGRAM
#============================================================

col3, col4 = st.columns(2)

#------------------------------------------------------------
# PIE CHART
#------------------------------------------------------------

with col3:

    with st.container(border=True, key="bg_pie"):

        st.markdown(
            "**Persentase Anggur Berdasarkan Quality**"
        )

        fig3, ax3 = plt.subplots()

        ax3.pie(
            jumlah_quality,
            labels=jumlah_quality.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=[
                "#2878A5",
                "#54A6D4",
                "#8CC8E8",
                "#B5DDF2",
                "#D8EDF8",
                "#6C91B5"
            ],
            textprops={"color": "#173B57"}
        )

        ax3.axis("equal")

        fig3.patch.set_facecolor("#EDF6FC")

        st.pyplot(fig3)
        plt.close(fig3)

#------------------------------------------------------------
# HISTOGRAM
#------------------------------------------------------------

with col4:

    with st.container(border=True, key="bg_hist"):

        st.markdown(
            "**Distribusi Kadar Alkohol Anggur**"
        )

        fig4, ax4 = plt.subplots()

        sns.histplot(
            data=df_filtered,
            x="alcohol",
            bins=30,
            color="#2878A5",
            edgecolor="#FFFFFF",
            ax=ax4
        )

        atur_grafik(
            fig4,
            ax4,
            "Kadar Alkohol (%)",
            "Frekuensi"
        )

        st.pyplot(fig4)
        plt.close(fig4)

#============================================================
# VISUALISASI HEATMAP
#============================================================

with st.container(border=True, key="bg_heatmap"):

    st.markdown(
        "**Heatmap Korelasi Antarvariabel Numerik**"
    )

    korelasi = df_filtered.select_dtypes(
        include=np.number
    ).corr()

    fig5, ax5 = plt.subplots(figsize=(10, 6))

    fig5.patch.set_facecolor("#EDF6FC")
    ax5.set_facecolor("#EDF6FC")

    sns.heatmap(
        korelasi,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        linewidths=1,
        linecolor="#FFFFFF",
        ax=ax5
    )

    ax5.tick_params(colors="#173B57")

    st.pyplot(fig5)
    plt.close(fig5)

#============================================================
# VIEW DATASET
#============================================================

with st.expander("Dataset Overview"):

    st.write(
        "Jumlah Data:",
        len(df_filtered)
    )

    st.write(
        "Jumlah Variabel:",
        df_filtered.shape[1]
    )

    st.dataframe(
        df_filtered,
        use_container_width=True
    )
