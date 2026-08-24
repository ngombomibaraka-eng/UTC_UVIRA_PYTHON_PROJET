
# ======================================================
# MODULE 4 – EXERCICES D'APPRENTISSAGE (20 pts)
# ======================================================

# ======================================================
# Exercice 1 (4 pts) – Fonction simple
# ======================================================
def bonjour():
    """Affiche un message de bienvenue."""
    print("Bonjour et bienvenue à l'UTC-Uvira !")


# ======================================================
# Exercice 2 (4 pts) – Fonction avec un paramètre
# ======================================================
def saluer(nom):
    """Affiche un message personnalisé."""
    print(f"Bonjour {nom}")


# ======================================================
# Exercice 3 (6 pts) – Fonction avec retour
# ======================================================
def carre(nombre):
    """Retourne le carré d'un nombre."""
    return nombre * nombre


# ======================================================
# Exercice 4 (6 pts) – Calcul de moyenne
# ======================================================
def moyenne(a, b, c):
    """Retourne la moyenne de trois notes."""
    return (a + b + c) / 3


# ======================================================
# TESTS DES EXERCICES
# ======================================================
def test_exercices():
    print("\n" + "="*50)
    print("EXERCICES D'APPRENTISSAGE – MODULE 4")
    print("="*50)

    print("\n--- Exercice 1 : Fonction bonjour() ---")
    bonjour()
    bonjour()

    print("\n--- Exercice 2 : Fonction saluer() ---")
    saluer("Jean")
    saluer("Marie")
    saluer("Alex")

    print("\n--- Exercice 3 : Fonction carre() ---")
    print(f"Le carré de 8 est : {carre(8)}")  # 64
    print(f"Le carré de 5 est : {carre(5)}")  # 25

    print("\n--- Exercice 4 : Fonction moyenne() ---")
    print(f"Moyenne de 14, 16, 17 = {moyenne(14, 16, 17):.2f}")  # 15.67
    print(f"Moyenne de 10, 12, 14 = {moyenne(10, 12, 14):.2f}")  # 12.00


# ======================================================
# EXÉCUTION PRINCIPALE
# ======================================================
if __name__ == "__main__":
    test_exercices()