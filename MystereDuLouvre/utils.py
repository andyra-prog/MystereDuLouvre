# andy has done this
import json
import os


def chemin(nom):
    return os.path.join("data", nom)

def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as fichier:
        donnees = json.load(fichier)
    return donnees

def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, indent=4, ensure_ascii=False)

def noter_au_journal(message):
    with open(chemin("journal_enquete.txt"), "a", encoding="utf-8") as fichier:
        fichier.write(message + "\n")

def remplacer_rapport(contenu):
    with open(chemin("rapport_final.txt"), "w", encoding="utf-8") as fichier:
        fichier.write(contenu)

def trier(scores):
    liste = []

    for code in scores:
        liste.append((code, scores[code]))

    for i in range(len(liste)):
        for j in range(i + 1, len(liste)):
            if liste[j][1] > liste[i][1]:
                temporaire = liste[i]
                liste[i] = liste[j]
                liste[j] = temporaire

    return liste

