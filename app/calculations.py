from .data import ALIMENTS

def apport(REPAS):
    '''Cette fonction calcule la quantité total des macronutriments contenue dans chaque aliment pour une masse'''

    total = [0, 0, 0]

    for aliment, masse in REPAS: # Parcours du tuple par élément pour obtenir la clé et la masse de l'aliment
        composition = ALIMENTS.get(aliment) # Récupération de la composition en macronutriments de l'aliment dans le dictionnaire "ALIMENTS" à partir de la clé "aliment" issue du parcours par élément de la liste repas 

        total[0] += (composition[0] * masse) / 100 # Calcul de la quantité total de glucides dans le repas -> utilisation de l'égalité du produit en croix, x correspond à la quantité du macro nutriment : quantité pour 100g/100 = quantité pour xmasse/masse dans le repas -> xmasse correspond à la donnée manquante
        total[1] += (composition[1] * masse) / 100 # Calcul de la quantité total de lipides dans le repas -> utilisation de l'égalité du produit en croix, x correspond à la quantité du macro nutriment : quantité pour 100g/100 = quantité pour xmasse/masse dans le repas -> xmasse correspond à la donnée manquante
        total[2] += (composition[2] * masse) / 100 # Calcul de la quantité total de protéines dans le repas -> utilisation de l'égalité du produit en croix, x correspond à la quantité du macro nutriment : quantité pour 100g/100 = quantité pour xmasse/masse dans le repas -> xmasse correspond à la donnée manquante

    return tuple(round(macronutriment) for macronutriment in total) # On retourne alors le tuple par compréhension qui arrondi chaque macronutriments à l'unité contenues dans la liste "total"