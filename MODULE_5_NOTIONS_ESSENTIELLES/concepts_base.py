
# ======================================================
# MODULE 5 – CONCEPTS DE BASE
# ======================================================

import math
import random
import csv
from datetime import datetime

# ======================================================
# 1. TUPLES (structures immuables)
# ======================================================
print("\n" + "="*50)
print("1. TUPLES")
print("="*50)

coordonnees = (10, 20)
print(f"Coordonnées : {coordonnees}")
print(f"Premier élément : {coordonnees[0]}")
print(f"Deuxième élément : {coordonnees[1]}")

# Un tuple est immuable – la ligne suivante provoquerait une erreur
# coordonnees[0] = 5

# Tuple avec un seul élément (la virgule est obligatoire)
unique = (5,)
print(f"Tuple d'un seul élément : {unique}")

# ======================================================
# 2. FICHIERS (lecture et écriture)
# ======================================================
print("\n" + "="*50)
print("2. FICHIERS")
print("="*50)

# Écriture (mode 'w' : crée ou écrase)
with open("exemple.txt", "w", encoding="utf-8") as f:
    f.write("Ligne 1 : Bonjour Python\n")
    f.write("Ligne 2 : Ceci est un fichier texte.\n")
    f.write("Ligne 3 : Apprentissage des fichiers.\n")
print("✓ Fichier 'exemple.txt' créé et écrit.")

# Ajout (mode 'a' : ajoute à la fin)
with open("exemple.txt", "a", encoding="utf-8") as f:
    f.write("Ligne 4 : Nouvelle ligne ajoutée.\n")
print("✓ Contenu ajouté au fichier.")

# Lecture complète (mode 'r')
print("\n--- Lecture complète ---")
with open("exemple.txt", "r", encoding="utf-8") as f:
    contenu = f.read()
    print(contenu)

# Lecture ligne par ligne
print("\n--- Lecture ligne par ligne ---")
with open("exemple.txt", "r", encoding="utf-8") as f:
    lignes = f.readlines()
    for i, ligne in enumerate(lignes, 1):
        print(f"Ligne {i} : {ligne.strip()}")

# ======================================================
# 3. BIBLIOTHÈQUE STANDARD
# ======================================================
print("\n" + "="*50)
print("3. BIBLIOTHÈQUE STANDARD")
print("="*50)

# Module math
print(f"Racine carrée de 25 : {math.sqrt(25)}")  # 5.0
print(f"Puissance 2^10 : {pow(2, 10)}")          # 1024
print(f"Valeur absolue de -15 : {abs(-15)}")     # 15

# Module random
print(f"Nombre aléatoire entre 1 et 100 : {random.randint(1, 100)}")
print(f"Choix aléatoire : {random.choice(['Python', 'Java', 'C++'])}")

# Module datetime
maintenant = datetime.now()
print(f"Date et heure actuelles : {maintenant.strftime('%d/%m/%Y à %H:%M:%S')}")

# Module CSV
print("\n--- Fichier CSV ---")
with open("etudiants.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Nom", "Âge", "Filière"])
    writer.writerow(["Alice", 20, "Informatique"])
    writer.writerow(["Bob", 22, "Mathématiques"])
    writer.writerow(["Charlie", 21, "Physique"])
print("✓ Fichier 'etudiants.csv' créé.")

print("\n--- Lecture du CSV ---")
with open("etudiants.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for ligne in reader:
        print(ligne)

# ======================================================
# 4. RÉCAPITULATIF DES STRUCTURES
# ======================================================
print("\n" + "="*50)
print("4. RÉCAPITULATIF DES STRUCTURES")
print("="*50)
print("- Liste : modifiable (ex: [1, 2, 3])")
print("- Tuple : immuable (ex: (1, 2, 3))")
print("- Dictionnaire : accès par clé (ex: {'nom': 'Alice'})")