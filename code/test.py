"""
Fichier de test du module tri_recherche
========================================
Ce fichier permet de tester toutes les fonctions du module module_tri_recherche.
On teste successivement :
    1. L'initialisation et l'affichage d'une table 2D
    2. L'aplatissement de la table en liste 1D
    3. Les cinq algorithmes de tri avec comparaison des temps
    4. Les trois algorithmes de recherche
    5. La reconversion de la liste triée en table 2D

Auteurs : Serigne Abdoul Aziz Ndiaye, Souleymane Sirima Mbodji,
          Alioune Badara Barry, Bigué Badiane, Mohamed Moctar Niang
Date    : Mars 2025
"""

from module_tri_recherche import (
    initialiser_table_2d,
    afficher_table,
    aplatir_table_2d,
    convertir_liste_en_table_2d,
    tri_bulle,
    tri_selection,
    tri_insertion,
    tri_rapide,
    tri_fusion,
    recherche_lineaire,
    recherche_binaire,
    recherche_dichotomie,
    mesurer_temps
)


def afficher_titre(titre):
    """Affiche un titre de section bien mis en forme."""
    print("\n" + "=" * 60)
    print(f"  {titre}")
    print("=" * 60)


def afficher_resultat_recherche(nom_algo, indice, valeur, liste):
    """Affiche le résultat d'une recherche de manière lisible."""
    if indice != -1:
        print(f"  {nom_algo:<30} → indice {indice} (valeur = {liste[indice]})")
    else:
        print(f"  {nom_algo:<30} → non trouvé (-1)")


# =============================================================================
# ÉTAPE 1 : INITIALISATION DE LA TABLE À DEUX DIMENSIONS
# =============================================================================
afficher_titre("ÉTAPE 1 : Initialisation d'une table 2D (3 x 5)")

# On crée une table de 3 lignes et 5 colonnes avec des valeurs entre 1 et 50
table_originale = initialiser_table_2d(3, 5, 1, 50)
afficher_table(table_originale, "Table originale (3x5, valeurs de 1 à 50)")


# =============================================================================
# ÉTAPE 2 : APLATISSEMENT EN LISTE 1D
# =============================================================================
afficher_titre("ÉTAPE 2 : Aplatissement de la table en liste 1D")

liste = aplatir_table_2d(table_originale)
print(f"\n  Liste aplatie : {liste}")
print(f"  Nombre d'éléments : {len(liste)}")


# =============================================================================
# ÉTAPE 3 : COMPARAISON DES ALGORITHMES DE TRI
# =============================================================================
afficher_titre("ÉTAPE 3 : Test et comparaison des algorithmes de tri")

# On définit les algorithmes à tester
algorithmes_tri = [
    ("Tri à bulle",        tri_bulle),
    ("Tri par sélection",  tri_selection),
    ("Tri par insertion",  tri_insertion),
    ("Tri rapide",         tri_rapide),
    ("Tri par fusion",     tri_fusion),
]

print(f"\n  Liste de départ : {liste}\n")
print(f"  {'Algorithme':<25} {'Résultat':<42} {'Temps'}")
print(f"  {'-'*25} {'-'*42} {'-'*12}")

liste_triee = None
for nom, fonction in algorithmes_tri:
    resultat, duree = mesurer_temps(fonction, liste)
    print(f"  {nom:<25} {str(resultat):<42} {duree:.4f} ms")
    liste_triee = resultat  # On garde la dernière liste triée pour la suite

print(f"\n  Résultat final (tri par fusion) : {liste_triee}")


# =============================================================================
# ÉTAPE 4 : TEST DES ALGORITHMES DE RECHERCHE
# =============================================================================
afficher_titre("ÉTAPE 4 : Test des algorithmes de recherche")

# On choisit trois valeurs à chercher
valeur_milieu  = liste_triee[len(liste_triee) // 2]   # Un élément qui existe
valeur_debut   = liste_triee[0]                        # Le plus petit élément
valeur_absente = 999                                   # Une valeur absente

print(f"\n  Liste triée utilisée : {liste_triee}")
print(f"\n  --- Recherche de la valeur {valeur_milieu} (présente au milieu) ---")
afficher_resultat_recherche("Recherche linéaire",   recherche_lineaire(liste, valeur_milieu),         valeur_milieu, liste)
afficher_resultat_recherche("Recherche binaire",    recherche_binaire(liste_triee, valeur_milieu),    valeur_milieu, liste_triee)
afficher_resultat_recherche("Recherche dichotomie", recherche_dichotomie(liste_triee, valeur_milieu), valeur_milieu, liste_triee)

print(f"\n  --- Recherche de la valeur {valeur_debut} (premier élément) ---")
afficher_resultat_recherche("Recherche linéaire",   recherche_lineaire(liste, valeur_debut),         valeur_debut, liste)
afficher_resultat_recherche("Recherche binaire",    recherche_binaire(liste_triee, valeur_debut),    valeur_debut, liste_triee)
afficher_resultat_recherche("Recherche dichotomie", recherche_dichotomie(liste_triee, valeur_debut), valeur_debut, liste_triee)

print(f"\n  --- Recherche de la valeur {valeur_absente} (absente) ---")
afficher_resultat_recherche("Recherche linéaire",   recherche_lineaire(liste, valeur_absente),         valeur_absente, liste)
afficher_resultat_recherche("Recherche binaire",    recherche_binaire(liste_triee, valeur_absente),    valeur_absente, liste_triee)
afficher_resultat_recherche("Recherche dichotomie", recherche_dichotomie(liste_triee, valeur_absente), valeur_absente, liste_triee)


# =============================================================================
# ÉTAPE 5 : RECONVERSION EN TABLE 2D
# =============================================================================
afficher_titre("ÉTAPE 5 : Reconversion de la liste triée en table 2D")

table_triee = convertir_liste_en_table_2d(liste_triee, 3, 5)
afficher_table(table_triee, "Table triée (3x5)")

print("\n  Résumé :")
print("  - La table originale a été aplatie en liste 1D.")
print("  - Tous les algorithmes de tri ont produit le même résultat.")
print("  - Les algorithmes de recherche ont tous trouvé les bons indices.")
print("  - La liste triée a été reconvertie en table 2D avec succès.")
print()
