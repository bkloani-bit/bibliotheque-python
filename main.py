"""
main.py
-------
Point d'entrée du programme.
Ce fichier lance la boucle principale et relie tous les autres modules ensemble.

Pour lancer le programme, taper dans le terminal :
    python main.py
"""

# On importe les fonctions dont on a besoin depuis les autres fichiers
from affichage import afficher_menu, afficher_livres
from gestion_livres import (
    ajouter_livre,
    supprimer_livre,
    rechercher_livres,
    modifier_statut,
    afficher_statistiques,
)
from utils import charger_livres, sauvegarder_livres


def main():
    """
    Fonction principale : charge les données au démarrage,
    puis lance la boucle du menu jusqu'à ce que l'utilisateur quitte.

    Notions utilisées :
        - while True  : boucle infinie (tourne jusqu'au break)
        - if/elif/else : pour traiter le choix de l'utilisateur
        - import       : pour utiliser les fonctions des autres fichiers
        - break        : pour sortir de la boucle while

    Retourne : None
    """

    # ── Chargement des livres au démarrage ──
    # On charge les données depuis livres.json (ou liste vide si 1er lancement)
    livres = charger_livres()

    # ── Boucle principale ──
    # while True = la boucle tourne indéfiniment jusqu'à un "break"
    while True:

        # Affiche le menu à chaque tour de boucle
        afficher_menu()

        # On attend que l'utilisateur tape son choix
        choix = input("Votre choix (1-8) : ").strip()

        if choix == "1":
            # Appel de la fonction pour ajouter un livre
            ajouter_livre(livres)

        elif choix == "2":
            # Affichage de tous les livres en tableau
            print("\n── Tous les livres ──")
            afficher_livres(livres)

        elif choix == "3":
            # Recherche par titre, auteur ou genre
            rechercher_livres(livres)

        elif choix == "4":
            # Basculer le statut lu <-> non lu
            modifier_statut(livres)

        elif choix == "5":
            # Supprimer un livre de la liste
            supprimer_livre(livres)

        elif choix == "6":
            # Afficher les statistiques de la bibliothèque
            afficher_statistiques(livres)

        elif choix == "7":
            # Sauvegarde manuelle dans le fichier JSON
            sauvegarder_livres(livres)

        elif choix == "8":
            # Sauvegarde automatique avant de quitter
            sauvegarder_livres(livres)
            print("👋 À bientôt !")
            break  # break = on sort de la boucle while, le programme se termine

        else:
            # L'utilisateur a tapé autre chose qu'un nombre entre 1 et 8
            print("❌ Choix invalide. Entrez un nombre entre 1 et 8.")


# ── Point d'entrée du programme ──
# Cette condition vérifie que le fichier est lancé directement
# et non importé depuis un autre fichier
if __name__ == "__main__":
    main()  # On appelle la fonction principale