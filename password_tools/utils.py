import os

def effacer_ecran():
    """Nettoie la console pour une interface plus propre."""
    # Commande pour Windows (cls) ou Linux/Mac (clear)
    os.system('cls' if os.name == 'nt' else 'clear')

def formater_message(type_msg, message):
    """Ajoute des préfixes visuels aux messages (Succès, Erreur, Info)."""
    if type_msg == "succes":
        return f"[V] SUCCÈS : {message}"
    elif type_msg == "erreur":
        return f"[X] ERREUR : {message}"
    else:
        return f"[*] INFO : {message}"

def valider_entree_numerique(invite, min_val, max_val):
    """Gère la saisie d'un nombre avec validation des bornes."""
    try:
        valeur = int(input(invite))
        if min_val <= valeur <= max_val:
            return valeur, True
        else:
            print(f"La valeur doit être comprise entre {min_val} et {max_val}.")
            return None, False
    except ValueError:
        print("Erreur : Veuillez entrer un nombre entier.")
        return None, False