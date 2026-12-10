# Psychobusiness : structures multidimensionnelles des attitudes et anticipations économiques des ménages — une étude exploratoire sur la Consumer Expectations Survey de la BCE

**Version de travail — 10 décembre 2026**  
**Statut :** manuscrit exploratoire, à ne pas présenter comme une validation psychométrique finale.

## Résumé

Les anticipations économiques des ménages sont souvent étudiées à partir de leurs réponses sur les prix, les revenus, les dépenses ou le logement. Le cadre Psychobusiness propose d'étudier conjointement ces anticipations et les caractéristiques observées qui peuvent leur être associées : connaissances financières, confiance, perceptions distributives, attitudes face au risque, horizon de planification et décisions économiques. Cette étude exploite les microdonnées de la Consumer Expectations Survey (CES) de la Banque centrale européenne pour examiner (i) la structure multivariée de plusieurs blocs de réponses, (ii) leur reproductibilité entre sous-échantillons et vagues, et (iii) leur association avec des anticipations économiques ultérieures.

Les analyses séparées par type de mesure révèlent plusieurs structures descriptives reproductibles. L'ACM du module Background est stable en split-half, tandis que les blocs qualitatifs Monthly et de confiance institutionnelle présentent une forte stabilité descriptive temporelle. Les caractéristiques Background sont associées à différentes dimensions des anticipations : le bloc confiance/inégalité contribue davantage à l'anticipation des prix, tandis que les connaissances financières sont davantage associées à l'incertitude subjective ERPS. Ces relations se reproduisent sur plusieurs vagues et présentent des directions ajustées similaires dans les onze pays, avec des amplitudes hétérogènes. Un test temporel strict entraîné sur la vague 73 et évalué sur la vague 81 conserve un pouvoir explicatif positif chez les répondants non observés dans la vague d'entraînement, mais le gain par rapport au modèle pays seul varie fortement selon l'issue.

Les résultats soutiennent une proposition limitée : les anticipations économiques déclarées sont associées à plusieurs caractéristiques psychologiques et cognitives observées, et certaines structures sont reproductibles dans les blocs CES étudiés. Ils ne valident ni une échelle psychologique générale, ni une typologie universelle, ni un indice Psychobusiness global, ni une relation causale. La recherche doit être prolongée par des modèles latents ordinaux, des tests formels d'invariance et des validations externes.

**Mots-clés :** anticipations économiques ; perceptions ; confiance ; connaissances financières ; incertitude subjective ; analyse des correspondances multiples ; données de panel ; Psychobusiness ; Consumer Expectations Survey.

## 1. Introduction

Les décisions économiques des ménages ne reposent pas uniquement sur les informations macroéconomiques disponibles. Elles s'inscrivent aussi dans des perceptions de la situation financière, des anticipations subjectives, des niveaux de confiance, des connaissances et des représentations de l'environnement économique. Une approche empirique de Psychobusiness consiste à étudier ces dimensions ensemble, sans supposer à l'avance qu'elles constituent une seule échelle ou un nombre déterminé de profils psychologiques.

La question centrale est la suivante : les réponses d'anticipation économique des ménages présentent-elles des structures multivariées reproductibles, et ces anticipations sont-elles associées à des caractéristiques observées du rapport des répondants à l'économie ?

Trois précautions guident l'étude. Premièrement, les variables observées ne sont pas assimilées automatiquement à des construits latents. Deuxièmement, les blocs Background, Monthly et Quarterly sont analysés séparément avant toute intégration, compte tenu de leurs échelles, périodes de référence, univers de réponse et pondérations différents. Troisièmement, les associations et performances prédictives ne sont pas interprétées comme des effets causaux.

## 2. Données et préparation

### 2.1 Source et modules

La CES de la BCE comprend des réponses répétées sur les anticipations de prix, revenus, dépenses, logement et situation économique, ainsi que des modules Background et Quarterly. Le module Background contient notamment des items sur l'horizon de planification, le risque, la confiance interpersonnelle, l'inégalité perçue, les décisions financières et les connaissances financières. Le module Monthly contient des mesures qualitatives, ouvertes et probabilistes des anticipations.

Les analyses mobilisent les onze pays de la diffusion 2026 lorsque les variables et vagues sont disponibles. Les poids sont spécifiques aux modules ; les poids Monthly ne sont pas interchangeables avec ceux des modules Quarterly ou Topical.

### 2.2 Contrôles d'intégrité et de liaison

Le fichier Background courant audité contient 169 785 identifiants distincts non vides. Les 158 347 identifiants observés dans les fichiers Monthly 2022–2026 sont retrouvés dans Background, avec cohérence du pays. L'unité d'observation des analyses répétées est l'individu-vague ; la présence d'un même répondant dans plusieurs vagues est conservée comme structure de panel et non traitée comme une duplication erronée.

Un écart persistant existe entre le CSV Background courant (169 785 répondants) et le tableau de dénombrement de l'archive de métadonnées (157 951). Cet écart est reproduit lors du rapprochement avec la diffusion BCE en ligne. Les analyses utilisent donc le périmètre du CSV effectivement audité et signalent cette discordance documentaire.

### 2.3 Construction des caractéristiques

Les modalités spéciales et les non-réponses sont conservées distinctement. Les items de connaissances financières sont corrigés selon les clés officielles, mais le nombre de bonnes réponses est traité comme un prédicteur descriptif, non comme une échelle validée. Les réponses « Don't know » sont suivies séparément.

Pour les vecteurs probabilistes, les règles de validité (valeurs dans [0,100], somme égale à 100 et règles spécifiques à la mesure) sont appliquées avant le calcul des caractéristiques. Les mesures ERPS décrivent l'incertitude ordinale des distributions. Les changements attendus MAM reposent sur les milieux des classes et restent des approximations, non des moments calculés par l'ajustement continu officiel de la BCE.

## 3. Méthodes

### 3.1 Analyse multivariée par bloc

Les analyses ne regroupent pas mécaniquement toutes les colonnes CES dans une seule ACP. Les blocs nominaux sont étudiés par ACM ; les réponses ordinales par sensibilités fondées sur les rangs ; les vecteurs probabilistes par caractéristiques de distribution et ACP ; les mesures de confiance par matrices de corrélations de rangs et analyse en composantes principales. Les profils de contributions sont comparés entre moitiés stratifiées et vagues.

### 3.2 Associations inter-blocs

Les variables Background sont reliées aux observations Monthly par identifiant répondant, avec validation de la cardinalité et du pays. Des modèles pondérés incluent des effets fixes pays. Les contributions conditionnelles des blocs sont résumées par le R² partiel. Les erreurs-types HC3 sont utilisées dans les analyses rapportées, mais ne constituent pas une estimation complète de variance tenant compte de tout le plan de sondage CES.

### 3.3 Réplication temporelle et hétérogénéité

Les associations sont répétées sur les vagues 73, 76 et 81 lorsque les familles de vecteurs probabilistes sont comparables. Les interactions pays sont examinées à l'aide de rangs pondérés intra-pays pour éviter d'imposer des distances égales entre catégories ordinales.

### 3.4 Validation hors pays

Un test leave-one-country-out est effectué sur la vague 81 : chaque pays est retiré entièrement de l'entraînement, puis prédit à partir des dix autres pays. Le modèle utilise les caractéristiques Background sans indicatrice du pays exclu. La référence est la moyenne pondérée des dix pays d'entraînement.

### 3.5 Évaluation prédictive temporelle

Un modèle est entraîné sur la vague 73 et évalué sur la vague 81. Les résultats sont calculés sur l'ensemble du test, puis séparément sur les répondants de vague 81 absents de la vague 73. Le modèle complet, fondé sur les catégories Background et le pays, est comparé à une référence comprenant le pays seul. Cette évaluation constitue un test de transport temporel au sein de la CES, et non une validation externe indépendante.

## 4. Résultats

### 4.1 Structure Background

L'ACM de dix variables Background comprend 165 882 cas complets. Les cinq premiers axes expliquent 18,44 % de l'inertie. Les items objectifs de connaissance financière et leurs modalités « Don't know » contribuent fortement aux premiers axes. La confiance, l'inégalité perçue, l'horizon de planification et les décisions financières contribuent davantage à d'autres axes.

Les profils de contributions des deux moitiés stratifiées par pays présentent des corrélations de 0,994 à 1,000 sur les cinq premiers axes. Les axes ultérieurs sont moins stables entre pays. L'exclusion des modalités « Don't know » conserve une inertie cumulée proche (18,27 %), mais élimine environ un tiers des observations et peut entraîner un biais de sélection.

Le KR-20 des quatre items objectifs de connaissance financière est de 0,462. La corrélation de Spearman entre auto-évaluation et nombre de réponses correctes est de 0,204. Ces résultats interdisent de traiter les quatre items comme une échelle unidimensionnelle validée.

### 4.2 Structure des anticipations qualitatives

L'ACM pondérée de treize items qualitatifs Monthly est reproduite sur les vagues 73, 76, 79, 80 et 81. Chaque vague comprend 19 268 à 20 111 cas complets, onze pays et les mêmes soixante catégories observées. Les cinq premiers axes expliquent 30,37 % à 31,23 % de l'inertie. Les corrélations des profils de contributions par rapport à la vague 81 vont de 0,914 à 0,998.

Cette stabilité est descriptive ; elle ne remplace pas un test d'invariance longitudinale des seuils et charges factorielles.

### 4.3 Confiance institutionnelle

Cinq items de confiance institutionnelle sont disponibles aux vagues 74, 77 et 80. L'alpha standardisé varie de 0,9392 à 0,9406 et la première composante explique 80,56 % à 80,91 % de la variance des rangs. Les matrices de corrélations et contributions se reproduisent fortement entre vagues. La cohérence élevée peut néanmoins refléter une redondance des items.

### 4.4 Distributions probabilistes

Sur la vague 81, le bloc MAM–ERPS à six caractéristiques présente un premier axe principalement porté par les trois mesures d'incertitude ERPS. Les composantes suivantes distinguent les anticipations de prix, de prix immobiliers et de revenus. Les profils de contributions sont très proches entre analyses pondérées et non pondérées et se reproduisent entre moitiés stratifiées.

Ces caractéristiques décrivent la structure des distributions d'anticipations. Elles ne sont pas des facteurs psychologiques latents.

### 4.5 Associations Background–Monthly en vague 81

La fusion technique donne 20 035 correspondances ; 19 272 répondants disposent de données complètes pour les modèles, dans les onze pays. Les R² pondérés sont compris entre 3,41 % et 6,95 %, indiquant un pouvoir explicatif modeste.

Le bloc confiance/inégalité présente le plus grand R² partiel pour l'anticipation des prix (2,70 %). Le bloc connaissances financières présente les contributions conditionnelles les plus importantes pour les trois incertitudes ERPS : 2,99 % pour les prix, 2,57 % pour les prix immobiliers et 2,69 % pour les revenus. Les blocs de risque, planification et contrôle des décisions apportent des contributions plus faibles dans cette spécification.

Un holdout aléatoire 70/30 stratifié par pays conserve des R² pondérés positifs de 2,15 % à 6,22 %. Cette vérification est interne à la vague 81.

### 4.6 Réplication sur trois vagues

Sur les vagues 73, 76 et 81, les modèles comprennent 19 272 à 19 422 cas complets par vague. Le bloc confiance/inégalité apporte un R² partiel de 2,24 % à 2,70 % à l'anticipation des prix. Le bloc connaissances est le plus grand bloc conditionnel pour les six modèles d'incertitude ERPS, avec des R² partiels de 2,01 % à 3,03 %. Les R² globaux restent modestes, environ 3,4 % à 8,8 %.

La répétition des répondants entre vagues interdit de présenter cette réplication comme une validation par échantillons indépendants.

### 4.7 Hétérogénéité entre pays

Les modèles ajustés par rangs pondérés intra-pays montrent une association négative entre confiance généralisée et anticipation des prix dans les onze pays, et une association positive entre accord avec l'énoncé sur les inégalités de revenu et anticipation des prix dans les onze pays. Les pentes ajustées de connaissance vers les trois incertitudes ERPS sont également négatives dans les onze pays.

Les interactions pays ajoutent toutefois seulement 0,33 % à 0,47 % de R² partiel. Les magnitudes varient entre pays ; les résultats ne démontrent pas l'existence de onze types psychologiques nationaux.

### 4.8 Test temporel strict vague 73 → vague 81

L'entraînement sur la vague 73 utilise 19 364 cas complets. Le test sur la vague 81 en comprend 19 272, dont 8 377 répondants présents dans les deux vagues et 10 895 répondants absents de la vague d'entraînement.

Sur les 10 895 nouveaux répondants, le modèle Background + pays obtient les R² pondérés suivants :

| Issue | R² test nouveaux répondants |
|---|---:|
| Anticipation des prix (MAM) | 3,18 % |
| Incertitude des prix (ERPS) | 3,07 % |
| Anticipation des prix immobiliers (MAM) | 4,03 % |
| Incertitude des prix immobiliers (ERPS) | 1,77 % |
| Anticipation des revenus (MAM) | 1,92 % |
| Incertitude des revenus (ERPS) | 3,26 % |

Le gain de R² de test par rapport au modèle pays seul est de +4,09 points pour l'anticipation des prix, +4,72 pour l'incertitude des prix, +0,37 pour l'anticipation immobilière, +2,78 pour l'incertitude immobilière, environ +0,01 pour l'anticipation des revenus et +3,46 pour l'incertitude des revenus.

Ce résultat est encourageant pour certaines issues, mais l'apport additionnel est quasi nul pour l'anticipation des revenus et faible pour l'anticipation immobilière. Le modèle ne constitue pas un outil de prévision individuelle à haute précision.

### 4.9 Validation leave-one-country-out

Le test leave-one-country-out comprend 19 272 cas complets et onze pays. Les R² pondérés agrégés hors pays du modèle Background sont de 2,43 % pour l'anticipation des prix, 3,24 % pour l'incertitude des prix, −1,94 % pour l'anticipation des prix immobiliers, 2,26 % pour l'incertitude immobilière, −0,34 % pour l'anticipation des revenus et 2,28 % pour l'incertitude des revenus. Le gain par rapport à la moyenne pondérée des dix pays d'entraînement est positif pour cinq issues sur six, mais l'anticipation immobilière et l'anticipation des revenus ne se généralisent pas correctement.

Le R² du modèle est positif dans 7/11 pays pour l'anticipation des prix, 9/11 pour l'incertitude des prix, 2/11 pour l'anticipation immobilière, 9/11 pour l'incertitude immobilière, 4/11 pour l'anticipation des revenus et 7/11 pour l'incertitude des revenus. Cette analyse confirme que la transférabilité entre pays est partielle et dépend fortement de l'issue. Le modèle pays seul est une référence simple (moyenne pondérée des dix pays), et le test n'est pas une validation externe à la CES.

## 5. Discussion

Les résultats apportent un soutien empirique initial à l'idée que les anticipations économiques déclarées sont associées à plusieurs caractéristiques observées du rapport des ménages à l'économie. Le test temporel sur de nouveaux répondants montre une transférabilité interne positive pour les six issues, mais le test leave-one-country-out révèle une généralisation transnationale inégale : les issues d'incertitude se transportent mieux que certaines approximations de changement attendu. Ce soutien repose sur plusieurs formes de preuve : reproductibilité split-half, stabilité descriptive entre vagues, associations conditionnelles inter-blocs, directions ajustées communes dans plusieurs pays et test temporel sur des répondants non observés dans la vague d'entraînement.

La contribution la plus importante n'est pas l'existence d'un score unique, mais la différenciation empirique des relations : confiance et inégalité perçue sont davantage liées à certaines anticipations de prix, tandis que les connaissances financières sont davantage associées à l'incertitude subjective des distributions. Cette différenciation est cohérente avec une conception multidimensionnelle de Psychobusiness.

La force de ces résultats doit cependant être appréciée à l'aune de leur pouvoir explicatif limité. Les R² restent modestes et les gains temporels sont inégaux selon les issues. Les mesures MAM sont approximatives, le score de connaissances est peu cohérent en interne et les erreurs-types HC3 ne représentent pas l'inférence complète du plan de sondage.

## 6. Limites et travaux nécessaires

1. Estimer des modèles latents ordinaux ou CFA/IRT adaptés aux distributions de réponses, sans supposer une structure unidimensionnelle.
2. Tester l'invariance configurationnelle, métrique et scalaire entre pays et vagues avant toute comparaison de moyennes latentes.
3. Répliquer les résultats sur de nouvelles vagues CES et, si possible, sur une autre enquête indépendante.
4. Comparer les prédictions à des modèles de référence plus riches et effectuer des évaluations prospectives pré-spécifiées.
5. Étudier l'attrition, la sélection des cas complets, les pondérations et l'inférence tenant compte du plan d'échantillonnage.
6. Ne construire des profils ou classes latentes qu'après validation des dimensions, avec bootstrap et réplication hors échantillon.
7. Ne proposer aucun indice Psychobusiness global tant que la validité convergente, discriminante, l'invariance et l'incertitude des scores ne sont pas documentées.

Les résultats ne permettent pas d'établir des effets causaux. Une identification causale exigerait un dessin de recherche distinct.

## 7. Conclusion

Les données CES fournissent un premier socle empirique à Psychobusiness : plusieurs blocs de réponses présentent des structures multivariées reproductibles, et les anticipations économiques sont associées à des caractéristiques observées telles que la confiance, les perceptions d'inégalité et les connaissances financières. Certaines associations sont répliquées sur plusieurs vagues et conservent un signal sur des répondants nouveaux dans le test temporel.

La conclusion défendable est celle d'un **cadre empirique multidimensionnel d'analyse des relations entre attitudes, connaissances, perceptions et anticipations économiques**. La recherche n'a pas encore établi une échelle psychologique générale, une typologie universelle, un indice global ou une causalité.

## Références

- European Central Bank (2026). *Consumer Expectations Survey: Guide to the computation of aggregate statistics*. https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.en.pdf
- Krüger, F. & Pavlova, L. (2023). *Quantifying subjective uncertainty in survey expectations*. International Journal of Forecasting. https://doi.org/10.1016/j.ijforecast.2023.06.001
- Watkins, M. W. (2018). *Exploratory Factor Analysis: A Guide to Best Practice*. Journal of Black Psychology, 44(3), 219–246. https://doi.org/10.1177/0095798418771807
- *Psychological, psychiatric, and behavioral sciences measurement scales: best practice guidelines for their development and validation* (2024). Frontiers in Psychology. https://doi.org/10.3389/fpsyg.2024.1494261
- *One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6757227/
- *Measurement Invariance Conventions and Reporting: The State of the Art and Future Directions for Psychological Research*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5145197/
