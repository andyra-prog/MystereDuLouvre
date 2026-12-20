import json
import unicodedata
detective = {"nom": "Arsène Lupin", "score": 0}
contexte = {"enigmes_terminees": []}
verite = {"type_affaire": "vol", "incoherence": "Le coffre était fermé"}

def charger_enigme(enigmes:json):
    with open("enigmes.json", "r") as enigme_final:
        enigmes = json.load(enigme_final)

    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme

    return {}


def normaliser(enigmes:json):
    enigmes = enigmes.strip().lower()
    enigmes = unicodedata.normalize("NFD", enigmes)
    enigmes = "".join(c for c in enigmes if unicodedata.category(c) != "Mn")
    return enigmes


def enigme_logique(detective):

    enigme = def_charger_enigme("E01")

    print(enigme["titre"])
    print(enigme["question"])

    for _ in range(3):

        reponse = input("Entrez le code : ")

        if normaliser(reponse) == normaliser(enigme["reponse"]):

            detective["score"] += 10
            print("Bonne réponse ! +10 points.")
            return True

        else:
            print("Mauvaise réponse.")

    detective["score"] -= 10
    print("Vous avez échoué. -10 points.")
    print("La bonne réponse était :", enigme["reponse"])

    return False


def mots_cles(detective):

    enigme = charger_enigme("E02")

    print(enigme["titre"])
    print(enigme["question"])

    for _ in range(3):

        reponse = input("Quel est le mot-clé ? ")

        if normaliser(reponse) == normaliser(enigme["reponse"]):

            detective["score"] += 10
            print("Bonne réponse ! +10 points.")
            return True

        else:
            detective["score"] -= 2
            print("Mauvaise réponse. -2 points.")

    print("Vous avez échoué.")
    print("La bonne réponse était :", enigme["reponse"])

    return False


def incoherence(detective, verite):

    enigme = charger_enigme("E03")

    type_affaire = verite["type_affaire"]

    version_trouvee = None

    for version in enigme["versions"]:

        if version["type_affaire"] == type_affaire:
            version_trouvee = version
            break

    if version_trouvee is None:
        return False

    print(enigme["titre"])
    print("Identifiez l'incohérence parmi ces éléments :")

    elements = version_trouvee["elements"]

    for i, element in enumerate(elements):
        print(i + 1, "-", element)

    tentatives = 0

    while tentatives < 3:

        reponse = input("Votre réponse : ")

        choix_valide = False

        for element in elements:
            if normaliser(reponse) == normaliser(element):
                choix_valide = True
                break

        if not choix_valide:
            print("Choix invalide. Cette saisie ne compte pas.")
            continue

        tentatives += 1

        if normaliser(reponse) == normaliser(verite["incoherence"]):

            detective["score"] += 10
            print("Bonne réponse ! +10 points.")
            return True

        else:

            detective["score"] -= 3
            print("Mauvaise réponse. -3 points.")

    print("Vous avez échoué.")
    print("La bonne réponse était :", verite["incoherence"])

    return False