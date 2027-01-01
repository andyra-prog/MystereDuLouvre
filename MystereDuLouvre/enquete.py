import json
import random
from pathlib import Path

DOSSIER_DATA = Path(__file__).parent / "data"


def charger_json(nom_fichier):

    chemin = DOSSIER_DATA / nom_fichier

    with open(chemin, "r", encoding="utf-8") as fichier:
        return json.load(fichier)
    return None


def def_trouver_personne(code):

    visiteurs = charger_json("visiteurs.json")
    employes = charger_json("employes.json")

    for personne in visiteurs:
        if personne["code"] == code:
            return "visiteur", personne["nom"], personne["role"]

    for personne in employes:
        if personne["code"] == code:
            return "employe", personne["nom"], personne["role"]

    return None, None, None


def def_interroger(detective, code, verite, contexte):

    categorie, nom, role = def_trouver_personne(code)

    if categorie is None:
        print("Personnage introuvable.")
        return

    temoignages = charger_json("temoignages.json")

    temoignage_personne = None

    for temoignage in temoignages:
        if temoignage["code"] == code:
            temoignage_personne = temoignage
            break

    if temoignage_personne is None:
        print("Aucun témoignage trouvé pour ce personnage.")
        return

    personnes_impliquees = []

    for cle in ["coupable", "complice", "complices"]:
        valeur = verite.get(cle)

        if isinstance(valeur, str):
            personnes_impliquees.append(valeur)

        elif isinstance(valeur, list):
            personnes_impliquees.extend(valeur)

    implique = code in personnes_impliquees

    if implique:
        version = "coupable"
    else:
        version = "innocent"

    texte = temoignage_personne["versions"][version]

    inversion = random.randint(1, 10) <= 3

    if implique:
        attitude = "nerveux"
    else:
        attitude = "calme"

    if inversion:
        if attitude == "nerveux":
            attitude = "calme"
        else:
            attitude = "nerveux"

    print("\n========== INTERROGATOIRE ==========")
    print("Personnage :", nom)
    print("Code :", code)
    print("Catégorie :", categorie)
    print("Rôle :", role)
    print("Attitude :", attitude)
    print("\nTémoignage :")
    print(texte)
    print("====================================")

    personnes_interrogees = contexte.setdefault(
        "personnes_interrogees", []
    )

    if code not in personnes_interrogees:
        personnes_interrogees.append(code)

        detective["score"] += 5

    if categorie == "visiteur":

        suspects = contexte.setdefault(
            "suspects_identifies", []
        )

        if code not in suspects:
            suspects.append(code)

    def_sauvegarder(detective, contexte, verite)
