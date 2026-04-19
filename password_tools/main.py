from generator import gen_mdp
from checker import verif_mdp
def menu():
    while True:
        print("\n menu de sécurité de notre systeme")
        print("1. Générer un mot de pass")
        print("2.Tester un mot de pass")
        print("3. Qitter")
        choix = input("votre choix:")
        if choix == "1":
            print(f"Mot de pass généré est {gen_mdp(long=20)}")
        if choix =="2":
            mdp_test = input(" Entrez un mot de pass et voir")
            niveau, conseil = verif_mdp(mdp_test)
            print(f"niveau {niveau}")
            print(f"conseils {conseil}")
        if choix == "3":
            print("Fermeture")
            break
        else:
            print("Choix non pris en compte!")
if __name__ == "__main__":
    menu()