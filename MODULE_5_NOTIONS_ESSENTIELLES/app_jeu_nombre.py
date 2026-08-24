# ======================================================
# MODULE 5 – APPLICATION STREAMLIT (Jeu du juste nombre)
# ======================================================

import streamlit as st
import random

# Configuration de la page
st.set_page_config(
    page_title="UTC Game - Devine le Nombre",
    page_icon="🎲"
)

st.title("🎲 Le Jeu du Juste Nombre")
st.subheader("Bienvenue à l'UTC - Peux-tu battre l'ordinateur ?")

# ======================================================
# INITIALISATION DU NOMBRE SECRET (session state)
# ======================================================
if 'nombre_secret' not in st.session_state:
    st.session_state.nombre_secret = random.randint(1, 100)
    st.session_state.essais = 0

st.write("J'ai choisi un nombre entre **1 et 100**. À toi de deviner !")

# ======================================================
# INTERFACE UTILISATEUR
# ======================================================
devinette = st.number_input(
    "Entre ta proposition :",
    min_value=1,
    max_value=100,
    step=1
)

bouton_valider = st.button("Vérifier")

# ======================================================
# TRAITEMENT DE LA PROPOSITION
# ======================================================
if bouton_valider:
    st.session_state.essais += 1
    
    if devinette < st.session_state.nombre_secret:
        st.warning("C'est **PLUS** !")
    elif devinette > st.session_state.nombre_secret:
        st.warning("C'est **MOINS** !")
    else:
        st.balloons()
        st.success(
            f"🎉 BRAVO ! Tu as trouvé le nombre "
            f"{st.session_state.nombre_secret} en "
            f"{st.session_state.essais} essais."
        )
        
        # Bouton pour recommencer
        if st.button("Rejouer ?"):
            st.session_state.nombre_secret = random.randint(1, 100)
            st.session_state.essais = 0
            st.rerun()

# ======================================================
# FOOTER
# ======================================================
st.divider()
st.info("📸 Partage ton score en faisant une capture d'écran !")
st.caption("🔹 Application réalisée dans le cadre du cours Python – UTC-Uvira")