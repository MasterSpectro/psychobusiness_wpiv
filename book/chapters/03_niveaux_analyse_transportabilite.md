# Chapitre 3 — Les niveaux individuel, collectif, temporel et institutionnel

*Version de travail — lot 3 du livre. Les références bibliographiques et les renvois aux résultats du dépôt seront vérifiés avant compilation.*

## 3.1. Une même variable ne signifie pas la même chose à toutes les échelles

Une réponse d'enquête est généralement recueillie auprès d'une personne, mais les chercheurs s'intéressent aussi aux ménages, aux groupes sociaux, aux régions, aux pays et aux évolutions historiques. Le passage d'une échelle à une autre n'est pas une simple opération de moyenne. Il modifie l'objet scientifique.

Une personne qui prévoit une inflation de 5 % exprime une anticipation individuelle. La moyenne des anticipations de mille personnes décrit un niveau collectif moyen. La dispersion de ces anticipations décrit leur hétérogénéité. La variation de cette moyenne entre deux vagues décrit une évolution temporelle agrégée. La comparaison de cette relation entre pays soulève une question de transportabilité institutionnelle. Ces quatre résultats peuvent être calculés à partir de réponses semblables, mais ils ne répondent pas à la même question.

Psychobusiness doit donc associer à chaque variable une unité d'analyse explicite. Avant d'estimer un modèle, le chercheur doit pouvoir répondre à quatre questions : qui est observé ? À quel groupe cette observation appartient-elle ? À quelle date l'information était-elle disponible ? Dans quel environnement institutionnel la mesure a-t-elle été produite ?

## 3.2. Niveau individuel : réponses, expériences et décisions

Le niveau individuel concerne les caractéristiques, croyances, perceptions, attitudes, anticipations et comportements d'une personne. L'unité statistique peut être un répondant, un ménage ou une autre entité, mais elle doit être définie sans ambiguïté.

Une analyse individuelle peut étudier, par exemple, si une personne qui attribue une distribution plus dispersée aux futurs prix présente aussi une plus grande variabilité de ses dépenses. Cette question exige que les deux mesures se rapportent à la même unité, à une période compatible et à des définitions cohérentes.

Les données individuelles ne sont pas nécessairement indépendantes. Des personnes appartenant au même ménage, à la même localité ou à la même grappe d'échantillonnage partagent des conditions et des chocs. Les modèles et les erreurs-types doivent tenir compte de cette structure lorsque le plan de collecte l'exige. Traiter toutes les réponses comme indépendantes peut sous-estimer l'incertitude.

L'analyse individuelle doit également distinguer les caractéristiques stables des variations dans le temps. Une personne peut avoir un niveau moyen de confiance différent d'une autre, tout en connaissant une hausse temporaire de sa confiance après une annonce publique. Une relation entre individus n'est pas nécessairement identique à une relation au sein d'un même individu au fil des vagues.

## 3.3. Niveau collectif : moyenne, dispersion et composition

Le niveau collectif décrit une population définie par une règle d'appartenance : pays et vague, région, classe de revenu, secteur d'activité ou groupe d'âge. Une statistique collective dépend à la fois des réponses individuelles et de la composition du groupe.

La moyenne est souvent utile, mais elle ne décrit pas toute la distribution. Deux pays peuvent présenter la même anticipation moyenne d'inflation alors que l'un rassemble des anticipations proches et l'autre des anticipations très dispersées. Les deux situations ne sont pas équivalentes.

Plusieurs statistiques peuvent être pertinentes :
- moyenne ou médiane ;
- variance et écart-type ;
- quantiles et étendue interquantile ;
- asymétrie ;
- concentration ou polarisation, si une définition opérationnelle distincte est justifiée ;
- entropie, lorsque les réponses constituent une distribution de probabilités adaptée à cette mesure.

Ces statistiques ne doivent pas être utilisées comme synonymes. La variance mesure des écarts numériques à une moyenne ; l'asymétrie caractérise une forme de distribution ; la concentration décrit l'accumulation autour de certaines valeurs ; la polarisation suppose une définition spécifique des groupes ou pôles ; l'entropie mesure une dispersion informationnelle dépendante du codage probabiliste. Une analyse doit choisir sa statistique en fonction de la question et de l'échelle de mesure.

La composition du groupe peut évoluer. Si la part des ménages urbains augmente entre deux vagues, la moyenne nationale peut changer même si les réponses de chaque sous-groupe restent stables. Il faut donc distinguer les changements de composition des changements de comportement ou de croyance à l'intérieur des groupes.

## 3.4. Erreur écologique et erreur atomistique

L'erreur écologique consiste à déduire des propriétés individuelles à partir d'associations observées entre groupes. La reconstruction de relations individuelles à partir de données agrégées constitue un problème d'inférence spécifique, qui ne peut être résolu par une simple lecture des corrélations entre groupes (King, 1997). Si les pays ayant une confiance institutionnelle moyenne plus élevée présentent également une croissance moyenne plus forte, on ne peut pas conclure que, dans chaque pays, les individus les plus confiants connaissent une croissance personnelle plus élevée. La relation agrégée peut refléter des facteurs institutionnels ou historiques.

L'erreur atomistique procède dans l'autre sens : elle suppose que les relations observées entre individus décrivent nécessairement les relations entre groupes. Une association individuelle entre connaissance financière et épargne ne permet pas de déduire que les pays ayant un niveau moyen de connaissance plus élevé auront automatiquement un taux d'épargne supérieur.

Ces deux erreurs sont évitées en définissant le niveau auquel l'hypothèse porte réellement. Une analyse multiniveau peut séparer les variations individuelles et collectives, mais elle ne rend pas automatiquement causale une relation. Les modèles multiniveaux offrent un cadre pour représenter le regroupement et les variations entre contextes, sous réserve d'une spécification et d'un plan d'échantillonnage adaptés (Hox, Moerbeek & van de Schoot, 2017 ; Merlo et al., 2006). Le choix du niveau d'analyse doit précéder l'interprétation.

## 3.5. Décomposer les relations individuelles et collectives

Considérons une mesure psychologique individuelle X_it pour la personne i à la date t. Elle peut être décomposée en une moyenne de groupe X_bar_gt et un écart individuel à cette moyenne :

`X_it = X_bar_gt + (X_it - X_bar_gt)`

Dans un modèle, ces deux composantes peuvent être introduites séparément. Le coefficient de l'écart individuel renseigne sur l'association entre les personnes d'un même groupe ; le coefficient de la moyenne de groupe renseigne sur une association entre groupes ou périodes. Ces coefficients peuvent différer, voire avoir des signes opposés.

Cette décomposition ne suffit pas à identifier un effet causal. Elle clarifie le niveau auquel l'association est estimée et réduit le risque de confondre deux relations différentes. Les choix de pondération, les unités de regroupement et les effets fixes doivent être justifiés par le plan d'analyse.

Lorsque les observations sont répétées, un modèle à effets fixes individuels peut contrôler les caractéristiques individuelles constantes dans le temps. Il ne contrôle pas les facteurs non observés qui varient dans le temps et affectent simultanément le prédicteur et le résultat. Les effets fixes ne remplacent donc ni une stratégie d'identification ni une mesure adéquate des facteurs de confusion.

## 3.6. Niveau temporel : distinguer évolution, choc et rupture

Une différence entre deux vagues peut avoir plusieurs origines :
- changement réel des croyances ou des comportements ;
- modification de la composition de l'échantillon ;
- changement de questionnaire ou de mode de collecte ;
- variation saisonnière ;
- choc économique ou institutionnel ;
- erreur d'échantillonnage ou de mesure.

La comparaison temporelle exige de vérifier que la mesure conserve un sens comparable. Si les questions, les échelles ou les procédures changent, une différence de score peut refléter le dispositif plutôt que le phénomène étudié.

Il faut aussi distinguer tendance, cycle et rupture. Une hausse progressive n'est pas une rupture ponctuelle. Un changement de moyenne après un choc ne démontre pas que le choc est la cause unique de cette évolution. Les modèles temporels doivent respecter la date de disponibilité des informations et éviter toute fuite du futur dans les prédicteurs.

Pour la prévision, chaque origine doit utiliser uniquement les informations disponibles à cette date. La validation à origine glissante mesure la stabilité des performances dans plusieurs périodes ; le holdout final fournit un test chronologique distinct. Les deux approches sont complémentaires, mais elles ne corrigent pas une cible mal mesurée ou une rupture structurelle non prise en compte.

## 3.7. Niveau institutionnel et comparaison entre pays

Les institutions, les marchés, les régimes de politique économique, les systèmes éducatifs et les pratiques de collecte peuvent modifier les relations entre connaissances, perceptions et comportements. Une association mesurée dans un pays ne doit donc pas être supposée universelle.

La comparaison internationale requiert au minimum :
- une définition comparable de la population cible ;
- une harmonisation des variables et des périodes ;
- une documentation des traductions et adaptations ;
- l'examen des différences de mode de collecte ;
- une prise en compte des plans d'échantillonnage ;
- une analyse des valeurs manquantes et de la non-réponse ;
- une évaluation de la comparabilité des mesures.

L'invariance de mesure est particulièrement importante lorsque l'on compare des construits latents. Elle constitue une condition méthodologique centrale pour interpréter les comparaisons de moyennes ou de relations entre groupes (Vandenberg & Lance, 2000). Avant de comparer des moyennes de facteurs, il faut vérifier que la structure de mesure est suffisamment comparable entre groupes. Si les items ne fonctionnent pas de la même manière, une différence de score peut être difficile à interpréter.

L'invariance n'est pas une formalité à obtenir à tout prix. Un échec d'invariance peut révéler que le construit s'exprime différemment, que les items sont culturellement situés ou que le questionnaire ne mesure pas la même chose. Ce résultat doit être rapporté et peut justifier des comparaisons plus limitées.

## 3.8. Transportabilité : ce qu'une réplication permet de dire

La réplication dans un autre pays, une autre vague ou une autre enquête permet d'évaluer la robustesse d'une relation dans un nouveau contexte. Elle ne garantit pas que les mêmes mécanismes sont à l'œuvre.

Il faut distinguer :
- **réplication interne :** reproduire le résultat avec les mêmes données et le même protocole ;
- **réplication temporelle :** tester le résultat sur une autre période ;
- **réplication géographique :** le tester dans une autre population ou un autre pays ;
- **validation externe :** confronter une mesure ou un modèle à une source indépendante ;
- **transportabilité :** déterminer dans quelles conditions un résultat peut être appliqué à une population différente.

Une analyse leave-one-country-out, par exemple, retire successivement un pays de l'estimation et évalue le comportement du modèle dans le pays laissé de côté. Elle peut montrer que le résultat ne dépend pas entièrement d'un seul pays. Elle ne prouve pas que tous les pays futurs auront la même relation, ni que les différences institutionnelles ont été expliquées.

La transportabilité exige de décrire les contextes, les populations et les conditions de mesure. Un modèle peut être stable dans plusieurs pays comparables et échouer dans un environnement où les institutions, les langues ou les pratiques d'enquête diffèrent fortement.

## 3.9. Exemple intégré : anticipations d'inflation et dépenses

Supposons qu'une enquête recueille, auprès de ménages de plusieurs pays et à plusieurs dates, les anticipations d'inflation et les dépenses déclarées.

Au niveau individuel, on peut étudier si la prévision d'inflation d'un ménage est associée à sa dépense future. Au niveau collectif, on peut examiner si la dispersion des anticipations d'un pays-vague est associée à la dispersion ou au niveau des dépenses. Au niveau temporel, on peut suivre les évolutions au sein d'un même pays. Au niveau institutionnel, on peut comparer la stabilité de ces associations entre pays.

Chaque analyse requiert un modèle distinct. Le fait que la dispersion collective des anticipations soit associée à la croissance des dépenses ne démontre pas que les ménages les plus incertains augmentent davantage leurs dépenses. Le fait qu'une association individuelle soit observée ne démontre pas qu'elle se retrouve au niveau national.

La composition du groupe, les prix réels, les revenus, les transferts, les conditions de crédit, les chocs et les différences de questionnaire doivent être pris en compte. Les données de panel doivent distinguer les ménages suivis dans le temps des échantillons transversaux répétés. Les poids d'enquête doivent être appliqués selon le plan et les estimations collectives doivent refléter l'incertitude d'échantillonnage.

Cet exemple illustre pourquoi Psychobusiness ne peut se limiter à calculer un indice et à le corréler avec une variable économique. L'unité, la période, la population et la méthode d'agrégation font partie intégrante de la question scientifique.

## 3.10. Règles de gouvernance analytique

Tout résultat du programme devrait être accompagné d'une fiche précisant :
1. l'unité d'observation et l'unité d'inférence ;
2. la population et la règle de regroupement ;
3. la période et la date de disponibilité des données ;
4. la source et la version du questionnaire ;
5. les poids, strates, grappes et corrections appliqués ;
6. la méthode d'agrégation des réponses ;
7. la séparation des variations individuelles et collectives ;
8. les limites de comparabilité entre vagues et pays ;
9. le type de preuve revendiqué : descriptif, associatif, prédictif ou causal.

Cette fiche rend les résultats plus faciles à auditer et limite les glissements d'interprétation. Elle permet également de déterminer si deux études peuvent réellement être comparées ou si elles répondent à des questions différentes.

## 3.11. Conclusion

Les niveaux individuel, collectif, temporel et institutionnel sont liés, mais ils ne sont pas interchangeables. Les confondre peut produire des conclusions séduisantes et incorrectes. Les séparer permet de préciser les mécanismes possibles, de choisir les modèles adaptés et de comprendre les limites de la généralisation.

Psychobusiness doit donc considérer l'échelle d'analyse comme une partie de sa définition scientifique. Une relation n'a de sens qu'en référence à une unité, une population, une période et un contexte clairement établis.

## Références bibliographiques — métadonnées vérifiées

- Hox, J. J., Moerbeek, M., & van de Schoot, R. (2017). *Multilevel Analysis: Techniques and Applications* (3rd ed.). New York: Routledge.
- King, G. (1997). *A Solution to the Ecological Inference Problem: Reconstructing Individual Behavior from Aggregate Data*. Princeton: Princeton University Press.
- Merlo, J., Chaix, B., Ohlsson, H., Beckman, A., Johnell, K., Hjerpe, P., Råstam, L., & Larsen, K. (2006). A brief conceptual tutorial of multilevel analysis in social epidemiology: Using measures of clustering in multilevel logistic regression to investigate contextual phenomena. *Journal of Epidemiology and Community Health, 60*(4), 290–297. https://doi.org/10.1136/jech.2004.029454
- Vandenberg, R. J., & Lance, C. E. (2000). A review and synthesis of the measurement invariance literature: Suggestions, practices, and recommendations for organizational research. *Organizational Research Methods, 3*(1), 4–70. https://doi.org/10.1177/109442810031002

Les métadonnées bibliographiques ont été confrontées aux pages éditeurs, aux catalogues de bibliothèques ou aux bases biomédicales reconnues. Les textes intégraux n'ont pas tous été consultés ; les références ne valent pas revue systématique.
