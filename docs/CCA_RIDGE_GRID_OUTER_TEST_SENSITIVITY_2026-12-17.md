# Sensibilité CCA régularisée — grille complète évaluée sur les tests externes

**Date :** 17 décembre 2026  
**Étude :** CES Background–Monthly, vague 81  
**Workflow :** [#50017701910](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/50017701910), succès.  
**Artefact :** psychobusiness-regularized-cca-wave81, ID 17099226594.  
**Commit du code :** `4892f3abcf18a1dfd78ea1515b6f0eb108c87313`.  
**SHA-256 du JSON agrégé :** `14fd1ad2780266ec7442036f285bf921e71e8944f986424f48fac2b542b718d2`.

## 1. Protocole

- 19 272 répondants complets liés entre Background et Monthly, 11 pays.
- Trois partitions répondants 70/30 stratifiées par pays.
- Centrage within-country et standardisation estimés sur l'échantillon d'apprentissage.
- Sélection de la pénalité ridge par validation interne 80/20, uniquement dans l'échantillon d'apprentissage.
- Grille préspécifiée : (lambda in {0.01, 0.03, 0.1, 0.3, 1, 3}).
- Les six valeurs de (lambda) ont maintenant aussi été évaluées sur le même échantillon externe de chaque partition, à titre de sensibilité. **Aucune pénalité n'a été choisie à partir des scores du test externe** ; la pénalité primaire reste celle sélectionnée par validation interne.
- 499 permutations des scores Monthly au sein des pays pour les tests des composantes du modèle sélectionné.

## 2. Corrélations canoniques externes médianes sur les trois partitions

| Ridge λ | Pondéré C1 | Pondéré C2 | Non pondéré C1 | Non pondéré C2 |
|---:|---:|---:|---:|---:|
| 0,01 | 0,2594 | 0,1764 | 0,2812 | 0,1847 |
| 0,03 | 0,2596 | 0,1770 | 0,2816 | 0,1857 |
| 0,10 | 0,2596 | 0,1770 | 0,2825 | 0,1859 |
| 0,30 | 0,2582 | 0,1760 | 0,2829 | 0,1831 |
| 1,00 | 0,2530 | 0,1752 | 0,2803 | 0,1792 |
| 3,00 | 0,2455 | 0,1736 | 0,2748 | 0,1762 |

Les étendues des trois partitions sont également conservées dans le JSON agrégé du workflow. Pour les deux premières composantes, les médianes externes restent positives sur toute la grille, avec une variation limitée. Les pénalités plus fortes réduisent progressivement la première corrélation, surtout en pondéré. La troisième composante reste faible (médianes d'environ 0,028–0,045 selon le régime et la pénalité) et n'est pas interprétée comme une dimension substantielle.

## 3. Pénalités retenues par validation interne

| Régime | Partition 1 | Partition 2 | Partition 3 |
|---|---:|---:|---:|
| Pondéré WGT | 3,00 | 0,01 | 1,00 |
| Non pondéré | 0,30 | 0,01 | 0,10 |

La sélection varie entre partitions, ce qui confirme qu'il n'existe pas un optimum ridge unique et stable. Toutefois, les deux premières corrélations de test sont relativement robustes sur la grille préspécifiée. Cette analyse ferme le point « scores de test absents pour les pénalités candidates » de la revue de publication ; elle ne ferme pas les sensibilités aux catégories rares, ni les autres contrôles de mesure.

## 4. Interprétation et limites

1. Les deux premières associations inter-blocs sont modestes mais robustes aux six pénalités examinées.
2. La troisième composante demeure faible et n'est pas nommée.
3. Les scores de test de la grille sont des diagnostics de sensibilité sur les mêmes partitions externes ; ils ne sont pas une validation indépendante et ne doivent pas servir à sélectionner (lambda).
4. La CCA mesure une association prédictive entre blocs, pas un facteur psychologique réflexif ni un mécanisme causal.
5. Les partitions sont des répondants tenus à l'écart dans la même vague CES ; elles ne constituent pas une validation externe de population ou de pays.

