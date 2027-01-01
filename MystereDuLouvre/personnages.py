import json

def _lire_personnages(nom_fichier):
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        personnages = json.load(fichier)

    resultat = []

    for personnage in personnages:
        resultat.append((
            personnage["code"],
            personnage["nom"],
            personnage["role"]
        ))

    return tuple(resultat)


VISITEURS = _lire_personnages(visiteurs.json)
EMPLOYES = _lire_personnages(employes.json)