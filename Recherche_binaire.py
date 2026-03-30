#Fonctionnement :

#La recherche binaire consiste à diviser répétitivement 
# en deux un tableau déjà trié pour trouver une valeur précise : 
# au lieu d'examiner chaque case une par une, l'algorithme compare la cible avec l'élément situé exactement au milieu du tableau. 
# Si la cible est plus petite, on ignore toute la moitié droite et on recommence l'opération sur la moitié gauche ;
#  si elle est plus grande, on ignore la moitié gauche pour se concentrer sur la droite. 
# En éliminant la moitié des possibilités à chaque étape, cette méthode permet de localiser un élément de manière extrêmement rapide, même dans des bases de données contenant des millions d'entrées.


def recherche_binaire_2d(tableau, cible):
   
    # ETAPE 1 : Recuperation des dimensions de la table
    # Necessaire pour convertir l'index lineaire en indices (ligne, colonne)
    n_lignes = len(tableau)
    n_colonnes = len(tableau[0])
    
    # ETAPE 2 : Initialiser les bornes de recherche
    # On imagine que le tableau est une seule ligne allant de 0 à (Total - 1)
    debut = 0
    fin = (n_lignes * n_colonnes) - 1

    # ETAPE 3 : Boucle de recherche (Dichotomie)
    # Tant que la zone de recherche n'est pas réduite à vide
    while debut <= fin:
        # Calcul de l'indice central pour diviser l'espace par deux
        milieu = (debut + fin) // 2
        
        # ETAPE 4 : Conversion de l'index 'milieu' en coordonnees 2D
        # La division entiere (//) donne la ligne, le modulo (%) donne la colonne
        r, c = divmod(milieu, n_colonnes)
        
        # Extraction de la valeur situee au centre de la zone actuelle
        valeur_milieu = tableau[r][c]

        # ETAPE 5 : Comparaison avec la cible
        if valeur_milieu == cible:
            # Succès : On renvoie un tuple contenant la position exacte
            return (r, c)
        
        elif cible < valeur_milieu:
            # La cible est plus petite : on ignore toute la partie droite
            # On deplace la borne 'fin' juste avant le milieu
            fin = milieu - 1
            
        else:
            # La cible est plus grande : on ignore toute la partie gauche
            # On deplace la borne 'debut' juste après le milieu
            debut = milieu + 1

    # ETAPE 6 : Sortie de boucle
    # Si on arrive ici, l'element n'existe pas dans le tableau
    return None

# --- Bloc de test pour verifier le fonctionnement ---

# Definition manuelle d'une matrice triée (condition obligatoire pour la recherche binaire)
matrice_test = [
    [1,  5,  9],
    [12, 18, 21],
    [30, 35, 40]
]

cible_test = 18

# Execution de la fonction
resultat = recherche_binaire_2d(matrice_test, cible_test)

# Affichage des resultats avec verification
if resultat:
    print(f"Cible {cible_test} trouvée !")
    print(f"Coordonnées -> Ligne : {resultat[0]}, Colonne : {resultat[1]}")
else:
    print(f"L'élément {cible_test} n'est pas présent dans la table.")