def moyenne(valeurs: list[float]) -> float:
    """Moyenne arrondie à 2 décimales. Lève ValueError si la liste est vide."""
    if not valeurs:
        raise ValueError("Liste de valeurs vide")
    return round(sum(valeurs)/len(valeurs), 2)

def compter_par(cles: list[str]) -> dict[str, int]:
    """Nombre d'occurrences de chaque clé."""
    dico: dict[str, int] = {}
    nb: int = 0
    for c in cles:
        if dico.get(c) is None:
            dico[c] = 1
        else:
            dico[c] = dico.get(c)+1
    return dico


def lire_score(texte: str) -> float:
    """Convertit en float. Lève ValueError si le texte n'est pas un nombre
    ou si le score n'est pas entre 0 et 1."""
    strToFloat : float
    try:
        strToFloat = float(texte)
    except:
        raise ValueError("Le texte n'est pas un float")

    if strToFloat > 1 or strToFloat <= 0:
        raise ValueError("Le texte est un float non ciompris entre 0 et 1")
    
    return strToFloat