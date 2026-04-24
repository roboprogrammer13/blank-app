import streamlit as st
import time
import random

st.set_page_config(page_title="Test postřehu", page_icon="⚡")

st.title("⚡ Měřič reakční rychlosti")
st.write("Jakmile červená plocha zezelená, co nejrychleji klikni na tlačítko!")

# Inicializace proměnných v paměti aplikace (Session State)
if 'start_time' not in st.session_state:
    st.session_state.start_time = None
if 'waiting' not in st.session_state:
    st.session_state.waiting = False

def start_test():
    st.session_state.waiting = True
    st.session_state.start_time = None

# Tlačítko pro start
if st.button("START TESTU"):
    start_test()

if st.session_state.waiting:
    # Náhodné čekání 1 až 5 sekund
    cekani = random.uniform(1, 5)
    
    # Červená zóna - ČEKEJ
    placeholder = st.empty()
    placeholder.error("### 🔴 ČEKEJ...")
    
    time.sleep(cekani)
    
    # Zelená zóna - TEĎ!
    st.session_state.start_time = time.time()
    placeholder.success("### 🟢 TEĎ! KLIKNI!")
    
    if st.button("KLIKNI ZDE!!!", key="click_button"):
        reakce = time.time() - st.session_state.start_time
        st.balloons() # Oslavný efekt
        st.write(f"## Tvůj čas: {reakce:.3f} sekundy")
        
        # Hodnocení
        if reakce < 0.25:
            st.info("🔥 Ty jsi ninja!")
        elif reakce < 0.4:
            st.info("🚀 Skvělý postřeh!")
        else:
            st.info("🐢 Zkus to znovu, tentokrát rychleji!")
            
        st.session_state.waiting = False
