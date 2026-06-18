import streamlit as st
import random
import time

# --- KONFIGURACE ---
SIRKA = 10
VYSKA = 10
RYCHLOST = 0.4

# --- 1. ROBUSTNÍ INICIALIZACE STAVU ---
# Seznam všech proměnných, které potřebujeme
initial_values = {
    'player_x': 5,
    'apple_x': random.randint(0, 9),
    'apple_y': 0,
    'score': 0,
    'misses': 0,
    'game_over': False
}

# Pokud jakákoliv proměnná chybí, vytvoříme ji
for key, value in initial_values.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --- 2. FUNKCE OVLÁDÁNÍ ---
def vlevo():
    if st.session_state.player_x > 0:
        st.session_state.player_x -= 1


def vpravo():
    if st.session_state.player_x < SIRKA - 1:
        st.session_state.player_x += 1


# --- 3. LOGIKA HRY (POKUD NENÍ KONEC) ---
if not st.session_state.game_over:
    # Posun jablka dolů
    st.session_state.apple_y += 1

    # Kontrola dopadu na zem (poslední řádek)
    if st.session_state.apple_y >= VYSKA:
        # Kontrola chycení (hráč je na y=VYSKA-1)
        if st.session_state.apple_x == st.session_state.player_x:
            st.session_state.score += 1
        else:
            st.session_state.misses += 1
            if st.session_state.misses >= 3:
                st.session_state.game_over = True

        # Nové jablko nahoru
        st.session_state.apple_y = 0
        st.session_state.apple_x = random.randint(0, SIRKA - 1)

    # --- 4. VYKRESLENÍ ---
    st.title("🍎 Chytej jablka!")
    st.write(f"Skóre: **{st.session_state.score}** | Životy: **{3 - st.session_state.misses}** ❤️")

    # Generování grafiky plochy
    plocha = ""
    for y in range(VYSKA):
        radek = ""
        for x in range(SIRKA):
            if x == st.session_state.player_x and y == VYSKA - 1:
                radek += "🧺"  # Košík
            elif x == st.session_state.apple_x and y == st.session_state.apple_y:
                radek += "🍎"  # Jablko
            else:
                radek += "⬜"  # Prázdné pole
        plocha += radek + "\n"

    # Zobrazení plochy
    st.code(plocha, language=None)

    # Tlačítka pod plochou
    c1, c2 = st.columns(2)
    c1.button("⬅️ VLEVO", on_click=vlevo, use_container_width=True)
    c2.button("VPRAVO ➡️", on_click=vpravo, use_container_width=True)

    # --- 5. SMYČKA ---
    time.sleep(RYCHLOST)
    st.rerun()

else:
    # --- OBRAZOVKA KONCE ---
    st.error("💀 KONEC HRY!")
    st.metric("Konečné skóre", st.session_state.score)

    if st.button("Hrát znovu", type="primary"):
        # Resetování všech hodnot pro novou hru
        for key, value in initial_values.items():
            st.session_state[key] = value
        st.rerun()