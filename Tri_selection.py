import random
#Fonctionnement : 

#Le tri par sélection (ou tri par extraction) consiste à parcourir un tableau pour y trouver le plus petit élément 
# et l'échanger avec celui situé à la première position non triée.
#  L'algorithme divise ainsi virtuellement le tableau en deux parties :
# - une zone à gauche qui se remplit progressivement de valeurs ordonnées,
#  et une zone à droite contenant le reste des éléments en désordre. 
# À chaque étape, on "extrait" le minimum de la partie non triée pour le placer à sa place définitive, et on recommence l'opération jusqu'à ce que l'ensemble du tableau soit parcouru.


def tri_selection_2d(tableau):
    
    n_lignes = len(tableau)
    n_colonnes = len(tableau[0])
    # Nombre total d'elements dans la table
    total_elements = n_lignes * n_colonnes

    # On parcourt chaque position du tableau 
    for i in range(total_elements):
        # 1. On suppose que l'élément actuel est le minimum
        min_idx = i
        
        # 2. On cherche le vrai minimum dans le reste du tableau
        for j in range(i + 1, total_elements):
            # Conversion de l'index linéaire 'j' en coordonnées (ligne, colonne)
            r_j, c_j = divmod(j, n_colonnes)
            # Conversion de l'index du minimum actuel en coordonnées
            r_min, c_min = divmod(min_idx, n_colonnes)
            
            if tableau[r_j][c_j] < tableau[r_min][c_min]:
                min_idx = j

        # 3. Si on a trouvé un élément plus petit, on l'échange avec l'élément à la position 'i'
        if min_idx != i:
            # Coordonnées pour la position actuelle 'i'
            r_i, c_i = divmod(i, n_colonnes)
            # Coordonnées pour le nouveau minimum trouvé
            r_min, c_min = divmod(min_idx, n_colonnes)
            
            # Échange des valeurs (Swap)
            tableau[r_i][c_i], tableau[r_min][c_min] = tableau[r_min][c_min], tableau[r_i][c_i]

# --- Initialisation et Test ---

# Creation d'une table 2D (ex: 3x4) initialisée aléatoirement
lignes, colonnes = 3, 4
matrice = [[random.randint(1, 100) for _ in range(colonnes)] for _ in range(lignes)]

print("Tableau avant le tri :")
for ligne in matrice:
    print(ligne)

# Appel de la fonction de tri
tri_selection_2d(matrice)

print("\nTableau après le tri par sélection :")
for ligne in matrice:
    print(ligne)