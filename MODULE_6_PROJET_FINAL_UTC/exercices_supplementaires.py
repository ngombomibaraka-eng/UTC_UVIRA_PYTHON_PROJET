# ======================================================
# MODULE 6 – EXERCICES PRATIQUES SUPPLÉMENTAIRES
# ======================================================

import json
from pathlib import Path

# ======================================================
# Exercice 1 : Ajouter un mélange dans le JSON
# ======================================================
def ajouter_melange():
    print("\n" + "="*50)
    print("EXERCICE 1 : AJOUTER UN MÉLANGE")
    print("="*50)
    
    nouveau = {
        "nom": "Détox verte",
        "objectifs": ["Détox", "Bien-être"],
        "ingredients": ["Concombre", "Citron", "Menthe"],
        "preparation": "Mixer tous les ingrédients avec de l'eau. Boire frais le matin.",
        "precautions": "À consommer avec modération."
    }
    
    chemin = Path("melanges.json")
    try:
        with open(chemin, "r", encoding="utf-8") as f:
            data = json.load(f)
        data.append(nouveau)
        with open(chemin, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print("✅ Nouveau mélange ajouté avec succès !")
    except FileNotFoundError:
        print("❌ Fichier 'melanges.json' introuvable.")
    except json.JSONDecodeError:
        print("❌ Le fichier JSON est mal formaté.")


# ======================================================
# Exercice 2 : Trier les mélanges par nombre d'ingrédients
# ======================================================
def trier_par_ingredients():
    print("\n" + "="*50)
    print("EXERCICE 2 : TRIER PAR NOMBRE D'INGRÉDIENTS")
    print("="*50)
    
    chemin = Path("melanges.json")
    try:
        with open(chemin, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        data_triee = sorted(data, key=lambda x: len(x["ingredients"]))
        
        print("\nMélanges triés par nombre d'ingrédients :")
        for m in data_triee:
            print(f"  - {m['nom']} : {len(m['ingredients'])} ingrédients")
    except FileNotFoundError:
        print("❌ Fichier 'melanges.json' introuvable.")


# ======================================================
# Exercice 3 : Version console (sans Streamlit)
# ======================================================
def version_console():
    print("\n" + "="*50)
    print("EXERCICE 3 : VERSION CONSOLE")
    print("="*50)
    
    chemin = Path("melanges.json")
    try:
        with open(chemin, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("❌ Fichier 'melanges.json' introuvable.")
        return
    
    # Extraire les objectifs uniques
    objectifs = set()
    for m in data:
        for obj in m["objectifs"]:
            objectifs.add(obj)
    
    print("\nObjectifs disponibles :")
    for i, obj in enumerate(sorted(objectifs), 1):
        print(f"  {i}. {obj}")
    
    choix = input("\nEntrez le nom exact de l'objectif : ")
    
    resultats = [m for m in data if choix in m["objectifs"]]
    
    if resultats:
        print(f"\n🔍 {len(resultats)} mélange(s) trouvé(s) :")
        for m in resultats:
            print(f"\n🍹 {m['nom']}")
            print(f"   Ingrédients : {', '.join(m['ingredients'])}")
            print(f"   Préparation : {m['preparation']}")
            if m.get("precautions"):
                print(f"   ⚠️ Précautions : {m['precautions']}")
    else:
        print("Aucun résultat trouvé pour cet objectif.")


# ======================================================
# MENU PRINCIPAL
# ======================================================
def menu_exercices():
    print("\n" + "="*50)
    print("MODULE 6 – EXERCICES SUPPLÉMENTAIRES")
    print("="*50)
    
    while True:
        print("\n1 - Exercice 1 : Ajouter un mélange")
        print("2 - Exercice 2 : Trier par ingrédients")
        print("3 - Exercice 3 : Version console")
        print("0 - Quitter")
        
        choix = input("\nVotre choix : ")
        
        if choix == "1":
            ajouter_melange()
        elif choix == "2":
            trier_par_ingredients()
        elif choix == "3":
            version_console()
        elif choix == "0":
            print("\nAu revoir !")
            break
        else:
            print("Choix invalide. Veuillez réessayer.")


# ======================================================
# EXÉCUTION PRINCIPALE
# ======================================================
if __name__ == "__main__":
    menu_exercices()