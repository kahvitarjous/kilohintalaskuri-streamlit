import csv
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Kilohintalaskuri", page_icon="☕")
st.title("☕ Kilohintalaskuri")
st.write("Vertaa kahvipakettien kilohintoja ja katso kahvin hintakehitys.")

def pack(label, price_default, weight_default):
    st.subheader(label)
    price = st.number_input(f"{label}: hinta (€)", min_value=0.0, value=price_default, step=0.10, format="%.2f")
    weight = st.number_input(f"{label}: paino (g)", min_value=1.0, value=weight_default, step=10.0, format="%.0f")
    ppk = price / (weight / 1000) if weight else 0.0
    st.metric(f"{label}: kilohinta", f"{ppk:.2f} €/kg".replace('.', ','))
    return ppk

col1, col2 = st.columns(2)
with col1:
    a = pack("Paketti A", 5.99, 500.0)
with col2:
    b = pack("Paketti B", 3.99, 300.0)

if a and b:
    cheaper = "Paketti A" if a < b else "Paketti B" if b < a else "Molemmat"
    diff = abs(a - b)
    st.success(f"Edullisempi: {cheaper} (ero {diff:.2f} €/kg)".replace('.', ','))

st.divider()
st.header("Kahvin hintakehitys")
rows = []
path = Path(__file__).with_name("coffee_price_index.csv")
if path.exists():
    with path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({"year": int(r["year"]), "index_2025_100": float(r["index_2025_100"]), "yoy": float(r["yoy"]) if r.get("yoy") else None})
if rows:
    st.line_chart(rows, x="year", y="index_2025_100")
    st.dataframe(rows, use_container_width=True)
    st.caption("Indeksi 2025 = 100. Lähde: Tilastokeskus, kuluttajahintaindeksi (CPI) 15b5, DOI 10.5281/zenodo.25369747.")

st.markdown("[Kahvin kilohinta](https://kahvitarjous.com/kahvin-kilohinta/) · [Kahvin hintakehitys](https://kahvitarjous.com/oppaat/kahvin-hintakehitys/)")
