"""
gestion_livres.py
-----------------
Ce fichier contient toutes les fonctions principales du projet :
- Ajouter un livre
- Supprimer un livre
- Rechercher des livres
- Modifier le statut de lecture
- Afficher les statistiques
"""


# ─────────────────────────────────────────────
# 1. AJOUTER UN LIVRE
# ─────────────────────────────────────────────

def ajouter_livre(livres):
    """
    Demande les informations d'un livre à l'utilisateur et l'ajoute à la liste.

    Notions utilisées :
        - dict  : chaque livre est un dictionnaire
        - set   : pour vérifier les doublons de titres
        - list  : la collection de tous les livres

    Paramètre : livres (list) - la liste existante des livres
    Retourne  : None (la liste livres est modifiée directement)
    """
    print("\n── Ajouter un livre ──")

    # ── Saisie du titre ──
    titre = input("Titre : ").strip()  # .strip() enlève les espaces inutiles
    if not titre:
        # Si l'utilisateur n'a rien tapé, on arrête la fonction
        print("❌ Le titre ne peut pas être vide.")
        return  # return sans valeur = on quitte la fonction

    # ── Vérification des doublons avec un SET ──
    # On crée un ensemble (set) de tous les titres existants en minuscules
    # Le set est utilisé ici car il permet une recherche rapide de doublons
    titres_existants = {livre["titre"].lower() for livre in livres}

    # On vérifie si le nouveau titre existe déjà (en ignorant les majuscules)
    if titre.lower() in titres_existants:
        print(f"❌ Un livre intitulé '{titre}' existe déjà.")
        return  # On quitte sans ajouter

    # ── Saisie de l'auteur ──
    auteur = input("Auteur : ").strip()
    if not auteur:
        print("❌ L'auteur ne peut pas être vide.")
        return

    # ── Saisie de l'année ──
    annee_str = input("Année de publication : ").strip()
    try:
        annee = int(annee_str)  # On convertit la chaîne en entier
    except ValueError:
        # Si l'utilisateur a tapé une lettre au lieu d'un nombre
        print("❌ L'année doit être un nombre entier.")
        return

    # ── Saisie du genre ──
    genre = input("Genre (ex: Roman, Science-fiction) : ").strip()
    if not genre:
        print("❌ Le genre ne peut pas être vide.")
        return

    # ── Saisie du statut par numéro (évite les erreurs de frappe) ──
    print("Statut : tapez  1  pour 'lu'  ou  2  pour 'non lu'")
    statut_choix = input("Votre choix : ").strip()

    # Opérateur ternaire : si choix == "1" alors "lu", sinon "non lu"
    statut = "lu" if statut_choix == "1" else "non lu"

    # ── Création du dictionnaire représentant le livre ──
    # Chaque livre est stocké sous forme de dictionnaire clé:valeur
    livre = {
        "titre"  : titre,   # clé "titre"  -> valeur saisie par l'utilisateur
        "auteur" : auteur,  # clé "auteur" -> valeur saisie par l'utilisateur
        "annee"  : annee,   # clé "annee"  -> entier
        "genre"  : genre,   # clé "genre"  -> valeur saisie par l'utilisateur
        "statut" : statut,  # clé "statut" -> "lu" ou "non lu"
    }

    # ── Ajout du livre à la liste ──
    # .append() ajoute un élément à la fin d'une liste
    livres.append(livre)

    print(f"\n✅ '{titre}' ajouté avec succès !")
    print(f"   📚 Total livres dans la liste : {len(livres)}")


# ─────────────────────────────────────────────
# 2. SUPPRIMER UN LIVRE
# ─────────────────────────────────────────────

def supprimer_livre(livres):
    """
    Supprime un livre de la liste en recherchant par son titre.

    Notions utilisées :
        - boucle for : pour parcourir tous les livres
        - condition if : pour comparer les titres

    Paramètre : livres (list)
    Retourne  : None
    """
    print("\n── Supprimer un livre ──")

    # On demande le titre du livre à supprimer
    titre = input("Titre du livre à supprimer : ").strip()

    # On parcourt chaque livre de la liste avec une boucle for
    for livre in livres:

        # On compare les titres en ignorant les majuscules (.lower())
        if livre["titre"].lower() == titre.lower():

            livres.remove(livre)  # .remove() supprime l'élément trouvé
            print(f"✅ '{livre['titre']}' supprimé.")
            return  # On quitte la fonction dès que c'est supprimé

    # Si on arrive ici, c'est qu'aucun livre n'a été trouvé
    print(f"❌ Aucun livre intitulé '{titre}' trouvé.")


# ─────────────────────────────────────────────
# 3. RECHERCHER DES LIVRES
# ─────────────────────────────────────────────

def rechercher_livres(livres):
    """
    Permet de rechercher des livres par titre (partiel), auteur ou genre.

    Notions utilisées :
        - if/elif/else : pour choisir le type de recherche
        - liste en compréhension : pour filtrer les résultats
        - boucle for implicite dans la compréhension

    Paramètre : livres (list)
    Retourne  : None
    """
    print("\n── Rechercher des livres ──")
    print("  1. Par titre (partiel)")
    print("  2. Par auteur")
    print("  3. Par genre")

    choix = input("Votre choix : ").strip()

    if choix == "1":
        mot_cle = input("Mot-clé dans le titre : ").strip().lower()
        # Liste en compréhension : on garde les livres dont le titre contient le mot-clé
        # C'est équivalent à : for l in livres: if mot_cle in l["titre"].lower(): garder l
        resultats = [l for l in livres if mot_cle in l["titre"].lower()]

    elif choix == "2":
        auteur = input("Nom de l'auteur : ").strip().lower()
        # On garde les livres dont l'auteur contient la chaîne recherchée
        resultats = [l for l in livres if auteur in l["auteur"].lower()]

    elif choix == "3":
        genre = input("Genre recherché : ").strip().lower()
        # On garde les livres dont le genre correspond
        resultats = [l for l in livres if genre in l["genre"].lower()]

    else:
        # Aucun des choix valides n'a été sélectionné
        print("❌ Choix invalide.")
        return

    # Affichage des résultats
    if resultats:
        print(f"\n{len(resultats)} livre(s) trouvé(s) :")
        from affichage import afficher_livres  # Import ici pour éviter la circularité
        afficher_livres(resultats)
    else:
        print("Aucun livre trouvé pour cette recherche.")


# ─────────────────────────────────────────────
# 4. MODIFIER LE STATUT DE LECTURE
# ─────────────────────────────────────────────

def modifier_statut(livres):
    """
    Bascule le statut de lecture d'un livre : 'lu' devient 'non lu' et inversement.

    Notions utilisées :
        - boucle for : pour parcourir les livres
        - opérateur ternaire : pour basculer le statut

    Paramètre : livres (list)
    Retourne  : None
    """
    print("\n── Modifier le statut de lecture ──")

    titre = input("Titre du livre : ").strip()

    # On parcourt tous les livres pour trouver le bon
    for livre in livres:

        if livre["titre"].lower() == titre.lower():

            # Opérateur ternaire : bascule le statut dans l'autre sens
            # Si statut == "lu"  → on met "non lu"
            # Si statut == autre → on met "lu"
            livre["statut"] = "non lu" if livre["statut"] == "lu" else "lu"

            print(f"✅ Statut de '{livre['titre']}' mis à jour : {livre['statut']}")
            return  # On quitte dès que le livre est trouvé et modifié

    # Aucun livre trouvé avec ce titre
    print(f"❌ Aucun livre intitulé '{titre}' trouvé.")


# ─────────────────────────────────────────────
# 5. STATISTIQUES
# ─────────────────────────────────────────────

def afficher_statistiques(livres):
    """
    Calcule et affiche les statistiques de la bibliothèque.

    Notions utilisées :
        - set    : pour obtenir les genres uniques (sans doublons)
        - tuple  : pour comparer les livres par année
        - sum()  : pour compter les livres lus
        - min() / max() : pour trouver le plus ancien / récent

    Paramètre : livres (list)
    Retourne  : None
    """
    print("\n── Statistiques ──")

    # Nombre total de livres dans la liste
    total = len(livres)

    # Si la bibliothèque est vide, pas besoin d'aller plus loin
    if total == 0:
        print("La bibliothèque est vide.")
        return

    # Compte le nombre de livres dont le statut est "lu"
    # sum() additionne les 1 (True) produits par la condition
    lus = sum(1 for l in livres if l["statut"] == "lu")

    # Les livres non lus = total - lus
    non_lus = total - lus

    # ── SET pour les genres uniques ──
    # Un set ne garde que les valeurs différentes, les doublons sont ignorés
    # Ex: {"Roman", "Roman", "Dystopie"} → {"Roman", "Dystopie"}
    genres_uniques = {l["genre"] for l in livres}

    # ── TUPLES pour comparer les années ──
    # On crée une liste de tuples (annee, titre) pour chaque livre
    # Python compare les tuples par leur premier élément (l'année)
    tuples_annees = [(l["annee"], l["titre"]) for l in livres]

    # min() retourne le tuple avec la plus petite année → livre le plus ancien
    plus_ancien = min(tuples_annees)

    # max() retourne le tuple avec la plus grande année → livre le plus récent
    plus_recent = max(tuples_annees)

    # ── Affichage des résultats ──
    print(f"  Total de livres        : {total}")
    print(f"  Livres lus             : {lus}")
    print(f"  Livres non lus         : {non_lus}")
    print(f"  Genres présents        : {', '.join(sorted(genres_uniques))}")
    # plus_ancien[0] = l'année, plus_ancien[1] = le titre
    print(f"  Livre le plus ancien   : '{plus_ancien[1]}' ({plus_ancien[0]})")
    print(f"  Livre le plus recent   : '{plus_recent[1]}' ({plus_recent[0]})")