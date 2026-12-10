# Psychobusiness — stabilité temporelle des associations canoniques Background–Monthly

**Workflow matriciel :** [GitHub Actions run 48595219004](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219004)  
**Vagues :** 73, 76, 81  
**Méthode :** CCA régularisée, centrage intra-pays, trois partitions 70/30, réglage ridge interne, test réservé et 499 permutations intra-pays par partition.  
**Statut :** deux associations interblocs reproduites sur les trois vagues ; stabilité du sous-espace confirmée, mais pas invariance d'un facteur latent.

## 1. Échantillons liés

| Vague | Monthly brut | Cas complets liés | Pays |
|---|---:|---:|---:|
| 73 | 20 068 | 19 364 | 11 |
| 76 | 20 111 | 19 422 | 11 |
| 81 | 20 035 | 19 272 | 11 |

Pour chaque vague, les cas complets associent dix variables catégorielles Background et six caractéristiques probabilistes Monthly (MAM et ERPS pour prix, prix immobiliers et revenus). Les mêmes répondants peuvent être présents dans plusieurs vagues ; les réplications temporelles ne sont donc pas des échantillons indépendants.

## 2. Corrélations canoniques hors échantillon

Médianes sur trois partitions respondent-level stratifiées par pays :

| Vague | CCA 1 pondérée | CCA 2 pondérée | CCA 3 pondérée | CCA 1 non pondérée | CCA 2 non pondérée |
|---|---:|---:|---:|---:|---:|
| 73 | 0,273 | 0,179 | 0,060 | 0,259 | 0,192 |
| 76 | 0,236 | 0,150 | 0,055 | 0,235 | 0,155 |
| 81 | 0,258 | 0,175 | 0,028 | 0,282 | 0,185 |

Pour les deux premières composantes, les trois partitions de chaque vague donnent p ≤ 0,002 après permutations intra-pays et p ajustée de Holm ≤ 0,006. La troisième composante est faible et moins robuste, surtout en pondération CES à la vague 81 ; elle n'est pas retenue comme dimension commune.

La proximité entre estimations pondérées et non pondérées renforce la sensibilité du résultat au choix de pondération, sans constituer une inférence complète tenant compte du plan d'échantillonnage.

## 3. Stabilité des profils de structure

Les corrélations de structure test sont moyennées sur les trois partitions de chaque vague. Les axes sont orientés pour rendre positive la plus forte corrélation de structure du bloc Monthly. Les signes restent conventionnels ; les comparaisons de sous-espaces utilisent les valeurs absolues.

### 3.1 Congruence axe par axe

| Paire de vagues | Background axe 1 | Background axe 2 | Monthly axe 1 | Monthly axe 2 |
|---|---:|---:|---:|---:|
| 73–76 | 0,791 | 0,915 | 0,865 | 0,799 |
| 73–81 | 0,973 | 0,952 | 0,998 | 0,997 |
| 76–81 | 0,793 | 0,924 | 0,891 | 0,807 |

La vague 73 et la vague 81 présentent des profils individuels d'axes très proches. La vague 76 présente davantage de redistribution entre les contributions des anticipations MAM et ERPS ; les axes restent néanmoins associés au même sous-espace de deux dimensions.

### 3.2 Congruence des sous-espaces à deux dimensions

Cosinus principaux entre les sous-espaces des deux premières composantes :

| Paire de vagues | Background | Monthly probabiliste |
|---|---|---|
| 73–76 | 0,975 ; 0,937 | 0,999 ; 0,976 |
| 73–81 | 0,973 ; 0,952 | 0,999 ; 0,998 |
| 76–81 | 0,969 ; 0,943 | 0,999 ; 0,964 |

Les deux sous-espaces restent très proches entre vagues, même lorsque les axes individuels se redistribuent. C'est un argument plus solide de stabilité temporelle que la simple comparaison du numéro d'une composante.

## 4. Interprétation des deux ponts statistiques

### Pont A — réponses de connaissance et incertitude anticipative

Les profils de structure les plus stables mobilisent les réponses correctes/incorrectes aux items b5030, b5040 et b5020 dans Background, et les trois ERPS dans Monthly. Les MAM de prix et de prix immobiliers apportent un contraste supplémentaire.

Cette relation relie donc un **profil de réponses aux questions de connaissance objective** à la dispersion des anticipations probabilistes. Elle ne valide pas une échelle de littératie financière : la cohérence interne des quatre items objectifs reste faible (KR-20 = 0,462).

### Pont B — attitudes sociales et divergence des anticipations

Le deuxième profil mobilise régulièrement :
- b4150, modalité 7 ;
- b4100, modalité 0 ;
- b4020, modalité 1 ;
- plusieurs réponses de connaissance objective et auto-évaluée.

Dans Monthly, il relie surtout les anticipations de prix et de prix immobiliers à l'anticipation de revenu, qui évolue en sens opposé dans la structure canonique. Les ERPS ont une contribution complémentaire.

Ce pont est un contraste statistique entre domaines d'anticipation, associé à des attitudes sociales et de planification. Il ne constitue pas une échelle psychologique homogène.

La signification précise de chaque modalité de b4020 doit être vérifiée dans le dictionnaire officiel avant une interprétation substantielle plus fine.

## 5. Décision

Les résultats apportent trois éléments :
1. deux associations canoniques modestes mais hors échantillon ;
2. reproduction de ces associations sur trois vagues ;
3. stabilité élevée du sous-espace à deux dimensions, malgré une redistribution partielle des axes individuels.

**Décision :** retenir provisoirement deux ponts statistiques interblocs, pas deux facteurs psychologiques validés. L'architecture de Psychobusiness doit rester modulaire : un bloc de connaissances/réponses, un bloc d'attitudes sociales et de planification, un bloc d'anticipations probabilistes, reliés par des associations qui doivent encore être interprétées et testées dans des modèles théoriques distincts.

## 6. Limites et prochaines portes

- Les vagues partagent une partie de leurs répondants ; la stabilité temporelle n'est pas une réplication externe indépendante.
- Les trois partitions d'une vague se recouvrent partiellement ; elles mesurent la sensibilité à la partition, pas trois réplications indépendantes.
- La CCA optimise les associations entre blocs et n'est pas un modèle de mesure réflexif.
- Les permutations intra-pays ne remplacent pas une variance d'échantillonnage complète du plan CES.
- Les résultats ne démontrent ni causalité, ni invariance psychométrique, ni validité d'un score individuel.

Étapes encore nécessaires :
1. validation leave-one-country-out des directions canoniques ;
2. bootstrap répondant/pays et stabilité des structures ;
3. vérification des modalités officielles avant nomination des ponts ;
4. confrontation aux régressions interblocs et aux modèles prédictifs déjà validés ;
5. validation discriminante avec le bloc de confiance institutionnelle.

Aucun indice global, typologie de ménage ou facteur psychologique général n'est autorisé à ce stade.
