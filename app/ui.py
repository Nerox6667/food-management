import customtkinter as ctk

# Configuration générale
def create_app(REPAS):
    '''Crée et configure la fenêtre principale'''

    app = ctk.CTk() # Création de la fenêtre principal de l'application avec la classe CTk, on utilisera "app." pour ajouter les widgets à la fenêtre
    app.title("food-management") # La méthode ".title" affecte comme titre de la fenêtre la chaine de caractère en paramètre
    app.geometry("1200x1000") # La géométrie de l'application correspond à la taille de la fenêtre en pixel (LARGEURxHAUTEUR)
    app.configure(fg_color="#6B8E78") # La méthode "configure" permet de configurer l'application, ici on modifie la couleur de la fenêtre pour un vert pale, de plus, "fg_color" permet d'affecter la couleur principal de la fenêtre, ici, pour la définir nous avons utiliser le code héxedécimal d'un vert pale à l'aide d'un site internet : "https://htmlcolorcodes.com/fr/selecteur-de-couleur/"

    # Configuration la grille principale (1 ligne, 2 colonnes)
    app.grid_rowconfigure(0, weight=1) # La ligne 0 prend toute la hauteur
    app.grid_columnconfigure(1, weight=1) # La colonne 1 (principale) prend tout l'espace restant

    général = créer_contenu_principal(app)
    créer_side_bar(app, général, REPAS)
    
    return app

# Construction des parties de l'app
def créer_side_bar(app, général, REPAS):
    '''Créer la barre latérale et ses boutons'''

    app.side_bar = ctk.CTkFrame(app, width=200, corner_radius=0) # Création de la barre latérale qui permet de se déplacer entre les différents onglets de l'application à l'aide d'un cadre : "CTkFrame". On lui attribue 3 paramètre : sa dépendence "app", un largeur de 200px et finalement on définie l'arrondissement des bords frame
    app.side_bar.grid(column=0, row=0, sticky="nsew") # Utilisation de la méthode ".grid()" qui permet de placer l'élément dans un tableau de lignes et de colonnes, on le place alors dans la ligne 0 et dans la colonne 0. Le paramètre "sticky" permet d'attacher le widget à plusieurs bords de la cellule, ici "nsew" correpond aux repères cardinaux en anglais : "Nord, Sud, Est, West"

    app.logo = ctk.CTkLabel(app.side_bar, text="food-management : ", font=ctk.CTkFont(family="Arial", size=25, weight="bold")) # Création d'un "logo", qui correspond au nom de la l'application à l'aide de "CTkLabel", on lui affecte un titre avec "text=" et une police d'écriture avec "font=", cette police est mise en gras, de la famille "Arial" et a une taille de 20px
    app.logo.pack(pady=20, padx=20) # Utilisation de la méthode ".pack()" qui permet d'empiler le widget sur son parent, ici avec les paramètre on applique respectivement une marge de 20px vertical et 20px horizontal

    # Création des boutons de barre latérale 
    app.btn_acceuil = ctk.CTkButton(
        app.side_bar,
        text="Accueil",
        fg_color="dark green",
        hover_color="#054516",
        corner_radius=50,
        height=50,
        width=250,
        font=ctk.CTkFont(family="Arial", size=30, slant="italic")
    ) # Création d'un bouton à l'aide de "CTkButton", on lui applique une hauteur de 50px avec "height" et une largeur de 250px avec "width" ainsi qu'une couleur d'un vert plus foncé lorsque la souris survole le bouton
    app.btn_acceuil.pack(pady=20, padx=20)

    app.btn_option2 = ctk.CTkButton(
        app.side_bar,
        text="Option 2",
        fg_color="dark green",
        hover_color="#054516",
        corner_radius=50,
        height=50,
        width=250,
        font=ctk.CTkFont(family="Arial", size=30, slant="italic")
    ) 
    app.btn_option2.pack(pady=20, padx=20)

    app.btn_option3 = ctk.CTkButton(
        app.side_bar,
        text="Option 3",
        fg_color="dark green",
        hover_color="#054516",
        corner_radius=50,
        height=50,
        width=250,
        font=ctk.CTkFont(family="Arial", size=30, slant="italic")
    ) 
    app.btn_option3.pack(pady=20, padx=20)

    app.btn_option4 = ctk.CTkButton(
        app.side_bar,
        text="Option 4",
        fg_color="dark green",
        hover_color="#054516",
        corner_radius=50,
        height=50,
        width=250,
        font=ctk.CTkFont(family="Arial", size=30, slant="italic")
    )
    app.btn_option4.pack(pady=20, padx=20)

    app.btn_option5 = ctk.CTkButton(
        app.side_bar,
        text="Option 5",
        fg_color="dark green",
        hover_color="#054516",
        corner_radius=50,
        height=50,
        width=250,
        font=ctk.CTkFont(family="Arial", size=30, slant="italic")
    ) 
    app.btn_option5.pack(pady=20, padx=20)

def créer_contenu_principal(app):
    '''Créer le contenu principale de l'application'''

    app.liste_repas = ctk.CTkLabel(
        app,
        text="Repas : ",
        fg_color="transparent",
        text_color="#3B8ED0",
        font=ctk.CTkFont(family="Arial",weight="bold", size=50, underline=True)
    )
    app.liste_repas.grid(column=1, row=0, sticky="nw", pady=20, padx=30)

# Action utilisateur
def ajouter_depuis_interface(REPAS, aliment, grammes, affichage):
    pass

def vider_repas_depuis_interface(REPAS, affichage):
    pass

# Mise à jour du contenu
def actualiser_affichage(REPAS, affichage):
    pass