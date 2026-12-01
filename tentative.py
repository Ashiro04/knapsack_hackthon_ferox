"""Tentative constructive et solveur à budget."""
from valider import valider


def tentative(objets, K, V, choisir):
    """choisir(candidats) -> indice. Retourne la liste d'indices (témoin) ou None."""
    pris, utilises, poids, valeur = [], set(), 0, 0
    while True:
        if valeur >= V:
            return pris if valider(objets, K, V, pris) else None
        cands = [j for j in range(len(objets))
                 if j not in utilises and objets[j][0] + poids <= K]
        if not cands:
            return None
        j = choisir(cands)
        pris.append(j)
        utilises.add(j)
        poids += objets[j][0]
        valeur += objets[j][1]


def solveur(objets, K, V, choisir, budget):
    """OUI + témoin au premier succès, sinon INCONNU (jamais NON)."""
    for _ in range(budget):
        t = tentative(objets, K, V, choisir)
        if t is not None:
            return "OUI", t
    return "INCONNU", None
