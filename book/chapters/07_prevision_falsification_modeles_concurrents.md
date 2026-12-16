# Chapitre 7 — Prévoir, comparer et réfuter : les mathématiques de la prédiction

*Version de travail — lot 7 du livre. Ce chapitre décrit un protocole de recherche prédictive. Il ne présente pas la Psychobusiness comme une discipline empiriquement validée.*

## 7.1. Prédire n'est pas expliquer

Une prédiction répond à une question opérationnelle : à partir des informations disponibles à une date donnée, quelle valeur ou quel événement sera observé ensuite ? Une explication causale pose une question différente : que se serait-il passé si une variable avait été modifiée, toutes choses pertinentes étant prises en compte ?

Un indicateur psychologique peut améliorer une prévision sans être la cause du résultat. Il peut simplement résumer une information déjà contenue dans l'environnement économique, dans la composition de la population ou dans une variable omise. Inversement, une variable peut avoir un effet causal intéressant tout en apportant peu de précision prévisionnelle.

La Psychobusiness doit donc séparer trois niveaux :
1. **Description** : décrire les distributions, les écarts, les trajectoires et les différences entre groupes.
2. **Prédiction** : déterminer si les indicateurs psychologiques améliorent, hors échantillon, la prévision d'une cible définie.
3. **Causalité** : identifier un effet causal à l'aide d'un dessin de recherche adapté, d'hypothèses d'identification et d'analyses de sensibilité.

Le passage d'un niveau au suivant n'est jamais automatique.

## 7.2. La cible doit être définie avant le modèle

Toute étude prévisionnelle doit préciser :
- la variable cible et sa définition opérationnelle ;
- la population et l'unité d'analyse ;
- l'horizon de prévision ;
- la date à laquelle la prévision est produite ;
- les informations réellement disponibles à cette date ;
- la fonction de perte ou le score utilisé pour juger la prévision.

Une cible telle que « le comportement économique futur » est trop vague. Il faut choisir une variable observable : probabilité d'épargne au cours des douze prochains mois, niveau de consommation déclaré, intention d'investissement, défaut de paiement, ou autre événement précisément daté. Chaque cible appelle une méthode et une métrique différentes.

Une prévision ne doit jamais utiliser une information publiée après sa date de production. Les variables retardées, les transformations, les imputations, les normalisations et la sélection des variables doivent être construites exclusivement à partir de la fenêtre d'entraînement.

## 7.3. Les modèles de référence sont des adversaires, pas des formalités

Un modèle psychologique ne doit pas être comparé uniquement à d'autres modèles psychologiques. Il doit être confronté à des références adaptées :
- persistance : dernière valeur observée ;
- moyenne historique ou prévision saisonnière, si elle est pertinente ;
- tendance simple ;
- modèle macroéconomique ou institutionnel sans indicateur psychologique ;
- modèle statistique classique adapté à la cible.

Le modèle macroéconomique de référence est noté M0. Les indicateurs psychologiques sont ajoutés progressivement : niveau moyen (M1), caractéristiques distributionnelles (M2), puis dynamiques, interactions ou trajectoires (M3). Cette construction emboîtée permet d'évaluer l'information incrémentale, mais ne garantit pas qu'un modèle plus riche soit meilleur.

La littérature montre que des modèles complexes peuvent ne pas battre la prévision naïve sur des séries peu prévisibles. Beck, Dovern et Vogl (2025) soulignent l'importance d'inclure cette référence dans l'évaluation. La persistance n'est toutefois pas toujours la meilleure référence : le choix dépend de la cible, de son horizon et de son processus générateur.

## 7.4. Hypothèses prédictives concurrentes

Plusieurs mécanismes peuvent être envisagés. Ils doivent être considérés comme des hypothèses concurrentes et non comme les manifestations nécessaires d'une théorie déjà établie.

**H1 — niveau moyen.** La moyenne des anticipations individuelles contient une information sur la valeur future de la cible. Cette hypothèse peut être testée par régression linéaire, modèle dynamique ou modèle multiniveau selon les données.

**H2 — dispersion.** La dispersion des anticipations apporte une information supplémentaire au-delà de leur moyenne. Il faut vérifier que cette dispersion ne reflète pas seulement l'erreur de mesure ou un changement de composition de l'échantillon.

**H3 — seuil et asymétrie.** La relation peut être différente dans les valeurs élevées et faibles. Une régression à seuil ou une fonction spline peut être utilisée, mais le seuil doit être fixé à l'avance ou sélectionné uniquement dans les données d'entraînement.

**H4 — interaction contextuelle.** Un indicateur psychologique peut être plus informatif dans un contexte économique particulier. L'interaction doit être préspécifiée et évaluée sur des périodes ou groupes qui n'ont pas servi à la sélectionner.

**H5 — rupture de régime.** La relation entre anticipations et résultats peut changer après un choc, une réforme, une crise ou une modification institutionnelle. Les modèles à changement de régime sont intéressants, mais une rupture détectée rétrospectivement n'est pas nécessairement prévisible en temps réel.

**H6 — inertie des états.** Les anticipations retardées peuvent conserver une information prédictive au-delà de leur niveau courant. Il faut les comparer à la persistance de la cible elle-même.

**H7 — hétérogénéité.** Une moyenne collective peut masquer des relations différentes entre individus, groupes sociaux, régions ou pays. Les modèles multiniveaux et la décomposition within/between peuvent distinguer ces sources, à condition de disposer d'un échantillon et d'un plan d'enquête adaptés.

**H8 — distribution plutôt que moyenne.** Les anticipations peuvent mieux prévoir certains quantiles, la probabilité d'un événement extrême ou une distribution future que la seule moyenne. La régression quantile et les prévisions probabilistes sont alors plus pertinentes.

**H9 — polarisation.** Deux populations peuvent avoir la même moyenne et la même variance mais des distributions différentes. Une éventuelle polarisation ou multimodalité doit être mesurée sur les microdonnées ; elle ne peut être déduite de la seule variance.

Ces hypothèses n'ont pas le même statut. Certaines peuvent être testées avec des agrégats, d'autres nécessitent les microdonnées et plusieurs vagues. Les méthodes doivent suivre la structure des données, et non l'inverse.

## 7.5. Validation temporelle et séparation des informations

Une validation aléatoire classique peut être trompeuse lorsque les observations sont ordonnées dans le temps. Pour une tâche de prévision, les données doivent être divisées chronologiquement.

Dans une validation à origine glissante (*rolling origin*), le modèle est ajusté sur une fenêtre initiale, puis prédit la période suivante. La fenêtre d'entraînement est ensuite étendue ou déplacée. Les modèles concurrents doivent être évalués sur les mêmes origines et les mêmes observations.

Un test final chronologique doit rester intact jusqu'à la fin du développement. Les paramètres, seuils, variables, poids d'ensemble et transformations ne doivent pas être choisis à partir de ce test. Lorsque la transportabilité entre pays ou régions est revendiquée, une validation géographique ou par groupe doit compléter la validation temporelle.

Il faut également conserver les dates de publication des données. Une statistique disponible aujourd'hui peut ne pas l'avoir été à la date de prévision simulée. La disponibilité temporelle fait partie du protocole, pas d'un simple détail administratif.

## 7.6. Mesurer la qualité des prévisions

Pour une cible continue, la MAE mesure l'erreur absolue moyenne et la RMSE pénalise davantage les grandes erreurs. Le choix doit être effectué avant l'analyse et correspondre à l'usage de la prévision.

Pour une cible binaire, le score de Brier et la log-loss évaluent les probabilités prédites. Une bonne discrimination ne suffit pas : les probabilités doivent également être calibrées. Si un modèle annonce 70 % de probabilité sur un grand nombre d'événements comparables, environ 70 % de ces événements devraient se produire.

Pour une distribution prédictive, le CRPS et d'autres scores propres permettent de juger la qualité de la distribution annoncée. Il faut aussi examiner la couverture et la largeur des intervalles prédictifs. Kleen (2024) montre que les classements par scores peuvent être sensibles à l'erreur de mesure et que le CRPS présente une moindre sensibilité à certaines erreurs grossières que le score logarithmique. Patton (2020) souligne que le classement des modèles peut dépendre de la fonction de perte lorsque les modèles sont mal spécifiés, estimés avec erreur ou fondés sur des ensembles d'information non emboîtés.

La métrique principale doit donc être choisie avant de voir les résultats. Les métriques secondaires complètent le diagnostic, elles ne servent pas à sélectionner après coup celle qui rend le modèle gagnant.

## 7.7. Incertitude des mesures et incertitude des prévisions

Une enquête ne mesure pas directement un construit psychologique sans erreur. Les réponses dépendent de la formulation, de l'échelle, de la compréhension, du contexte et du plan d'échantillonnage. Une prévision calculée à partir d'un agrégat estimé hérite de cette incertitude.

Il faut distinguer :
- l'incertitude d'échantillonnage ;
- l'erreur de mesure des indicateurs ;
- l'incertitude des paramètres du modèle ;
- l'incertitude liée à la forme du modèle ;
- l'incertitude propre à la réalisation future.

La propagation Monte-Carlo de matrices de covariance peut explorer l'effet d'une incertitude de mesure spécifiée. Elle ne remplace pas une variance d'enquête correctement calculée. Pour un plan complexe, les strates, unités primaires, poids répliqués, facteurs de réplication et corrections pertinentes doivent être pris en compte.

Les scores probabilistes doivent eux-mêmes être évalués avec prudence : une distribution prédictive peut sembler meilleure parce que la cible observée est une mesure bruitée de la grandeur véritable. La qualité de la mesure de la cible doit être documentée.

## 7.8. Ce que le premier banc V1.5 permet de conclure — et ce qu'il ne permet pas

Le dépôt contient un banc synthétique qui oppose plusieurs candidats : modèle macro M0, niveau moyen, dispersion, seuil, interaction, rupture de régime, état retardé et combinaison. Il comprend un DGP nul et compare les modèles sur des origines glissantes communes.

Dans les simulations déclarées, les modèles spécialisés retrouvent le mécanisme qui a été injecté : le modèle moyen dans le DGP moyen, le seuil dans le DGP à seuil, l'interaction dans le DGP d'interaction, le modèle de régime après rupture et le retard dans le DGP d'inertie. Sous le DGP nul, les modèles plus complexes ne gagnent pas systématiquement ; le modèle combiné peut même dégrader la MAE.

Ce résultat est utile parce qu'il vérifie la capacité du banc logiciel à distinguer des structures artificiellement créées. Il ne prouve pas que ces structures existent dans les populations réelles. Les simulations sont conçues par le développeur et ne constituent pas une validation indépendante. Les fréquences de gains entre graines ne sont ni des p-values ni des probabilités que les hypothèses soient vraies.

Le banc a également révélé un problème d'identification : avant l'apparition d'un régime post-rupture, le modèle de rupture ne peut pas estimer son effet. Le protocole utilise alors un repli explicite sur M0 et compte ces prévisions. Ce comportement doit être rapporté, car une hypothèse non identifiable au moment de la prévision ne peut pas être présentée comme un avantage opérationnel.

## 7.9. Quand une hypothèse doit-elle être abandonnée ?

Une hypothèse doit être rejetée ou déclarée non soutenue lorsque :
- son avantage disparaît face à M0 ou à la persistance ;
- le gain n'apparaît que sur l'échantillon d'entraînement ;
- il dépend d'une seule période, d'un seul pays ou d'un seul sous-groupe ;
- il disparaît après prise en compte de l'incertitude de mesure ;
- il dépend d'un seuil ou d'un réglage choisi après observation du test ;
- sa performance est mal calibrée ou trop instable pour l'usage visé ;
- une réplication indépendante ne retrouve pas le résultat.

Une hypothèse peut aussi être remplacée par une hypothèse concurrente, mais cette révision doit être documentée. Le nouveau modèle doit recevoir un nouveau protocole et un nouveau test indépendant. Il ne faut pas modifier rétroactivement la définition de l'hypothèse pour faire correspondre les résultats aux attentes.

L'absence de gain n'est pas un échec de la recherche. Elle peut montrer que l'information psychologique n'ajoute rien à une prévision économique déjà suffisamment informative, que la mesure est trop bruitée ou que la cible n'est pas prévisible à l'horizon choisi.

## 7.10. Conclusion : une science de la prédiction doit accepter de perdre

La valeur d'un programme de prédiction ne se mesure pas au nombre de modèles qu'il produit, mais à sa capacité à écarter les modèles inutiles et à identifier les contextes dans lesquels une information supplémentaire améliore réellement la prévision.

La Psychobusiness ne gagnera pas en crédibilité en promettant que les variables psychologiques prédisent toujours les comportements économiques. Elle gagnera en crédibilité si elle indique précisément quand elles prédisent, quand elles ne prédisent pas, à quel horizon, pour quelle population, avec quelle incertitude et face à quelles références.

Le critère scientifique central est donc simple : chaque hypothèse doit pouvoir échouer, et l'échec doit pouvoir être publié.

## Références du chapitre

- Beck, N., Dovern, J., & Vogl, S. (2025). Mind the naive forecast! A rigorous evaluation of forecasting models for time series with low predictability. *Applied Intelligence*, 55, Article 395. https://doi.org/10.1007/s10489-025-06268-w
- Kleen, O. (2024). Scaling and measurement error sensitivity of scoring rules for distribution forecasts. *Journal of Applied Econometrics*, 39(5), 833–849. https://doi.org/10.1002/jae.3056
- Marcotte, É., Zantedeschi, V., Drouin, A., & Chapados, N. (2023). Regions of Reliability in the Evaluation of Multivariate Probabilistic Forecasts. *Proceedings of the 40th International Conference on Machine Learning*, PMLR 202, 23958–24004.
- Martin, G. M., Loaiza-Maya, R., Maneesoonthorn, W., Frazier, D. T., & Ramírez-Hassan, A. (2022). Optimal probabilistic forecasts: When do they work? *International Journal of Forecasting*, 38(1), 384–406. https://doi.org/10.1016/j.ijforecast.2021.05.008
- Patton, A. J. (2020). Comparing Possibly Misspecified Forecasts. *Journal of Business & Economic Statistics*, 38(4), 796–809. https://doi.org/10.1080/07350015.2019.1585256
