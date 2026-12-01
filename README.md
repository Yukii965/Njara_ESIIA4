# Sac à dos 0–1 — compte rendu

**Groupe :** travail en solo (1 étudiante) · **Mention et niveau :** ESIIA, M1

| Membre (NOM, prénom) | Compte GitHub |
|---|---|
| RAKOTO ANTOINE Njara Tinasoa | @Yukii965 |

| | |
|---|---|
| **Dépôt** | https://github.com/Yukii965/Njara_ESIIA4.git |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui / Non |
| **Date du dernier commit** | … |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | Python 3.… (résultat de `python --version`) |
| **Bibliothèques utilisées** (et pourquoi) | `random` et `math` (bibliothèque standard : générateur et exponentielle du softmax) ; `matplotlib` (courbe de la partie 3) ; `csv` (bibliothèque standard : fichiers de mesures) |
| **Générateur pseudo-aléatoire** | `random.Random(graine)` de Python, un générateur par graine, créé au début de chaque expérience. Un seul appel à `rng.random()` par choix d'objet. |
| **Graines** | 101, 202, 303 |
| **Tentatives par graine et par réglage** | 300 |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
pip install -r requirements.txt
python -m experiences.exp_controle      # Partie 1 : cours_3 et impossible_3
python -m experiences.exp_qualite6      # Partie 2 : Q5, Q6 (qualite_6)
python -m experiences.exp_compromis10   # Partie 3 : mesures, CSV, courbe
```

Organisation du dépôt :

```
README.md                 compte rendu
IA_log.md                 journal des invites à l'IA
requirements.txt          dépendances (matplotlib)
instances/                instances JSON fournies par le sujet
src/sac.py                valider, choisir (uniforme/glouton/softmax), tentative, solveur_budget
src/qualites.py           qualites (valeur, densité) et normalisation min-max
experiences/              un script par expérience (voir commandes ci-dessus)
resultats/                CSV bruts et courbe de température
```

Format de nos fichiers CSV (une ligne par réglage et par graine) :

Colonnes : `reglage` (nom du réglage), `T` (température, vide pour l'uniforme), `graine`, `tentatives` (300), `succes` (nombre de tentatives réussies), `taux` (succes / tentatives).

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|---|---|---|---|---|
| (1, 1, 0) | {A, B} | 7 | 12 | Rejeté : poids 7 > K = 6 |
| (1, 0, 0) | {A} | 4 | 7 | Rejeté : poids 4 ≤ 6 mais valeur 7 < V = 10 |
| (0, 1, 1) | {B, C} | 6 | 10 | Accepté : 6 ≤ 6 et 10 ≥ 10 |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

Le premier objet est tiré uniformément : probabilité 1/3 pour chacun de A, B, C.
- Premier objet A (poids 4) : il reste une capacité de 2, ni B ni C (poids 3) ne tient. Échec.
- Premier objet B : il reste 3, seul C tient, on l'ajoute, poids 6 et valeur 10. Succès.
- Premier objet C : même raisonnement avec B. Succès.

P(succès) = 2/3 ≈ 0,667.

### Questions 2 et 3 — nos choix d'implémentation

- Représentation des objets, d'une décision x et d'un témoin : les objets sont une liste de couples `(poids, valeur)`, l'indice dans la liste est l'indice de l'objet. Une décision (et donc un témoin) est la liste des indices des objets pris (ceux tels que xᵢ = 1). L'absence de témoin est `None`.
- Ce que vérifie notre fonction de validation, dans quel ordre : (1) pas de doublon dans les indices, (2) tous les indices sont dans [0, n−1], (3) poids total ≤ K, (4) valeur totale ≥ V.
- Comment notre tentative liste les candidats (xⱼ = 0 et wⱼ + Σ wᵢxᵢ ≤ K) et s'arrête : on part du sac vide. À chaque étape, on teste d'abord valeur ≥ V (succès : on renvoie le sac après l'avoir validé). Sinon on liste les objets non utilisés qui tiennent encore. Si la liste est vide, on renvoie `None`. Sinon on tire un objet avec `choisir` et on l'ajoute. Une nouvelle tentative repart du sac vide.

### Premier contrôle

| Instance | Graine | Tentatives | Succès | Taux |
|---|---|---|---|---|
| `cours_3` | 101 | 300 | 188 | 0.627 |
| `cours_3` | 202 | 300 | 206 | 0.687 |
| `cours_3` | 303 | 300 | 208 | 0.693 |
| **Total** | | 900 | 602 | 0.669 |

Écart entre notre prédiction et notre mesure, et explication :

Prédiction 2/3 ≈ 0,667, mesure 602/900 ≈ 0,669 : l'écart est d'environ 0,002. L'écart-type attendu sur 900 tentatives est √(p(1−p)/900) ≈ 0,016, donc la mesure est parfaitement compatible avec la prédiction. Les taux par graine varient plus (écart-type ≈ 0,027 pour 300 tentatives), ce qui explique 0,627 pour la graine 101. (Une première version avec `rng.choice` donnait 595/900 ≈ 0,661 ; le passage à un seul `rng.random()` par choix, demandé par le sujet, change la suite de nombres tirée, donc les valeurs par graine.)

Notre solveur à budget sur `cours_3` et sur `impossible_3` (budget utilisé, réponse obtenue, témoin éventuel) :

- `impossible_3` (V = 11), budget 300, graine 101 : réponse `INCONNU`, pas de témoin.
- `cours_3` (V = 10) : … (à compléter après avoir lancé `solveur_budget(cours_3, 6, 10, 300, 101)`)

**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**

L'absence de réussite après plusieurs tentatives ne constitue pas une preuve suffisante de l'impossibilité de trouver une solution. En effet, les résultats dépendent d'un tirage aléatoire : le solveur n'explore qu'un échantillon des sacs possibles et peut avoir manqué une solution. Il ne faut donc jamais conclure « NON » sur la seule base de tentatives infructueuses.

Ce qu'on peut conclure : si une tentative réussit, la réponse `OUI` est certaine, car le témoin est vérifié par le validateur. Ce qu'on ne peut pas conclure : l'inexistence d'une solution. Sur `impossible_3`, aucune solution n'existe (le meilleur sac vaut 10 < 11), mais le solveur ne peut pas le prouver, il répond seulement `INCONNU`.

---

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

Instance : K = 10, V = 25, un objet (poids 9, valeur 19) et cinq objets (poids 2, valeur 5).

- Premier choix du glouton par valeur : l'objet (9, 19), de valeur maximale ; conséquence sur le remplissage : il reste une capacité de 1, plus aucun objet ne tient, la valeur finale est 19 < 25. Échec systématique (0 %).
- Premier choix du glouton par densité : un objet (2, 5), de densité 2,5 contre 19/9 ≈ 2,11 ; conséquence sur le remplissage : on prend successivement cinq petits objets, poids 10 et valeur 25. Succès systématique (100 %).

### Question 4 — notre tirage pondéré

Sans scores : `choisir` tire u dans [0, 1[ avec `rng.random()` et renvoie le candidat d'indice `int(u × nombre de candidats)`. Glouton (T = 0) : on garde les candidats de score maximal et on tire uniformément parmi eux avec le même u. Softmax (T > 0) : m = score maximal parmi les candidats, aᵢ = exp((qᵢ − m)/T), Pᵢ = aᵢ / Σ aⱼ ; on parcourt les candidats en cumulant les Pᵢ et on renvoie le premier dont le cumul dépasse strictement u. Si les arrondis empêchent tout dépassement, on renvoie le dernier candidat (`return` placé après la boucle). Un seul appel à `rng.random()` par choix.

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet | Densité qᵢ | aᵢ | Pᵢ | Cumul |
|---|---|---|---|---|
| A | 7/4 = 1,75 | 1 | 0,5350 | 0,5350 |
| B | 5/3 ≈ 1,667 | exp(−0,833) ≈ 0,4346 | 0,2325 | 0,7675 |
| C | 5/3 ≈ 1,667 | ≈ 0,4346 | 0,2325 | 1,0000 |

Somme des probabilités : 1 · Objet tiré pour u = 0,60 : **B** (0,5350 ≤ 0,60 < 0,7675).

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (100 000 tirages, graine 101, T = 0,10, densités brutes) :

| Objet | Probabilité attendue | Fréquence observée |
|---|---|---|
| A | 0,5350 | 0,5323 |
| B | 0,2325 | 0,2349 |
| C | 0,2325 | 0,2329 |

Mesures sur `qualite_6` (graines 101, 202, 303 ; 300 tentatives par graine ; pour les gloutons, la normalisation min-max ne change pas l'ordre des scores donc pas le résultat) :

| Politique | Succès / tentatives | Taux |
|---|---|---|
| Uniforme | ≈ 755 / 900 (taux par graine : 0,840 ; 0,850 ; 0,827) | ≈ 0,839 |
| Glouton par valeur | 0 / 900 | 0,000 |
| Glouton par densité | 900 / 900 | 1,000 |

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

Oui. Le glouton par valeur tombe dans le piège de l'objet (9, 19), alors que le glouton par densité remplit le sac avec cinq objets (2, 5). L'uniforme échoue seulement si le premier tirage est le gros objet (probabilité 1/6), car dès qu'un petit objet est pris le gros ne tient plus (2 + 9 > 10) : taux théorique 5/6 ≈ 0,833, mesuré ≈ 0,839. La valeur est donc un mauvais critère ici car elle ignore le poids consommé ; la densité mesure la valeur par unité de capacité, qui est justement la ressource limitée.

*Bug repéré par la vérification de la question 6 :* une première version de `choisir` renvoyait B avec une fréquence de 0 et C avec ≈ 0,47 (au lieu de 0,2325), et la question 5 donnait C pour u = 0,60. Cause : le `return candidats[-1]` était indenté à l'intérieur de la boucle. Corrigé en le plaçant après la boucle ; les fréquences observées collent ensuite aux probabilités.

---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

- Si le tirage favorise presque toujours le plus grand score : c'est le glouton par densité. A (densité 1,75) est toujours pris en premier ; il reste une capacité de 2, plus rien ne tient (tous les autres pèsent 3). Valeur 7 < 10, échec. Taux attendu ≈ 0 %.
- Si les dix objets sont presque équiprobables : c'est l'uniforme. Le premier tirage tombe sur un des 7 objets (3, 1) avec probabilité 7/10 : il est alors impossible d'atteindre 10 (au mieux 1 + 5 = 6). Pour réussir, il faut tirer B ou C en premier (2/10) puis l'autre au deuxième tirage parmi 8 candidats admissibles (1/8). Taux attendu ≈ 2/10 × 1/8 = 2,5 %.
- Le meilleur réglage devrait être un compromis : une température assez basse pour favoriser B et C (bonnes densités) sans toujours tomber sur A.

*(Ces prédictions sont à confirmer par la mesure.)*

### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---|---|
| Uniforme | 20/900 | 0.0222 |
| Glouton par densité (T = 0) | 0/900 | 0.0000 |
| T = 0,05 | 341/900 | 0.3789 |
| T = 0,15 | 503/900 | 0.5589 |
| T = 0,30 | 390/900 | 0.4333 |
| T = 0,70 | 121/900 | 0.1344 |
| T = 2 | 42/900 | 0.0467 |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](resultats/courbe_temperature.png)

**Meilleur réglage essayé :** T = 0.15, avec 503/900 = 0.5589

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

- Premier tirage : il faut evite A et les plus petits objets. Avec les scores normalisés, A vaut 1, B et C valent environ 0.94,les petits objets valent 0. À T = 0,15, P(A) ≈ 0,42, P(B) = P(C) ≈ 0,29, et les petits objets ne pèsent presque rien (≈ 0,4 % au total). Si on tire A, c'est l'échec (il reste 2 de capacité). À T = 0,05, A écrase tout (P(B ou C) ≈ 0,38) : le premier tirage échoue trop souvent.
- Deuxième tirage : après B (ou C), il reste 3 de capacité. A ne tient plus, restent l'autre objet (B ou C) et les 7 petits objets. À T = 0,15, P(bon objet) ≈ 0,99. À T = 0,7 ou 2, les 8 candidats deviennent presque équiprobables, donc cette probabilité s'effondre vers 1/8, et le premier tirage tombe souvent sur un petit objet, ce qui rend la réussite impossible.
- Le taux est donc à peu près P(B ou C au 1er tirage) × P(bon objet au 2e tirage). Un T bas fait gagner sur le deuxième facteur mais perd sur le premier (A trop favorisé). Un T haut fait l'inverse. D'où la cloche avec un pic vers 0,15.

meilleur réglage essayé » veut dire parmi les 5 températures testées. Le vrai optimum est quelque part entre 0,05 et 0,3, mais on ne l'a pas affiné.
---

## 4. Approfondissement (facultatif)

Non traité.

---

## 5. Lien avec l'IA

…

---

## 6. Conclusion

…

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| RAKOTO ANTOINE Njara Tinasoa | Claude (Anthropic), Claude Sonnet 5.5 | Comprendre le sujet, planifier (roadmap), concevoir l'architecture, coder, déboguer, aide à la rédaction du README | `src/sac.py`, `src/qualites.py`, `experiences/exp_controle.py`, `experiences/exp_qualite6.py`, questions 1 à 6, README |

### Principales invites (prompts)

1. « basant sur le fichier que je t'ai donné, explique moi ce que je dois faire » (avec l'énoncé en PDF)
2. « crée une roadmap étape par étape pour finir le projet en 3h »
3. « ya pas une genre d'architecture de fichier ? »
4. « c'est bon ? » / « c'est bon maintenant ? » avec collage de la sortie du terminal pour vérification
5. Collage de ma fonction `choisir` pour trouver pourquoi B n'était jamais tiré
6. « voici mon Readme.md, aide moi a le remplir »

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| Partie 1 (`valider`, `tentative`, `solveur_budget`) | Code proposé, vérifié par exécution (taux ≈ 2/3, INCONNU sur `impossible_3`) | `choisir` remplacé par la version à un seul `rng.random()` | … |
| Partie 2 (`qualites`, `normaliser`, softmax) | Fonctions `qualites` et `normaliser` | `choisir` : erreur d'indentation corrigée après vérification (voir ci-dessous) | … |
| README | Structure des sections proposée | Contenu relu et à ajuster avec mes propres mots | … |

### Comment nous avons vérifié

Calculs à la main (question 1, question 5, prédiction 2/3 et 5/6), comparaison avec les mesures, et vérification du tirage pondéré sur une liste fixe (100 000 tirages). Cette vérification a révélé un bug : B jamais tiré. Une première hypothèse de l'IA (le `cumul = 0.0` mal placé) était fausse ; la vraie cause était le `return candidats[-1]` indenté dans la boucle `for`, trouvé en relisant le code collé. Une erreur de colonnes (tentatives/succès inversées) dans le tableau du premier contrôle a aussi été corrigée.

---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| RAKOTO ANTOINE Njara Tinasoa | Travail en solo : l'ensemble du projet (code, expériences, CSV, courbe, README) |

---

## 9. Autres aides

Documentation Python (`random`, `math`, `matplotlib`) : … (à compléter si tu as consulté d'autres sources ou personnes).

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| RAKOTO ANTOINE Njara Tinasoa | … |