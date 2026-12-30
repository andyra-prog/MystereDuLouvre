from jeu import debuter_enquete

def titre():
    print("=== LE MYSTÈRE DU LOUVRE ===")

def main():
    nom = input("Nom du détective : ").strip()
    while nom == "":
        nom = input("Le nom ne peut pas être vide : ").strip()

    detective = {"nom": nom,"chapitre": 1,"score": 0,"suspects_identifies": [],"indices_trouves": []}

    titre()
    print("Bienvenue Détective", detective["nom"])
    debuter_enquete(detective)


if __name__ == "__main__":
    main()
