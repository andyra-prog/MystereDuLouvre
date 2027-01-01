import json

def lire_employes(employes:json):
    with open(employes, "r") as employe:
        personnages = json.load(employe)
    resultat = ()
    for personnage in personnages:
        code = personnage["code"]
        nom = personnage["nom"]
        role = personnage["role"]
        resultat += ((code, nom, role),)
    return resultat

def lire_visiteurs(visiteurs:json):
    with open(visiteurs.json, "r") as visiteur:
        personnages = json.load(visiteur)
    resultat_v = ()
    for personnage in personnages:
        code = personnage["code"]
        nom = personnage["nom"]
        role = personnage["role"]
        resultat_v += ((code, nom, role),)
    return resultat
