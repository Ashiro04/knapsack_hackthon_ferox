import random


def valider(objets, K, V, indices):

    for i in indices:
        if i < 0 or i >= len(objets):
            return False

    if len(indices) != len(set(indices)):
        return False

    poids_total = sum(objets[i][0] for i in indices)

    valeur_total = sum(objets[i][1] for i in indices)

    if poids_total <= K and valeur_total >= V:
        return True

    return False



def choisir(candidats):
    return random.choice(candidats)



def tentative(objets, K, V):

    sac = []
    poids_total = 0
    valeur_total = 0

    while valeur_total < V:

        candidats = []

        for i in range(len(objets)):

            if i not in sac:

                poids = objets[i][0]

                if poids_total + poids <= K:
                    candidats.append(i)

        if len(candidats) == 0:
            return None

        i = choisir(candidats)

        sac.append(i)

        poids_total += objets[i][0]
        valeur_total += objets[i][1]

    if valider(objets, K, V, sac):
        return sac

    return None



objets = [(4, 7), (3, 5), (3, 5)]

K = 6
V = 10

resultat = tentative(objets, K, V)

if resultat is not None:
    print("Solution trouvée :", resultat)
    print("Objets sélectionnés :", [chr(65+i) for i in resultat])
else:
    print("Aucune solution trouvée")