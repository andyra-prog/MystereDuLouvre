def titre():
    print("Mystère du Louvre")


def main():
    nom_saisi = intput("Saisir un nom")
    detective = {"nom": nom_saisi, "chapitre": 1, "score": 0, "suspects_identifies": [], "indices_trouves": []}
    titre()
    print("Bienvenue Détective", detective["nom"])