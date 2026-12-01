"""Règles de choix : uniforme, glouton (T = 0) et softmax (T > 0)."""
import math


def choisir_uniforme(cands, rng):
    """Tire uniformément un indice parmi les candidats (un seul tirage)."""
    return cands[int(rng.random() * len(cands))]


def probabilites(cands, q, T):
    """Probabilités de chaque candidat (même ordre que cands)."""
    m = max(q[j] for j in cands)
    if T == 0:
        meilleurs = [j for j in cands if q[j] == m]
        return [1.0 / len(meilleurs) if q[j] == m else 0.0 for j in cands]
    a = [math.exp((q[j] - m) / T) for j in cands]
    s = sum(a)
    return [x / s for x in a]


def choisir_avec_u(cands, probas, u):
    """Premier candidat dont le cumul dépasse STRICTEMENT u.
    Si les arrondis empêchent tout dépassement : dernier candidat de proba > 0."""
    cumul = 0.0
    for j, p in zip(cands, probas):
        cumul += p
        if cumul > u:
            return j
    for j, p in zip(reversed(cands), reversed(probas)):
        if p > 0:
            return j
    return cands[-1]


def choisir(cands, q, T, rng):
    """Un seul tirage de u par choix (reproductibilité)."""
    u = rng.random()
    return choisir_avec_u(cands, probabilites(cands, q, T), u)
