"""
=============================================================================
MODULE : TRI RAPIDE (Quick Sort) sur une table à deux dimensions
=============================================================================

DESCRIPTION :
    Ce module implémente le tri rapide appliqué à une table à deux
    dimensions initialisée aléatoirement.

    Stratégie adoptée :
        1. La table 2D est "aplatie" en une liste 1D.
        2. Le tri rapide est appliqué récursivement sur cette liste 1D.
        3. La liste triée est reconstruite en table 2D.

UTILISATION :
    # Importer le module
    import tri_rapide

    # Générer une table aléatoire
    table = tri_rapide.generer_table_2d(3, 4)

    # Trier la table
    table_triee = tri_rapide.tri_rapide_2d(table)
=============================================================================
"""

import random


# ==============================================================================
# UTILITAIRES
# ==============================================================================

def generer_table_2d(lignes: int, colonnes: int,
                     min_val: int = 0, max_val: int = 100) -> list[list[int]]:
    """
    Génère une table à deux dimensions remplie de valeurs entières aléatoires.

    Paramètres :
        lignes   : nombre de lignes de la table
        colonnes : nombre de colonnes de la table
        min_val  : valeur minimale possible (incluse)
        max_val  : valeur maximale possible (incluse)

    Retourne :
        Une liste de listes d'entiers (table 2D).

    Exemple :
        >>> generer_table_2d(2, 3, 0, 9)
        [[4, 7, 1],
         [9, 2, 5]]
    """
    return [
        [random.randint(min_val, max_val) for _ in range(colonnes)]
        for _ in range(lignes)
    ]


def aplatir(table: list[list[int]]) -> list[int]:
    """
    Convertit une table 2D en liste 1D en lisant ligne par ligne.

    Exemple :
        aplatir([[4, 7, 1], [9, 2, 5]]) → [4, 7, 1, 9, 2, 5]
    """
    return [element for ligne in table for element in ligne]


def reconstruire(liste: list[int], colonnes: int) -> list[list[int]]:
    """
    Reconstruit une table 2D depuis une liste 1D.
    Chaque ligne contient 'colonnes' éléments.

    Exemple :
        reconstruire([1, 2, 3, 4, 5, 6], 3) → [[1, 2, 3], [4, 5, 6]]
    """
    return [liste[i:i + colonnes] for i in range(0, len(liste), colonnes)]


def afficher_table(table: list[list[int]], titre: str = "Table") -> None:
    """Affiche une table 2D de façon lisible."""
    print(f"\n{'='*50}")
    print(f"  {titre}")
    print(f"{'='*50}")
    for i, ligne in enumerate(table):
        print(f"  Ligne {i} : {ligne}")


# ==============================================================================
# TRI RAPIDE — Algorithme principal
# ==============================================================================

def tri_rapide_1d(liste: list[int], profondeur: int = 0,
                  verbose: bool = False) -> list[int]:
    """
    Tri rapide sur une liste 1D (implémentation récursive).

    -------------------------------------------------------------------------
    FONCTIONNEMENT DÉTAILLÉ :
    -------------------------------------------------------------------------
    Le tri rapide applique la stratégie "diviser pour régner" :
    on divise le problème en sous-problèmes plus petits jusqu'à ce que
    chaque sous-problème soit trivial (0 ou 1 élément = déjà trié).

    ÉTAPES DE L'ALGORITHME :

      1. CAS DE BASE :
         Si la liste contient 0 ou 1 élément → elle est déjà triée, on retourne.

      2. CHOIX DU PIVOT :
         On sélectionne un élément de référence appelé "pivot".
         Ici, on choisit toujours le DERNIER élément de la liste.
         (D'autres stratégies existent : premier, milieu, médiane de 3...)

      3. PARTITION :
         On divise les autres éléments (liste[:-1]) en deux groupes :
           - inferieurs : éléments <= pivot  → iront à GAUCHE du pivot
           - superieurs : éléments >  pivot  → iront à DROITE du pivot

      4. RÉCURSION :
         On applique récursivement tri_rapide sur 'inferieurs' et 'superieurs'.

      5. RECOMPOSITION :
         On concatène : [inferieurs triés] + [pivot] + [superieurs triés]
         Le pivot est maintenant à sa position DÉFINITIVE.

    EXEMPLE VISUEL (liste = [3, 6, 8, 10, 1, 2, 1]) :
      Pivot = 1
      Inférieurs = []    (aucun élément < 1 parmi [3,6,8,10,1,2])
                         (1 == pivot est dans inférieurs aussi → [1])
      Supérieurs = [3, 6, 8, 10, 2]
      → tri_rapide([1]) + [1] + tri_rapide([3, 6, 8, 10, 2])
      → [1] + [1] + [2, 3, 6, 8, 10]
      → [1, 1, 2, 3, 6, 8, 10] ✓

    COMPLEXITÉ :
        - Moyenne   : O(n log n) — pivots bien choisis
        - Pire cas  : O(n²)     — liste déjà triée, pivot toujours min/max
        - Espace    : O(log n)  — pile d'appels récursifs
    -------------------------------------------------------------------------

    Paramètres :
        liste      : liste d'entiers à trier
        profondeur : niveau de récursion (utilisé pour l'affichage verbose)
        verbose    : si True, affiche chaque appel récursif

    Retourne :
        Une nouvelle liste triée en ordre croissant.
    """
    # ------------------------------------------------------------------
    # CAS DE BASE : liste vide ou d'un seul élément → déjà triée
    # ------------------------------------------------------------------
    if len(liste) <= 1:
        if verbose and liste:
            indent = "  " * profondeur
            print(f"{indent}Cas de base : {liste} (déjà triée)")
        return liste

    # ------------------------------------------------------------------
    # CHOIX DU PIVOT : dernier élément de la liste
    # ------------------------------------------------------------------
    pivot = liste[-1]

    if verbose:
        indent = "  " * profondeur
        print(f"{indent}Appel niveau {profondeur} | Liste : {liste} | Pivot choisi : {pivot}")

    # ------------------------------------------------------------------
    # PARTITION : séparer les éléments par rapport au pivot
    # On exclut le pivot lui-même (liste[:-1]) pour éviter de le
    # traiter deux fois.
    # ------------------------------------------------------------------
    inferieurs = [x for x in liste[:-1] if x <= pivot]   # ≤ pivot → gauche
    superieurs = [x for x in liste[:-1] if x > pivot]    # > pivot → droite

    if verbose:
        print(f"{indent}  ├─ Inférieurs (≤ {pivot}) : {inferieurs}")
        print(f"{indent}  ├─ Pivot                  : [{pivot}]")
        print(f"{indent}  └─ Supérieurs (> {pivot}) : {superieurs}")

    # ------------------------------------------------------------------
    # RÉCURSION : trier chaque sous-liste, puis recomposer
    # ------------------------------------------------------------------
    gauche  = tri_rapide_1d(inferieurs, profondeur + 1, verbose)
    droite  = tri_rapide_1d(superieurs, profondeur + 1, verbose)
    resultat = gauche + [pivot] + droite

    if verbose:
        print(f"{indent}  → Résultat recomposé : {resultat}")

    return resultat


def tri_rapide_2d(table: list[list[int]], verbose: bool = False) -> list[list[int]]:
    """
    Applique le tri rapide sur une table à deux dimensions.

    -------------------------------------------------------------------------
    FONCTIONNEMENT :
      1. APLATISSEMENT : La table 2D est convertie en liste 1D.
            [[34, 7, 82],        →    [34, 7, 82, 60, 45, 3]
             [60, 45,  3]]

      2. TRI : Le tri rapide récursif est appliqué sur la liste 1D.
            [34, 7, 82, 60, 45, 3]  →  [3, 7, 34, 45, 60, 82]

      3. RECONSTRUCTION : La liste triée est redécoupée en lignes.
            [3, 7, 34, 45, 60, 82]  →  [[ 3,  7, 34],
                                         [45, 60, 82]]
    -------------------------------------------------------------------------

    Paramètres :
        table   : table 2D d'entiers à trier
        verbose : si True, affiche le détail de chaque appel récursif

    Retourne :
        Une nouvelle table 2D triée en ordre croissant (lecture ligne/colonne).
    """
    if not table:
        return table

    colonnes = len(table[0])

    # Étape 1 : aplatir la table 2D → liste 1D
    liste_aplatie = aplatir(table)

    if verbose:
        print(f"\n  Liste aplatie (avant tri) : {liste_aplatie}")
        print(f"\n--- Arbre des appels récursifs ---")

    # Étape 2 : trier la liste 1D avec le tri rapide
    liste_triee = tri_rapide_1d(liste_aplatie, profondeur=0, verbose=verbose)

    if verbose:
        print(f"\n  Liste aplatie (après tri) : {liste_triee}")

    # Étape 3 : reconstruire la table 2D triée
    return reconstruire(liste_triee, colonnes)


# ==============================================================================
# DÉMONSTRATION
# ==============================================================================

if __name__ == "__main__":

    print("\n" + "="*60)
    print("   DÉMONSTRATION — TRI RAPIDE SUR TABLE 2D")
    print("="*60)

    # ------------------------------------------------------------------
    # ÉTAPE 1 : Génération de la table aléatoire
    # ------------------------------------------------------------------
    # On crée une table de 4 lignes et 5 colonnes avec des valeurs
    # comprises entre 0 et 99. La graine (seed) est fixée à 42 pour
    # obtenir des résultats reproductibles à chaque exécution.
    # ------------------------------------------------------------------
    random.seed(42)
    LIGNES, COLONNES = 4, 5
    table_originale = generer_table_2d(LIGNES, COLONNES, 0, 99)

    afficher_table(table_originale, "Table originale (initialisée aléatoirement)")
    print(f"\n  → {LIGNES} lignes × {COLONNES} colonnes = {LIGNES * COLONNES} éléments à trier")

    # ------------------------------------------------------------------
    # ÉTAPE 2 : Déroulement du tri rapide (mode verbose)
    # ------------------------------------------------------------------
    # On active verbose=True pour visualiser l'arbre de récursion :
    # - chaque appel récursif est indenté selon sa profondeur
    # - on voit le pivot choisi à chaque niveau
    # - on voit les sous-listes inférieures et supérieures formées
    # - on voit le résultat recomposé à chaque remontée
    # ------------------------------------------------------------------
    print("\n\n--- Déroulement du tri rapide (arbre de récursion) ---")
    print("(L'indentation représente la profondeur de récursion)")
    table_triee = tri_rapide_2d(table_originale, verbose=True)

    # ------------------------------------------------------------------
    # ÉTAPE 3 : Résultat final
    # ------------------------------------------------------------------
    afficher_table(table_triee, "Table triée (tri rapide)")
    print("\n  → Les éléments sont maintenant triés en ordre croissant,")
    print("    de la position (ligne 0, colonne 0) à la dernière position.")
