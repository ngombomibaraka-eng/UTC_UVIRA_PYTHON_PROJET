# 🍃 Module 6 – Projet de fin de cours : Plateforme de mélanges naturels

## Description
Cette application web recommande des mélanges naturels de fruits en fonction d'un objectif de santé (digestion, immunité, énergie, etc.).

## Fonctionnalités
- Sélection d'un objectif de santé parmi une liste.
- Affichage des mélanges recommandés.
- Détails : ingrédients, préparation, précautions.
- Disclaimer médical obligatoire.

## Structure du projet
- `app.py` : Interface utilisateur avec Streamlit.
- `melanges.json` : Base de données des mélanges.
- `requirements.txt` : Dépendances.

## Exécution locale
```bash
pip install streamlit
streamlit run app.py