"""
affichage.py
------------
Ce fichier gère tout ce qui est affiché à l'écran :
- Le tableau des livres formaté
- Le menu principal interactif
"""


def afficher_livres(livres):
    """
    Affiche tous les livres sous forme de tableau simple dans le terminal.

    Notions utilisées :
        - boucle for      : pour parcourir chaque livre
        - enumerate()     : pour avoir le numéro de ligne en même temps
        - f-string        : pour formater l'affichage
        - :<N             : pour aligner le texte sur N caractères

    Paramètre : livres (list) - liste de dictionnaires
    Retourne  : None
    """

    # Si la liste est vide, on affiche un message et on arrête
    if not livres:
        print("  (aucun livre à afficher)")
        return

    # ── En-tête du tableau ──
    # \n ajoute une ligne vide avant le tableau
    print("\n" + "─" * 75)

    # f-string avec :<N = aligne à gauche sur N caractères (pour faire des colonnes)
    print(f"{'N°':<4} {'Titre':<25} {'Auteur':<20} {'Année':<6} {'Genre':<15} {'Statut'}")

    print("─" * 75)  # Ligne de séparation

    # ── Lignes du tableau ──
    # enumerate(livres, start=1) donne (1, livre1), (2, livre2), etc.
    for i, livre in enumerate(livres, start=1):

        print(
            f"{i:<4} "                        # Numéro sur 4 caractères
            f"{livre['titre'][:24]:<25} "     # Titre tronqué à 24 caractères, sur 25
            f"{livre['auteur'][:19]:<20} "    # Auteur tronqué à 19 caractères, sur 20
            f"{livre['annee']:<6} "           # Année sur 6 caractères
            f"{livre['genre'][:14]:<15} "     # Genre tronqué à 14 caractères, sur 15
            f"{livre['statut']}"              # Statut (lu / non lu)
        )

    # Pied du tableau
    print("─" * 75)
    print(f"  Total : {len(livres)} livre(s)\n")


def afficher_menu():
    """
    Affiche le menu principal avec toutes les options disponibles.

    Retourne : None
    """
    # "═" * 40 répète le caractère 40 fois pour faire une bordure
    print("\n" + "═" * 40)
    print("   📚  MA BIBLIOTHÈQUE PERSONNELLE")
    print("═" * 40)

    # Chaque option correspond à un numéro que l'utilisateur peut taper
    print("  1. Ajouter un livre")
    print("  2. Afficher tous les livres")
    print("  3. Rechercher des livres")
    print("  4. Modifier le statut de lecture")
    print("  5. Supprimer un livre")
    print("  6. Statistiques")
    print("  7. Sauvegarder")
    print("  8. Quitter")

    print("─" * 40)