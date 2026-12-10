# Psychobusiness — CCA régularisée entre Background et Monthly, vague 81

**Workflow :** [GitHub Actions run 48594747444](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48594747444)  
**Script :** scripts/run_psychobusiness_regularized_cca.py  
**Méthode :** CCA régularisée, centrage intra-pays appris dans l'échantillon d'entraînement, réglage ridge interne, test réservé et permutations intra-pays.  
**Statut :** deux associations canoniques transversales prometteuses ; aucune échelle psychologique commune validée.

## 1. Échantillon et prévention de la confusion entre pays

L'analyse reprend les 19 272 cas complets liés entre les dix variables catégorielles Background et les six caractéristiques probabilistes Monthly de la vague 81, répartis dans onze pays.

Pour chaque réplication :
- séparation répondant-level 70/30, stratifiée par pays ;
- centrage intra-pays des deux blocs à partir des seules observations d'entraînement ;
- standardisation et réglage de la pénalisation ridge uniquement dans l'entraînement ;
- évaluation des corrélations canoniques sur l'échantillon test intact ;
- 499 permutations des scores Monthly à l'intérieur de chaque pays dans le test ;
- correction de Holm sur les trois composantes testées.

Trois graines produisent trois séparations différentes. Les échantillons test se recouvrent partiellement : il s'agit d'une analyse de sensibilité à la partition, pas de trois réplications indépendantes.

## 2. Corrélations canoniques hors échantillon

| Bloc | Composante | Médiane des corrélations test | Étendue entre les trois partitions | p permutation pondérée, Holm |
|---|---:|---:|---:|---|
| WGT | 1 | 0,258 | 0,233–0,259 | p ≤ 0,002 ; p ajustée ≤ 0,006 dans les 3 partitions |
| WGT | 2 | 0,175 | 0,167–0,177 | p ≤ 0,002 ; p ajustée ≤ 0,006 dans les 3 partitions |
| WGT | 3 | 0,028 | 0,020–0,037 | non robuste : p = 0,100 ; 0,132 ; 0,012 |
| Non pondéré | 1 | 0,282 | 0,272–0,290 | p ≤ 0,002 ; p ajustée ≤ 0,006 dans les 3 partitions |
| Non pondéré | 2 | 0,185 | 0,178–0,185 | p ≤ 0,002 ; p ajustée ≤ 0,006 dans les 3 partitions |
| Non pondéré | 3 | 0,039 | 0,035–0,057 | significatif aux permutations, mais corrélation très faible |

La résolution minimale des p-values avec 499 permutations est 1/500 = 0,002 ; les valeurs rapportées p = 0,002 signifient donc p ≤ 0,002 à cette résolution.

**Décision :** retenir provisoirement les deux premières associations canoniques comme relations statistiques interblocs reproductibles dans la vague 81. La troisième composante n'est pas retenue : son amplitude est très faible et son résultat pondéré n'est pas stable entre partitions.

Les corrélations restent modestes. Leur significativité ne doit pas être confondue avec une grande puissance explicative ni avec une validité psychométrique.

## 3. Structure des deux associations — interprétation prudente

Les corrélations de structure ci-dessous sont calculées sur les observations test. L'orientation des axes est harmonisée pour rendre positive la plus forte corrélation de structure du bloc Monthly ; le signe absolu d'un axe canonique reste conventionnel.

### Association 1 — connaissances objectives et incertitude subjective

Les variables Background les plus fortement associées sont les réponses correctes/incorrectes à :
- b5030 ;
- b5040 ;
- b5020.

Du côté Monthly, les trois mesures ERPS (prix, prix immobiliers, revenus) présentent des corrélations de structure élevées et de même sens (environ 0,79 à 0,93 en valeur absolue selon la partition). L'approximation MAM des prix présente une relation de sens opposé ; l'effet sur l'ERPS des revenus reste le signal le plus transversal.

Lecture prudente : les réponses de connaissance objective sont associées à la dispersion des anticipations probabilistes, au-delà des différences de moyennes entre pays. Les réponses correctes s'alignent avec une incertitude ERPS plus faible et une anticipation MAM des prix plus élevée dans cette représentation orientée.

**Limite majeure :** KR-20 = 0,462 pour les quatre items objectifs. Cette association ne valide donc pas une échelle unidimensionnelle de littératie financière. Elle porte sur un profil de réponses observées à des questions de connaissance, avec le comportement de réponse « Don't know » conservé séparément.

### Association 2 — attitudes sociales et divergence des anticipations

Les variables Background les plus récurrentes sont :
- b4150, modalité 7 : accord fort avec l'affirmation selon laquelle les différences de revenus sont trop importantes ;
- b4100, modalité 0 : absence de confiance déclarée ;
- b4020, modalité 1 : modalité de l'horizon de planification ;
- plusieurs modalités des items de connaissance et de connaissance auto-évaluée.

Dans le bloc Monthly, les corrélations de structure associent surtout les anticipations MAM de prix et de prix immobiliers, tandis que l'anticipation MAM de revenu évolue en sens opposé. Les mesures ERPS ont des contributions plus modestes.

Lecture prudente : ce deuxième axe traduit un contraste entre anticipations de prix/logement et anticipation de revenu, associé à un ensemble d'attitudes sociales, de planification et de réponses de connaissance. Il ne correspond pas à une dimension psychologique unitaire.

Aucune interprétation sémantique de b4020=1 n'est donnée ici sans vérification du libellé officiel de cette modalité.

## 4. Ce que la CCA ajoute à la MFA

La MFA équilibrée avait montré que les axes communs Background–Monthly sont faiblement couplés et que la plupart des axes restent dominés par un bloc. La CCA cherche explicitement les combinaisons linéaires qui maximisent l'association entre les deux blocs ; elle révèle donc deux relations prédictives modestes que la MFA ne résume pas dans un axe global dominant.

Les résultats sont cohérents avec une architecture modulaire :
- une première relation entre réponses de connaissance objective et incertitude des anticipations ;
- une seconde relation entre attitudes sociales/planification et divergence entre anticipations de prix, logement et revenu.

Ces deux relations sont des **ponts statistiques interblocs**, pas des facteurs latents réflexifs. Elles ne doivent pas être fusionnées en un indice unique.

## 5. Limites

1. Les trois partitions testées appartiennent à la même vague CES et se recouvrent partiellement.
2. Le test intra-vague ne remplace pas une validation temporelle indépendante ni un test leave-one-country-out de la CCA.
3. Les permutations intra-pays contrôlent la structure nationale, mais ne remplacent pas une inférence complète tenant compte du plan d'échantillonnage CES.
4. Les MAM sont des approximations par milieux de classes ; les ERPS sont des mesures ordinales de dispersion des distributions, pas des traits psychologiques.
5. La CCA produit des combinaisons optimales de variables observées ; elle ne prouve ni un mécanisme causal, ni une mesure latente commune.
6. Aucun score individuel, coordonnée ou prédiction n'est exporté.

## 6. Prochaine validation

La réplication temporelle sur les vagues 73, 76 et 81 est terminée. Les deux premières associations sont présentes sur chaque vague et les sous-espaces de chargements à deux dimensions sont très congruents (rapport [CCA temporelle](psychobusiness_regularized_cca_temporal.md)). Les vagues partagent des répondants ; ce résultat constitue une stabilité temporelle interne au CES, pas une validation externe indépendante.

Le prochain test est la validation leave-one-country-out des directions canoniques sur la vague 81, suivie de la stabilité bootstrap répondant/pays et de la confrontation aux modèles interblocs déjà estimés.

**Décision actuelle :** deux associations interblocs sont reproduites dans trois partitions de la vague 81 ; aucune dimension psychologique commune générale ni aucun indice Psychobusiness n'est validé.
