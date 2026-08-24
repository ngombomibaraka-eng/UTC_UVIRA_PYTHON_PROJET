# 🚀 Guide de déploiement – GitHub + Streamlit

## Étape 1 : Créer un dépôt GitHub

1. Connectez-vous sur [GitHub](https://github.com)
2. Cliquez sur **"New repository"** (bouton vert)
3. Donnez-lui un nom (ex: `utc-uvira-sante-fruits`)
4. Choisissez **"Public"**
5. Cochez **"Add a README file"** (optionnel)
6. Cliquez sur **"Create repository"**

## Étape 2 : Ajouter les fichiers

1. Dans votre dépôt, cliquez sur **"Add file" → "Create new file"**
2. Nommez le fichier **`app.py`**
3. Collez le code de `app.py` fourni
4. Cliquez sur **"Commit changes"** en bas
5. Répétez pour :
   - `melanges.json`
   - `requirements.txt`
   - `README.md`

## Étape 3 : Déployer sur Streamlit

1. Allez sur [Streamlit Community Cloud](https://share.streamlit.io)
2. Connectez-vous avec votre compte GitHub
3. Cliquez sur **"New app"**
4. Sélectionnez votre dépôt
5. Branche : `main`
6. Fichier principal : `app.py`
7. Cliquez sur **"Deploy!"**

## Étape 4 : Récupérer et partager le lien

- Lien public : `https://votre-nom-app.streamlit.app`
- Partagez sur WhatsApp, réseaux sociaux ou dans votre rapport.

## Commandes Git rapides (si vous travaillez en local)

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/votre-compte/votre-repo.git
git push -u origin main