# ======================================================
# MODULE 4 – MINI-PROJETS (40 pts)
# ======================================================

# ======================================================
# Mini-projet 1 (20 pts) – Tester si un nombre est pair
# ======================================================
def est_pair(nombre):
    """Retourne True si le nombre est pair, False sinon."""
    return nombre % 2 == 0

def test_pair_impair():
    print("\n" + "="*50)
    print("MINI-PROJET 1 – PAIR OU IMPAIR")
    print("="*50)
    n = int(input("Entrez un nombre : "))
    if est_pair(n):
        print(f"{n} est pair")
    else:
        print(f"{n} est impair")


# ======================================================
# Mini-projet 2 (20 pts) – Gestion des notes d'un étudiant
# ======================================================
def saisir_nom():
    return input("Entrez le nom de l'étudiant : ")

def saisir_notes():
    n1 = float(input("Note de Mathématiques : "))
    n2 = float(input("Note de Python : "))
    n3 = float(input("Note de Base de données : "))
    return n1, n2, n3

def calculer_moyenne(a, b, c):
    return (a + b + c) / 3

def decision(moyenne):
    if moyenne >= 10:
        return "Admis"
    else:
        return "Ajourné"

def afficher_rapport():
    print("\n" + "="*50)
    print("MINI-PROJET 2 – GESTION DES NOTES")
    print("="*50)
    
    nom = saisir_nom()
    n1, n2, n3 = saisir_notes()
    moy = calculer_moyenne(n1, n2, n3)
    resultat = decision(moy)
    
    print("\n" + "="*50)
    print("RAPPORT DE L'ÉTUDIANT")
    print("="*50)
    print(f"Nom : {nom}")
    print("\nNotes :")
    print(f"  - Mathématiques : {n1}")
    print(f"  - Python : {n2}")
    print(f"  - Base de données : {n3}")
    print(f"\nMoyenne : {moy:.2f}")
    print(f"Résultat : {resultat}")
    if resultat == "Admis":
        print("Félicitations !")
    else:
        print("Encouragements !")
    print("="*50)


# ======================================================
# MENU PRINCIPAL
# ======================================================
def menu_mini_projets():
    print("\n" + "="*50)
    print("MODULE 4 – MINI-PROJETS")
    print("="*50)
    print("\n1 - Mini-projet 1 : Pair ou impair")
    print("2 - Mini-projet 2 : Gestion des notes")
    print("0 - Quitter")
    
    choix = input("\nVotre choix : ")
    
    if choix == "1":
        test_pair_impair()
    elif choix == "2":
        afficher_rapport()
    elif choix == "0":
        print("\nAu revoir !")
    else:
        print("Choix invalide.")


# ======================================================
# EXÉCUTION PRINCIPALE
# ======================================================
if __name__ == "__main__":
    menu_mini_projets()