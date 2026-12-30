from utils import charger_fichier, trier
from personnages import VISITEURS, CODES

def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        return ["I01", "I07", "I09", "I10"]
    liste = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        liste.append("I08")
    return liste
    

def cibles(role, verite):
    implique = []
    innocente = []
    coupable = verite.get("coupable_principal")
    complice = verite.get("complice")
    piege = verite.get("innocente")
    type_affaire = verite.get("type_affaire")

    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice is not None:
            implique.append(complice)
        elif coupable is not None:
            implique.append(coupable)
    elif role == "empreinte_gants" or role == "chronologie_trou":
        if coupable is not None:
            implique.append(coupable)
    elif role == "extrait_camera":
        if type_affaire == "mise_en_scene":
            if piege is not None:
                implique.append(piege)
        elif coupable is not None:
            implique.append(coupable)
    elif role == "mise_en_scene":
        if piege is not None:
            implique.append(piege)
    elif role == "alibi_solide":
        for v in VISITEURS:
            code = v[0]
            if code != coupable and code != piege:
                innocente.append(code)
    elif role == "faux_vol":
        for v in VISITEURS:
            innocente.append(v[0])

    return implique, innocente

def cartes_trouvees(detective, verite):
    cartes = charger_fichier("indices.json")
    trouves = detective["indices_trouves"]
    resultat = []

    for carte in cartes:
        code_carte = carte.get("id")
        if code_carte is None:
            code_carte = carte.get("code")
        if code_carte in trouves:
            copie = {}
            for cle in carte:
                copie[cle] = carte[cle]
            implique, innocente = cibles(carte["role"], verite)
            copie["implique"] = implique
            copie["innocente"] = innocente
            resultat.append(copie)

    return resultat
