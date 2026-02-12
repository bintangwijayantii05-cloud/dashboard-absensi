import streamlit as st
import pandas as pd

st.title("📊 Dashboard Update Absensi")
st.markdown("---")

url = "https://docs.google.com/spreadsheets/d/16tw0WBUz7h3lksCi6PwozQ1d9Q-FFi-So2j5jsshENs/export?format=csv"

df = pd.read_csv(url)

df["Timestamp"] = pd.to_datetime(df["Timestamp"])
df["Bulan"] = df["Timestamp"].dt.strftime("%B")

col1, col2, col3, col4, col5, col6 = st.columns(6)

# Filter
bulan = col1.selectbox("Bulan", df["Bulan"].unique(), key="bulan_atas")
nama = col2.selectbox("nama", df["nama"].unique(), key="nama_atas")

# Filter data
df_filtered = df[
    (df["Bulan"] == bulan) &
    (df["nama"] == nama)
]

# Ambil data pertama (jika ada)
if not df_filtered.empty:
    row = df_filtered.iloc[0]

    col3.write("Area")
    col3.write(row["area"])

    col4.write("Cabang")
    col4.write(row["cabang"])

    col5.write("Presensi")
    col5.write(row["presensi"])

    col6.write("Dokumentasi")
    col6.write(row["dokumentasi"])


st.markdown("---")
st.subheader("Ringkasan cabang")

colA, colB, colC = st.columns(3)

area_filter = colA.selectbox("area", df["area"].unique(), key="area_bawah")
bulan_filter = colB.selectbox("Bulan", df["Bulan"].unique(), key="bulan_bawah")

df_summary = df[
    (df["area"] == area_filter) &
    (df["Bulan"] == bulan_filter)
]
jumlah_cabang = df_summary["cabang"].nunique()

colC.write("Jumlah cabang")
colC.write(jumlah_cabang)



