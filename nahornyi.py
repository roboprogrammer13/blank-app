import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(page_title="Správce financí", page_icon="💰", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b, #334155);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

div.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white !important;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    padding: 0.6em 1.2em;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #1d4ed8, #6d28d9);
    color: white !important;
}

.card {
    background: rgba(255,255,255,0.12);
    padding: 20px;
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.2);
}
</style>
""", unsafe_allow_html=True)

FILE = "finance.csv"

if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["Datum", "Typ", "Kategorie", "Částka", "Poznámka"])
    df.to_csv(FILE, index=False)

df = pd.read_csv(FILE)

st.title("💰 Správce osobních financí")
st.write("Jednoduchá aplikace pro sledování příjmů a výdajů")

st.subheader("➕ Přidat záznam")

col1, col2, col3 = st.columns(3)

with col1:
    typ = st.selectbox("Typ", ["Příjem", "Výdaj"])

with col2:
    kategorie = st.selectbox(
        "Kategorie",
        ["Jídlo", "Doprava", "Škola", "Zábava", "Oblečení", "Brigáda", "Jiné"]
    )

with col3:
    castka = st.number_input("Částka (Kč)", min_value=0)

poznamka = st.text_input("Poznámka")
datum = st.date_input("Datum", date.today())

if st.button("➕ Přidat"):
    if castka > 0:
        novy = pd.DataFrame([{
            "Datum": datum,
            "Typ": typ,
            "Kategorie": kategorie,
            "Částka": castka,
            "Poznámka": poznamka
        }])

        df = pd.concat([df, novy], ignore_index=True)
        df.to_csv(FILE, index=False)
        st.success("Záznam byl přidán")
        st.rerun()
    else:
        st.warning("Částka musí být větší než 0")

st.divider()

prijmy = df[df["Typ"] == "Příjem"]["Částka"].sum()
vydaje = df[df["Typ"] == "Výdaj"]["Částka"].sum()
zustatek = prijmy - vydaje

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Celkové příjmy", f"{prijmy} Kč")

with col2:
    st.metric("Celkové výdaje", f"{vydaje} Kč")

with col3:
    st.metric("Zůstatek", f"{zustatek} Kč")

st.subheader("📊 Výdaje podle kategorií")

vydaje_kategorie = df[df["Typ"] == "Výdaj"].groupby("Kategorie")["Částka"].sum()

if not vydaje_kategorie.empty:
    st.bar_chart(vydaje_kategorie)
else:
    st.info("Zatím nejsou žádné výdaje")

st.subheader("📋 Všechny záznamy")
st.dataframe(df, use_container_width=True)