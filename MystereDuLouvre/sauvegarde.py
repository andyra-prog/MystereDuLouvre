import json
import os
from datetime import datetime

def def_verifier():

    if not os.path.exists("data/sauvegarde.json"):
        return False

    try:
        with open("data/sauvegarde.json", "r", encoding="utf-8") as fichier:
            sauvegarde = json.load(fichier)

        if not sauvegarde:
            return False

        if sauvegarde.get("detective") is None:
            return False

        if sauvegarde.get("contexte") is None:
            return False

        if sauvegarde.get("verite") is None:
            return False

        return True

    except (json.JSONDecodeError, OSError):
        return False

def def_charger():

    with open("data/sauvegarde.json", "r", encoding="utf-8") as fichier:
        sauvegarde = json.load(fichier)

    detective = sauvegarde["detective"]
    contexte = sauvegarde["contexte"]
    verite = sauvegarde["verite"]

    return detective, contexte, verite

def def_sauvegarder(detective, contexte, verite):

    sauvegarde = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite,
        "sauvegarde_le": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }

    os.makedirs("data", exist_ok=True)

    with open("data/sauvegarde.json", "w", encoding="utf-8") as fichier:
        json.dump(sauvegarde, fichier, indent=4, ensure_ascii=False)

def def_effacer():

    sauvegarde = {
        "detective": None,
        "contexte": None,
        "verite": None,
        "sauvegarde_le": None
    }

    os.makedirs("data", exist_ok=True)

    with open("data/sauvegarde.json", "w", encoding="utf-8") as fichier:
        json.dump(sauvegarde, fichier, indent=4, ensure_ascii=False)

