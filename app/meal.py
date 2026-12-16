from data import ALIMENTS

# Repas -> liste de tuples (aliment, grammes)
REPAS = [] # La liste du repas est par défaut vide car l'utilisateur n'a encore rien ajouté à son repas

def ajouter(REPAS, aliment, grammes):
    '''Cette fonction vérifie si l'aliment et sa masse sont valides puis ajoute à la liste "repas" un tuple qui contient l'aliment et sa quantité en grammes'''
    if aliment not in ALIMENTS.keys(): # Vérification de la présence de la validité de l'aliment renseigné par l'utilisateur
        return False

    if not isinstance(grammes, (int, float)) or grammes <= 0: # Vérification que la masse renseignée est bien un entier ou un nombre décimal et qu'elle ne soit pas inférieur ou égal à 0
        return False

    REPAS.append((aliment, grammes)) # Ajout du tuple qui contient l'aliment ainsi que sa masse à la liste "repas"

    return True