# ======================================================
# MODULE 5 – GESTION DES ERREURS (TRY/EXCEPT)
# ======================================================

# ======================================================
# Exemple 1 : Capture d'erreurs précises
# ======================================================
def division_securisee():
    print("\n" + "="*50)
    print("EXEMPLE 1 : DIVISION SÉCURISÉE")
    print("="*50)
    
    try:
        x = int(input("Entrez un nombre : "))
        print(f"10 / {x} = {10 / x}")
    except ValueError:
        print("❌ Erreur : Vous devez entrer un nombre valide.")
    except ZeroDivisionError:
        print("❌ Erreur : Division par zéro impossible.")
    else:
        print("✅ Calcul réussi !")
    finally:
        print("🔹 Bloc finally exécuté (quoi qu'il arrive).")


# ======================================================
# Exemple 2 : Boucle while avec validation
# ======================================================
def saisie_age():
    print("\n" + "="*50)
    print("EXEMPLE 2 : VALIDATION AVEC BOUCLE WHILE")
    print("="*50)
    
    while True:
        try:
            age = int(input("Entrez votre âge : "))
            if age < 0:
                raise ValueError("L'âge ne peut pas être négatif.")
            print(f"✅ Âge enregistré : {age}")
            break
        except ValueError as e:
            print(f"❌ Erreur : {e}. Réessayez.")


# ======================================================
# Exemple 3 : Gestion de fichier introuvable
# ======================================================
def lecture_fichier():
    print("\n" + "="*50)
    print("EXEMPLE 3 : GESTION DE FICHIER INTROUVABLE")
    print("="*50)
    
    try:
        with open("fichier_inexistant.txt", "r", encoding="utf-8") as f:
            print(f.read())
    except FileNotFoundError:
        print("❌ Erreur : Le fichier 'fichier_inexistant.txt' est introuvable.")
    except PermissionError:
        print("❌ Erreur : Permission refusée pour lire ce fichier.")
    else:
        print("✅ Fichier lu avec succès.")
    finally:
        print("🔹 Opération terminée.")


# ======================================================
# Exemple 4 : Validation sans try (utilisation de isdigit)
# ======================================================
def validation_sans_try():
    print("\n" + "="*50)
    print("EXEMPLE 4 : VALIDATION SANS TRY")
    print("="*50)
    
    x = input("Entrez un nombre différent de 0 : ")
    while not x.isdigit() or int(x) == 0:
        print("❌ Entrée invalide. Veuillez entrer un nombre valide.")
        x = input("Entrez un nombre différent de 0 : ")
    
    x = int(x)
    print(f"✅ 10 / {x} = {10 / x}")
    print("Note : isdigit() vérifie que la chaîne ne contient que des chiffres.")


# ======================================================
# MENU PRINCIPAL
# ======================================================
def menu_gestion_erreurs():
    print("\n" + "="*50)
    print("MODULE 5 – GESTION DES ERREURS")
    print("="*50)
    
    while True:
        print("\n1 - Exemple 1 : Division sécurisée")
        print("2 - Exemple 2 : Validation avec while")
        print("3 - Exemple 3 : Fichier introuvable")
        print("4 - Exemple 4 : Validation sans try")
        print("0 - Quitter")
        
        choix = input("\nVotre choix : ")
        
        if choix == "1":
            division_securisee()
        elif choix == "2":
            saisie_age()
        elif choix == "3":
            lecture_fichier()
        elif choix == "4":
            validation_sans_try()
        elif choix == "0":
            print("\nAu revoir !")
            break
        else:
            print("Choix invalide. Veuillez réessayer.")


# ======================================================
# EXÉCUTION PRINCIPALE
# ======================================================
if __name__ == "__main__":
    menu_gestion_erreurs()