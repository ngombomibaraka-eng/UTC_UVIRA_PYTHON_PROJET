# 🐍 Projet Python — UTC-Uvira

> **Travaux pratiques, exercices et projet final du cours de Programmation Python**

## 📖 Présentation du projet

**UTC_UVIRA_PYTHON_PROJET** est un projet académique réalisé dans le cadre du cours de **Programmation Python pour Débutant** à l’**Université Technologique du Congo (UTC-Uvira)**.

Ce dépôt rassemble les différents travaux réalisés au cours de la formation, depuis les notions fondamentales de Python jusqu’à la conception d’une application web avec **Streamlit**.

L’objectif principal est de permettre une progression pratique à travers :

* les fonctions et méthodes Python ;
* les structures de données ;
* la manipulation des fichiers ;
* l’utilisation des bibliothèques ;
* la gestion des erreurs et des exceptions ;
* la création d’applications avec Streamlit ;
* la réalisation d’un projet final complet.

---

## 🎯 Objectifs pédagogiques

À la fin de ce projet, l’étudiant doit être capable de :

* comprendre les concepts fondamentaux du langage Python ;
* créer et utiliser des fonctions ;
* manipuler les méthodes associées aux différents types de données ;
* travailler avec les tuples et les fichiers ;
* utiliser des bibliothèques Python ;
* gérer les erreurs avec `try/except` ;
* développer de petites applications interactives ;
* utiliser **Streamlit** pour créer une interface web ;
* organiser un projet Python de manière structurée ;
* documenter et présenter un projet informatique.

---

# 📚 Modules du projet

## 🔹 Module 4 — Fonctions et méthodes

Le quatrième module est consacré à l’apprentissage des **fonctions et méthodes en Python**.

Il contient :

* des exercices d’apprentissage ;
* des travaux pratiques ;
* des mini-projets ;
* des captures d’écran des résultats obtenus.

### Contenu

```text
MODULE_4_FONCTIONS_METHODES/
├── README.md
├── exercices_apprentissage.py
├── travaux_pratiques.py
├── mini_projets.py
└── captures/
```

Ce module permet notamment de comprendre comment créer des fonctions réutilisables, transmettre des paramètres et retourner des résultats.

---

## 🔹 Module 5 — Notions essentielles

Le cinquième module approfondit plusieurs notions importantes du langage Python.

Il aborde notamment :

* les tuples ;
* les fichiers ;
* les bibliothèques ;
* la gestion des erreurs ;
* la validation des données ;
* les premières applications avec Streamlit.

### Contenu

```text
MODULE_5_NOTIONS_ESSENTIELLES/
├── README.md
├── concepts_base.py
├── gestion_erreurs.py
├── app_bienvenue.py
├── app_jeu_nombre.py
├── requirements.txt
└── captures/
```

Deux applications Streamlit sont notamment proposées :

* **Application de bienvenue** ;
* **Jeu du juste nombre**.

---

## 🔹 Module 6 — Projet final

Le sixième module constitue l’étape finale du parcours.

Il consiste à développer une **plateforme de mélanges naturels** avec Python et Streamlit.

L’application principale est développée dans `app.py` et utilise un fichier JSON comme source de données.

### Contenu

```text
MODULE_6_PROJET_FINAL/
├── README.md
├── app.py
├── melanges.json
├── requirements.txt
├── exercices_supplementaires.py
└── captures/
```

### Principaux éléments

* `app.py` : application principale ;
* `melanges.json` : données utilisées par l'application ;
* `requirements.txt` : dépendances nécessaires ;
* `exercices_supplementaires.py` : exercices pratiques ;
* `captures/` : captures d’écran de l’application.

---

# 📁 Architecture complète du projet

```text
UTM_UVIRA_PYTHON_PROJET/
│
├── README.md
│
├── MODULE_4_FONCTIONS_METHODES/
│   ├── README.md
│   ├── exercices_apprentissage.py
│   ├── travaux_pratiques.py
│   ├── mini_projets.py
│   └── captures/
│       └── (images des résultats)
│
├── MODULE_5_NOTIONS_ESSENTIELLES/
│   ├── README.md
│   ├── concepts_base.py
│   ├── gestion_erreurs.py
│   ├── app_bienvenue.py
│   ├── app_jeu_nombre.py
│   ├── requirements.txt
│   └── captures/
│       └── (images des résultats)
│
├── MODULE_6_PROJET_FINAL/
│   ├── README.md
│   ├── app.py
│   ├── melanges.json
│   ├── requirements.txt
│   ├── exercices_supplementaires.py
│   └── captures/
│       └── (images de l'application déployée)
│
└── DOCUMENTS_SUPPLEMENTAIRES/
    ├── guide_depLOIEMENT.md
    ├── annexe_pseudocode.md
    └── bibliographie.md
```

---

# 🛠️ Technologies utilisées

| Technologie     | Utilisation                                          |
| --------------- | ---------------------------------------------------- |
| **Python 3.8+** | Langage principal                                    |
| **Streamlit**   | Création des interfaces web                          |
| **JSON**        | Stockage et gestion des données                      |
| **Git**         | Gestion des versions                                 |
| **GitHub**      | Hébergement et partage du code                       |
| **HTML/CSS**    | Personnalisation éventuelle des interfaces Streamlit |

### Bibliothèques Python

Le projet utilise notamment des bibliothèques standards telles que :

```text
json
csv
datetime
random
math
```

ainsi que :

```text
streamlit
```

pour les applications web.

---

# ⚙️ Installation

## 1. Vérifier Python

Avant de commencer, vérifiez que Python est installé :

```bash
python --version
```

ou :

```bash
python3 --version
```

Le projet nécessite **Python 3.8 ou une version plus récente**.

---

## 2. Cloner le projet

Si le projet est disponible sur GitHub :

```bash
git clone URL_DU_DEPOT
```

Puis accéder au dossier :

```bash
cd UTM_UVIRA_PYTHON_PROJET
```

---

## 3. Installer les dépendances

Pour le Module 5 :

```bash
cd MODULE_5_NOTIONS_ESSENTIELLES
pip install -r requirements.txt
```

Pour le projet final :

```bash
cd ../MODULE_6_PROJET_FINAL
pip install -r requirements.txt
```

---

# ▶️ Exécution des applications

## Module 5

### Application de bienvenue

Depuis le dossier `MODULE_5_NOTIONS_ESSENTIELLES` :

```bash
streamlit run app_bienvenue.py
```

### Jeu du juste nombre

```bash
streamlit run app_jeu_nombre.py
```

---

## Module 6 — Projet final

Depuis le dossier :

```bash
cd MODULE_6_PROJET_FINAL
```

Lancer l'application :

```bash
streamlit run app.py
```

L'application sera ensuite accessible depuis le navigateur à l'adresse locale indiquée par Streamlit.

---

# 🧪 Exercices et travaux pratiques

Le projet ne se limite pas à l'application finale. Il contient également plusieurs exercices permettant de suivre progressivement l'apprentissage.

### Module 4

* Exercices d'apprentissage ;
* Travaux pratiques TP1 à TP4 ;
* Mini-projets 1 et 2.

### Module 5

* Exercices sur les tuples ;
* Manipulation des fichiers ;
* Utilisation des bibliothèques ;
* Gestion des erreurs ;
* Validation des données ;
* Applications Streamlit.

### Module 6

* Exercices supplémentaires ;
* Conception du projet final ;
* Développement de l'application ;
* Gestion des données JSON ;
* Déploiement de l'application.

---

# 📄 Documents supplémentaires

Le dossier `DOCUMENTS_SUPPLEMENTAIRES/` contient les documents nécessaires à la compréhension et à la présentation du projet.

```text
DOCUMENTS_SUPPLEMENTAIRES/
├── guide_depLOIEMENT.md
├── annexe_pseudocode.md
└── bibliographie.md
```

### `guide_depLOIEMENT.md`

Contient les instructions relatives au déploiement du projet, notamment avec **GitHub** et **Streamlit**.

### `annexe_pseudocode.md`

Présente le pseudo-code utilisé pour concevoir le projet final avant son implémentation en Python.

### `bibliographie.md`

Répertorie les ressources et références utilisées pendant la réalisation du projet.

---

# 🔄 Méthode de travail

Le projet suit une progression pédagogique en trois grandes étapes :

```text
MODULE 4
Fonctions & Méthodes
        ↓
MODULE 5
Notions essentielles
        ↓
MODULE 6
Projet final
        ↓
Application Streamlit
```

Cette organisation permet de passer progressivement de la **compréhension des concepts** à leur **mise en pratique dans une application complète**.

---

# 🚀 Projet final

Le projet final constitue la synthèse des connaissances acquises durant les différents modules.

Il met en œuvre :

* Python ;
* fonctions et méthodes ;
* structures de données ;
* fichiers JSON ;
* gestion des erreurs ;
* interface utilisateur ;
* Streamlit ;
* organisation modulaire des fichiers ;
* documentation du projet.

---

# 📸 Captures d'écran

Les captures d'écran des différents exercices, travaux pratiques et applications sont conservées dans les dossiers `captures/` de chaque module.

Elles permettent de présenter visuellement les résultats obtenus lors de l'exécution des programmes.

---

# 👨‍🎓 Contexte académique

**Université :** Université Technologique du Congo (UTC-Uvira)
**Cours :** Programmation Python pour Débutant
**Projet :** Travaux pratiques et projet final Python
**Langage principal :** Python
**Framework web :** Streamlit
**Année académique :** 2025–2026

---

# 📌 Conclusion
Ce projet représente un parcours pratique d'apprentissage de Python, allant des notions fondamentales jusqu'à la réalisation d'une application web interactive.

L'organisation en modules permet de faciliter la compréhension, la maintenance et l'évolution du projet tout en conservant une documentation claire de chaque étape du travail.
---
## 👤 Auteur
## Mibaraka Michael Ngombo - Etudiant Bac2/ Polytechnique/ Genie logiciel et informatique

**Projet académique — UTC-Uvira 2025-2026**

> *Apprendre la programmation par la pratique, construire des solutions et progresser vers des projets professionnels.*
