import json
import random
import unicodedata


def _charger_enigme(identifiant):
    with open("data/enigmes.json", "r", encoding="utf-8") as fichier:
        enigmes = json.load(fichier)

    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme

    return {}


def _normaliser(texte):
    texte = str(texte).strip().lower()
    texte = unicodedata.normalize("NFD", texte)

    resultat = ""

    for caractere in texte:
        if unicodedata.category(caractere) != "Mn":
            resultat += caractere

    return resultat


def enigme_logique(detective):
    enigme = _charger_enigme("E01")

    if not enigme:
        print("Erreur : énigme E01 introuvable.")
        return False

    print("\n" + enigme["titre"])
    print(enigme["question"])

    for _ in range(3):
        reponse = input("\nEntrez le code à trois chiffres : ")

        if _normaliser(reponse) == _normaliser(enigme["reponse"]):
            detective["score"] += 10

            print("Bonne réponse ! Vous gagnez 10 points.")
            return True

        print("Mauvaise réponse.")

    detective["score"] -= 10

    print("\nVous avez échoué.")
    print("Vous forcez la porte avec un pied-de-biche.")
    print("Vous perdez 10 points.")
    print("La bonne réponse était :", enigme["reponse"])

    return False

def mots_cles(detective):
    enigme = _charger_enigme("E02")

    if not enigme:
        print("Erreur : énigme E02 introuvable.")
        return False

    print("\n" + enigme["titre"])
    print(enigme["question"])

    for _ in range(3):
        reponse = input("\nQuel est le mot-clé ? ")

        if _normaliser(reponse) == _normaliser(enigme["reponse"]):
            detective["score"] += 10

            print("Bonne réponse ! Vous gagnez 10 points.")
            return True

        detective["score"] -= 2
        print("Mauvaise réponse. Vous perdez 2 points.")

    print("\nVous avez épuisé vos trois tentatives.")
    print("La bonne réponse était :", enigme["reponse"])

    return False


def incoherence(detective, verite):
    enigme = _charger_enigme("E03")

    if not enigme:
        print("Erreur : énigme E03 introuvable.")
        return False

    version_trouvee = None

    for version in enigme["versions"]:
        if version["type_affaire"] == verite["type_affaire"]:
            version_trouvee = version
            break

    if version_trouvee is None:
        print("Aucune version ne correspond à cette affaire.")
        return False

    elements = version_trouvee["elements"]

    print("\n" + enigme["titre"])
    print("Identifiez l'incohérence parmi les éléments suivants :\n")

    for i in range(len(elements)):
        print(str(i + 1) + " - " + elements[i])

    bonne_reponse = version_trouvee["reponse"]

    tentatives = 0

    while tentatives < 3:
        reponse = input("\nVotre réponse : ")

        choix_valide = False

        for element in elements:
            if _normaliser(reponse) == _normaliser(element):
                choix_valide = True
                break

        if not choix_valide:
            print("Choix invalide. Cette saisie ne compte pas.")
            continue

        tentatives += 1

        if _normaliser(reponse) == _normaliser(bonne_reponse):
            detective["score"] += 10

            print("Bonne réponse ! Vous gagnez 10 points.")
            return True

        detective["score"] -= 3
        print("Mauvaise réponse. Vous perdez 3 points.")

    print("\nVous avez épuisé vos trois tentatives.")
    print("La bonne réponse était :", bonne_reponse)

    return False


def horaires(detective):
    enigme = _charger_enigme("E04")

    if not enigme:
        print("Erreur : énigme E04 introuvable.")
        return False

    evenements = enigme["evenements"]

    evenements_melanges = evenements[:]
    random.shuffle(evenements_melanges)

    ordre_correct = sorted(
        evenements,
        key=lambda hm: hm["ordre"])

    print("\n" + enigme["titre"])
    print("Remettez les événements dans l'ordre chronologique.")
    print("Vous disposez de trois tentatives.\n")

    for i in range(len(evenements_melanges)):
        print(str(i + 1) + " - "+ evenements_melanges[i]["description"])

    for tentative in range(3):
        print("\nTentative", tentative + 1, "/3")

        reponse = input("Entrez les numéros dans l'ordre chronologique ","(exemple : 2, 1, 3, 4) : ")

        numeros = reponse.split(",")

        ordre_valide = True

        if len(numeros) != len(evenements_melanges):
            ordre_valide = False

        ordre_joueur = []

        if ordre_valide:
            for numero in numeros:
                numero = numero.strip()

                if not numero.isdigit():
                    ordre_valide = False
                    break

                ordre_joueur.append(int(numero))

        numeros_valides = list(range(1, len(evenements_melanges) + 1))

        if ordre_valide:
            if sorted(ordre_joueur) != numeros_valides:
                ordre_valide = False

        if ordre_valide:
            ordre_propose = []

            for numero in ordre_joueur:
                ordre_propose.append(evenements_melanges[numero - 1])

            if ordre_propose == ordre_correct:
                detective["score"] += 10

                print("\nBravo ! Chronologie correcte.")
                print("Vous gagnez 10 points.")

                print("\nChronologie correcte :")

                for evenement in ordre_correct:
                    print("- " + evenement["description"])

                return True

        detective["score"] -= 3
        print("Ordre incorrect. Vous perdez 3 points.")

    print("\nVous avez épuisé vos trois tentatives.")
    print("Voici la chronologie correcte :")

    for evenement in ordre_correct:
        print("- " + evenement["description"])

    return False
