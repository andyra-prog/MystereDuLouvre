def choisir_indices(type_affaire) :
    l = []
    if type_affaire == "faux_vol" :
        l = ["I01", "I07", "I09", "I10"]
    else:
        l = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
        if type_affaire == "mise_en_scene" :
            l.append("I08")
    return l

def _cibles(role,verite):
    implique = []
    innocente = []
    if role == "temoignage_contradictoire" or role =="contournement_alarme":
        if complice == None:
            implique += verite["coupable_principal"]
        else:
            implique += verite["complice"]
    elif role == "empreinte_gants" or role == "temoignage_contradictoire":
        implique += verite["coupable_principal"]
    elif role == "extrait_camera":
        if innocente == None:
            implique += verite["coupable_principal"]
        else:
            implique += verite["innocente"]
    elif role == "mise_en_scene":
        if verite["innocente"] != None:
            implique += verite["innocente"]
    elif role == "alibi_solide":
        for i in verite["scores_de_base"]:
            if i != verite["coupable_principal"] or i != verite["innocente"]:
                implique += verite["scores_de_base"][i]
    elif role == "faux_vol":
        for i in verite["scores_de_base"]:
            implique += verite["scores_de_base"][i]
    return implique, innocente

def cartes_trouvees(detective,verite):

