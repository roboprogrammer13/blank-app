import streamlit as st
import random

st.title("⚔️ RPG Dobrodružství")

# Inicializace
if "hp" not in st.session_state:
    st.session_state.hp = 100
    st.session_state.gold = 20
    st.session_state.attack = 10
    st.session_state.enemy_hp = 0
    st.session_state.enemy_name = ""
    st.session_state.in_battle = False

st.subheader("📊 Statistiky")
st.write(f"❤️ Životy: {st.session_state.hp}")
st.write(f"⚔️ Síla: {st.session_state.attack}")
st.write(f"💰 Zlato: {st.session_state.gold}")

st.divider()

# Průzkum
if not st.session_state.in_battle:
    if st.button("🌲 Prozkoumat les"):
        udalost = random.randint(1, 4)

        if udalost == 1:
            zisk = random.randint(5, 15)
            st.session_state.gold += zisk
            st.success(f"💰 Našel jsi {zisk} zlata!")

        elif udalost == 2:
            enemy = random.choice([
                ("🐺 Vlk", 30),
                ("👹 Skřet", 40),
                ("🧟 Zombie", 50),
                ("🐉 Malý drak", 70)
            ])

            st.session_state.enemy_name = enemy[0]
            st.session_state.enemy_hp = enemy[1]
            st.session_state.in_battle = True

            st.error(f"Narazil jsi na {enemy[0]}!")

        elif udalost == 3:
            heal = random.randint(10, 20)
            st.session_state.hp = min(100, st.session_state.hp + heal)
            st.success(f"🍎 Našel jsi jídlo. +{heal} HP")

        else:
            st.info("🦉 Nic zajímavého jsi nenašel.")

# Souboj
if st.session_state.in_battle:
    st.subheader(f"⚔️ Souboj proti {st.session_state.enemy_name}")
    st.write(f"❤️ Nepřítel: {st.session_state.enemy_hp} HP")

    if st.button("⚔️ Zaútočit"):
        dmg = random.randint(
            st.session_state.attack - 2,
            st.session_state.attack + 5
        )

        st.session_state.enemy_hp -= dmg
        st.success(f"Zasáhl jsi za {dmg}!")

        if st.session_state.enemy_hp <= 0:
            reward = random.randint(10, 25)
            st.session_state.gold += reward
            st.success(
                f"🎉 Porazil jsi nepřítele a získal {reward} zlata!"
            )
            st.session_state.in_battle = False

        else:
            enemy_dmg = random.randint(5, 15)
            st.session_state.hp -= enemy_dmg
            st.error(
                f"{st.session_state.enemy_name} tě zasáhl za {enemy_dmg}!"
            )

# Obchod
st.divider()
st.subheader("🏪 Obchod")

if st.button("🗡️ Koupit lepší meč (30 zlata)"):
    if st.session_state.gold >= 30:
        st.session_state.gold -= 30
        st.session_state.attack += 5
        st.success("Nový meč! +5 útok.")
    else:
        st.error("Nemáš dost zlata.")

if st.button("🧪 Léčivý lektvar (15 zlata)"):
    if st.session_state.gold >= 15:
        st.session_state.gold -= 15
        st.session_state.hp = min(100, st.session_state.hp + 30)
        st.success("+30 HP")
    else:
        st.error("Nemáš dost zlata.")

# Konec hry
if st.session_state.hp <= 0:
    st.error("☠️ Zemřel jsi!")
    if st.button("🔄 Nová hra"):
        st.session_state.hp = 100
        st.session_state.gold = 20
        st.session_state.attack = 10
        st.session_state.in_battle = False