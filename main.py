import customtkinter as ctk

##Structure de données imposées : 

# Aliment -> tuple (glucide, lipide, protéine) en gramme pour 100g (valeurs aproximatives)
ALIMENTS = {'pate cuite': (30, 1, 5), # Déclaration du dictionnaire "ALIMENTS" qui contient tous les aliments en clé et en valeur leur composition en macronutriments
            'riz cuit': (28, 0.3, 3),
            'pain': (50, 1.5, 9),
            'lentille cuite': (17, 0.5, 9),
            'poulet': (0, 4, 27),
            'oeuf': (0.5, 10, 13),
            'brocoli': (4, 0.4, 3),
            'carrote': (7, 0.2, 1),
            'pomme': (12, 0.2, 0.3),
            'yaourt nature': (5, 1.5, 4),
            'emmental': (0, 29, 28),
            'huile': (0, 100, 0)}

# Aliment -> chaine de caractère : famille
FAMILLES = {'pate cuite': 'féculent', # Déclaration du dictionnaire "FAMILLES" qui contient tous les aliments en clé et en valeur leur famille
            'riz cuit': 'féculent',
            'pain': 'féculent',
            
            'lentille cuite': 'légumineuse',

            'brocoli': 'légume',
            'carrote': 'légume',

            'pomme': 'fruit',
            
            'poulet': 'produit animal',
            'oeuf': 'produit animal',
            
            'yaourt nature': 'produit laitier (animal)',
            'emmental': 'produit laitier (animal)',
            
            'huile': 'matière grasse'}

# Repas -> liste de tuples (aliment, grammes)
REPAS = [] # La liste du repas est par défaut vide car l'utilisateur n'a encore rien ajouté à son repas

def apport(REPAS):
    '''Cette fonction calcule la quantité total des macronutriments contenue dans chaque aliment pour une masse'''

    total = [0, 0, 0]

    for aliment, masse in REPAS: # Parcours du tuple par élément pour obtenir la clé et la masse de l'aliment
        composition = ALIMENTS.get(aliment) # Récupération de la composition en macronutriments de l'aliment dans le dictionnaire "ALIMENTS" à partir de la clé "aliment" issue du parcours par élément de la liste repas 

        total[0] += (composition[0] * masse) / 100 # Calcul de la quantité total de glucides dans le repas -> utilisation de l'égalité du produit en croix, x correspond à la quantité du macro nutriment : quantité pour 100g/100 = quantité pour xmasse/masse dans le repas -> xmasse correspond à la donnée manquante
        total[1] += (composition[1] * masse) / 100 # Calcul de la quantité total de lipides dans le repas -> utilisation de l'égalité du produit en croix, x correspond à la quantité du macro nutriment : quantité pour 100g/100 = quantité pour xmasse/masse dans le repas -> xmasse correspond à la donnée manquante
        total[2] += (composition[2] * masse) / 100 # Calcul de la quantité total de protéines dans le repas -> utilisation de l'égalité du produit en croix, x correspond à la quantité du macro nutriment : quantité pour 100g/100 = quantité pour xmasse/masse dans le repas -> xmasse correspond à la donnée manquante

    return tuple(round(macronutriment) for macronutriment in total) # On retourne alors le tuple par compréhension qui arrondi chaque macronutriments à l'unité contenues dans la liste "total"

def ajouter(REPAS, aliment, grammes):
    '''Cette fonction vérifie si l'aliment est valide puis l'ajoute à la liste "repas" un tuple qui contient l'aliment et sa quantité en grammes'''

    if aliment not in ALIMENTS.keys(): # Vérification de la présence de la validité de l'aliment renseigné par l'utilisateur
        return False
  
    REPAS.append((aliment, grammes)) # Ajout du tuple qui contient l'aliment ainsi que sa masse à la liste "repas"

    return True

app = ctk.CTk() # Création de la fenêtre principal the l'application avec la classe CTk
app.title("food-management") # La méthode ".title" affecte comme titre de la fenêtre la chaine de caractère en paramètre
app.geometry("1200x1000") # La géométrie de l'application correspond à la taille de la fenêtre en pixel (LARGEURxHAUTEUR)
app.configure(fg_color="#6B8E78") # La méthode "configure" permet de configurer l'application, ici on modifie la couleur de la fenêtre pour un vert pale

app.grid_columnconfigure(0, weight=1)
app.grid_rowconfigure(0, weight=1)

frame = ctk.CTkFrame(app)
frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
frame.grid_columnconfigure((0, 1), weight=1)

app.mainloop() # Démarre l'application


def main():
    '''Fonction principal où sera éxécuté l'essentiel du code'''
    pass

if __name__ == '__main__':
    main()