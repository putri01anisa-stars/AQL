import streamlit as st

st.title("QC-Stat: Kalkulator Sampling AQL")

# Input dari User
lot_size = st.number_input("Masukkan Jumlah Lot (Batch)", min_value=1)
aql_value = st.selectbox("Pilih Nilai AQL", [0.65, 1.0, 1.5, 2.5, 4.0])

# Logika sederhana (Contoh dummy, nanti disesuaikan dengan tabel asli)
if lot_size <= 50:
    sample_size = 8
    ac = 0
    re = 1
else:
    sample_size = 13
    ac = 1
    re = 2

# Output
st.subheader("Hasil Rencana Sampling:")
col1, col2, col3 = st.columns(3)
col1.metric("Ukuran Sampel", f"{sample_size} pcs")
col2.metric("Batas Terima (Ac)", ac)
col3.metric("Batas Tolak (Re)", re)
