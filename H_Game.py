
import tkinter as tk
from tkinter import messagebox
import random


# Générer une couleur aléatoire
def generer_couleur_aleatoire():
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))


# Déterminer la relation entre deux joueurs
def determiner_relation():
    nom1 = entry_nom1.get().lower()
    nom2 = entry_nom2.get().lower()

    # Supprimer les lettres communes dans les noms des joueurs
    nom1_set = set(nom1)
    nom2_set = set(nom2)

    lettres_communes = nom1_set.intersection(nom2_set)

    nom1_reduit = ''.join(
        [lettre for lettre in nom1 if lettre not in lettres_communes]
    )

    nom2_reduit = ''.join(
        [lettre for lettre in nom2 if lettre not in lettres_communes]
    )

    # Compter les lettres restantes
    nombre_lettres_restantes = len(set(nom1_reduit + nom2_reduit))

    # Déterminer la relation
    if nombre_lettres_restantes == 1:
        relation = "Ennemie"
    elif nombre_lettres_restantes == 2:
        relation = "Solidaire"
    elif nombre_lettres_restantes == 3:
        relation = "Toxique"
    elif nombre_lettres_restantes == 4:
        relation = "Intime"
    elif nombre_lettres_restantes == 5:
        relation = "Amitié"
    elif nombre_lettres_restantes == 6:
        relation = "Hypocrite"
    elif nombre_lettres_restantes == 7:
        relation = "Ennemie"
    elif nombre_lettres_restantes == 8:
        relation = "Solidaire"
    elif nombre_lettres_restantes == 9:
        relation = "Toxique"
    elif nombre_lettres_restantes == 10:
        relation = "Intime"
    else:
        relation = "Indéfinie"

    return relation


# Afficher le résultat
def afficher_resultat():
    nom1 = entry_nom1.get().strip()
    nom2 = entry_nom2.get().strip()

    if not nom1 or not nom2:
        messagebox.showinfo(
            "Erreur",
            "Veuillez saisir les deux noms."
        )
        return

    relation = determiner_relation()

    messagebox.showinfo(
        "Résultat",
        f"Le statut de la relation : {relation}"
    )

    # Effacer les noms après le calcul
    entry_nom1.delete(0, tk.END)
    entry_nom2.delete(0, tk.END)


# Changer la couleur de la fenêtre
def rejouer():
    fenetre.configure(bg=generer_couleur_aleatoire())


# Création de la fenêtre principale
fenetre = tk.Tk()
fenetre.title("HESTIM Game")
fenetre.geometry("450x250")

# Configuration de la fenêtre
fenetre.configure(bg=generer_couleur_aleatoire())

# Police du titre
police_titre = ("Helvetica", 18, "bold")

# Titre
label_titre = tk.Label(
    fenetre,
    text="HESTIM Game",
    font=police_titre,
    fg=generer_couleur_aleatoire()
)

label_titre.grid(
    row=0,
    column=0,
    columnspan=3,
    pady=(20, 10)
)

# Joueur 1
label_nom1 = tk.Label(
    fenetre,
    text="Nom Joueur 1:",
    fg=generer_couleur_aleatoire()
)

entry_nom1 = tk.Entry(
    fenetre,
    font=("Helvetica", 12)
)

# Joueur 2
label_nom2 = tk.Label(
    fenetre,
    text="Nom Joueur 2:",
    fg=generer_couleur_aleatoire()
)

entry_nom2 = tk.Entry(
    fenetre,
    font=("Helvetica", 12)
)

# Bouton Calculer
button_calculer = tk.Button(
    fenetre,
    text="Calculer",
    command=afficher_resultat,
    bg=generer_couleur_aleatoire(),
    fg="white",
    font=("Helvetica", 12)
)

# Bouton Rejouer
button_rejouer = tk.Button(
    fenetre,
    text="Rejouer",
    command=rejouer
)

button_rejouer.grid(
    row=3,
    column=1,
    columnspan=3,
    pady=10
)

# Placement des éléments
label_nom1.grid(row=1, column=0, padx=10, pady=5)
entry_nom1.grid(row=1, column=1, padx=10, pady=5)

label_nom2.grid(row=2, column=0, padx=10, pady=5)
entry_nom2.grid(row=2, column=1, padx=10, pady=5)

button_calculer.grid(row=3, column=0, pady=10)

# Lancement de l'application
fenetre.mainloop()