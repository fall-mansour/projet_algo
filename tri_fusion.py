"""
Module : tri_fusion_2d.py
Description : Implémentation du tri par fusion (Merge Sort) sur une table à deux dimensions.
              Chaque ligne du tableau est triée indépendamment, puis les lignes sont triées
              entre elles selon leur premier élément.
Auteur : Idrissa Sek SOW
"""

import random


# ==============================================================================
#  GÉNÉRATION D'UNE TABLE À DEUX DIMENSIONS ALÉATOIRE
# ==============================================================================

def generer_table(nb_lignes=4, nb_colonnes=5, min_val=0, max_val=100):
    """
    Génère une table à deux dimensions remplie de valeurs aléatoires.

    Exemple pour nb_lignes=3, nb_colonnes=4 :
        [[45, 12, 78, 3],
         [90, 22, 5,  61],
         [33, 47, 19, 88]]
    """
    return [
        [random.randint(min_val, max_val) for _ in range(nb_colonnes)]
        for _ in range(nb_lignes)
    ]


def afficher_table(table, titre="Table"):
    """Affiche joliment une table 2D."""
    print(f"\n{'─' * 40}")
    print(f"  {titre}")
    print(f"{'─' * 40}")
    for i, ligne in enumerate(table):
        print(f"  Ligne {i} : {ligne}")
    print(f"{'─' * 40}")


# ==============================================================================
#  TRI PAR FUSION (MERGE SORT)
# ==============================================================================

# ------------------------------------------------------------------------------
# PRINCIPE DU TRI PAR FUSION :
#
#   Le tri par fusion utilise la stratégie « diviser pour régner » :
#
#   1. DIVISER   → On divise la liste en deux moitiés égales (ou presque).
#   2. CONQUÉRIR → On trie récursivement chaque moitié par la même méthode.
#   3. FUSIONNER → On fusionne les deux moitiés déjà triées en une seule liste triée.
#
#   Exemple sur [38, 27, 43, 3, 9, 82, 10] :
#
#       [38, 27, 43, 3, 9, 82, 10]
#            /                \
#     [38, 27, 43]        [3, 9, 82, 10]
#       /      \            /         \
#   [38, 27]  [43]      [3, 9]     [82, 10]
#    /    \              /   \      /    \
#  [38]  [27]          [3]  [9]  [82]  [10]
#    \    /              \   /      \    /
#   [27, 38]            [3, 9]    [10, 82]
#       \                   \      /
#    [27, 38, 43]          [3, 9, 10, 82]
#              \           /
#       [3, 9, 10, 27, 38, 43, 82]
#
#   Complexité temporelle : O(n log n) dans tous les cas (meilleur, moyen, pire).
#   Complexité spatiale   : O(n) — nécessite un tableau auxiliaire pour la fusion.
# ------------------------------------------------------------------------------


def _fusionner(gauche, droite):
    """
    Fusionne deux listes DÉJÀ TRIÉES en une seule liste triée.

    Fonctionnement :
      - On compare les premiers éléments de 'gauche' et 'droite'.
      - On place le plus petit dans 'resultat'.
      - On avance dans la liste dont on a pris l'élément.
      - Quand une liste est épuisée, on ajoute le reste de l'autre.

    Exemple :
      gauche = [27, 38, 43]
      droite = [3,  9,  82]
      → comparer 27 et 3  → prendre 3  → resultat = [3]
      → comparer 27 et 9  → prendre 9  → resultat = [3, 9]
      → comparer 27 et 82 → prendre 27 → resultat = [3, 9, 27]
      → comparer 38 et 82 → prendre 38 → resultat = [3, 9, 27, 38]
      → comparer 43 et 82 → prendre 43 → resultat = [3, 9, 27, 38, 43]
      → droite reste [82] → on l'ajoute → resultat = [3, 9, 27, 38, 43, 82]

    Paramètres :
      gauche (list) : première sous-liste triée
      droite (list) : deuxième sous-liste triée

    Retourne :
      list : liste fusionnée et triée
    """
    resultat = []
    i = 0  # curseur pour parcourir 'gauche'
    j = 0  # curseur pour parcourir 'droite'

    # Étape 1 : Comparer et fusionner tant que les deux listes ont des éléments
    while i < len(gauche) and j < len(droite):
        if gauche[i] <= droite[j]:
            # L'élément de gauche est plus petit ou égal → on le prend
            resultat.append(gauche[i])
            i += 1
        else:
            # L'élément de droite est plus petit → on le prend
            resultat.append(droite[j])
            j += 1

    # Étape 2 : Ajouter les éléments restants de 'gauche' (si droite est épuisée)
    while i < len(gauche):
        resultat.append(gauche[i])
        i += 1

    # Étape 3 : Ajouter les éléments restants de 'droite' (si gauche est épuisée)
    while j < len(droite):
        resultat.append(droite[j])
        j += 1

    return resultat


def tri_fusion(liste):
    """
    Trie une liste d'entiers par l'algorithme du tri par fusion (récursif).

    Cas de base :
      Si la liste a 0 ou 1 élément, elle est déjà triée → on la retourne telle quelle.

    Cas récursif :
      1. Trouver le milieu : milieu = len(liste) // 2
      2. Trier récursivement la moitié gauche  : liste[:milieu]
      3. Trier récursivement la moitié droite  : liste[milieu:]
      4. Fusionner les deux moitiés triées avec _fusionner()

    Paramètres :
      liste (list) : liste d'entiers à trier

    Retourne :
      list : nouvelle liste triée (la liste originale n'est PAS modifiée)
    """

    # Cas de base : une liste vide ou à un seul élément est déjà triée
    if len(liste) <= 1:
        return liste

    # Trouver l'indice du milieu pour diviser la liste en deux parties
    milieu = len(liste) // 2

    # Diviser la liste en deux moitiés
    moitie_gauche = liste[:milieu]   # Éléments de l'indice 0 jusqu'à milieu-1
    moitie_droite = liste[milieu:]   # Éléments de l'indice milieu jusqu'à la fin

    # Appel récursif : trier chaque moitié indépendamment
    gauche_triee = tri_fusion(moitie_gauche)
    droite_triee = tri_fusion(moitie_droite)

    # Fusionner les deux moitiés triées et retourner le résultat
    return _fusionner(gauche_triee, droite_triee)


# ==============================================================================
#  APPLICATION DU TRI PAR FUSION SUR UNE TABLE À DEUX DIMENSIONS
# ==============================================================================

def tri_fusion_table_lignes(table):
    """
    Applique le tri par fusion sur CHAQUE LIGNE de la table 2D.

    Stratégie :
      - On itère sur chaque ligne du tableau.
      - On applique tri_fusion() sur chaque ligne individuellement.
      - Le résultat est une nouvelle table où chaque ligne est triée.

    Exemple :
      Avant : [[45, 12, 78],
               [90, 5,  22]]
      Après : [[12, 45, 78],
               [5,  22, 90]]

    Paramètres :
      table (list[list[int]]) : table 2D à trier

    Retourne :
      list[list[int]] : nouvelle table avec chaque ligne triée
    """
    # On crée une nouvelle table en appliquant tri_fusion à chaque ligne
    return [tri_fusion(ligne) for ligne in table]


def tri_fusion_table_global(table):
    """
    Trie une table 2D globalement :
      1. Trie d'abord chaque ligne par tri par fusion.
      2. Trie ensuite les lignes entre elles selon leur premier élément.

    Étape 2 détaillée :
      On compare les listes ligne par ligne. Python compare les listes
      élément par élément, donc tri_fusion() appliqué aux lignes comme
      éléments les ordonne lexicographiquement (par premier élément,
      puis second en cas d'égalité, etc.).

    Exemple :
      Après tri des lignes :
        [[5, 22, 90],
         [12, 45, 78],
         [3, 33, 71]]
      Après tri inter-lignes (par premier élément) :
        [[3, 33, 71],
         [5, 22, 90],
         [12, 45, 78]]

    Paramètres :
      table (list[list[int]]) : table 2D originale

    Retourne :
      list[list[int]] : table entièrement triée (lignes et ordre des lignes)
    """
    # Étape 1 : trier chaque ligne individuellement
    table_lignes_triees = tri_fusion_table_lignes(table)

    # Étape 2 : trier les lignes entre elles grâce au tri par fusion
    # On réutilise tri_fusion en adaptant la comparaison sur des listes
    def _fusionner_lignes(gauche, droite):
        """Fusion de deux listes de listes triées (comparaison lexicographique)."""
        resultat = []
        i, j = 0, 0
        while i < len(gauche) and j < len(droite):
            # Comparer les lignes lexicographiquement (premier élément d'abord)
            if gauche[i] <= droite[j]:
                resultat.append(gauche[i])
                i += 1
            else:
                resultat.append(droite[j])
                j += 1
        resultat.extend(gauche[i:])
        resultat.extend(droite[j:])
        return resultat

    def _tri_fusion_lignes(lignes):
        """Tri par fusion récursif sur une liste de lignes."""
        if len(lignes) <= 1:
            return lignes
        milieu = len(lignes) // 2
        gauche_triee = _tri_fusion_lignes(lignes[:milieu])
        droite_triee  = _tri_fusion_lignes(lignes[milieu:])
        return _fusionner_lignes(gauche_triee, droite_triee)

    return _tri_fusion_lignes(table_lignes_triees)


# ==============================================================================
#  DÉMONSTRATION PRINCIPALE
# ==============================================================================

if __name__ == "__main__":

    print("=" * 50)
    print("   TRI PAR FUSION SUR TABLE À DEUX DIMENSIONS")
    print("=" * 50)

    # ── 1. Générer une table aléatoire ──────────────────────────────────────
    random.seed(42)  # Seed fixe pour la reproductibilité
    table_originale = generer_table(nb_lignes=4, nb_colonnes=6)
    afficher_table(table_originale, "Table originale (aléatoire)")

    # ── 2. Trier uniquement les lignes ──────────────────────────────────────
    table_lignes_triees = tri_fusion_table_lignes(table_originale)
    afficher_table(table_lignes_triees, "Après tri par fusion de chaque ligne")

    # ── 3. Tri global (lignes + ordre des lignes) ────────────────────────────
    table_globale = tri_fusion_table_global(table_originale)
    afficher_table(table_globale, "Après tri global (lignes + inter-lignes)")

    # ── 4. Vérification sur un exemple simple ───────────────────────────────
    print("\n── Vérification sur liste simple ──")
    exemple = [38, 27, 43, 3, 9, 82, 10]
    print(f"  Avant : {exemple}")
    print(f"  Après : {tri_fusion(exemple)}")

    print("\n✅ Tri par fusion terminé avec succès.\n")
