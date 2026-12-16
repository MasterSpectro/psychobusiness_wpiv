# CCA leave-one-country-out — vague 81

**Run :** [49726853035](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49726853035)  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Statut du job wave 81 :** success  
**Artefact :** `psychobusiness-loco-cca-wave-81`, ID 16966396726.

## 1. Design

La CCA régularisée est entraînée sur dix pays et testée sur le pays entièrement exclu. La pénalité ridge et la mise à l'échelle sont déterminées uniquement dans les dix pays d'entraînement. Le bloc test est centré dans le pays laissé de côté à partir de ses propres moyennes marginales afin de cibler le transport des associations intra-pays.

Les tests de permutation utilisent 499 permutations des scores canoniques Monthly dans le pays test. La correction de Holm est appliquée aux trois composantes dans chaque pays.

Échantillon : 19 272 cas complets, onze pays, 10 variables Background catégorielles et six caractéristiques probabilistes Monthly.

## 2. Résultats pondérés WGT

| Composante | Corrélation médiane test | Étendue entre pays | Pays positifs | Pays Holm p<0,05 | Pays Holm p<0,01 |
|---|---:|---:|---:|---:|---:|
| 1 | 0,2445 | [0,1524 ; 0,3363] | 11/11 | 11/11 | 10/11 |
| 2 | 0,1791 | [0,0803 ; 0,3029] | 11/11 | 11/11 | 10/11 |
| 3 | 0,0330 | [−0,0029 ; 0,0757] | 10/11 | 3/11 | 1/11 |

## 3. Résultats non pondérés

| Composante | Corrélation médiane test | Étendue entre pays | Pays positifs | Pays Holm p<0,05 | Pays Holm p<0,01 |
|---|---:|---:|---:|---:|---:|
| 1 | 0,2380 | [0,2067 ; 0,3581] | 11/11 | 11/11 | 11/11 |
| 2 | 0,1707 | [0,0990 ; 0,2532] | 11/11 | 11/11 | 11/11 |
| 3 | 0,0355 | [−0,0022 ; 0,1049] | 10/11 | 5/11 | 4/11 |

Les deux premières directions se transportent donc de façon cohérente entre les onze pays dans cette procédure. La troisième composante est faible et non retenue.

## 4. Interprétation

Ce test soutient la stabilité géographique de deux ponts statistiques entre caractéristiques Background et distributions probabilistes Monthly. Les deux premières corrélations sont positives dans les onze pays et restent significatives après correction de Holm.

Il s'agit d'une preuve de transport des directions d'association, pas d'une validation d'un construit latent psychologique. Le centrage du bloc test utilise les moyennes marginales du pays exclu ; cette procédure n'est pas une prévision individuelle prospective sans calibration locale. Les pays appartiennent à la même enquête et à la même vague. Les résultats ne démontrent aucune causalité.

## 5. Limites

- Le bootstrap pays-stratifié ne rééchantillonne pas les pays.
- Les composantes canoniques peuvent subir des rotations dans des sous-espaces proches ; l'alignement par permutation et signe ne résout pas entièrement les rotations continues.
- La troisième composante est instable et ne doit pas être interprétée comme un pont robuste.
- La validation est interne à la CES, pas externe à la source.
- Les variables de connaissance ne forment pas une échelle unidimensionnelle validée.

## 6. Décision

Les deux premières composantes CCA présentent une stabilité géographique convaincante dans cette analyse leave-one-country-out. Ce résultat renforce l'existence de relations inter-blocs reproductibles au sein de la CES. Il ne permet pas de fusionner les variables en un facteur global ni de revendiquer une théorie psychologique universelle.
