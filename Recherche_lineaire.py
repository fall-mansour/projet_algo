import random
#Fonctionnement :
#La recherche linéaire est la méthode la plus simple pour trouver un élément dans un tableau,
#  qu'il soit trié ou non : elle consiste à examiner chaque case l'une après l'autre,
#  en commençant par la toute première jusqu'à la dernière, un peu comme si l'on lisait un livre mot à mot pour y trouver un terme spécifique.
#  Dès que la valeur recherchée est localisée, l'algorithme s'arrête et renvoie sa position ; si la fin du tableau est atteinte sans succès,
#  cela signifie que l'élément est absent. Bien que très facile à mettre en œuvre, cette technique devient lente sur de très grands ensembles de données car,
#  dans le pire des cas, elle oblige l'ordinateur à vérifier absolument toutes les entrées.

def recherche_lineaire_2d(tableau, cible):
    
    # ETAPE 1 : Déterminer le nombre de lignes dans la table
    n_lignes = len(tableau)
    
    # ETAPE 2 : Parcourir chaque ligne une par une
    for r in range(n_lignes):
        # Déterminer le nombre de colonnes pour la ligne actuelle
        n_colonnes = len(tableau[r])
        
        # ETAPE 3 : Parcourir chaque colonne de la ligne actuelle
        for c in range(n_colonnes):
            # ETAPE 4 : Comparer l'élément actuel avec la valeur recherchée
            if tableau[r][c] == cible:
                # Si correspondance, on retourne immédiatement la position
                return (r, c)
                
    # ETAPE 5 : Si les boucles se terminent sans retour, l'element n'est pas là
    return None

# --- Initialisation d'une table aleatoire pour le test ---
lignes, cols = 3, 3
# Création d'une table non triée avec des nombres de 1 à 50
matrice_aleatoire = [[random.randint(1, 50) for _ in range(cols)] for _ in range(lignes)]

# On choisit une valeur à chercher (soit présente, soit arbitraire)
valeur_recherchee = matrice_aleatoire[1][1]

print("Tableau de test :")
for l in matrice_aleatoire:
    print(l)

# Execution de la recherche
resultat = recherche_lineaire_2d(matrice_aleatoire, valeur_recherchee)

if resultat:
    print(f"\n[Succès] {valeur_recherchee} trouvé à la Ligne {resultat[0]}, Colonne {resultat[1]}.")
else:
    print(f"\n[Échec] {valeur_recherchee} n'est pas dans le tableau.")