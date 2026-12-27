
def titre():
    print("Le mystère du Louvre")
contexte = {"interroges": []}
verite = {"coupable_principal": None,"complice": None,"type_affaire": None, "innocente": None,"vol_au_depart": 0,"scores_de_base": {} }

def main():
    nom_saisi = input("Saisir le nom du detective : ")

    while nom_saisi == "":
        nom_saisi = input("Le nom ne peut pas etre vide. Reessayez : ")

    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }

    titre()

    print("Bienvenue Détective", detective["nom"])

