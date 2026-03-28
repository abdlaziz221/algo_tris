"""
Module de Tri et Recherche dans une Table à Deux Dimensions
============================================================
Ce module propose un ensemble de fonctions pour initialiser, afficher,
trier et rechercher des éléments dans des tables à deux dimensions.

Les algorithmes de tri disponibles :
    - Tri à bulle
    - Tri par sélection
    - Tri par insertion
    - Tri rapide (QuickSort)
    - Tri par fusion (MergeSort)

Les algorithmes de recherche disponibles :
    - Recherche linéaire
    - Recherche binaire (version itérative)
    - Recherche par dichotomie (version récursive)

Auteurs : Serigne Abdoul Aziz Ndiaye, Souleymane Sirima Mbodji,
          Alioune Badara Barry, Bigué Badiane, Mohamed Moctar Niang
Date    : Mars 2025
"""

import random
import copy
import time


# =============================================================================
# PARTIE 1 : INITIALISATION ET AFFICHAGE DE LA TABLE À DEUX DIMENSIONS
# =============================================================================

def initialiser_table_2d(lignes, colonnes, min_val=1, max_val=100):
    """
    Génère une table à deux dimensions remplie de nombres entiers aléatoires.

    Paramètres :
        lignes   (int) : nombre de lignes de la table
        colonnes (int) : nombre de colonnes de la table
        min_val  (int) : valeur minimale des nombres générés (défaut : 1)
        max_val  (int) : valeur maximale des nombres générés (défaut : 100)

    Retourne :
        list : une table 2D (liste de listes) remplie de nombres aléatoires

    Fonctionnement :
        On commence par vérifier que les paramètres sont valides. Ensuite,
        on construit la table ligne par ligne. Pour chaque ligne, on crée
        une liste de nombres aléatoires générés avec random.randint().
        Chaque ligne est ensuite ajoutée à la table principale.
    """
    # Vérification des paramètres pour éviter les erreurs
    if lignes <= 0 or colonnes <= 0:
        raise ValueError("Le nombre de lignes et de colonnes doit être positif.")
    if min_val > max_val:
        raise ValueError("min_val doit être inférieur ou égal à max_val.")

    # On construit la table ligne par ligne
    table = []
    for i in range(lignes):
        ligne = []
        for j in range(colonnes):
            # On génère un nombre aléatoire entre min_val et max_val
            ligne.append(random.randint(min_val, max_val))
        table.append(ligne)

    return table


def afficher_table(table, nom="Table"):
    """
    Affiche une table à deux dimensions de manière lisible dans la console.

    Paramètres :
        table (list) : la table 2D à afficher
        nom   (str)  : le titre affiché au-dessus de la table (défaut : "Table")

    Fonctionnement :
        On affiche d'abord le titre, puis une ligne de séparation calculée
        selon le nombre de colonnes. Chaque ligne de la table est affichée
        avec les valeurs alignées à droite sur 4 caractères, séparées par " | ".
    """
    if not table or not table[0]:
        print("La table est vide.")
        return

    nb_colonnes = len(table[0])
    largeur = nb_colonnes * 8
    separateur = "-" * largeur

    print(f"\n{'='*largeur}")
    print(f"  {nom}")
    print(separateur)

    for ligne in table:
        # Chaque nombre est affiché sur 4 caractères, séparé par " | "
        contenu = " | ".join(f"{num:4d}" for num in ligne)
        print(f"  {contenu}")

    print(separateur)


# =============================================================================
# PARTIE 2 : CONVERSION ENTRE TABLE 2D ET LISTE 1D
# =============================================================================

def aplatir_table_2d(table):
    """
    Transforme une table à deux dimensions en une liste à une dimension.

    Paramètres :
        table (list) : la table 2D à aplatir

    Retourne :
        list : une liste 1D contenant tous les éléments de la table,
               ligne par ligne, dans l'ordre de gauche à droite.

    Fonctionnement :
        On parcourt chaque ligne de la table et on ajoute ses éléments
        à une nouvelle liste à l'aide de extend(). L'ordre est préservé :
        d'abord la ligne 0, puis la ligne 1, etc.
    """
    liste_plate = []
    for ligne in table:
        liste_plate.extend(ligne)
    return liste_plate


def convertir_liste_en_table_2d(liste, lignes, colonnes):
    """
    Reconstruit une table à deux dimensions à partir d'une liste plate.

    Paramètres :
        liste    (list) : la liste 1D à convertir
        lignes   (int)  : le nombre de lignes souhaité
        colonnes (int)  : le nombre de colonnes souhaité

    Retourne :
        list : une table 2D de taille (lignes x colonnes)

    Fonctionnement :
        On remplit la table case par case en prélevant les éléments
        de la liste d'entrée dans l'ordre, en utilisant un compteur
        d'indice pour suivre la progression.
    """
    table = []
    indice = 0  # Indice courant dans la liste source

    for i in range(lignes):
        ligne = []
        for j in range(colonnes):
            if indice < len(liste):
                ligne.append(liste[indice])
                indice += 1
        table.append(ligne)

    return table


# =============================================================================
# PARTIE 3 : ALGORITHMES DE TRI
# =============================================================================

def tri_bulle(tableau):
    """
    Trie une liste par ordre croissant avec l'algorithme du tri à bulles.

    Paramètres :
        tableau (list) : la liste à trier (non modifiée)

    Retourne :
        list : une nouvelle liste triée en ordre croissant

    Fonctionnement :
        Le tri à bulles compare deux éléments voisins et les échange s'ils
        sont dans le mauvais ordre. On répète ce processus jusqu'à ce qu'aucun
        échange ne soit nécessaire. À chaque passage, le plus grand élément
        "remonte" vers la fin, comme une bulle dans l'eau.

        Optimisation : si aucun échange n'a eu lieu pendant un passage,
        cela signifie que la liste est déjà triée et on peut s'arrêter.

        Complexité : O(n²) dans le pire cas, O(n) si déjà trié.
    """
    arr = copy.deepcopy(tableau)
    n = len(arr)

    for i in range(n):
        echange = False  # On suppose qu'aucun échange n'aura lieu ce passage

        # On compare les éléments adjacents jusqu'à la partie déjà triée
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Échange des deux éléments voisins
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                echange = True

        # Si aucun échange lors de ce passage, la liste est triée
        if not echange:
            break

    return arr


def tri_selection(tableau):
    """
    Trie une liste par ordre croissant avec l'algorithme du tri par sélection.

    Paramètres :
        tableau (list) : la liste à trier (non modifiée)

    Retourne :
        list : une nouvelle liste triée en ordre croissant

    Fonctionnement :
        À chaque étape, on cherche le minimum dans la partie non triée
        de la liste, puis on l'échange avec l'élément en début de cette partie.
        On recommence jusqu'à ce que toute la liste soit triée.

        Exemple : [64, 25, 12, 22, 11]
          Étape 1 : min=11 à l'indice 4, on échange avec 64 → [11, 25, 12, 22, 64]
          Étape 2 : min=12 à l'indice 2, on échange avec 25 → [11, 12, 25, 22, 64]
          Étape 3 : min=22 à l'indice 3, on échange avec 25 → [11, 12, 22, 25, 64]
          Résultat : [11, 12, 22, 25, 64]

        Complexité : O(n²) dans tous les cas.
    """
    arr = copy.deepcopy(tableau)
    n = len(arr)

    for i in range(n):
        # On suppose que le minimum est à la position i
        indice_min = i

        # On cherche le vrai minimum dans la partie non triée
        for j in range(i + 1, n):
            if arr[j] < arr[indice_min]:
                indice_min = j  # On met à jour l'indice du minimum

        # On place le minimum trouvé à la position i
        arr[i], arr[indice_min] = arr[indice_min], arr[i]

    return arr


def tri_insertion(tableau):
    """
    Trie une liste par ordre croissant avec l'algorithme du tri par insertion.

    Paramètres :
        tableau (list) : la liste à trier (non modifiée)

    Retourne :
        list : une nouvelle liste triée en ordre croissant

    Fonctionnement :
        C'est la méthode que l'on utilise naturellement pour trier des cartes
        à jouer. On prend les éléments un par un (à partir du second) et on
        les insère à leur bonne place dans la partie déjà triée à gauche.

        Pour insérer un élément (la "clé"), on décale vers la droite tous les
        éléments qui lui sont supérieurs, puis on place la clé dans l'espace
        libéré.

        Complexité : O(n²) dans le pire cas, O(n) si déjà trié.
    """
    arr = copy.deepcopy(tableau)
    n = len(arr)

    # On commence à partir du deuxième élément (indice 1)
    for i in range(1, n):
        cle = arr[i]   # L'élément à insérer dans la partie triée
        j = i - 1      # On part de la fin de la partie triée

        # On décale les éléments plus grands que la clé vers la droite
        while j >= 0 and arr[j] > cle:
            arr[j + 1] = arr[j]  # Décalage vers la droite
            j -= 1

        # On insère la clé à sa bonne position
        arr[j + 1] = cle

    return arr


def tri_rapide(tableau):
    """
    Trie une liste par ordre croissant avec l'algorithme du tri rapide (QuickSort).

    Paramètres :
        tableau (list) : la liste à trier (non modifiée)

    Retourne :
        list : une nouvelle liste triée en ordre croissant

    Fonctionnement :
        Le tri rapide utilise le principe "diviser pour régner" :
        1. On choisit un élément appelé "pivot" (ici le dernier élément).
        2. On réorganise la liste : les éléments < pivot vont à gauche,
           les éléments >= pivot vont à droite. C'est le "partitionnement".
        3. Le pivot se retrouve à sa position définitive.
        4. On applique récursivement ces étapes sur les deux sous-listes.

        Complexité : O(n log n) en moyenne, O(n²) dans le pire cas.
    """
    def partitionner(arr, bas, haut):
        """Réorganise les éléments autour du pivot et retourne sa position finale."""
        pivot = arr[haut]   # On choisit le dernier élément comme pivot
        i = bas - 1         # Indice de la frontière gauche (éléments < pivot)

        for j in range(bas, haut):
            if arr[j] <= pivot:
                # Cet élément est plus petit que le pivot, on le met à gauche
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        # On place le pivot à sa position définitive
        arr[i + 1], arr[haut] = arr[haut], arr[i + 1]
        return i + 1  # On retourne la position du pivot

    def tri_rapide_recursif(arr, bas, haut):
        """Applique le tri rapide de manière récursive sur [bas, haut]."""
        if bas < haut:
            # On partitionne et on récupère la position du pivot
            pos_pivot = partitionner(arr, bas, haut)

            # On trie la partie gauche (éléments avant le pivot)
            tri_rapide_recursif(arr, bas, pos_pivot - 1)

            # On trie la partie droite (éléments après le pivot)
            tri_rapide_recursif(arr, pos_pivot + 1, haut)

    arr = copy.deepcopy(tableau)
    if len(arr) > 1:
        tri_rapide_recursif(arr, 0, len(arr) - 1)
    return arr


def tri_fusion(tableau):
    """
    Trie une liste par ordre croissant avec l'algorithme du tri par fusion (MergeSort).

    Paramètres :
        tableau (list) : la liste à trier (non modifiée)

    Retourne :
        list : une nouvelle liste triée en ordre croissant

    Fonctionnement :
        Le tri par fusion utilise aussi le principe "diviser pour régner" :
        1. On divise la liste en deux moitiés égales.
        2. On trie chaque moitié séparément (de façon récursive).
        3. On fusionne les deux moitiés triées en une seule liste triée.

        La fusion compare les éléments tête-à-tête et prend toujours le plus
        petit pour construire la liste finale.

        Complexité : O(n log n) dans tous les cas.
    """
    def fusionner(gauche, droite):
        """Fusionne deux listes triées en une seule liste triée."""
        resultat = []
        i = 0  # Indice de parcours dans la liste gauche
        j = 0  # Indice de parcours dans la liste droite

        # On compare les éléments tête-à-tête et on prend le plus petit
        while i < len(gauche) and j < len(droite):
            if gauche[i] <= droite[j]:
                resultat.append(gauche[i])
                i += 1
            else:
                resultat.append(droite[j])
                j += 1

        # On ajoute les éléments restants (l'une des listes est épuisée)
        resultat.extend(gauche[i:])
        resultat.extend(droite[j:])
        return resultat

    def tri_fusion_recursif(arr):
        """Divise et trie récursivement la liste."""
        # Cas de base : une liste de 0 ou 1 élément est déjà triée
        if len(arr) <= 1:
            return arr

        # On coupe la liste en deux moitiés
        milieu = len(arr) // 2
        gauche = arr[:milieu]
        droite = arr[milieu:]

        # On trie chaque moitié récursivement
        gauche = tri_fusion_recursif(gauche)
        droite = tri_fusion_recursif(droite)

        # On fusionne les deux moitiés triées
        return fusionner(gauche, droite)

    arr = copy.deepcopy(tableau)
    return tri_fusion_recursif(arr)


# =============================================================================
# PARTIE 4 : ALGORITHMES DE RECHERCHE
# =============================================================================

def recherche_lineaire(tableau, cible):
    """
    Recherche un élément dans une liste en parcourant tous les éléments un par un.

    Paramètres :
        tableau (list) : la liste dans laquelle on cherche
        cible          : la valeur à rechercher

    Retourne :
        int : l'indice de la première occurrence de cible, ou -1 si absent

    Fonctionnement :
        On parcourt la liste du premier au dernier élément et on compare
        chaque élément avec la valeur cible. Dès qu'une correspondance est
        trouvée, on retourne l'indice. Si on atteint la fin sans trouver,
        on retourne -1.

        Avantage     : fonctionne sur une liste non triée.
        Inconvénient : lent pour de grandes listes car on peut tout parcourir.
        Complexité   : O(n).
    """
    for indice in range(len(tableau)):
        if tableau[indice] == cible:
            return indice   # On a trouvé l'élément, on retourne son indice
    return -1               # L'élément n'est pas dans la liste


def recherche_binaire(tableau, cible):
    """
    Recherche un élément dans une liste TRIÉE (version itérative).

    Paramètres :
        tableau (list) : la liste TRIÉE dans laquelle on cherche
        cible          : la valeur à rechercher

    Retourne :
        int : l'indice de cible dans la liste, ou -1 si absent

    Attention :
        La liste doit obligatoirement être triée pour que cet algorithme
        fonctionne correctement.

    Fonctionnement :
        On maintient deux bornes : bas (début) et haut (fin) de la zone
        de recherche. À chaque étape, on calcule le milieu et on compare :
        - Si arr[milieu] == cible → on retourne milieu
        - Si cible < arr[milieu]  → on restreint à la moitié gauche
        - Si cible > arr[milieu]  → on restreint à la moitié droite

        À chaque étape, on divise la zone de recherche par 2.
        Complexité : O(log n).
    """
    bas = 0
    haut = len(tableau) - 1

    while bas <= haut:
        milieu = (bas + haut) // 2        # On calcule l'indice du milieu
        valeur_milieu = tableau[milieu]

        if valeur_milieu == cible:
            return milieu                 # Trouvé !
        elif cible < valeur_milieu:
            haut = milieu - 1             # On cherche dans la moitié gauche
        else:
            bas = milieu + 1              # On cherche dans la moitié droite

    return -1  # L'élément n'est pas dans la liste


def recherche_dichotomie(tableau, cible):
    """
    Recherche un élément dans une liste TRIÉE (version récursive).

    Paramètres :
        tableau (list) : la liste TRIÉE dans laquelle on cherche
        cible          : la valeur à rechercher

    Retourne :
        int : l'indice de cible dans la liste, ou -1 si absent

    Attention :
        La liste doit obligatoirement être triée pour que cet algorithme
        fonctionne correctement.

    Fonctionnement :
        C'est la même logique que la recherche binaire, mais implémentée
        de façon récursive. À chaque appel, on réduit l'intervalle [bas, haut]
        de moitié. La condition d'arrêt est :
        - bas > haut : l'élément est absent, on retourne -1
        - arr[milieu] == cible : trouvé, on retourne milieu

        Complexité : O(log n).
    """
    def dichotomie_recursive(arr, cible, bas, haut):
        """Fonction interne qui effectue la recherche récursivement."""
        # Condition d'arrêt : l'intervalle est vide, l'élément est absent
        if bas > haut:
            return -1

        milieu = (bas + haut) // 2
        valeur_milieu = arr[milieu]

        if valeur_milieu == cible:
            return milieu                                               # Trouvé !
        elif cible < valeur_milieu:
            return dichotomie_recursive(arr, cible, bas, milieu - 1)   # Cherche à gauche
        else:
            return dichotomie_recursive(arr, cible, milieu + 1, haut)  # Cherche à droite

    return dichotomie_recursive(tableau, cible, 0, len(tableau) - 1)


# =============================================================================
# PARTIE 5 : FONCTION UTILITAIRE - MESURE DU TEMPS D'EXÉCUTION
# =============================================================================

def mesurer_temps(fonction, *args):
    """
    Mesure le temps d'exécution d'une fonction.

    Paramètres :
        fonction : la fonction à mesurer
        *args    : les arguments à passer à la fonction

    Retourne :
        tuple : (résultat de la fonction, temps d'exécution en millisecondes)

    Utilisation :
        resultat, duree = mesurer_temps(tri_bulle, ma_liste)
        print(f"Résultat : {resultat}, Durée : {duree:.4f} ms")
    """
    debut = time.time()
    resultat = fonction(*args)
    fin = time.time()
    duree_ms = (fin - debut) * 1000  # Conversion secondes → millisecondes
    return resultat, duree_ms
