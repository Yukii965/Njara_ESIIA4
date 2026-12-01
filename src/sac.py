import random

def valider(objets, K, V, indices):
    """objets = liste de (poids, valeur). indices = objets pris (x_i = 1)."""
    if len(set(indices)) != len(indices):
        return False
    if any(i < 0 or i >= len(objets) for i in indices):
        return False
    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids <= K and valeur >= V

def choisir(candidats, rng):
    """Tirage uniforme parmi les candidats."""
    return rng.choice(candidats)

def tentative(objets, K, V, rng):
    """Repart du sac vide. Retourne un sac validé, ou None."""
    sac, poids, valeur = [], 0, 0
    while True:
        if valeur >= V:
            return sac if valider(objets, K, V, sac) else None
        candidats = [j for j in range(len(objets))
                     if j not in sac and poids + objets[j][0] <= K]
        if not candidats:
            return None
        j = choisir(candidats, rng)
        sac.append(j)
        poids += objets[j][0]
        valeur += objets[j][1]

def solveur_budget(objets, K, V, budget, graine):
    """Enchaîne les tentatives. Répond OUI ou INCONNU."""
    rng = random.Random(graine)
    for _ in range(budget):
        t = tentative(objets, K, V, rng)
        if t is not None:
            return "OUI", t
    return "INCONNU", None