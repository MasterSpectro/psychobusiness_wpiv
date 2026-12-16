# Chapitre 6 — Anticipations probabilistes : moyenne, dispersion et incertitude subjective

*Version de travail — lot 6 du livre. Les références et les choix de calcul devront être adaptés à chaque questionnaire et vérifiés lors de l'audit final.*

## 6.1. Pourquoi une prévision ponctuelle ne suffit pas toujours

Lorsqu'une personne est interrogée sur l'inflation future, elle peut donner une valeur unique, choisir une catégorie ou répartir des probabilités entre plusieurs résultats possibles. Ces formats ne contiennent pas la même quantité d'information.

Une prévision ponctuelle, telle que « 4 % », renseigne sur une valeur centrale déclarée. Elle ne permet pas de savoir si le répondant considère 3,5 % et 4,5 % comme presque aussi plausibles, ou s'il juge possibles des résultats allant de 0 % à 12 %. Deux répondants ayant la même prévision ponctuelle peuvent donc présenter des distributions subjectives très différentes.

Les anticipations probabilistes permettent d'observer une partie de cette distribution. Elles offrent une manière directe d'étudier les croyances sur les résultats futurs, plutôt que de les inférer uniquement à partir des choix réalisés (Manski, 2004 ; Dominitz & Manski, 1997). Leur qualité dépend toutefois de la compréhension du questionnaire et de la capacité du répondant à exprimer des probabilités.

## 6.2. Définir l'événement et l'horizon

Une distribution subjective n'a de sens que si son objet est précisément défini. Une question doit préciser :
- la grandeur concernée ;
- l'unité et la période de référence ;
- l'horizon de prévision ;
- la population ou l'objet auquel elle se rapporte ;
- les bornes et catégories de réponse ;
- le traitement des événements extrêmes et des réponses manquantes.

« Quelle sera l'inflation ? » est trop vague. Une formulation plus opérationnelle précise l'indice, le territoire, la période de douze mois et l'unité en pourcentage. Si le répondant reçoit une information de référence, cette information doit être documentée.

Le questionnaire doit éviter les catégories qui se chevauchent ou laissent des intervalles non couverts. Les bornes ouvertes, telles que « moins de 0 % » ou « 10 % et plus », doivent être traitées explicitement dans les calculs.

## 6.3. Formats de collecte probabiliste

Plusieurs formats peuvent être utilisés.

**Répartition entre intervalles.** Le répondant répartit 100 points de probabilité entre plusieurs intervalles. Le format est intuitif, mais la somme à 100 peut être difficile à respecter et la largeur des intervalles influence la réponse.

**Probabilités cumulées.** Le répondant indique la probabilité que le résultat soit inférieur à plusieurs seuils. Cette approche permet de reconstruire une fonction de répartition approximative, sous réserve de cohérence monotone.

**Événements binaires.** Le répondant indique la probabilité qu'un événement se produise, par exemple que l'inflation dépasse un seuil. Cette mesure est simple, mais ne décrit qu'une partie de la distribution.

**Plages subjectives.** Le répondant indique un intervalle dans lequel il pense que le résultat se situera avec une probabilité donnée. Il faut distinguer une plage centrale, une plage de confiance déclarée et un intervalle simplement jugé plausible.

Le choix dépend du niveau de compréhension des répondants, de la longueur du questionnaire et de l'usage analytique. Un format plus riche peut produire davantage d'information, mais aussi davantage d'erreurs de réponse.

## 6.4. Reconstruire une distribution à partir de probabilités par intervalles

Supposons que le répondant attribue des probabilités p_k à K intervalles disjoints couvrant l'ensemble des résultats possibles. Les probabilités doivent satisfaire :

`p_k >= 0` et `sum(p_k) = 1`.

Si l'intervalle k est représenté par un point x_k, une moyenne approximative peut être calculée :

`mu = sum(p_k * x_k)`

Une variance approximative peut ensuite être calculée :

`sigma2 = sum(p_k * (x_k - mu)^2)`

Cette approximation suppose que chaque intervalle peut être représenté par un point. Elle peut être sensible au choix de ce point, notamment lorsque les intervalles sont larges ou ouverts. Pour les classes extrêmes, il faut documenter les hypothèses utilisées pour attribuer une valeur représentative.

Lorsque les réponses sont des probabilités cumulées F(c_k), il faut vérifier que la fonction est non décroissante et comprise entre 0 et 1. Les violations peuvent provenir d'une erreur de saisie, d'une incompréhension ou d'une incohérence de réponse. Les corrections éventuelles doivent être explicites et faire l'objet d'une analyse de sensibilité.

## 6.5. Moyenne, médiane, variance et quantiles

La moyenne subjective résume le centre arithmétique d'une distribution. La médiane subjective correspond au point qui partage la masse de probabilité en deux. Les quantiles décrivent d'autres positions de la distribution.

La variance et l'écart-type décrivent la dispersion autour de la moyenne. Ils sont sensibles aux valeurs extrêmes et à la représentation des classes ouvertes. Les quantiles peuvent être plus robustes pour certaines distributions asymétriques, mais leur précision dépend du format de collecte.

Une moyenne subjective identique peut coexister avec une dispersion très différente. Inversement, deux distributions peuvent avoir le même écart-type et des formes distinctes. Il est donc utile de rapporter plusieurs caractéristiques lorsque le questionnaire le permet.

L'asymétrie peut renseigner sur la concentration de la masse de probabilité vers les valeurs basses ou élevées. Son estimation est cependant sensible à la taille du nombre d'intervalles, aux classes extrêmes et aux réponses atypiques. Elle ne doit pas être calculée comme si les probabilités par classes constituaient une distribution continue parfaitement observée.

## 6.6. Entropie : dispersion informationnelle et choix du codage

Pour une distribution discrète de probabilités p_k, l'entropie de Shannon est :

`H = -sum(p_k * log(p_k))`

Elle est maximale lorsque la probabilité est répartie uniformément entre les catégories et minimale lorsqu'une seule catégorie reçoit toute la masse.

L'entropie dépend du nombre et de la définition des catégories, conformément à la formulation informationnelle de Shannon (1948). Modifier les intervalles peut modifier sa valeur, même si les croyances sous-jacentes sont proches. Comparer des entropies entre questionnaires ou pays exige donc une partition harmonisée ou une transformation justifiée.

L'entropie n'est pas la variance. Une distribution peut présenter une variance élevée avec une forme très concentrée sur quelques valeurs éloignées, ou une entropie élevée avec une répartition plus uniforme dans un ensemble de catégories. Les deux mesures répondent à des questions différentes.

Elle ne doit pas non plus être interprétée automatiquement comme un niveau de confusion psychologique. Une distribution diffuse peut refléter une incertitude rationnelle face à un environnement instable. Une distribution concentrée peut être très confiante mais mal calibrée.

## 6.7. Incertitude individuelle et désaccord collectif

L'incertitude individuelle est une propriété de la distribution subjective d'un répondant. Le désaccord collectif est une propriété de la dispersion des anticipations entre répondants.

Ces deux quantités doivent être calculées séparément. La variance des moyennes subjectives entre individus mesure le désaccord sur le centre des distributions. La moyenne des variances individuelles mesure la dispersion moyenne à l'intérieur des distributions de chaque répondant.

Une décomposition descriptive peut distinguer :
- la dispersion entre les moyennes subjectives individuelles ;
- la dispersion au sein des distributions subjectives individuelles ;
- la dispersion de la distribution agrégée, qui combine ces deux sources.

La distribution agrégée ne doit pas être confondue avec l'incertitude d'un répondant représentatif. Elle mélange les anticipations de personnes différentes et dépend de la composition du groupe.

La distinction est centrale pour WPIV : l'incertitude individuelle et le désaccord collectif sont des objets analytiques différents. Une hypothèse portant sur l'un ne peut être considérée comme testée par une mesure de l'autre.

## 6.8. Calibration et qualité des anticipations

Une distribution subjective peut être évaluée lorsque le résultat futur devient observable. La calibration demande si les probabilités annoncées correspondent, sur un ensemble de prévisions comparables, aux fréquences observées.

Si des événements auxquels les répondants attribuent 70 % de probabilité se produisent environ 70 % du temps dans un ensemble suffisamment large de prévisions comparables, cela constitue un indice de calibration. Une seule prévision ne suffit pas à évaluer cette propriété.

Les scores propres, tels que le score de Brier pour des événements binaires ou le score logarithmique pour des distributions probabilistes, permettent d'évaluer la qualité des prévisions (Gneiting & Raftery, 2007) tout en pénalisant les probabilités excessivement confiantes et incorrectes. Le choix du score dépend du format de la réponse et de la cible.

La calibration et la précision sont distinctes. Une prévision peut être bien calibrée mais peu informative si elle attribue toujours des probabilités proches de la fréquence moyenne. Une prévision peut être très informative dans certaines périodes et mal calibrée dans d'autres. Les deux aspects doivent être étudiés.

L'évaluation doit respecter l'information disponible au moment de la prévision. Les chocs inattendus ne rendent pas automatiquement irrationnelle une anticipation qui était raisonnable ex ante.

## 6.9. Agrégation des distributions

La moyenne des distributions individuelles peut être construite en agrégeant les probabilités par catégories, avec des poids appropriés. Elle décrit alors une distribution collective des croyances, mais pas nécessairement la distribution subjective d'un individu moyen.

La pondération doit tenir compte du plan d'enquête et de la population cible. Si les répondants ont des probabilités de sélection différentes, une moyenne non pondérée peut représenter la composition de l'échantillon plutôt que celle de la population.

La distribution agrégée peut être utilisée pour étudier la diversité des croyances, mais elle ne doit pas être interprétée comme une prévision collective unique sans préciser la règle d'agrégation. La moyenne des probabilités, la médiane des anticipations ponctuelles et la moyenne des quantiles ne produisent pas nécessairement la même information.

Les statistiques collectives doivent également être accompagnées de leur incertitude d'échantillonnage. Les poids répliqués peuvent aider à propager cette incertitude, à condition de respecter les facteurs et le plan officiel.

## 6.10. Erreurs de réponse et difficultés cognitives

Les probabilités sont difficiles à exprimer pour une partie des répondants. Certaines personnes peuvent confondre pourcentage de chance et fréquence, utiliser les valeurs extrêmes pour exprimer une préférence plutôt qu'une croyance, ou répartir les probabilités de manière incohérente.

Les réponses doivent être examinées à l'aide de contrôles de cohérence, d'entretiens cognitifs et de tests pilotes. Les consignes, les exemples et les interfaces de réponse peuvent améliorer la compréhension, mais ils peuvent aussi introduire des effets d'ancrage ou de cadrage.

Les réponses manquantes, les valeurs impossibles, les probabilités qui ne totalisent pas 100 et les intervalles incohérents doivent être conservés dans les diagnostics. Les corrections automatiques ne doivent pas masquer le taux d'erreur initial.

## 6.11. Application au programme PPM

Le moteur PPM compare des modèles emboîtés :
- M0 : variables économiques, démographiques et institutionnelles ;
- M1 : ajout de mesures psychologiques individuelles agrégées ;
- M2 : ajout de caractéristiques distributionnelles ;
- M3 : ajout de retards, changements et interactions.

Cette architecture n'est pertinente que si les mesures psychologiques sont définies et disponibles à chaque origine de prévision. Une variable de dispersion ne peut être ajoutée que si sa construction est justifiée, sa précision évaluée et sa date de disponibilité respectée.

Les indicateurs de moyenne, dispersion et asymétrie ne doivent pas être considérés comme interchangeables. Leurs erreurs de mesure peuvent être corrélées, et leur incertitude doit être propagée dans les comparaisons prédictives. Les extensions PPM V1.3 et V1.4 fournissent un prototype logiciel pour cette propagation à partir de matrices de covariance fournies ; elles ne valident pas les mesures elles-mêmes.

Le critère de succès n'est pas que M3 améliore toujours M0. Le modèle enrichi doit apporter une information prévisionnelle incrémentale sur des données indépendantes, avec une calibration adéquate et une incertitude rapportée. L'absence de gain constitue un résultat scientifique à conserver.

## 6.12. Conclusion

Les anticipations probabilistes donnent accès à une partie de la distribution subjective des futurs possibles. Elles permettent de distinguer le centre, la dispersion et la forme des croyances, mais leur qualité dépend du questionnaire, de la compréhension des répondants et de la méthode d'agrégation.

Psychobusiness doit utiliser ces mesures avec prudence : incertitude individuelle, désaccord collectif, entropie et variance ne sont pas des synonymes. Leur distinction rend les hypothèses plus précises et les modèles plus interprétables.

## Références bibliographiques — métadonnées vérifiées

- Dominitz, J., & Manski, C. F. (1997). Using expectations data to study subjective income expectations. *Journal of the American Statistical Association, 92*(439), 855–867. https://doi.org/10.1080/01621459.1997.10474041
- Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. *Journal of the American Statistical Association, 102*(477), 359–378. https://doi.org/10.1198/016214506000001437
- Manski, C. F. (2004). Measuring expectations. *Econometrica, 72*(5), 1329–1376. https://doi.org/10.1111/j.1468-0262.2004.00537.x
- Shannon, C. E. (1948). A mathematical theory of communication. *The Bell System Technical Journal, 27*(3), 379–423. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x

Les métadonnées bibliographiques ont été contrôlées sur les pages éditeurs ou notices reconnues. Les textes intégraux n'ont pas tous été examinés ; les références ne valent pas revue systématique.
