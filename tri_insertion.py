def aplatir(table):
    """Convertit une table 2D en liste 1D pour faciliter le tri."""
    return [item for sub_table in table for item in sub_table]

def restructurer(liste, lignes, colonnes):
    """Transforme une liste 1D en table 2D."""
    return [liste[i * colonnes:(i + 1) * colonnes] for i in range(lignes)]

def trier(table):
    """
    Prend chaque élément et l'insère à sa place correcte parmi les éléments
    déjà triés à sa gauche.
    """
    l, c = len(table), len(table[0])
    data = aplatir(table)
    for i in range(1, len(data)):
        cle = data[i]
        j = i - 1
        while j >= 0 and cle < data[j]:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = cle
    return restructurer(data, l, c)