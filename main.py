import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Otsus Kab. Jayapura 2026", layout="wide")

st.title("Otsus Papua pada Kabupaten Jayapura tahun 2026")
st.write("Otsus Kab. Jayapura")

# Baca data
data = pd.read_csv("Realisasi_otsus2026_bersih.csv")

# Kartu ringkasan
total = data["PAGU ALOKASI"].sum()
blok = data["OTSUS BLOK GRANT"].sum()
spesifik = data["OTSUS SPESIFIK GRANT"].sum()

c1, c2, c3 = st.columns(3)
c1.metric("Total Pagu", f"Rp {total:,.0f}")
c2.metric("Blok Grant", f"Rp {blok:,.0f}")
c3.metric("Spesifik Grant", f"Rp {spesifik:,.0f}")

# Data mentah
if st.checkbox("Show raw data"):
    st.subheader("Raw data")
    st.dataframe(data, hide_index=True)

# Bar chart: pagu per perangkat daerah
bar = (
    alt.Chart(data)
    .mark_bar()
    .encode(
        y=alt.Y("PERANGKAT DAERAH:N", sort="-x", title="Perangkat Daerah"),
        x=alt.X("PAGU ALOKASI:Q", title="Pagu Alokasi (Rp)"),
        color=alt.Color("PERANGKAT DAERAH:N", legend=None),
        tooltip=["PERANGKAT DAERAH:N",
                 alt.Tooltip("PAGU ALOKASI:Q", format=",.0f")],
    )
    .properties(height=450, title="Alokasi Dana Otsus Kabupaten Jayapura")
    .interactive()
)

# Pie chart: komposisi pagu
pie = (
    alt.Chart(data)
    .mark_arc()
    .encode(
        theta="PAGU ALOKASI:Q",
        color="PERANGKAT DAERAH:N",
        tooltip=["PERANGKAT DAERAH:N",
                 alt.Tooltip("PAGU ALOKASI:Q", format=",.0f")],
    )
    .properties(height=450, title="Komposisi Alokasi Dana")
)

# Stacked bar: Blok Grant vs Spesifik Grant
long = data.melt(
    id_vars=["PERANGKAT DAERAH"],
    value_vars=["OTSUS BLOK GRANT", "OTSUS SPESIFIK GRANT"],
    var_name="JENIS", value_name="NILAI",
)
stacked = (
    alt.Chart(long)
    .mark_bar()
    .encode(
        y=alt.Y("PERANGKAT DAERAH:N", title="Perangkat Daerah"),
        x=alt.X("NILAI:Q", title="Nilai (Rp)"),
        color=alt.Color("JENIS:N", title="Jenis Grant"),
        tooltip=["PERANGKAT DAERAH:N", "JENIS:N",
                 alt.Tooltip("NILAI:Q", format=",.0f")],
    )
    .properties(height=450, title="Blok Grant vs Spesifik Grant")
)

# Tab: tema Streamlit (default) dan tema bawaan Altair
tab1, tab2 = st.tabs(["Streamlit theme (default)", "Altair native theme"])

with tab1:
    st.altair_chart(bar, theme="streamlit", width="stretch")
    st.altair_chart(pie, theme="streamlit", width="stretch")
    st.altair_chart(stacked, theme="streamlit", width="stretch")

with tab2:
    st.altair_chart(bar, theme=None, width="stretch")
    st.altair_chart(pie, theme=None, width="stretch")
    st.altair_chart(stacked, theme=None, width="stretch")
