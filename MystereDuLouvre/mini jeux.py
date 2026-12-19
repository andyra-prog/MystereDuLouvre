import json

def def_charger_enigme(enigmes:json):
    with open("enigmes.json", "r") as enigme_f:
        enigmes = json.load(enigme_f)

    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme

    return {}

import unicodedata

def def_normaliser(enigmes:json):
    enigmes = enigmes.strip().lower()
    enigmes = unicodedata.normalize("NFD", enigmes)
    enigmes = "".join(c for c in enigmes if unicodedata.category(c) != "Mn")
    return enigmes
