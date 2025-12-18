#Projet 1 écrit par MOISANT lény TNSIB
# Importe tout le module Tkinter
from tkinter import *
# Importe tout le module random
from random import *


# Initialise la fenêtre principale
fenetre = Tk()
# Définit le titre de la fenêtre.
fenetre.title('Projet n°1     TNSIB_Lény_MOISANT')
# Configure la taille de la fenêtre et sa couleur de fond.
fenetre.config(width=1200, height=800, bg='lightgrey')

# Création d'un canevas pour afficher les avatars
canevas = Canvas(fenetre, height=3000, width=3000, bg='lightgrey')
canevas.place(x=-2, y=-2)

# Dictionnaire pour stocker les images des maisons.
images_maison = {}
# Dictionnaire pour stocker les images des personnages.
images_personnage = {}

# Liste qui contiendra des éléments graphiques
elements_graphiques = []
# Liste vide pour stocker des fonctions
fonctions = []

# Liste de personnages
liste_personnages = ['personnage1', 'personnage2', 'personnage3']
# Liste de maisons
liste_maisons = ['maison1', 'maison2', 'maison3']

# Dictionnaire pour stocker les préférences des personnages pour les maisons.
preference_maisons_par_personnage = {}
# Dictionnaire pour stocker les préférences des maisons pour les personnages.
preference_personnages_par_maison = {}

# Dictionnaire pour stocker des boutons liés aux préférences des maisons par personnage.
bouton_preference_maisons_par_personnage = {}
# Dictionnaire pour stocker des labels liés aux préférences des maisons par personnage.
label_preference_maisons_par_personnage = {}

# Dictionnaire pour stocker des boutons liés aux préférences des personnages par maison.
bouton_preference_personnages_par_maison = {}
# Dictionnaire pour stocker des labels liés aux préférences des personnages par maison.
label_preference_personnages_par_maison = {}

# Label pour afficher l'erreur de doublon ou plus
label_erreur = Label(fenetre, text="Attention doublon en rouge sur le chiffre de préférence !!!", bg="lightgrey",
                     fg="red", font=('arial', 14, 'bold'))

# Cette fonction fait une copie de la liste donnée, élément par élément, dans une nouvelle liste.
# cela permet de pas modifier la liste d'origine
def copie_liste(liste):
    # Initialise une liste vide qui va stocker les éléments de la liste d'entrée
    liste_resultat = []
    # Parcours chaque élément de la liste d'entrée
    for element in liste:
        # Ajoute l'élément courant dans la liste de résultat
        liste_resultat.append(element)
    # Retourne la liste copiée
    return liste_resultat

# Cette fonction fait une copie de du dictionnaire, liste par liste, dans un nouveau dictionnaire.
# cela permet de pas modifier le dictionnaire d'origine
def copie_dictionnaire_de_liste(dictionnaire):
    # Initialise le dictionnaire de retour
    dictionnaire_resultat = {}
    # Parcours chaque clé du disctionnaire pour faire la copie dans le dictionnaire de retour
    for cle in dictionnaire:
        dictionnaire_resultat[cle] = copie_liste(dictionnaire[cle])
    # Retourne le dictionnaire copié
    return dictionnaire_resultat

# Cette fonction mélange la liste en utilisant une copie de la liste d'entrée pour extraire des éléments aléatoires,
# les ajouter à une nouvelle liste, et les supprimer de la liste d'origine.
def melange_liste(liste):
    # Crée une liste vide pour stocker le résultat mélangé
    liste_resultat = []
    # Crée une copie de la liste d'entrée pour ne pas la modifier directement
    liste_entree = copie_liste(liste)
    # Continue tant qu'il reste des éléments dans la liste d'entrée
    while len(liste_entree) > 0:
        # Sélectionne un élément aléatoire dans la liste d'entrée
        element = choice(liste_entree)
        # Ajoute cet élément dans la liste de résultat
        liste_resultat.append(element)
        # Retire cet élément de la liste d'entrée pour éviter les doublons
        liste_entree.remove(element)
    # Retourne la liste mélangée
    return liste_resultat


#  Cette fonction initialise les deux types de préférences dans l'interface graphique et dans les dictionnaires de
# préférences
def initialise_preferences():
    # Initialisation d'un compteur pour suivre l'index des maisons dans la boucle
    numero_maison = 0
    # Boucle pour chaque maison dans la liste des maisons
    for maison in liste_maisons:
        # Associe à chaque maison une liste de personnages mélangée (préférence des personnages par maison)
        preference_personnages_par_maison[maison] = melange_liste(liste_personnages)
        # Initialise une liste vide pour les boutons de préférence des personnages par maison
        bouton_preference_personnages_par_maison[maison] = []
        # Initialise une liste vide pour les labels de préférence des maisons par personnage
        label_preference_personnages_par_maison[maison] = []
        # Compteur pour suivre la position du personnage dans les préférences de la maison
        numero_preference = 0
        # Boucle pour chaque personnage dans les préférences de la maison actuelle
        for personnage in preference_personnages_par_maison[maison]:
            # Crée un bouton avec l'image du personnage et lie une commande à l'événement de clic
            bouton = Button(fenetre, image=images_personnage[personnage][1],
                            command=click_maison_choix[numero_maison][numero_preference])
            # Ajoute ce bouton à la liste de boutons associée à cette maison
            bouton_preference_personnages_par_maison[maison].append(bouton)
            # Crée un label pour le numéro de preference de cette maison
            label = Label(fenetre, text=str(numero_preference + 1), bg='lightgrey', font=('arial', 30, 'bold'))
            # Ajoute ce label à la liste de labels associée à cette maison
            label_preference_personnages_par_maison[maison].append(label)
            # Incrémente le numéro de préférence pour le personnage suivant
            numero_preference = numero_preference + 1
        # Incrémente le compteur de maison pour la maison suivante
        numero_maison = numero_maison + 1

    # Initialisation d'un compteur pour suivre l'index des personnages dans la boucle
    numero_personnage = 0
    # Boucle pour chaque personnage dans la liste des personnages
    for personnage in liste_personnages:
        # Associe à chaque personnage une liste de maisons mélangée (préférence des maisons par personnage)
        preference_maisons_par_personnage[personnage] = melange_liste(liste_maisons)
        # Initialise une liste vide pour les boutons de préférence des maisons par personnage
        bouton_preference_maisons_par_personnage[personnage] = []
        # Initialise une liste vide pour les labels de préférence des maisons par personnage
        label_preference_maisons_par_personnage[personnage] = []
        # Compteur pour suivre la position de la maison dans les préférences du personnage
        numero_preference = 0
        # Boucle pour chaque maison dans les préférences du personnage actuel
        for maison in preference_maisons_par_personnage[personnage]:
            # Crée un bouton avec l'image de la maison et lie une commande à l'événement de clic
            bouton = Button(fenetre, image=images_maison[maison][1],
                            command=click_personnage_choix[numero_personnage][numero_preference])
            # Ajoute ce bouton à la liste de boutons associée à ce personnage
            bouton_preference_maisons_par_personnage[personnage].append(bouton)
            # Crée un label pour le numéro de preference de ce personnage
            label = Label(fenetre, text=str(numero_preference + 1), bg='lightgrey', font=('arial', 30, 'bold'))
            # Ajoute ce label à la liste de labels associée à ce personnage
            label_preference_maisons_par_personnage[personnage].append(label)
            # Incrémente le numéro de préférence pour la maison suivante
            numero_preference = numero_preference + 1
        # Incrémente le compteur de personnage pour le personnage suivant
        numero_personnage = numero_personnage + 1

# Cette fonction permet de récupérer l'élément suivant dans une liste donnée.
# quand on arrive au dernier, on repart du premier
def recupere_element_suivant(liste_element, element):
    # Trouve l'indice de l'élément dans la liste.
    position = liste_element.index(element)
    # Renvoie l'élément suivant dans la liste. Le modulo % permet de gérer le cas où l'élément est le
    # dernier de la liste, en renvoyant le premier élément.
    return liste_element[(position+1)%len(liste_element)]

# Cette fonction modifie la préférence d'un personnage pour une maison spécifique.
def change_preference_maison(numero_maison, numero_preference):
    # Utilise une variable globale qui associe les maisons à des personnages.
    global preference_personnages_par_maison
    #Récupère la maison correspondant à numero_maison.
    maison = liste_maisons[numero_maison - 1]
    #  Récupère le personnage lié à cette maison et cette préférence.
    personnage = preference_personnages_par_maison[maison][numero_preference-1]
    # Détermine le personnage suivant.
    personnage_suivant = recupere_element_suivant(liste_personnages, personnage)
    # Remplace l'ancien personnage par le suivant.
    preference_personnages_par_maison[maison][numero_preference - 1] = personnage_suivant
    # Affiche les préférences mises à jour pour la maison.
    affiche_preferences_maison(maison, numero_maison - 1)

# Cette fonction modifie la préférence d'une maison pour un personnage spécifique.
def change_preference_personnage(numero_personnage, numero_preference):
    # Utilise une variable globale qui associe les personnages à des maisons.
    global preference_maisons_par_personnage
    # Récupère le personnage correspondant.
    personnage = liste_personnages[numero_personnage - 1]
    # Récupère la maison liée à ce personnage et cette préférence.
    maison = preference_maisons_par_personnage[personnage][numero_preference-1]
    # Détermine la maison suivante.
    maison_suivante = recupere_element_suivant(liste_maisons, maison)
    # Met à jour la maison pour cette préférence.
    preference_maisons_par_personnage[personnage][numero_preference - 1] = maison_suivante
    # Affiche les préférences mises à jour pour le personnage.
    affiche_preferences_personnage(personnage, numero_personnage - 1)


# Cette fonction vérifie s'il y a des doublons dans une liste de préférences. Si une préférence
# est répétée, elle enregistre la position de la première occurrence ainsi que celles des
# répétitions dans liste_erreurs, puis renvoie cette liste d'erreurs.
def verifie_preferences(liste_preferences):
    # Initialisation d'une liste vide pour stocker les erreurs trouvées
    liste_erreurs = []
    # Initialisation d'un dictionnaire vide pour suivre les préférences déjà rencontrées
    dictionnaire_verif = {}
    # Variable pour suivre l'index actuel dans la liste des préférences
    numero_preference = 0
    # Parcourt chaque élément de la liste des préférences
    for preference in liste_preferences:
        # Si la préférence n'a pas encore été rencontrée
        if preference not in dictionnaire_verif.keys():
            # Ajoute la préférence dans le dictionnaire avec sa position dans la liste
            dictionnaire_verif[preference] = numero_preference
        else:
            # Si la préférence a déjà été rencontrée et que l'erreur n'a pas encore été ajoutée
            if dictionnaire_verif[preference] not in liste_erreurs:
                # Ajoute la position initiale de la première occurrence à la liste des erreurs
                liste_erreurs.append(dictionnaire_verif[preference])
            # Ajoute la position actuelle de la répétition à la liste des erreurs
            liste_erreurs.append(numero_preference)
        # Incrémente l'index de la préférence
        numero_preference = numero_preference + 1
    # Retourne la liste des erreurs (indices des doublons)
    return liste_erreurs


# Ces fonctions redirigent des clics sur des boutons vers la bonne fonction de traitement de click
# avec les bons arguments pour interragir avec l'interface graphique,
# liée au système de préférences. Chaque fonction appelle
# change_preference_personnage() avec un personnage et une colonne spécifique
def click_p1_c1():
    change_preference_personnage(1, 1)

def click_p1_c2():
    change_preference_personnage(1, 2)

def click_p1_c3():
    change_preference_personnage(1, 3)

def click_p2_c1():
    change_preference_personnage(2, 1)

def click_p2_c2():
    change_preference_personnage(2, 2)

def click_p2_c3():
    change_preference_personnage(2, 3)

def click_p3_c1():
    change_preference_personnage(3, 1)

def click_p3_c2():
    change_preference_personnage(3, 2)

def click_p3_c3():
    change_preference_personnage(3, 3)

click_personnage_choix = [
    [click_p1_c1, click_p1_c2, click_p1_c3],
    [click_p2_c1, click_p2_c2, click_p2_c3],
    [click_p3_c1, click_p3_c2, click_p3_c3],
]

def click_m1_c1():
    change_preference_maison(1, 1)

def click_m1_c2():
    change_preference_maison(1, 2)

def click_m1_c3():
    change_preference_maison(1, 3)

def click_m2_c1():
    change_preference_maison(2, 1)

def click_m2_c2():
    change_preference_maison(2, 2)

def click_m2_c3():
    change_preference_maison(2, 3)

def click_m3_c1():
    change_preference_maison(3, 1)

def click_m3_c2():
    change_preference_maison(3, 2)

def click_m3_c3():
    change_preference_maison(3, 3)

click_maison_choix = [
    [click_m1_c1, click_m1_c2, click_m1_c3],
    [click_m2_c1, click_m2_c2, click_m2_c3],
    [click_m3_c1, click_m3_c2, click_m3_c3],
]

# Cette fonction charge des images associées à des maisons et des personnages, les
# stocke dans des dictionnaires globaux images_maison et images_personnage.
# les grandes images sont stockées en permière position dans chaque liste, et les miniatures en deuxième position
def chargement_images():
    # images_maison et images_personnage sont définies comme des variables globales
    # pour être accessibles en dehors de la fonction.
    global images_maison, images_personnage
    #Pour chaque maison dans la liste liste_maisons,
    for maison in liste_maisons:
        # un tableau images est créé.
        images = []
        # Deux images sont chargées pour chaque maison : l'image principale et sa version miniature
        images.append(PhotoImage(file="Images/"+ maison + ".png"))
        images.append(PhotoImage(file="Images/"+ maison + "_miniature.png"))
        images_maison[maison] = images

    # #Pour chaque personnage dans la liste liste_maisons,
    for personnage in liste_personnages:
        # un tableau images est créé.
        images = []
        # Deux images sont chargées pour chaque personnage : l'image principale et sa version miniature
        images.append(PhotoImage(file="Images/" + personnage + ".png"))
        images.append(PhotoImage(file="Images/" + personnage + "_miniature.png"))
        images_personnage[personnage] = images

# Cette fonction affiche les préférences de personnages pour une maison donnée.
def affiche_preferences_maison(maison, numero_maison):
    # Les préférences des personnages (preference_personnages_par_maison), les boutons, et les
    # labels correspondants sont récupérés à partir des dictionnaires globaux.
    preference_personnages = preference_personnages_par_maison[maison]
    bouton_preference_personnages = bouton_preference_personnages_par_maison[maison]
    label_preference_personnages = label_preference_personnages_par_maison[maison]
    numero_preference = 0
    # Pour chaque personnage dans les préférences de la maison, l'image miniature du
    # personnage est affichée dans le bouton.
    for personnage in preference_personnages:
        # Le bouton et le label sont positionnés selon des coordonnées calculées
        bouton = bouton_preference_personnages[numero_preference]
        bouton.config(image=images_personnage[personnage][1])
        bouton.place(x=682, y=110 + numero_maison * 200 + numero_preference * 56)
        label = label_preference_personnages[numero_preference]
        label.place(x=735, y=110 + numero_maison * 200 + numero_preference * 56)
        # La variable numero_preference permet de gérer l'index des personnages dans les préférences.
        numero_preference = numero_preference + 1

# Affiche une maison en créant un Label avec son image et affiche les préférences associées à cette maison.
def affiche_maison(maison, numero_maison):
    # Crée un Label pour afficher l'image de la maison
    label = Label(fenetre, image=images_maison[maison][0])
    # Crée un widget Label pour afficher l'image de la maison
    label.place(x=770, y=110 + numero_maison * 200)
    # Ajoute ce label à la liste des éléments graphiques pour le garder en référence
    elements_graphiques.append(label)
    # Appelle la fonction pour afficher les préférences associées à la maison
    affiche_preferences_maison(maison, numero_maison)

# affiche et détermine la position respective des maisons.
def affiche_maisons():
    # Initialise le compteur pour les maisons
    numero_maison = 0
    # Parcourt la liste des maisons à afficher
    for maison in liste_maisons:
        # Affiche chaque maison avec son numéro correspondant
        affiche_maison(maison, numero_maison)
        # Incrémente le compteur pour la maison suivante
        numero_maison = numero_maison + 1

# Affiche les maisons préférées d'un personnage.
def affiche_preferences_personnage(personnage, numero_personnage):
    # Récupère la liste des maisons préférées pour le personnage donné
    preference_maisons = preference_maisons_par_personnage[personnage]
    # Récupère les boutons et labels liés aux préférences de maisons pour ce personnage
    bouton_preference_maisons = bouton_preference_maisons_par_personnage[personnage]
    label_preference_maisons = label_preference_maisons_par_personnage[personnage]
    # Initialise le compteur pour les préférences
    numero_preference = 0
    # Parcourt la liste des maisons préférées du personnage
    for maison in preference_maisons:
        # Configure et place le bouton correspondant à la maison préférée
        bouton = bouton_preference_maisons[numero_preference]
        # Utilise une image spécifique pour les préférences
        bouton.config(image=images_maison[maison][1])
        bouton.place(x=220, y=110 + numero_personnage * 200 + numero_preference * 56)
        # Configure et place le label correspondant
        label = label_preference_maisons[numero_preference]
        label.place(x=185, y=110 + numero_personnage * 200 + numero_preference * 56)
        # Incrémente le compteur pour la préférence suivante
        numero_preference = numero_preference + 1

# Affiche un personnage sous forme de label avec une image, positionné selon son index (gestion de l'affichage vertical). Les préférences (comme les maisons) sont également affichées.
def affiche_personnage(personnage, numero_personnage):
    # Création d'un label pour afficher l'image du personnage.
    label = Label(fenetre, image=images_personnage[personnage][0])
    # Placement du label dans la fenêtre selon la position Y calculée en fonction du numéro du personnage.
    label.place(x=50, y=110 + numero_personnage * 200)
    # Ajout du label à la liste des éléments graphiques pour une gestion ultérieure (affichage, suppression, etc.).
    elements_graphiques.append(label)
    # Appel de la fonction pour afficher les préférences du personnage (maisons associées).
    affiche_preferences_personnage(personnage, numero_personnage)


#  Affiche tous les personnages de la liste en appelant affiche_personnage pour chaque personnage.
def affiche_personnages():
    # Initialisation du compteur de personnage à 0.
    numero_personnage = 0
    # Parcours de la liste de personnages et affichage de chaque personnage un par un.
    for personnage in liste_personnages:
        # Appel de la fonction pour afficher le personnage et ses préférences.
        affiche_personnage(personnage, numero_personnage)
        # Incrémentation du numéro de personnage pour gérer l'affichage en position verticale.
        numero_personnage = numero_personnage + 1

# Réinitialise la couleur des labels associés aux préférences des personnages et des maisons pour corriger des erreurs (par exemple, une mauvaise couleur de texte).
def efface_erreur():
    # Parcourt chaque personnage et met à jour la couleur de police de leurs préférences (maisons) à noir pour corriger des erreurs d'affichage.
    for personnage in label_preference_maisons_par_personnage:
        for label in label_preference_maisons_par_personnage[personnage]:
            # Configuration de la couleur de texte à noir.
            label.config(fg="black")
    # Parcourt chaque maison et met également à jour la couleur de police des préférences de personnages associés.
    for maison in label_preference_personnages_par_maison:
        for label in label_preference_personnages_par_maison[maison]:
            # Configuration de la couleur de texte à noir.
            label.config(fg="black")

# Cette fonction affiche les erreurs de préférences pour un personnage donné.
def affiche_erreur_preferences_personnage(personnage, liste_erreurs):
    # Récupère la liste des labels associés aux préférences du personnage.
    labels = label_preference_maisons_par_personnage[personnage]
    # Initialise un compteur pour suivre l'index du label actuel.
    numero_label = 0
    # Parcourt chaque label dans la liste des labels du personnage.
    for label in labels:
        # Si l'index actuel du label est dans la liste des erreurs, cela signifie qu'il y a une erreur à cet endroit.
        if numero_label in liste_erreurs:
            # Change la couleur du texte du label en rouge pour indiquer une erreur.
            label.config(fg="red")
        # Incrémente l'index du label pour continuer le parcours.
        numero_label = numero_label + 1

# Cette fonction fonctionne de manière similaire à affiche_erreur_preferences_personnage, mais elle s'applique
# aux préférences des personnages liées à une maison spécifique.
def affiche_erreur_preferences_maison(maison, liste_erreurs):
    # Récupère les labels pour tous les personnages concernant une maison spécifique.
    labels = label_preference_personnages_par_maison[maison]
    numero_label = 0
    for label in labels:
        if numero_label in liste_erreurs:
            label.config(fg="red")
        numero_label = numero_label + 1

# Cette fonction dessine le résultat sous forme de lignes entre les "mariages"
def affiche_ligne(personnage, maison):
    #  Récupère l'index du personnage dans la liste des personnages.
    numero_personnage = liste_personnages.index(personnage)
    #  Récupère l'index de la maison dans la liste des maisons.
    numero_maison = liste_maisons.index(maison)

    # Dessine une ligne entre le personnage et la maison sur le canevas graphique.
    canevas.create_line(370,180 + numero_personnage * 200, 650, 180 + numero_maison * 200, width=3)
    # Crée deux petits cercles noirs aux extrémités de la ligne pour les démarquer visuellement.
    canevas.create_oval(365,175 + numero_personnage * 200, 375, 185 + numero_personnage * 200, fill="black")
    canevas.create_oval(645,175 + numero_maison * 200, 655, 185 + numero_maison * 200, fill="black")

# Cette fonction fait l'appel à la fonction de résolution d'un problème de "mariage stable" (l'algorithme de Gale-Shapley)
# entre des personnages et des maisons en vérifiant d'abord les préférences des uns pour les autres et en affichant les erreurs éventuelles.
def calcule_mariage():
    #  Cette variable est utilisée pour compter le nombre d'erreurs rencontrées.
    nombre_erreurs = 0
    # Cette fonction réinitialise ou cache toutes les erreurs affichées précédemment.
    efface_erreur()

    # Pour chaque personnage, on vérifie ses préférences avec verifie_preferences().
    for personnage in preference_maisons_par_personnage:
        liste_erreurs = verifie_preferences(preference_maisons_par_personnage[personnage])
        # Si des erreurs sont trouvées dans les préférences, elles sont affichées via affiche_erreur_preferences_personnage() et le compteur d'erreurs est incrémenté.
        if len(liste_erreurs) > 0:
            affiche_erreur_preferences_personnage(personnage, liste_erreurs)
            nombre_erreurs = nombre_erreurs + 1

    # Le même processus est appliqué aux maisons, en vérifiant les préférences des personnages associées à chaque maison.
    for maison in preference_personnages_par_maison:
        liste_erreurs = verifie_preferences(preference_personnages_par_maison[maison])
        if len(liste_erreurs) > 0:
            affiche_erreur_preferences_maison(maison, liste_erreurs)
            nombre_erreurs = nombre_erreurs + 1

    # Si des erreurs ont été détectées (nombre_erreurs > 0), elles sont affichées à un endroit spécifique dans l'interface graphique
    if nombre_erreurs > 0:
        label_erreur.place(x=260, y=690)
        return
    # Si aucune erreur n’est détectée, l’étiquette d'erreur est cachée
    label_erreur.place_forget()

    # Si tout est en ordre, l'algorithme de Gale-Shapley est exécuté pour produire un mariage stable entre les personnages et les maisons.
    mariage = gale_shapley(liste_personnages, liste_maisons,
                           # copie_dictionnaire_de_liste() est utilisé pour éviter de modifier les données originales pendant le calcul.
                           copie_dictionnaire_de_liste(preference_maisons_par_personnage),
                           copie_dictionnaire_de_liste(preference_personnages_par_maison))
    # Un rectangle est dessiné sur le canevas pour afficher le résultat.
    canevas.create_rectangle(350, 150, 650, 600, fill="lightgrey", outline="lightgrey")
    # Ensuite, pour chaque personnage, la maison correspondante lui étant attribuée est affichée via affiche_ligne(personnage, maison).
    for personnage in mariage:
        maison = mariage[personnage]
        affiche_ligne(personnage, maison)

# Affiche les textes utiles pour l'interface
def affiche_tout():
    # Création d'un bouton pour démarrer l'algorithme des mariages stables (algorithme de Gale-Shapley)
    bouton_mariages = Button(fenetre, fg='black', bg='white', font=('arial', 15, 'bold'),
                             text="Débuter l'algorithme des mariages stables \n(Gale – Shapley) ", command=calcule_mariage)
    # Placement du bouton à une position spécifique sur la fenêtre
    bouton_mariages.place(x=310, y=720)

    # Texte introductif pour expliquer le but de l'application (choix immobilier, réponses des loueurs)
    texte1 = Label(fenetre,
                   text="Application où l'on propose ses choix immobilier \net on y retrouve les réponses des loueurs",
                   bg='lightgrey', font=('arial', 14, 'bold'))
    # Placement du texte explicatif dans la fenêtre
    texte1.place(x=400, y=20)
    # Ajout du texte dans une liste pour gérer les éléments graphiques
    elements_graphiques.append(texte1)

    # Texte pour indiquer la section des locataires
    texte2 = Label(fenetre, text='Locataire en recherche \n de bien immobilier', bg='lightgrey')
    # Placement du label locataire
    texte2.place(x=50, y=70)
    elements_graphiques.append(texte2)

    # Texte pour indiquer la section des loueurs
    texte3 = Label(fenetre, text='Loueurs en recherche \n de locataires', bg='lightgrey')
    # Placement du label loueurs
    texte3.place(x=1000, y=70)
    elements_graphiques.append(texte3)

    # Label avec instructions pour l'utilisateur sur la manière d'interagir avec l'interface
    label_message = Label(fenetre, text=("Changer la selection des préférences en cliquant \n sur les mignatures"
                                         "(roulement d'images)\npuis cliquez sur le bouton [Débuter l'algorithme]"),
                          bg="lightgrey", font=('arial', 11))
    # Placement des instructions pour l'utilisateur
    label_message.place(x=800, y=700)
    # Appel à la fonction qui affiche les maisons disponibles
    affiche_maisons()
    # Appel à la fonction qui affiche les personnages (locataires ou loueurs)
    affiche_personnages()


# Cette fonction fait la résolution d'un problème de "mariage stable" (l'algorithme de Gale-Shapley)
def gale_shapley(listeF, listeH, prefF, prefH):
    # Dictionnaire qui stockera les mariages (femme : homme)
    mariages = {}
    # Dictionnaire pour suivre les hommes célibataires
    celibataire_homme = {}
    # Tous les hommes commencent célibataires
    for homme in listeH:
        celibataire_homme[homme] = True

    # Tant qu'il reste des femmes non mariées
    while len(mariages) < len(listeF):
        for homme in listeH:
            # Si l'homme est encore célibataire
            if celibataire_homme[homme]:
                # L'homme propose à la première femme sur sa liste de préférences
                femme = prefH[homme].pop(0)
                # Si la femme est célibataire, elle accepte le mariage
                if femme not in mariages.keys():
                    mariages[femme] = homme
                    # L'homme n'est plus célibataire
                    celibataire_homme[homme] = False
                else:
                    # Si la femme préfère cet homme à son mari actuel
                    if prefF[femme].index(homme) < prefF[femme].index(mariages[femme]):
                        # Son ancien mari devient célibataire
                        celibataire_homme[mariages[femme]] = True
                        # L'homme actuel n'est plus célibataire
                        celibataire_homme[homme] = False
                        # La femme se marie avec cet homme
                        mariages[femme] = homme
    # Retourne le dictionnaire des mariages finaux
    return mariages

# Appel des fonctions au démarrage pour l'interface, les préférences
chargement_images()
initialise_preferences()
affiche_tout()

fenetre.mainloop()