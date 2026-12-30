from utils import charger_fichier, trier


def _codes_visiteurs():
    visiteurs = charger_fichier("visiteurs.json")
    codes = []
    for personne in visiteurs:
        codes.append(personne["code"])
    return codes


def _table_noms():
    noms = {}
    for nom_fichier in ("visiteurs.json", "employes.json"):
        personnes = charger_fichier(nom_fichier)
        for personne in personnes:
            noms[personne["code"]] = personne["nom"]
    return noms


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
    codes_visiteurs = _codes_visiteurs()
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
        for code in codes_visiteurs:
            if code != coupable and code != piege:
                innocente.append(code)
    elif role == "faux_vol":
        for code in codes_visiteurs:
            innocente.append(code)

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


def analyser(detective, verite):
    scores = {}
    bases = verite["scores_de_base"]
    for code in bases:
        valeur = bases[code]
        if valeur < 0:
            scores[code] = 0
        elif valeur > 100:
            scores[code] = 100
        else:
            scores[code] = valeur

    cartes = cartes_trouvees(detective, verite)
    for carte in cartes:
        for code in carte["implique"]:
            if code in scores:
                scores[code] += 15
                if scores[code] > 100:
                    scores[code] = 100
        for code in carte["innocente"]:
            if code in scores:
                scores[code] -= 20
                if scores[code] < 0:
                    scores[code] = 0

    noms = _table_noms()
    hypotheses = []
    for code, score in trier(scores):
        nom = noms.get(code, code)
        if score >= 70:
            hypotheses.append(nom + " : très suspect, concentrez vos recherches.")
        elif score >= 45:
            hypotheses.append(nom + " : suspect, à interroger en priorité.")
        elif score <= 10:
            hypotheses.append(nom + " : quasiment innocenté.")

    detective["hypotheses"] = hypotheses
    return scores


def afficher_cartes(detective, verite):
    cartes = cartes_trouvees(detective, verite)
    if len(cartes) == 0:
        print("Aucun indice trouvé pour le moment.")
        return
    for carte in cartes:
        ident = carte.get("id")
        if ident is None:
            ident = carte.get("code")
        print(f"[{ident}] {carte['titre']}")
        print(f"  {carte['texte']}")


def afficher_scores(scores):
    noms = _table_noms()
    print("Scores de suspicion (sur 100)")
    for code, score in trier(scores):
        nom = noms.get(code, code)
        print(f"{nom:<22} {score}")
