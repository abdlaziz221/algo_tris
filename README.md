#  Module de Tri et Recherche dans une Table 2D

> Projet réalisé dans le cadre du cours d'algorithmique — Licence 3 GLSI

##  Membres du groupe

| Nom | Prénom |
|-----|--------|
| Ndiaye | Serigne Abdoul Aziz |
| Mbodji | Souleymane Sirima |
| Barry | Alioune Badara |
| Badiane | Bigué |
| Niang | Mohamed Moctar |

---

##  Description du projet

Ce projet consiste à développer un **module Python** permettant de trier et de rechercher des éléments dans une **table à deux dimensions** (matrice). La table est initialisée de manière aléatoire, puis aplatie en liste 1D pour appliquer les algorithmes, avant d'être reconstituée en 2D.

---

##  Algorithmes implémentés

### Algorithmes de tri

| Algorithme | Complexité (pire cas) | Complexité (meilleur cas) |
|---|---|---|
| Tri à bulle | O(n²) | O(n) |
| Tri par sélection | O(n²) | O(n²) |
| Tri par insertion | O(n²) | O(n) |
| Tri rapide (QuickSort) | O(n²) | O(n log n) |
| Tri par fusion (MergeSort) | O(n log n) | O(n log n) |

### Algorithmes de recherche

| Algorithme | Liste triée requise ? | Complexité |
|---|---|---|
| Recherche linéaire | Non | O(n) |
| Recherche binaire | Oui | O(log n) |
| Recherche par dichotomie | Oui | O(log n) |

---

##  Installation et utilisation

### Prérequis

- Python 3.6 ou version supérieure
- Aucune bibliothèque externe requise (uniquement `random`, `copy`, `time`)

### Cloner le dépôt

```bash
git clone https://github.com/abdlaziz221/algo_tris.git
cd module-tri-recherche
```

### Lancer les tests

```bash
python test.py
```

### Utiliser le module dans votre code

```python
from module_tri_recherche import (
    initialiser_table_2d,
    afficher_table,
    aplatir_table_2d,
    convertir_liste_en_table_2d,
    tri_bulle,
    tri_fusion,
    recherche_binaire,
    mesurer_temps
)

# Créer une table 3x5 avec des valeurs entre 1 et 50
table = initialiser_table_2d(3, 5, 1, 50)
afficher_table(table, "Ma table")

# Aplatir et trier
liste = aplatir_table_2d(table)
liste_triee = tri_fusion(liste)

# Rechercher un élément
indice = recherche_binaire(liste_triee, liste_triee[0])
print(f"Élément trouvé à l'indice : {indice}")

# Mesurer le temps d'un tri
resultat, duree = mesurer_temps(tri_bulle, liste)
print(f"Tri à bulle : {duree:.4f} ms")
```

---

##  Documentation des fonctions

### Initialisation

- `initialiser_table_2d(lignes, colonnes, min_val, max_val)` — Génère une table 2D aléatoire
- `afficher_table(table, nom)` — Affiche la table dans la console
- `aplatir_table_2d(table)` — Convertit une table 2D en liste 1D
- `convertir_liste_en_table_2d(liste, lignes, colonnes)` — Reconstruit une table 2D depuis une liste

### Tri

- `tri_bulle(tableau)` — Tri à bulles avec optimisation
- `tri_selection(tableau)` — Tri par sélection du minimum
- `tri_insertion(tableau)` — Tri par insertion (méthode des cartes)
- `tri_rapide(tableau)` — QuickSort récursif avec pivot = dernier élément
- `tri_fusion(tableau)` — MergeSort récursif (diviser pour régner)

### Recherche

- `recherche_lineaire(tableau, cible)` — Parcours séquentiel (liste non triée acceptée)
- `recherche_binaire(tableau, cible)` — Recherche binaire itérative (liste triée requise)
- `recherche_dichotomie(tableau, cible)` — Recherche dichotomique récursive (liste triée requise)

### Utilitaire

- `mesurer_temps(fonction, *args)` — Retourne `(résultat, durée en ms)` pour toute fonction

---

##  Remarques

- Toutes les fonctions de tri retournent une **nouvelle liste** sans modifier l'originale (`copy.deepcopy`).
- Les recherches binaire et dichotomique **nécessitent une liste triée** pour fonctionner correctement.
- La recherche linéaire retourne l'indice dans la **liste d'entrée** (triée ou non).
- La fonction `mesurer_temps` peut être utilisée pour comparer les performances des algorithmes.

---


