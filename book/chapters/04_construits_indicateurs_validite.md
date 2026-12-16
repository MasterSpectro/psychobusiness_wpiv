# Chapitre 4 — Construits, indicateurs et validité : pourquoi un indice global ne se décrète pas

*Version de travail — lot 4 du livre. Les références bibliographiques et les renvois aux rapports empiriques seront vérifiés lors de l'audit final.*

## 4.1. Le construit n'est pas la variable observée

Un construit est une notion théorique que le chercheur souhaite étudier : confiance, connaissance financière, incertitude subjective, perception de la situation économique ou préférence temporelle. Un indicateur est une observation utilisée pour représenter une partie de ce construit : réponse à un item, score de test, comportement, mesure administrative ou statistique calculée.

La distinction est fondamentale. Une réponse à la question « faites-vous confiance à cette institution ? » n'est pas la confiance elle-même dans toute sa complexité. Elle est une réponse produite dans un contexte précis, avec une formulation, une échelle, une langue et un mode de collecte déterminés. L'interpréter comme une mesure parfaite du construit revient à ignorer l'erreur de mesure et les conditions de réponse.

Une représentation simple peut s'écrire :

`X = T + E`

où X est le score observé, T la composante que l'on souhaite mesurer et E l'erreur de mesure. Cette décomposition est pédagogique : dans les données réelles, l'erreur peut être systématique, corrélée à d'autres variables, hétéroscédastique ou dépendante du contexte. Elle ne doit pas être automatiquement assimilée à un bruit aléatoire indépendant.

Le chercheur doit donc préciser ce qui est théoriquement visé, ce qui est effectivement observé et les hypothèses qui relient les deux.

## 4.2. Validité : une argumentation, pas un label

La validité ne se résume pas à une statistique unique. La notion de validité de construit a précisément été développée pour relier les interprétations d'un test à un réseau théorique d'hypothèses et d'observations (Cronbach & Meehl, 1955). Elle repose sur un ensemble d'éléments qui soutiennent l'interprétation des scores pour un usage et une population définis.

Une argumentation de validité peut examiner :
- **le contenu :** les items couvrent-ils le domaine conceptuel pertinent ?
- **les processus de réponse :** les répondants comprennent-ils les questions comme prévu ?
- **la structure interne :** les relations entre items correspondent-elles au modèle de mesure annoncé ?
- **les relations avec d'autres variables :** les scores présentent-ils des associations cohérentes avec des mesures proches ou distinctes ?
- **les conséquences et l'usage :** l'interprétation et les décisions fondées sur le score sont-elles justifiées et équitables ?

La validité est relative à une interprétation. Une approche unifiée insiste également sur le sens des scores, leur usage et les conséquences des décisions qui en découlent (Messick, 1995). Un score peut être utile pour comparer des groupes dans un contexte donné sans être adapté au diagnostic individuel. Un instrument validé dans une population adulte francophone ne devient pas automatiquement valide dans une population jeune, multilingue ou institutionnellement différente.

La cohérence interne, l'ajustement d'un modèle factoriel ou une corrélation attendue ne suffisent donc pas, isolément, à établir la validité d'un construit.

## 4.3. Modèles réflexifs et formatifs

Dans un modèle réflexif, le construit latent est supposé contribuer à produire les réponses observées. Les indicateurs sont des manifestations d'une dimension commune. Une représentation simplifiée est :

`X_j = lambda_j eta + epsilon_j`

où `eta` représente le construit latent, `lambda_j` la charge de l'indicateur j et `epsilon_j` son erreur spécifique.

Cette logique peut être pertinente si plusieurs items sont des manifestations d'une même dimension. Elle implique des hypothèses sur la covariance des items, leur contenu et les sources d'erreur.

Dans un modèle formatif, les indicateurs contribuent à définir ou composer l'indice. Les modèles d'équations structurelles montrent pourquoi les règles intuitives de cohérence interne ou de corrélation entre items ne peuvent pas être appliquées sans spécifier la relation entre indicateurs, construits et erreurs (Bollen & Lennox, 1991). Ils ne sont pas nécessairement interchangeables ni fortement corrélés. Par exemple, une mesure composite de ressources financières pourrait combiner revenu, patrimoine et accès au crédit, sans supposer que ces dimensions sont des manifestations équivalentes d'un facteur latent unique.

La distinction change la méthode. Dans un modèle réflexif, l'analyse porte notamment sur la structure commune et les erreurs spécifiques. Dans un modèle formatif, il faut justifier le choix des composantes, leur pondération et le domaine couvert. Une faible corrélation entre composantes formatives n'est pas automatiquement un défaut ; une forte corrélation entre items réflexifs ne prouve pas que le construit est bien défini.

Le chercheur ne doit pas choisir entre ces deux logiques après avoir observé celle qui produit le meilleur ajustement statistique. Le modèle de mesure doit découler d'une théorie du construit et d'une définition de l'usage du score.

## 4.4. Fiabilité : stabilité et précision de la mesure

La fiabilité concerne la précision ou la reproductibilité d'une mesure dans des conditions définies. Elle peut être examinée par plusieurs approches :
- cohérence entre items, lorsque cette hypothèse est pertinente ;
- stabilité test-retest ;
- accord entre évaluateurs ;
- précision conditionnelle le long d'une échelle ;
- variance d'erreur issue d'un modèle de mesure.

L'alpha de Cronbach est souvent utilisé comme indice de cohérence interne, mais il repose sur des hypothèses qui ne sont pas toujours satisfaites. Une valeur élevée peut résulter d'items redondants et ne démontre pas l'unidimensionnalité. Elle ne garantit ni la validité de contenu ni la comparabilité entre groupes.

L'oméga et les modèles factoriels peuvent fournir une estimation plus adaptée dans certaines structures, mais ils ne suppriment pas la nécessité de justifier le modèle. Le choix de l'indice de fiabilité doit être cohérent avec la structure des items et la finalité de la mesure.

Une mesure fiable peut être invalide : une série d'items redondants peut mesurer de façon stable une notion différente de celle que le chercheur prétend étudier. À l'inverse, une mesure très courte peut être pertinente pour un usage limité mais comporter une précision insuffisante pour des décisions individuelles.

## 4.5. Structure factorielle et dimensionnalité

L'analyse factorielle exploratoire peut aider à examiner les structures de covariance entre items et à formuler des modèles candidats. Elle ne transforme pas automatiquement les facteurs obtenus en réalités psychologiques. Le nombre de facteurs, les rotations, les exclusions d'items et les décisions de codage doivent être documentés.

L'analyse factorielle confirmatoire teste une structure spécifiée à l'avance. Les indices d'ajustement apportent des informations complémentaires, mais aucun seuil ne doit être appliqué mécaniquement sans considérer la taille d'échantillon, la distribution des items, l'estimateur et la complexité du modèle.

Les données ordinales exigent une attention particulière. Traiter des catégories ordinales comme des mesures continues peut être acceptable dans certaines conditions, mais ce choix doit être justifié. Pour des items catégoriels ou fortement asymétriques, des estimateurs adaptés peuvent être nécessaires.

Une solution à un facteur n'est pas toujours préférable à une structure multidimensionnelle. Si des items de confiance envers plusieurs institutions ne reflètent pas un facteur commun suffisamment défendable, il est plus rigoureux de conserver des dimensions distinctes que de fabriquer un score global.

## 4.6. Validité convergente et discriminante

La validité convergente examine si des mesures censées représenter un même domaine présentent des relations cohérentes. La validité discriminante examine si des construits théoriquement distincts peuvent être distingués empiriquement.

Ces deux questions sont complémentaires. Si deux instruments proches ne présentent aucune relation, le chercheur doit examiner la qualité des mesures, les populations et les contextes. Si deux construits différents sont presque indiscernables dans les données, il faut se demander si les items mesurent réellement deux concepts ou s'ils reflètent une dimension commune, un effet de méthode ou une formulation similaire.

Les matrices multitrait-multiméthode, proposées par Campbell et Fiske (1959), peuvent contribuer à cette analyse en séparant les relations entre traits et les effets liés aux méthodes de mesure. Les corrélations entre scores ne suffisent pas toujours à établir la convergence ou la distinction des construits.

## 4.7. Invariance : comparer les groupes sans supposer l'équivalence

Une comparaison de scores entre pays, langues, sexes, générations ou vagues suppose que les indicateurs fonctionnent de manière suffisamment comparable. L'invariance de mesure examine si la structure et les paramètres du modèle conservent un sens comparable entre groupes.

Dans les modèles factoriels, les analyses distinguent généralement plusieurs niveaux :
- invariance configurationnelle : même organisation générale des facteurs et des items ;
- invariance métrique : charges factorielles comparables ;
- invariance scalaire : intercepts ou seuils comparables ;
- invariance stricte : paramètres d'erreur comparables, selon le modèle considéré.

Les niveaux nécessaires dépendent de la comparaison envisagée. Comparer des relations entre variables peut exiger un niveau différent de celui requis pour comparer des moyennes latentes. Une invariance partielle peut parfois être défendable, mais elle doit être spécifiée et justifiée ; elle ne doit pas servir à masquer un échec général de comparabilité.

Les différences de langue, de traduction, de familiarité avec les échelles, de normes de réponse et de contexte institutionnel peuvent affecter les items. Les entretiens cognitifs, les pilotes et les analyses qualitatives complètent les tests statistiques.

## 4.8. Pourquoi un indice Psychobusiness global ne peut être décrété

Un indice global qui additionnerait connaissances, perceptions, confiance, attitudes, incertitude et anticipations supposerait que ces dimensions peuvent être réunies dans une même quantité interprétable. Cette hypothèse n'est pas évidente.

Ces blocs ont des échelles, des directions et des significations différentes. Une connaissance élevée n'est pas nécessairement « meilleure » qu'une connaissance faible dans le même sens qu'une confiance plus élevée ; une incertitude subjective plus élevée n'est pas nécessairement défavorable dans tous les contextes ; une perception pessimiste peut être exacte lorsque les conditions économiques se dégradent.

Pour construire un indice global, il faudrait au minimum :
1. définir l'usage et la population cible ;
2. établir une théorie explicite des dimensions incluses ;
3. déterminer si le modèle est réflexif, formatif ou hybride ;
4. justifier les transformations et les pondérations ;
5. vérifier la structure et la fiabilité ;
6. examiner la validité convergente et discriminante ;
7. évaluer l'invariance entre populations et dans le temps ;
8. analyser la sensibilité aux choix de construction ;
9. vérifier que l'indice améliore réellement la description ou la prédiction par rapport aux dimensions séparées.

En l'absence de ces éléments, un indice global donne une apparence de synthèse sans garantir une signification scientifique stable. Le programme doit donc privilégier des profils multidimensionnels et des relations testables entre blocs, plutôt qu'un score universel prématuré.

## 4.9. Incertitude de mesure et conséquences pour l'analyse

Un score estimé n'est pas une valeur parfaitement connue. L'incertitude peut provenir de l'échantillonnage, des réponses manquantes, du choix des items, des paramètres d'un modèle latent, de la pondération et de la composition des groupes.

Traiter un score estimé comme une variable observée sans erreur peut conduire à sous-estimer l'incertitude des relations ultérieures et, dans certains contextes, à atténuer ou déformer les coefficients. Les stratégies possibles incluent les modèles conjoints de mesure et de structure, les méthodes de variables latentes, les imputations multiples, les réplications de plan et les analyses de sensibilité.

Le programme PPM V1.3 introduit un prototype de propagation Monte Carlo de l'incertitude des indicateurs psychométriques moyenne, écart-type et asymétrie. Il permet d'étudier comment des matrices de covariance fournies modifient les performances de prévision M0–M3. Il ne remplace pas un modèle psychométrique, ne vérifie pas la validité des construits et ne produit pas automatiquement des intervalles de confiance d'enquête. Son hypothèse d'indépendance temporelle doit notamment être révisée pour les panels longitudinaux ou les échantillons chevauchants.

La distinction entre incertitude d'échantillonnage, erreur de mesure et incertitude de modèle doit rester explicite. Les agréger dans un seul intervalle sans préciser leur origine rendrait le résultat difficile à interpréter.

## 4.10. Application au programme Psychobusiness

L'analyse multivariée CES fournit un exemple concret de la nécessité de distinguer les construits. Des associations modestes et reproductibles entre certains blocs de variables ne valident pas automatiquement une échelle générale. L'échec d'une CFA unidimensionnelle de la confiance institutionnelle doit être rapporté comme une limite du modèle de mesure examiné, et non contourné par l'addition des items.

Les résultats WPIV constituent un autre exemple : une mesure de l'incertitude individuelle et une mesure du désaccord collectif ne sont pas interchangeables. Elles répondent à des questions différentes et doivent être construites à leur niveau d'analyse respectif. Une mesure collective calculée à partir des réponses individuelles comporte elle-même une incertitude d'échantillonnage qui doit être propagée dans les analyses ultérieures.

L'objectif n'est donc pas de fabriquer un instrument global qui résume toutes les dimensions, mais de développer des mesures défendables, documentées et adaptées aux hypothèses testées.

## 4.11. Conclusion

Un construit n'est pas un item, un score n'est pas une réalité psychologique directement observée, et un indice n'est pas valide parce qu'il est calculable. La qualité d'une mesure dépend de la cohérence entre théorie, contenu des items, processus de réponse, structure statistique, population et usage prévu.

Pour Psychobusiness, cette exigence est structurante. Elle protège le programme contre les agrégations arbitraires, rend visibles les limites des instruments et permet de faire progresser les hypothèses à partir de mesures contrôlables. La crédibilité ne dépendra pas d'un indice spectaculaire, mais de la qualité et de la comparabilité de chaque mesure.

## Références bibliographiques — métadonnées vérifiées

- Bollen, K. A., & Lennox, R. (1991). Conventional wisdom on measurement: A structural equation perspective. *Psychological Bulletin, 110*(2), 305–314. https://doi.org/10.1037/0033-2909.110.2.305
- Campbell, D. T., & Fiske, D. W. (1959). Convergent and discriminant validation by the multitrait-multimethod matrix. *Psychological Bulletin, 56*(2), 81–105. https://doi.org/10.1037/h0046016
- Cronbach, L. J., & Meehl, P. E. (1955). Construct validity in psychological tests. *Psychological Bulletin, 52*(4), 281–302. https://doi.org/10.1037/h0040957
- Messick, S. (1995). Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning. *American Psychologist, 50*(9), 741–749. https://doi.org/10.1037/0003-066X.50.9.741
- Vandenberg, R. J., & Lance, C. E. (2000). A review and synthesis of the measurement invariance literature: Suggestions, practices, and recommendations for organizational research. *Organizational Research Methods, 3*(1), 4–70. https://doi.org/10.1177/109442810031002

Les métadonnées bibliographiques ont été contrôlées sur des pages éditeurs, bases bibliographiques ou notices de revues. Les textes intégraux n'ont pas tous été examinés ; la vérification des métadonnées ne vaut pas revue systématique.
