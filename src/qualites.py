def qualites(objets, criteres):
    if criteres == "valeur":
        return [v for (w, v) in objets]
    if criteres == "densite":
        return [v / w for (w, v) in objets]
    raise ValueError(f"Critère inconnu : {criteres}")

def normaliser(scores):
    min, max = min(scores), max(scores)
    if max == min:
        return [1.0] * len(scores)
    return [(s - min) / (max - min) for s in scores]