# ======================================================
# MODULE 4 – TRAVAUX PRATIQUES (40 pts)
# ======================================================

# ======================================================
# TP1 (10 pts) – Calculatrice simple
# ======================================================
def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Erreur: Division par zéro impossible"
    return a / b

def test_calculatrice():
    print("\n" + "="*50)
    print("TP1 – CALCULATRICE SIMPLE")
    print("="*50)
    a = float(input("Entrez le premier nombre : "))
    b = float(input("Entrez le deuxième nombre : "))
    print(f"\n{a} + {b} = {addition(a, b)}")
    print(f"{a} - {b} = {soustraction(a, b)}")
    print(f"{a} * {b} = {multiplication(a, b)}")
    print(f"{a} / {b} = {division(a, b)}")


# ======================================================
# TP2 (10 pts) – Calcul des aires
# ======================================================
def rectangle(longueur, largeur):
    return longueur * largeur

def carre(cote):
    return cote * cote

def cercle(rayon):
    return 3.14159 * rayon * rayon

def test_aires():
    print("\n" + "="*50)
    print("TP2 – CALCUL DES AIRES")
    print("="*50)
    
    l = float(input("Longueur du rectangle : "))
    L = float(input("Largeur du rectangle : "))
    print(f"Aire du rectangle : {rectangle(l, L)}")
    
    c = float(input("\nCôté du carré : "))
    print(f"Aire du carré : {carre(c)}")
    
    r = float(input("\nRayon du cercle : "))
    print(f"Aire du cercle : {cercle(r):.2f}")


# ======================================================
# TP3 (10 pts) – Nombres pairs avec boucle for
# ======================================================
def pair(n):
    """Affiche tous les nombres pairs de 2 à n."""
    print(f"\nNombres pairs jusqu'à {n} :")
    for i in range(2, n+1, 2):
        print(i, end=" ")
    print()

def test_pair():
    print("\n" + "="*50)
    print("TP3 – NOMBRES PAIRS")
    print("="*50)
    n = int(input("Entrez la limite (ex: 20) : "))
    pair(n)


# ======================================================
# TP4 (10 pts) – Utilisation des méthodes
# ======================================================
def test_phrases():
    print("\n" + "="*50)
    print("TP4 – MANIPULATION DE PHRASES (méthodes)")
    print("="*50)
    phrase = input("Saisissez une phrase : ")
    print(f"\nPhrase en majuscules : {phrase.upper()}")
    print(f"Phrase en minuscules : {phrase.lower()}")
    print(f"Nombre de caractères : {len(phrase)}")
    print(f"Nombre de mots : {len(phrase.split())}")
    print("\nNote : upper(), lower(), split() sont des méthodes.")
    print("len() est une fonction intégrée.")


# ======================================================
# MENU PRINCIPAL
# ======================================================
def menu_tp():
    print("\n" + "="*50)
    print("MODULE 4 – TRAVAUX PRATIQUES")
    print("="*50)
    while True:
        print("\n1 - TP1 : Calculatrice simple")
        print("2 - TP2 : Calcul des aires")
        print("3 - TP3 : Nombres pairs")
        print("4 - TP4 : Manipulation de phrases")
        print("0 - Quitter")
        
        choix = input("\nVotre choix : ")
        
        if choix == "1":
            test_calculatrice()
        elif choix == "2":
            test_aires()
        elif choix == "3":
            test_pair()
        elif choix == "4":
            test_phrases()
        elif choix == "0":
            print("\nAu revoir !")
            break
        else:
            print("Choix invalide. Veuillez réessayer.")


# ======================================================
# EXÉCUTION PRINCIPALE
# ======================================================
if __name__ == "__main__":
    menu_tp()