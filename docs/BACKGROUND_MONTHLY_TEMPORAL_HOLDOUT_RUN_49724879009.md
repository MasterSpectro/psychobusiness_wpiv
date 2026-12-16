# Background–Monthly — holdout temporel strict des vagues 73 à 81

**Run :** [49724879009](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49724879009)  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Statut :** success  
**Artefact :** `psychobusiness-temporal-holdout-wave73-to-81`, ID 16965312765.

## 1. Design

Le modèle est entraîné uniquement sur la vague 73 et testé sur la vague 81. Le modèle de référence comprend des indicatrices pays ; le modèle enrichi ajoute les variables Background catégorielles préspécifiées. Les six issues portent sur les anticipations probabilistes de prix, prix immobiliers et revenus :
- MAM : approximation du changement attendu par milieux de classes ;
- ERPS : mesure ordinale de dispersion de la distribution.

L'échantillon contient 19 364 observations complètes à l'entraînement et 19 272 au test. Les deux vagues partagent 8 377 répondants ; 10 895 répondants de la vague 81 n'étaient pas présents dans la vague 73. Les onze pays sont présents dans les deux vagues.

## 2. Résultats sur tout le test

| Issue | R² pondéré pays seul | R² pondéré Background + pays | Gain de R² |
|---|---:|---:|---:|
| Anticipation des prix (MAM) | 0,0049 | 0,0415 | +0,0366 |
| Incertitude prix (ERPS) | 0,0113 | 0,0467 | +0,0354 |
| Anticipation immobilière (MAM) | 0,0481 | 0,0508 | +0,0027 |
| Incertitude immobilière (ERPS) | 0,0106 | 0,0346 | +0,0241 |
| Anticipation revenus (MAM) | 0,0197 | 0,0237 | +0,0040 |
| Incertitude revenus (ERPS) | 0,0135 | 0,0430 | +0,0295 |

Le modèle enrichi réduit aussi la MAE et la RMSE sur cinq des six issues ; l'anticipation de revenus MAM a une MAE plus élevée malgré un très faible gain de R².

## 3. Résultats parmi les nouveaux répondants

Le sous-échantillon de 10 895 répondants absents de la vague 73 constitue le test le plus exigeant du rapport :

| Issue | R² pondéré pays seul | R² pondéré Background + pays | Gain de R² |
|---|---:|---:|---:|
| Anticipation des prix (MAM) | −0,0090 | 0,0318 | +0,0409 |
| Incertitude prix (ERPS) | −0,0165 | 0,0307 | +0,0472 |
| Anticipation immobilière (MAM) | 0,0366 | 0,0403 | +0,0037 |
| Incertitude immobilière (ERPS) | −0,0101 | 0,0177 | +0,0278 |
| Anticipation revenus (MAM) | 0,0191 | 0,0192 | +0,0001 |
| Incertitude revenus (ERPS) | −0,0019 | 0,0326 | +0,0346 |

L'amélioration est substantielle pour les distributions de prix et d'incertitude, mais quasi nulle pour l'anticipation de revenus MAM. Le modèle n'améliore donc pas toutes les dimensions de façon égale.

## 4. Interprétation

Ce résultat soutient l'idée que certaines caractéristiques Background contiennent une information utile pour prévoir des distributions d'anticipations Monthly dans une vague ultérieure, y compris chez des répondants non observés à l'entraînement.

Il s'agit d'une validation temporelle interne au même programme CES, pas d'une validation externe indépendante. Les variables Background sont des caractéristiques de répondants ; les modèles ne démontrent pas que ces caractéristiques causent les anticipations. Le test ne valide pas directement les mesures WPIV (U_{it}) et (D_{gt}), car les issues, prédicteurs et modèles sont différents.

## 5. Limites

- Le benchmark pays seul est utile mais ne remplace pas une comparaison avec des modèles macroéconomiques et démographiques plus compétitifs.
- Les MAM utilisent des milieux de classes et sont des approximations.
- Les ERPS sont des mesures ordinales de dispersion, distinctes de l'entropie de Shannon.
- Les modèles sont pondérés avec WGT, mais ne fournissent pas une variance complète fondée sur le plan d'enquête.
- Le rapport ne fournit pas d'intervalle de confiance sur les différences de performance.
- Les vagues 73 et 81 appartiennent à la même enquête ; une partie des répondants est commune.

## 6. Décision

Le test fournit un signal prédictif temporel prometteur pour certaines issues Background–Monthly, surtout l'anticipation et l'incertitude des prix, ainsi que l'incertitude des revenus. Il ne justifie pas de généraliser la performance à toutes les variables ni de revendiquer une prévision macroéconomique validée.

La prochaine étape est une validation rolling-origin, une comparaison à des benchmarks plus forts et un test de transport géographique renforcé par un modèle démographique de référence.
