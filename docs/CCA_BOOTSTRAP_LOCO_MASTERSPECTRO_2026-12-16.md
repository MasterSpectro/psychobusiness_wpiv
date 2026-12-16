# CCA — synthèse des réexécutions MasterSpectro sur les vagues 73, 76 et 81

**Date :** 16 décembre 2026  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Workflows :** CCA country-stratified bootstrap run 49726847573 ; LOCO CCA run 49726853035 ; export full loadings run 49726847606.  
**Statut :** les jobs wave 73, 76 et 81 sont tous terminés avec succès.

## 1. Bootstrap des corrélations canoniques hors échantillon

Le split est 70/30, stratifié par pays et répondants. Les échantillons d'entraînement et de test sont rééchantillonnés à l'intérieur des pays. Chaque vague comporte 199 réplications bootstrap ; aucune réplication n'a échoué.

### WGT pondéré

| Vague | N complet | C1 test | IC95 % C1 | C2 test | IC95 % C2 | C3 test | IC95 % C3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 73 | 19 364 | 0,292 | [0,208 ; 0,359] | 0,234 | [0,148 ; 0,282] | 0,053 | [−0,005 ; 0,095] |
| 76 | 19 422 | 0,238 | [0,192 ; 0,275] | 0,148 | [0,098 ; 0,173] | 0,045 | [−0,002 ; 0,078] |
| 81 | 19 272 | 0,264 | [0,210 ; 0,293] | 0,177 | [0,138 ; 0,203] | 0,031 | [−0,024 ; 0,072] |

Les deux premières composantes ont des intervalles bootstrap entièrement positifs dans les trois vagues. La troisième composante est faible et son intervalle pondéré inclut zéro dans les trois vagues.

### Non pondéré

| Vague | C1 test | IC95 % C1 | C2 test | IC95 % C2 | C3 test | IC95 % C3 |
|---|---:|---:|---:|---:|---:|---:|
| 73 | 0,282 | [0,236 ; 0,311] | 0,213 | [0,162 ; 0,235] | 0,065 | [0,014 ; 0,079] |
| 76 | 0,237 | [0,197 ; 0,262] | 0,165 | [0,125 ; 0,181] | 0,056 | [0,015 ; 0,080] |
| 81 | 0,291 | [0,250 ; 0,313] | 0,191 | [0,153 ; 0,206] | 0,056 | [0,005 ; 0,077] |

Les résultats non pondérés confirment les deux premières composantes. La troisième devient positive dans les intervalles non pondérés, mais reste de faible amplitude et n'est pas retenue comme pont principal, car sa robustesse dépend de la pondération et de la stabilité des composantes.

## 2. LOCO CCA — transport des directions entre pays

Pour chaque pays, le modèle est entraîné sur les dix autres pays. Le ridge et la mise à l'échelle sont déterminés dans les pays d'entraînement. Le bloc test est centré dans le pays exclu à partir de ses propres moyennes marginales. Les p-values proviennent de 499 permutations des scores canoniques Monthly ; Holm est appliqué aux trois composantes dans chaque pays.

### Résultats WGT pondérés

| Vague | Composante | Corrélation médiane | Étendue pays | Pays positifs | Holm p<0,05 | Holm p<0,01 |
|---|---:|---:|---:|---:|---:|---:|
| 73 | 1 | 0,228 | [0,148 ; 0,286] | 11/11 | 11/11 | 11/11 |
| 73 | 2 | 0,184 | [0,040 ; 0,271] | 11/11 | 10/11 | 10/11 |
| 73 | 3 | 0,067 | [−0,025 ; 0,143] | 10/11 | 6/11 | 4/11 |
| 76 | 1 | 0,231 | [0,183 ; 0,320] | 11/11 | 11/11 | 11/11 |
| 76 | 2 | 0,178 | [0,020 ; 0,303] | 11/11 | 10/11 | 8/11 |
| 76 | 3 | 0,055 | [−0,003 ; 0,157] | 10/11 | 5/11 | 4/11 |
| 81 | 1 | 0,244 | [0,152 ; 0,336] | 11/11 | 11/11 | 10/11 |
| 81 | 2 | 0,179 | [0,080 ; 0,303] | 11/11 | 11/11 | 10/11 |
| 81 | 3 | 0,033 | [−0,003 ; 0,076] | 10/11 | 3/11 | 1/11 |

Les deux premières composantes sont positives dans les onze pays à chacune des trois vagues. Après correction de Holm, elles sont significatives dans 10 à 11 pays sur 11 selon la composante et la vague. La troisième composante est nettement plus faible et beaucoup moins souvent significative.

Les résultats non pondérés conservent le même profil général : deux premières composantes positives dans les onze pays, troisième composante faible et moins stable.

## 3. Interprétation

La convergence des bootstraps et des tests LOCO sur les vagues 73, 76 et 81 fournit une preuve robuste, au sein de la CES, de deux relations canoniques entre caractéristiques Background et distributions probabilistes Monthly. Les directions statistiques sont reproductibles dans des échantillons de test et transportables entre pays selon la procédure retenue.

Il ne s'agit pas de facteurs psychologiques latents validés. Les composantes canoniques sont des combinaisons statistiques de variables hétérogènes. La procédure LOCO centre le bloc test à l'aide de ses propres moyennes marginales ; elle teste donc le transport d'associations intra-pays et non une prévision individuelle prospective sans calibration. Le bootstrap ne rééchantillonne pas les pays et ne constitue pas une validation externe indépendante.

## 4. Décision

- Retenir deux ponts CCA comme structures statistiques interblocs reproductibles dans la CES.
- Ne pas interpréter la troisième composante comme un pont stable.
- Conserver séparément les variables et les domaines théoriques ; ne pas créer un indice Psychobusiness global à partir des composantes.
- Prévoir une réplication sur une enquête indépendante et une validation de mesure avant toute généralisation.
