# ======================================================
# MODULE 6 – PROJET DE FIN DE COURS
# PLATEFORME DE MÉLANGES NATURELS
# ======================================================

import streamlit as st
import json
from pathlib import Path

# ======================================================
# CONFIGURATION DE LA PAGE
# ======================================================
st.set_page_config(
    page_title="Santé Préventive - Mélanges Naturels",
    page_icon="🌿",
    layout="centered"
)

st.title("🌿 Plateforme de Mélanges Naturels")
st.subheader("Bienvenue à l'UTC-Uvira !")
st.markdown("Découvrez des recettes naturelles pour votre bien-être.")

# ======================================================
# CHARGEMENT DES DONNÉES (fichier JSON)
# ======================================================
def charger_melanges():
    """Charge la base de données JSON des mélanges."""
    fichier_json = Path(__file__).parent / "melanges.json"
    try:
        with open(fichier_json, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        st.error("❌ Fichier 'melanges.json' introuvable.")
        return []
    except json.JSONDecodeError:
        st.error("❌ Le fichier JSON est mal formaté.")
        return []

melanges = charger_melanges()

if not melanges:
    st.stop()

# ======================================================
# ÉTAPE 1 : AFFICHER LA LISTE DES OBJECTIFS
# ======================================================
# Extraire la liste unique des objectifs
tous_objectifs = set()
for m in melanges:
    for obj in m["objectifs"]:
        tous_objectifs.add(obj)

objectifs_tries = sorted(tous_objectifs)

st.markdown("### 🎯 Choisissez votre objectif de santé")
objectif_choisi = st.selectbox(
    "Sélectionnez un objectif :",
    options=objectifs_tries,
    index=0
)

# ======================================================
# ÉTAPE 2 : FILTRER LES MÉLANGES
# ======================================================
def filtrer_melanges(melanges, objectif):
    """Retourne la liste des mélanges correspondant à l'objectif."""
    resultats = []
    for m in melanges:
        if objectif in m["objectifs"]:
            resultats.append(m)
    return resultats

melanges_filtres = filtrer_melanges(melanges, objectif_choisi)

# ======================================================
# ÉTAPE 3 : AFFICHER LES RÉSULTATS
# ======================================================
st.divider()

if not melanges_filtres:
    st.warning(f"Aucune recommandation disponible pour l'objectif **{objectif_choisi}**.")
else:
    st.success(f"🔍 {len(melanges_filtres)} mélange(s) recommandé(s) pour **{objectif_choisi}** :")

    for melange in melanges_filtres:
        with st.expander(f"🍹 {melange['nom']}"):
            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Ingrédients :**")
                for ing in melange["ingredients"]:
                    st.write(f"• {ing}")

            with col2:
                st.markdown("**Préparation :**")
                st.write(melange["preparation"])

            # Précautions (si présentes)
            if melange.get("precautions"):
                st.warning(f"⚠️ {melange['precautions']}")

# ======================================================
# DISCLAIMER MÉDICAL (obligatoire)
# ======================================================
st.divider()
st.caption(
    "📢 **Information importante** : Cette application fournit uniquement des informations "
    "éducatives et préventives. Elle ne remplace en aucun cas un avis médical professionnel. "
    "Consultez toujours un médecin pour toute question relative à votre santé."
)

# ======================================================
# FOOTER
# ======================================================
st.caption("🔹 Projet réalisé dans le cadre du cours Python – UTC-Uvira")