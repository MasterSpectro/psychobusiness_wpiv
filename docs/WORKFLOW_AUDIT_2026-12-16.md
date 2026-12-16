# Audit de continuité des workflows MasterSpectro — 16 décembre 2026

## Périmètre

Audit des workflows déjà lancés sur le dépôt privé `MasterSpectro/psychobusiness_wpiv`. Les résultats ci-dessous décrivent l'état CI et les artifacts disponibles ; ils ne constituent pas une nouvelle analyse statistique des données sous-jacentes. Aucun workflow confirmatoire WPIV/CES n'a été réécrit dans le cadre de cet audit.

## Workflows terminés avec succès

| Axe | Run | Branche | Job(s) | Artifact(s) |
|---|---:|---|---|---|
| Audit WPIV reproductible | 49740519240 | `automation/wpiv-reproducible-pipeline` | `audit-and-describe` | 16975531751 |
| Sensibilités reviewer et pont externe NY Fed SCE | 49740851175 | `research/psychobusiness-science-book-v1` | `pending-reviewer-sensitivities`, `nyfed-sce-external-validation` | 16974873512, 16972456538 |
| Leave-one-country-out CCA | 49740902582 | `research/psychobusiness-science-book-v1` | vagues 73, 76, 81 | 16971224462, 16972014426, 16971982797 |
| Bootstrap CCA | 49740909488 | `research/psychobusiness-science-book-v1` | vagues 73, 76, 81 | 16972348545, 16972436631, 16972372329 |
| Holdout temporel | 49741050072 | `research/psychobusiness-science-book-v1` | `temporal-holdout` | 16971853276 |
| Leave-one-country-out | 49741401654 | `research/psychobusiness-science-book-v1` | `leave-one-country-out` | 16972461869 |
| PPM sensibilité et holdout V1.1 | 49744160050 | `research/ppm-survey-weights-prototype` | suite complète | 16973553992 |
| PPM reproduction V1.1 | 49744284767 | `research/ppm-survey-weights-prototype` | suite complète | 16973802818 |
| PPM grille/holdout V1.1, reprise complète | 49764178491 | `research/ppm-survey-weights-prototype` | suite, baseline, grille et holdout | 16982848205 |
| PPM poids répliqués V1.2 | 49745545137 | `research/ppm-survey-weights-prototype` | `replicate-weight-tests` | tests ciblés |
| PPM contract CI | 49745552000 | `research/ppm-survey-weights-prototype` | `contract-tests` | — |
| PPM incertitude psychométrique V1.3 | 49764206278 | `research/ppm-survey-weights-prototype` | tests, régression moteur, benchmark | 16982511640 |
| PPM covariance temporelle conjointe V1.4 | 49765063130 | `research/ppm-survey-weights-prototype` | tests, régression moteur, benchmark | 16983375465 |
| PPM hypothèses alternatives V1.5 | 49771478989 | `research/ppm-alternative-hypotheses-v1` | tests V1.5, régression moteur, benchmark 30 graines | 16985332613 |
| Psychobusiness contract CI (PR V1.5) | 49771478966 | `research/ppm-alternative-hypotheses-v1` | validation schémas, smoke tests, moteur PPM et Monte-Carlo | — |

Les artifacts WPIV, reviewer, CCA et temporal indiqués ci-dessus ont une expiration annoncée au 23 décembre 2026 ou au 15 janvier 2027 selon le run. Les artifacts PPM V1.1 expirent en janvier 2027 ; les artifacts PPM V1.3 et V1.4 expirent le 16 mars 2027. Il faut télécharger et archiver localement les livrables nécessaires avant leur expiration.

## Détails de provenance sélectionnés

- WPIV : artifact `16975531751`, SHA-256 `b0fa8632c0dffc2872eddf36b33b3b241df26a67b3c203ec271e83c7ce164d91`.
- Sensibilités reviewer : artifact `16974873512`, SHA-256 `217389edb277460126afb14df999d89e03b9e9f04d951c4ab8c149f12c0c3708`.
- NY Fed SCE bridge : artifact `16972456538`, SHA-256 `4c639e77320ab4852f5c1703804444bfa80022cdf3396fc942cb7c82b05f1e41`.
- Temporal holdout : artifact `16971853276`, SHA-256 `a5b6849e149813fa392bff58f6c3045708a84761874e5b69780efca4f4e413b8`.
- Leave-one-country-out : artifact `16972461869`, SHA-256 `0fd6d6c73b5c26dd3906693a9f539f4900e3a9a0370318ca3f3beab1fc1ae7e3`.
- PPM V1.3 : artifact `16982511640`, SHA-256 `ca8eb823fa96a1025e76ac239b0d5b272694863e77a448b82ee8bbe87196d08f`.
- PPM V1.4 : artifact `16983375465`, SHA-256 `8a06edc022fe13b1bb3fb0d00de0a7f2ce7accc526d8605af860d50f364438df`.
- PPM V1.5 : artifact final `16985332613`, SHA-256 `2852032d5ba608c78b5294ae1d1ff4cbb7c7beb9d7808ed3e2b264978d9a3856`.
- PPM sensibilité/holdout V1.1 : artifact `16982848205`, SHA-256 `646e685fb8852bb90d79afc4ab60b99f9e918833667394fbf5af6302ca1fe6e7`.

## PR et gouvernance

La PR #3 (`ci: schedule weekly integrity checks for the full research branch`) demeure ouverte et en brouillon. Elle n'est pas fusionnée. La PR #5 (`PPM V1.5 — alternative hypotheses and falsification benchmark`) est également ouverte et en brouillon, non fusionnée ; elle porte la nouvelle extension de recherche, le protocole du pilote empirique Togo et le registre des sources candidates. Son workflow V1.5 et le workflow de contrats ont réussi sur le commit contenant le code et les tests ; les commits ultérieurs n'ont modifié que la documentation et les registres. Aucun merge automatique n'a été effectué.

Les résultats CCA, bootstrap, temporal holdout, WPIV et NY Fed SCE restent attachés à leurs branches et protocoles respectifs. Leur réussite CI confirme l'exécution des contrôles automatisés, pas une validation universelle, causale ou indépendante de Psychobusiness.

## Suite du travail

1. Archiver les artifacts avant expiration et conserver leurs SHA-256.
2. Lire et interpréter les rapports agrégés, pas seulement les statuts CI.
3. Vérifier les sources, le plan d'enquête, les pondérations et les versions des questionnaires avant toute nouvelle inférence.
4. Poursuivre la validation indépendante et la rédaction du livre sans fusionner automatiquement les branches ni modifier les analyses confirmatoires.
