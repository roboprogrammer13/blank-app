import streamlit as st
import random
import math

# Nastavení stránky
st.set_page_config(page_title="Hra: Uhádni barvu!", page_icon="🎨")
st.title("🎨 Hra: Uhádni skrytou barvu")
st.write("Počítač si myslí barvu. Tvým úkolem je vybrat na paletě takovou barvu, která je té skryté co nejblíže!")

# Inicializace skryté barvy v session_state
if 'target_color' not in st.session_state:
    st.session_state.target_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

target_rgb = st.session_state.target_color

# Tlačítko pro restart hry
if st.button("🔄 Generovat novou skrytou barvu"):
    st.session_state.target_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    st.rerun()

# --- FORMULÁŘ PRO VÝBĚR A POTVRZENÍ BARVY ---
with st.form("color_form"):
    # Výběr barvy od uživatele
    user_color_hex = st.color_picker("Vyber barvu, o které si myslíš, že je ta pravá:", "#ffffff")
    
    # Potvrzovací tlačítko uvnitř formuláře
    submit_button = st.form_submit_button("Potvrdit výběr 🎯")

# Výpočet a zobrazení výsledků proběhne až PO kliknutí na tlačítko
if submit_button:
    # Převod HEX na RGB
    hex_val = user_color_hex.lstrip('#')
    user_rgb = tuple(int(hex_val[i:i+2], 16) for i in (0, 2, 4))

    # Výpočet maximální možné vzdálenosti v RGB prostoru
    max_dist = math.sqrt(3 * (255 ** 2))

    # Výpočet reálné vzdálenosti mezi barvami
    dist = math.sqrt(
        (target_rgb[0] - user_rgb[0])**2 + 
        (target_rgb[1] - user_rgb[1])**2 + 
        (target_rgb[2] - user_rgb[2])**2
    )

    # Přepočet na procentuální shodu
    closeness_pct = (1 - (dist / max_dist)) * 100

    # Zobrazení výsledku
    st.subheader(f"Tvoje přesnost: {closeness_pct:.2f} %")

    # Hodnocení podle úspěšnosti
    if closeness_pct == 100:
        st.success("🎉 Dokonalost! Uhodl jsi to přesně na 100 %!")
    elif closeness_pct > 95:
        st.info("🔥 Extrémně blízko! Už ti chybí jen kousíček!")
    elif closeness_pct > 85:
        st.info("👍 Skvělá práce, přihořívá!")
    elif closeness_pct > 70:
        st.warning("🤔 Celkem to jde, ale zkus to ještě doladit.")
    else:
        st.error("❄️ Samá voda... zkus úplně jiný odstín!")

# Možnost vzdát to a ukázat řešení
st.write("---")
if st.checkbox("🏳️ Jsem v úzkých, ukaž mi správnou barvu"):
    target_hex = '#{:02x}{:02x}{:02x}'.format(*target_rgb)
    st.write(f"Skrytá barva byla: **{target_hex}**")
    st.color_picker("Tady je:", target_hex, disabled=True)