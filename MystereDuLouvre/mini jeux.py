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

def enigme_logique(joueur, etat_partie):

    enigme = charger_enigme("E01")

    if not enigme:
        print("Erreur : énigme E01 introuvable.")
        return False

    print("\n" + enigme["titre"])
    print(enigme["question"])

    for _ in range(3):

        reponse = input("\nEntrez le code : ")

        if normaliser(reponse) == normaliser(enigme["reponse"]):

            joueur["score"] += 10
            etat_partie["enigmes_terminees"].append("E01")

            print("Bonne réponse ! +10 points.")
            return True

        print("Mauvaise réponse.")

    joueur["score"] -= 10
    etat_partie["enigmes_terminees"].append("E01")

    print("Vous avez échoué. -10 points.")
    print("La bonne réponse était :", enigme["reponse"])

    return False

def mots_cles(joueur, etat_partie):

    enigme = charger_enigme("E02")

    if not enigme:
        print("Erreur : énigme E02 introuvable.")
        return False

    print("\n" + enigme["titre"])
    print(enigme["question"])

    for _ in range(3):

        reponse = input("\nQuel est le mot-clé ? ")

        if normaliser(reponse) == normaliser(enigme["reponse"]):

            joueur["score"] += 10
            etat_partie["enigmes_terminees"].append("E02")

            print("Bonne réponse ! +10 points.")
            return True

        else:
            detective["score"] -= 2
            print("Mauvaise réponse. -2 points.")

    print("Vous avez échoué.")
    print("La bonne réponse était :", enigme["reponse"])

    etat_partie["enigmes_terminees"].append("E02")

    return False

def incoherence(joueur, etat_partie, scenario_verite):

    enigme = charger_enigme("E03")

    if not enigme:
        print("Erreur : énigme E03 introuvable.")
        return False

    version_trouvee = None

    for version in enigme["versions"]:

        if version["type_affaire"] == scenario_verite["type_affaire"]:
            version_trouvee = version
            break

    if version_trouvee is None:
        print("Aucune version ne correspond à cette affaire.")
        return False

    print("\n" + enigme["titre"])
    print("Identifiez l'incohérence parmi les éléments suivants :\n")

    elements = version_trouvee["elements"]

    for i, element in enumerate(elements):
        print(i + 1, "-", element)

    tentatives = 0

    while tentatives < 3:

        reponse = input("\nVotre réponse : ")

        choix_valide = False

        for element in elements:

            if normaliser(reponse) == normaliser(element):
                choix_valide = True
                break

        if not choix_valide:
            print("Choix invalide. Cette saisie ne compte pas.")
            continue

        tentatives += 1

        if normaliser(reponse) == normaliser(scenario_verite["incoherence"]):

            joueur["score"] += 10
            etat_partie["enigmes_terminees"].append("E03")

            print("Bonne réponse ! +10 points.")
            return True

        joueur["score"] -= 3
        print("Mauvaise réponse. -3 points.")

    print("\nVous avez échoué.")
    print("La bonne réponse était :", scenario_verite["incoherence"])

    etat_partie["enigmes_terminees"].append("E03")

    return False


import random

def horaires(joueur, etat_partie, scenario_verite):

    enigme = def_charger_enigme("E04")

    if not enigme:
        print("Erreur : énigme E04 introuvable.")
        return False

    evenements = enigme["evenements"]

    evenements_melanges = evenements.copy()
    random.shuffle(evenements_melanges)

    print("\n" + enigme["titre"])
    print("\nRemets les événements dans l'ordre chronologique.")
    print("Tu disposes de 3 tentatives.\n")

    for i, evenement in enumerate(evenements_melanges):
        print(f"{i + 1}. {evenement['description']}")

    ordre_correct = sorted(evenements,key=lambda evenement: evenement["ordre"])

    for tentative in range(3):

        print(f"\nTentative {tentative + 1}/3")

        reponse = input("Entre les numéros dans l'ordre chronologique ", "(exemple : 2, 1, 3, 4) : ")

        try:
            ordre_joueur = [int(numero.strip())for numero in reponse.split(",")]
        except ValueError:
            print("Réponse invalide. Tu perds 3 points.")
            joueur["score"] -= 3

            def_sauvegarder(joueur, etat_partie, scenario_verite)
            continue

        numeros_valides = list(range(1, len(evenements_melanges) + 1))

        if sorted(ordre_joueur) != numeros_valides:
            print("Ordre invalide. Tu perds 3 points.")
            joueur["score"] -= 3

            def_sauvegarder(joueur, etat_partie, scenario_verite)
            continue

        ordre_propose = [evenements_melanges[numero - 1] for numero in ordre_joueur]

        if ordre_propose == ordre_correct:

            print("\nBravo ! Chronologie correcte.")

            joueur["score"] += 10

            print("\nChronologie correcte :")

            for evenement in ordre_correct:
                print("-", evenement["description"])

            if "E04" not in etat_partie["enigmes_terminees"]:
                etat_partie["enigmes_terminees"].append("E04")

            def_sauvegarder(joueur, etat_partie, scenario_verite)

            return True

        else:
            print("Mauvais ordre ! Tu perds 3 points.")

            joueur["score"] -= 3

            def_sauvegarder(joueur, etat_partie, scenario_verite)

    print("\nTu as épuisé tes trois tentatives.")

    print("\nVoici la chronologie correcte :")

    for evenement in ordre_correct:
        print("-", evenement["description"])

    if "E04" not in etat_partie["enigmes_terminees"]:
        etat_partie["enigmes_terminees"].append("E04")

    def_sauvegarder(joueur, etat_partie, scenario_verite)

    return False

