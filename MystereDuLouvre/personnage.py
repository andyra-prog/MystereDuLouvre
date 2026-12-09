def _lire_personnages(employex.json) 
employes:[]
employes.append("E01","Indiana Jones","chef de sécurité")
employes.append("E02","Tintin","garde de nuit")
employes.append("E03","Lara Croft","conservatrice")
employes.append("E04","Sherlock Holmes","responsable des réserves")
employes.append("E05","Phileas Fogg","régisseur des salles")
visiteur:[]
visiteur.append("V01","Arsène Lupin","guide du musée")
visiteur.append("V02","Fantômas","mécène anonyme")
visiteur.append("V03","Carmen Sandiego","experte en art")
visiteur.append("V04","Catwomen","collectionneuse")
visiteur.append("V05","Rocambole","journaliste")
visiteur.append("V06","Raffles","antiquaire")
visiteur.append("V07","Vautrin","historien")

def _lire_personnages(employes.json):
    employe = []
    for fichier in employes.json:
        employe.append(tuple(fichier.values()))
    return employe

