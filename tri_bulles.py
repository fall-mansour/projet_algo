"""
=============================================================================
MODULE : TRI À BULLES (Bubble Sort) sur une table à deux dimensions
=============================================================================

DESCRIPTION :
    Ce module implémente le tri à bulles appliqué à une table à deux
    dimensions initialisée aléatoirement.

    Stratégie adoptée :
        1. La table 2D est "aplatie" en une liste 1D.
        2. Le tri à bulles est appliqué sur cette liste 1D.
        3. La liste triée est reconstruite en table 2D.

UTILISATION :
    # Importer le module
    import tri_bulles

    # Générer une table aléatoire
    table = tri_bulles.generer_table_2d(3, 4)

    # Trier la table
    table_triee = tri_bulles.tri_bulles_2d(table)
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
# TRI À BULLES — Algorithme principal
# ==============================================================================

def tri_bulles_1d(liste: list[int], verbose: bool = False) -> list[int]:
    """
    Tri à bulles sur une liste 1D.

    -------------------------------------------------------------------------
    FONCTIONNEMENT DÉTAILLÉ :
    -------------------------------------------------------------------------
    Le tri à bulles tire son nom du comportement des éléments : les grandes
    valeurs "remontent" progressivement vers la fin de la liste, comme des
    bulles qui montent à la surface.

    ÉTAPES DE L'ALGORITHME :
      Soit n = longueur de la liste.

      Passage 1 :
        - On compare lst[0] et lst[1] → si lst[0] > lst[1], on échange.
        - On compare lst[1] et lst[2] → si lst[1] > lst[2], on échange.
        - ...
        - On compare lst[n-2] et lst[n-1] → échange si nécessaire.
        → Résultat : le plus grand élément est maintenant en dernière position.

      Passage 2 :
        - On répète, mais on s'arrête à l'avant-dernière position (déjà triée).
        → Résultat : le 2ème plus grand est en avant-dernière position.

      Passage k :
        - On s'arrête à la position (n-k).
        → Les k derniers éléments sont définitivement triés.

      Optimisation :
        - Si un passage entier s'effectue sans aucun échange,
          la liste est déjà triée → on arrête immédiatement.

    COMPLEXITÉ :
        - Pire cas  : O(n²) — liste triée en ordre inverse
        - Meilleur  : O(n)  — liste déjà triée (grâce à l'optimisation)
        - Espace    : O(1)  — tri en place (sur la copie)
    -------------------------------------------------------------------------

    Paramètres :
        liste   : liste d'entiers à trier
        verbose : si True, affiche le détail de chaque passage

    Retourne :
        Une nouvelle liste triée en ordre croissant.
    """
    lst = liste[:]      # Copie pour ne pas modifier la liste originale
    n = len(lst)
    nb_echanges_total = 0

    for i in range(n - 1):
        # ----------------------------------------------------------------
        # Passage numéro (i+1).
        # Après ce passage, les (i+1) plus grands éléments sont en place
        # dans les (i+1) dernières positions → inutile de les recomparer.
        # La zone active va donc de l'indice 0 à (n-2-i).
        # ----------------------------------------------------------------
        echange_effectue = False
        nb_echanges_passage = 0

        for j in range(n - 1 - i):
            # Comparaison de deux éléments adjacents
            if lst[j] > lst[j + 1]:
                # lst[j] est plus grand que son voisin → on les échange
                # pour "faire remonter" la grande valeur vers la droite
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
                echange_effectue = True
                nb_echanges_passage += 1
                nb_echanges_total += 1

        if verbose:
            print(f"  Passage {i+1:2d} | Zone active [0..{n-2-i}] "
                  f"| Échanges : {nb_echanges_passage:2d} | État : {lst}")

        # Optimisation : aucun échange → liste déjà triée, on s'arrête
        if not echange_effectue:
            if verbose:
                print(f"  → Aucun échange au passage {i+1}, tri terminé prématurément.")
            break

    if verbose:
        print(f"\n  Total échanges effectués : {nb_echanges_total}")

    return lst


def tri_bulles_2d(table: list[list[int]], verbose: bool = False) -> list[list[int]]:
    """
    Applique le tri à bulles sur une table à deux dimensions.

    -------------------------------------------------------------------------
    FONCTIONNEMENT :
      1. APLATISSEMENT : La table 2D est convertie en liste 1D.
            [[34, 7, 82],        →    [34, 7, 82, 60, 45, 3]
             [60, 45,  3]]

      2. TRI : Le tri à bulles est appliqué sur la liste 1D.
            [34, 7, 82, 60, 45, 3]  →  [3, 7, 34, 45, 60, 82]

      3. RECONSTRUCTION : La liste triée est redécoupée en lignes.
            [3, 7, 34, 45, 60, 82]  →  [[ 3,  7, 34],
                                         [45, 60, 82]]
    -------------------------------------------------------------------------

    Paramètres :
        table   : table 2D d'entiers à trier
        verbose : si True, affiche le détail de chaque passage du tri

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

    # Étape 2 : trier la liste 1D avec le tri à bulles
    liste_triee = tri_bulles_1d(liste_aplatie, verbose=verbose)

    if verbose:
        print(f"\n  Liste aplatie (après tri) : {liste_triee}")

    # Étape 3 : reconstruire la table 2D triée
    return reconstruire(liste_triee, colonnes)


# ==============================================================================
# DÉMONSTRATION
# ==============================================================================

if __name__ == "__main__":

    print("\n" + "="*60)
    print("   DÉMONSTRATION — TRI À BULLES SUR TABLE 2D")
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
    # ÉTAPE 2 : Déroulement du tri à bulles (mode verbose)
    # ------------------------------------------------------------------
    # On active verbose=True pour voir chaque passage de l'algorithme :
    # - le numéro du passage
    # - la zone encore active (éléments non encore triés)
    # - le nombre d'échanges effectués durant ce passage
    # - l'état de la liste après le passage
    # ------------------------------------------------------------------
    print("\n\n--- Déroulement du tri à bulles ---")
    print("(Chaque passage fait 'remonter' la plus grande valeur restante)")
    table_triee = tri_bulles_2d(table_originale, verbose=True)

    # ------------------------------------------------------------------
    # ÉTAPE 3 : Résultat final
    # ------------------------------------------------------------------
    afficher_table(table_triee, "Table triée (tri à bulles)")
    print("\n  → Les éléments sont maintenant triés en ordre croissant,")
    print("    de la position (ligne 0, colonne 0) à la dernière position.")
