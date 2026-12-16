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