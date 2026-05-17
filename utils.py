"""
utils.py
--------
Ce fichier contient les fonctions utilitaires du projet :
- Validation des données saisies par l'utilisateur
- Sauvegarde et chargement des livres dans un fichier JSON
"""

import json   # Pour lire et écrire des fichiers JSON
import os     # Pour gérer les chemins de fichiers sur l'ordinateur

# On récupère le dossier où se trouve ce fichier utils.py
DOSSIER = os.path.dirname(os.path.abspath(__file__))

# On construit le chemin complet vers le fichier de sauvegarde livres.json
FICHIER_JSON = os.path.join(DOSSIER, "livres.json")


def valider_annee(annee_str):
    """
    Vérifie que l'année saisie par l'utilisateur est un nombre entier valide.

    Paramètre : annee_str (str) - l'année tapée par l'utilisateur (ex: "2001")
    Retourne  : int si valide, None sinon
    """
    try:
        # On essaie de convertir la chaîne en nombre entier
        annee = int(annee_str)

        # On vérifie que l'année est dans un intervalle logique
        if 0 < annee <= 2100:
            return annee  # L'année est valide, on la retourne
        else:
            print("❌ Année invalide. Entrez une année entre 1 et 2100.")
            return None  # L'année est hors intervalle

    except ValueError:
        # Si l'utilisateur a tapé autre chose qu'un nombre (ex: "abc")
        print("❌ Veuillez entrer un nombre entier pour l'année.")
        return None


def valider_chaine(texte, nom_champ):
    """
    Vérifie qu'un champ texte saisi par l'utilisateur n'est pas vide.

    Paramètres :
        texte     (str) - le texte saisi
        nom_champ (str) - le nom du champ (pour afficher un message clair)
    Retourne : str nettoyé si valide, None si vide
    """
    # .strip() supprime les espaces inutiles au début et à la fin
    texte = texte.strip()

    if not texte:
        # Si le texte est vide après suppression des espaces
        print(f"❌ Le champ '{nom_champ}' ne peut pas être vide.")
        return None

    return texte  # Le texte est valide, on le retourne


def sauvegarder_livres(livres):
    """
    Sauvegarde toute la liste des livres dans le fichier livres.json.

    Paramètre : livres (list) - la liste de dictionnaires représentant les livres
    Retourne  : None
    """
    # On ouvre le fichier en mode écriture ("w")
    # encoding="utf-8" permet d'écrire les accents correctement
    with open(FICHIER_JSON, "w", encoding="utf-8") as f:
        # json.dump() convertit la liste Python en texte JSON et l'écrit dans le fichier
        # ensure_ascii=False garde les accents tels quels
        # indent=4 formate le JSON avec des indentations pour le rendre lisible
        json.dump(livres, f, ensure_ascii=False, indent=4)

    print(f"✅ Données sauvegardées ({len(livres)} livre(s)).")


def charger_livres():
    """
    Charge la liste des livres depuis le fichier livres.json au démarrage.

    Retourne : list - la liste des livres (vide si le fichier n'existe pas encore)
    """
    # On vérifie si le fichier de sauvegarde existe déjà
    if os.path.exists(FICHIER_JSON):

        # On ouvre le fichier en mode lecture ("r")
        with open(FICHIER_JSON, "r", encoding="utf-8") as f:
            donnees = json.load(f)  # json.load() convertit le JSON en liste Python

        print(f"✅ {len(donnees)} livre(s) chargé(s) depuis la sauvegarde.")
        return donnees  # On retourne la liste chargée

    else:
        # Le fichier n'existe pas encore (premier lancement du programme)
        print("ℹ️  Aucune sauvegarde trouvée. Bibliothèque vide.")
        return []  # On retourne une liste vide