# Leave-one-country-out — test de transport géographique Background–Monthly

**Run :** [49725489963](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49725489963)  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Date :** 16 décembre 2026  
**Statut :** success  
**Artefact :** `psychobusiness-leave-one-country-out-wave81`, ID 16966286287.

## 1. Correction méthodologique préalable

Le premier rapport de ce workflow avait nommé `country_only_baseline` une moyenne pondérée calculée sur les dix pays d'entraînement. Cette dénomination était erronée. Elle a été corrigée en « moyenne pondérée de l'échantillon d'entraînement ».

Le protocole a ensuite été renforcé. Le résultat ci-dessous provient de la version qui compare :
1. une moyenne pondérée calculée dans les dix pays d'entraînement ;
2. un modèle démographique seul ;
3. un modèle démographie + variables Psychobusiness.

Aucun indicateur du pays laissé de côté n'est fourni au modèle. Les variables démographiques sont le sexe, la taille du ménage, l'éducation, l'âge et le quintile de revenu. Les variables candidates Psychobusiness sont six items Background d'attitudes/perceptions et deux indicateurs de connaissance objective/« ne sait pas ».

## 2. Design et échantillon

Pour chaque pays, le modèle est entraîné sur les dix autres pays et testé sur le pays entièrement exclu. L'opération est répétée sur les onze pays de la vague 81. Le fichier analytique contient 19 272 cas complets. Le test mesure un transport géographique entre pays d'une même enquête et d'une même vague ; il ne constitue pas une réplication indépendante ni une validation temporelle.

Les six issues sont les approximations MAM des anticipations de prix, prix immobiliers et revenus, et les mesures ERPS de dispersion des distributions correspondantes.

## 3. Résultats groupés sur les onze pays laissés de côté

| Issue | R² démographie seule | R² démographie + Psychobusiness | Gain de R² | MAE démographie → complet |
|---|---:|---:|---:|---:|
| Anticipation des prix (MAM) | 0,0071 | 0,0356 | +0,0284 | 3,2618 → 3,2073 |
| Incertitude prix (ERPS) | 0,0374 | 0,0590 | +0,0215 | 0,1394 → 0,1387 |
| Anticipation immobilière (MAM) | −0,0220 | −0,0241 | −0,0021 | 3,5693 → 3,5771 |
| Incertitude immobilière (ERPS) | 0,0253 | 0,0424 | +0,0170 | 0,1487 → 0,1479 |
| Anticipation revenus (MAM) | −0,0007 | −0,0010 | −0,0003 | 3,6210 → 3,6316 |
| Incertitude revenus (ERPS) | 0,0305 | 0,0471 | +0,0166 | 0,1487 → 0,1478 |

Le modèle complet améliore le (R^2) sur quatre issues sur six : anticipation des prix, incertitude prix, incertitude immobilière et incertitude revenus. Il ne l'améliore pas pour les anticipations immobilières et de revenus. La MAE s'améliore également sur quatre issues, mais se dégrade légèrement sur les deux anticipations MAM non améliorées.

## 4. Hétérogénéité pays

Le gain démographie + Psychobusiness versus démographie seule est généralement positif pour les issues liées aux prix et aux mesures ERPS, mais il varie selon le pays. Les gains peuvent être nuls ou négatifs pour certaines issues et certains pays, notamment les mesures de revenu MAM et certaines issues immobilières.

Le rapport complet conserve les métriques par pays. Il ne fournit pas d'intervalles de confiance pour les différences de performance ; les gains ponctuels ne doivent donc pas être présentés comme statistiquement établis.

## 5. Interprétation autorisée

Ce test fournit un élément plus exigeant que la comparaison à une moyenne globale : les variables candidates Psychobusiness ajoutent une information prédictive au-delà d'un modèle démographique dans quatre des six issues, lorsque le modèle est transporté vers un pays qui n'a pas participé à son entraînement.

Le résultat soutient la pertinence empirique de certaines variables Background pour prévoir des anticipations Monthly dans le cadre CES. Il ne valide pas toutes les dimensions de Psychobusiness, ni les mesures WPIV (U_{it}) et (D_{gt}), ni un indice global. Il ne démontre pas la causalité et ne garantit pas la performance dans d'autres vagues, d'autres enquêtes ou en Afrique de l'Ouest.

## 6. Limites

- La vague 81 est commune à tous les pays ; la validation est géographique mais non indépendante de la source.
- Les benchmarks sont démographiques, mais pas encore un ensemble complet de modèles macroéconomiques ou de confiance existants.
- Les pondérations WGT sont utilisées en WLS, sans calcul complet de variance tenant compte du plan de sondage.
- Les MAM utilisent des milieux de classes ; les ERPS sont des mesures ordinales.
- Les intervalles d'incertitude des différences de performance et une calibration complète restent à produire.
- Le score de connaissance reste une combinaison exploratoire d'items, non une échelle psychométrique validée.

## 7. Décision

Le test LOCO fournit un signal prédictif de transportabilité pour quatre issues sur six, au-delà des caractéristiques démographiques. Il constitue une preuve prometteuse mais limitée de la valeur ajoutée de certaines variables Psychobusiness. La prochaine étape est de répéter l'évaluation sur plusieurs vagues, de renforcer les benchmarks et d'ajouter une quantification de l'incertitude des gains.
