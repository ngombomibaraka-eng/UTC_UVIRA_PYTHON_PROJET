# ======================================================
# MODULE 5 – APPLICATION STREAMLIT (Bienvenue)
# ======================================================

import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="Bienvenue à l'UTC",
    page_icon="🎈"
)

# Titre et sous-titre
st.title("🎈 Bienvenue à l'UTC – Programmation en Python")
st.write("Ceci est notre première application web avec Streamlit !")

# Widgets interactifs
nom = st.text_input("Entrez votre nom :")
genre = st.radio("Sexe :", ["M", "F"])

# Traitement et affichage
if nom:
    if genre == "F":
        st.success(f"Bonjour Mme {nom} !")
    elif genre == "M":
        st.success(f"Bonjour Mr {nom} !")
    
    # Bonus visuel
    st.balloons()
else:
    st.info("Veuillez entrer votre nom pour continuer.")

# Footer
st.divider()
st.caption("🔹 Application réalisée dans le cadre du cours Python – UTC-Uvira")