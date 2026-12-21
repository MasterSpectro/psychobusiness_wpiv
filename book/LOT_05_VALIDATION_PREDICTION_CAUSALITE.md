# Partie V — Démontrer la valeur ajoutée de Psychobusiness

**Lot 5 — version de travail, 16 décembre 2026**  
**Auteur : Tété Etonam Kondo**

## Chapitre 21 — Comparer les prévisions aux références économiques



### 21.1. Une revendication prédictive doit être comparative

Un modèle ne prédit pas utilement parce qu'il produit une valeur future. Il prédit utilement s'il fait mieux que des méthodes concurrentes, sur des données qui n'ont pas servi à le construire, selon des métriques définies à l'avance.

La question pertinente n'est donc pas : « Le modèle Psychobusiness explique-t-il une partie des données ? » Elle est : « Les informations subjectives et comportementales apportent-elles un gain hors échantillon au-delà des informations économiques, démographiques et temporelles déjà disponibles ? »

Le programme doit comparer au minimum :
- une référence naïve (moyenne historique, persistance ou dernière observation) ;
- une référence démographique et socio-économique ;
- une référence macroéconomique ou de confiance déjà établie ;
- un modèle de référence combinant les variables disponibles à la date de prévision ;
- un modèle qui ajoute les dimensions Psychobusiness préspécifiées.

La référence doit être compétitive. Un modèle complexe comparé uniquement à une moyenne globale peut sembler performant sans apporter une valeur ajoutée substantielle.

### 21.2. Distinguer les familles de prédicteurs

Le programme Psychobusiness contient plusieurs familles de variables : perceptions, connaissances, confiance, attitudes face au risque, anticipations probabilistes, désaccord collectif et contraintes matérielles. Elles ne doivent pas être introduites simultanément sans justification.

Une stratégie utile consiste à comparer des modèles emboîtés :
- M0 : variables économiques et démographiques de référence ;
- M1 : M0 + perceptions et connaissances ;
- M2 : M1 + distributions subjectives et incertitude individuelle ;
- M3 : M2 + mesures collectives de désaccord ;
- M4 : modèle régularisé sélectionné dans les seules données d'entraînement.

Cette séquence permet de tester la contribution marginale de chaque bloc. Elle évite d'attribuer à l'ensemble du cadre un gain qui proviendrait en réalité d'une seule variable.

### 21.3. Choisir la bonne métrique

Pour une issue continue, la MAE mesure l'erreur absolue moyenne et la RMSE pénalise davantage les erreurs importantes. Pour une distribution probabiliste, le score logarithmique ou le Brier score peut être préférable. Pour une probabilité d'événement, la calibration et les scores propres doivent être examinés en plus de la discrimination.

Le (R^2) hors échantillon peut être négatif : le modèle fait alors moins bien qu'une référence fondée sur la moyenne du test. Il faut rapporter la métrique dans l'unité d'origine, les écarts absolus et relatifs, et une mesure d'incertitude sur les différences de performance.

### 21.4. Le test doit correspondre à l'usage

Une prévision individuelle de dépense, une prévision de l'incertitude moyenne d'un pays et une prévision macroéconomique agrégée ne sont pas la même tâche. Le modèle, l'unité d'analyse, les poids et les métriques doivent être choisis en conséquence.

Psychobusiness ne doit pas revendiquer une performance macroéconomique à partir d'un test qui prédit uniquement des réponses individuelles d'enquête. Le passage de l'individu à l'agrégat exige une validation distincte.

### Développement pédagogique — comprendre le mécanisme

Une comparaison équitable impose que les modèles utilisent la même cible, les mêmes observations, les mêmes origines de prévision et des budgets de réglage comparables. Il faut inclure des références simples et compétitives. Le modèle le plus complexe n'est pas automatiquement le meilleur.

### Exemple concret

Pour prévoir une anticipation de dépense, comparons d'abord la dernière valeur connue, une moyenne historique et un modèle économique avec revenu, emploi et prix. Ensuite, ajoutons les perceptions et l'incertitude. Si l'ajout ne réduit pas l'erreur hors échantillon de façon stable, la complexité supplémentaire n'est pas justifiée.

### Ce que cet exemple ne prouve pas

Un modèle Psychobusiness doit gagner contre des concurrents sérieux, pas seulement produire des coefficients intéressants.
## Chapitre 22 — Prévoir hors échantillon sans fuite d'information



### 22.1. Le principe du holdout temporel

Dans un holdout temporel, le modèle est entraîné sur une période passée et évalué sur une période future. Toutes les étapes de préparation — sélection des variables, imputation, standardisation, réglage des hyperparamètres et choix du modèle — doivent être réalisées sans consulter les résultats du test.

Le découpage aléatoire est souvent inadapté aux séries temporelles et aux panels. Il peut laisser des observations futures dans l'entraînement et créer une information qui ne serait pas disponible au moment réel de la prévision.

### 22.2. Le test Background–Monthly de la vague 73 à la vague 81

Un test distinct du modèle WPIV a été exécuté sur les vagues CES 73 et 81. Il entraîne des modèles sur la vague 73 et les évalue sur la vague 81, pour six issues dérivées des distributions d'anticipations de prix, de prix immobiliers et de revenus.

L'échantillon comprend 19 364 observations complètes à l'entraînement et 19 272 au test. Les deux vagues partagent 8 377 répondants ; 10 895 répondants du test ne sont pas présents dans l'entraînement. Les prédicteurs Background sont reliés aux résultats Monthly.

Sur l'ensemble du test, l'ajout des variables Background au modèle pays seul améliore le (R^2) pondéré pour les six issues, avec des gains de 0,27 à 3,66 points selon l'issue. Le résultat est plus nuancé parmi les 10 895 nouveaux répondants : le gain est de 4,09 points pour l'anticipation des prix, 4,72 pour l'incertitude des prix, 0,37 pour l'anticipation immobilière, 2,78 pour l'incertitude immobilière, presque nul pour l'anticipation des revenus et 3,46 pour l'incertitude des revenus. Le gain de 4,09 points concerne donc les nouveaux répondants pour l'anticipation des prix, et non l'ensemble du test.

Cette analyse constitue une validation temporelle interne du lien entre caractéristiques Background et anticipations Monthly. Elle ne teste pas directement l'entropie WPIV ni le désaccord collectif. Les résultats MAM reposent sur des milieux de classes ; les ERPS sont des mesures ordinales de dispersion. Le holdout reste dans la même enquête et la même source de données.

**Traçabilité :** run 49741050072, commit `4ea8adf8c55cb26364717980d6b0cb83183164a7`, artefact ID 16971853276. Le rapport technique `docs/PSYCHOBUSINESS_TEMPORAL_HOLDOUT_RUN_49741050072.md` conserve les métriques détaillées et l'empreinte de l'artefact. Les empreintes des fichiers CES d'entrée ne sont toutefois pas présentes dans le JSON de ce run.

### 22.3. Le contraste avec le holdout WPIV

Le test français WPIV M0–M3, qui prédit l'anticipation de dépenses à la vague suivante, ne montre pas de gain prédictif matériel de M3 sur M0 : la MAE s'améliore d'environ 0,10 %, tandis que la RMSE se dégrade légèrement.

Les deux résultats ne sont pas contradictoires. Ils portent sur des prédicteurs, des issues et des modèles différents :
- le test Background–Monthly examine la contribution de caractéristiques d'attitudes, de connaissances et de perceptions à plusieurs distributions d'anticipations ;
- le test WPIV examine la contribution de l'entropie individuelle et du désaccord collectif à l'anticipation de dépenses ultérieure.

La conclusion raisonnable est que certaines dimensions Background semblent transporter une information prédictive entre vagues, alors que les mesures WPIV n'ont pas montré de gain matériel dans le test français disponible. Il serait erroné de transférer le résultat favorable de l'un à l'autre.

### 22.4. Le test leave-one-country-out

Une validation leave-one-country-out entraîne le modèle sur dix pays et prédit les réponses du pays laissé de côté. Elle teste une forme de transport géographique à l'intérieur de la même enquête. Elle ne constitue pas une validation externe indépendante, car les pays appartiennent au même dispositif de collecte.

Le protocole doit comparer un modèle démographique à un modèle ajoutant les variables Psychobusiness. Une comparaison au seul niveau moyen des dix pays d'entraînement est une référence naïve et ne suffit pas pour démontrer une valeur ajoutée. Les performances par pays doivent être rapportées, avec les tailles d'échantillon et l'incertitude.

Le run 49725489963 a exécuté cette comparaison sur 19 272 cas complets de la vague 81, en laissant chaque pays entièrement hors de l'entraînement. Le modèle démographie + variables Psychobusiness améliore le (R^2) pondéré par rapport au modèle démographique seul pour quatre issues sur six : anticipation des prix (+0,0284), incertitude prix (+0,0215), incertitude immobilière (+0,0170) et incertitude revenus (+0,0166). Il ne l'améliore pas pour l'anticipation immobilière (−0,0021) ni l'anticipation de revenus (−0,0003). Les métriques MAE suivent une tendance comparable. Le rapport complet est `docs/LOCO_BACKGROUND_MONTHLY_RUN_49725489963.md`.

Ce résultat constitue une preuve de transport géographique interne au dispositif CES pour certaines issues, au-delà des caractéristiques démographiques. Il n'est pas une validation indépendante, les différences de performance n'ont pas encore d'intervalles d'incertitude, et les MAM restent des approximations. Il ne valide pas directement les mesures WPIV (U_{it}) et (D_{gt}).

**Traçabilité :** run 49725489963, commit `c729689887a710d63bcd2f796200d65f9818aef9`, artefact ID 16966286287. Le rapport `docs/LOCO_BACKGROUND_MONTHLY_RUN_49725489963.md` reproduit les six comparaisons groupées. Les empreintes des fichiers CES d'entrée ne sont pas consignées dans le JSON de cette exécution.

### Développement pédagogique — comprendre le mécanisme

Un test temporel simule la situation réelle : à une date donnée, seules les informations déjà disponibles peuvent être utilisées pour prévoir la suite. La fuite d'information survient lorsqu'une variable, une transformation ou une décision de modèle utilise indirectement des données futures.

### Exemple concret

Pour prévoir les anticipations de juin à partir de mai, il serait incorrect d'utiliser une variable publiée en juillet, même si elle décrit économiquement le mois de mai. Le modèle réel de mai ne pouvait pas connaître cette publication. Il faut donc conserver la date de disponibilité, pas seulement la période à laquelle la variable se rapporte.

### Ce que cet exemple ne prouve pas

Une prévision rétrospective doit respecter l'information qui était réellement accessible à l'époque.
## Chapitre 23 — Réplications indépendantes et validation externe



### 23.1. Les degrés de réplication

Une répétition d'analyse sur le même échantillon avec une autre formule constitue une sensibilité interne. Une nouvelle vague de la même enquête constitue une réplication temporelle, mais peut conserver une partie des mêmes répondants, instruments et biais. Un pays laissé de côté teste le transport géographique au sein du dispositif. Une enquête indépendante ou une collecte nouvelle offre une validation externe plus forte.

Le vocabulaire doit refléter le niveau réellement atteint. Les mots « réplication indépendante » et « validation externe » ne doivent pas être utilisés pour un simple changement de spécification.

### 23.2. Le pont NY Fed SCE

Le programme a exécuté une analyse sur la Survey of Consumer Expectations (SCE) de la Federal Reserve Bank of New York. Deux fichiers sont distingués : l'archive 2020-01 à 2024-12 (8 184 répondants ayant un bloc QNUM complet) et l'extraction récente 2025-01 à 2026-01 (1 551 répondants ayant un bloc QNUM complet). Les items QNUM sont administrés aux nouveaux répondants ; les régressions utilisent respectivement 8 083 et 1 534 observations complètes.

Les corrélations de Spearman pondérées entre les scores de connaissances et l'intervalle interquartile Q9_iqr de la distribution d'inflation à un an sont négatives dans les deux périodes. Pour 2020-2024, elles sont de −0,377 pour la numératie, −0,307 pour la littératie financière et −0,406 pour le score exploratoire à sept items. Pour janvier 2025 à janvier 2026, elles sont respectivement de −0,443, −0,341 et −0,471. Les régressions pondérées, avec erreurs-types HC3 et contrôle de la médiane Q9_cent50, conservent le même signe. Pour l'extraction récente, les coefficients sont −1,784 (numératie), −2,605 (littératie) et −1,555 (score à sept items). Les intervalles bootstrap reposent sur 999 rééchantillonnages de répondants ; ils ne sont pas des intervalles de variance fondés sur le plan d'enquête.

Ce résultat fournit un pont externe partiel entre connaissances financières et dispersion des anticipations. Il ne s'agit pas d'une réplication exacte de la CES : Q9_iqr est une mesure différente de l'entropie et de l'ERPS, l'enquête est américaine et les poids/erreurs-types utilisés ne reproduisent pas intégralement le plan de sondage. Le score à sept items est exploratoire et ne constitue pas une échelle unidimensionnelle validée. Le résultat ne démontre pas que la littératie financière cause une réduction de l'incertitude.

**Traçabilité :** run 50017870307, commit `36d33b4ca410aef55179d5ed4ee58c3733781d10`, artefact ID 17099436623. Les fichiers SCE et leurs empreintes, les coefficients, les intervalles bootstrap et les limites sont décrits dans `docs/psychobusiness_nyfed_sce_external_bridge_validation.md`.

**Attribution de la source, reprise du fichier de résultats :**

> Source: Survey of Consumer Expectations, © 2013-2026 Federal Reserve Bank of New York (FRBNY). The SCE data are available without charge at newyorkfed.org and may be used subject to license terms posted there. FRBNY disclaims any responsibility for this analysis and interpretation of SCE data.

L'usage du nom et du logo de la New York Fed ne doit jamais suggérer un soutien ou un endossement de l'analyse par l'institution (Federal Reserve Bank of New York, Terms of Use, consulté le 21 décembre 2026).

### 23.3. Réplication par d'autres sources

Le dépôt prévoit d'autres ponts de validation, notamment l'European Social Survey (ESS) pour les mesures de confiance. Une analyse externe n'est considérée comme achevée que lorsque le fichier exact, sa licence, son dictionnaire, les règles d'appariement, l'échantillon, les pondérations et les résultats sont présents et vérifiés.

Une variable qui porte un nom similaire dans deux enquêtes peut mesurer des concepts différents. La validation doit porter sur la définition opérationnelle et les propriétés de la mesure, pas seulement sur l'étiquette.

### 23.4. Ce qu'une validation externe ne prouve pas

Une association qui se répète dans deux enquêtes augmente la plausibilité d'une relation, mais ne démontre pas une invariance psychométrique, une causalité ou une performance universelle. Les populations, les questionnaires, les modes de collecte, les périodes et les pondérations peuvent différer.

Il faut donc publier les convergences et les divergences, et ne pas agréger les coefficients comme s'ils provenaient d'un protocole identique.

### Développement pédagogique — comprendre le mécanisme

Une validation externe teste le modèle dans un environnement qui diffère réellement de celui où il a été construit. Une autre enquête peut utiliser des questions, des populations ou des calendriers différents. Il faut donc comparer les concepts, pas seulement les noms de variables.

### Exemple concret

Un modèle d'anticipations entraîné sur CES peut être confronté à la Survey of Consumer Expectations de la Federal Reserve de New York. Si les questions et les populations diffèrent, le test doit être décrit comme un pont externe partiel, et non comme une réplication identique.

### Ce que cet exemple ne prouve pas

La validation externe porte aussi sur la comparabilité des mesures et la définition des résultats.
## Chapitre 24 — Expériences et stratégies d'identification causale



### 24.1. Pourquoi les associations ne suffisent pas

Une association entre connaissance financière et incertitude subjective peut refléter un effet de la connaissance, mais aussi l'éducation, le revenu, l'expérience, la confiance, la sélection dans l'enquête ou d'autres facteurs. Un modèle à effets fixes contrôle certaines différences invariantes ; il ne supprime pas tous les facteurs de confusion variant dans le temps.

Une revendication causale exige une stratégie qui identifie une variation exogène du prédicteur ou un traitement assigné selon une règle crédible.

### 24.2. Essai randomisé d'information

Une étude pourrait assigner aléatoirement une information économique claire, un outil d'explication probabiliste ou une formation courte à certains participants, avec un groupe de comparaison. Le protocole mesurerait avant et après l'intervention :
- la compréhension de l'information ;
- la distribution probabiliste déclarée ;
- la confiance et le niveau d'anticipation ;
- les décisions déclarées ;
- les comportements effectivement observés, lorsque disponibles.

L'effet en intention de traiter serait estimé selon le plan d'assignation. La randomisation, la non-réponse, l'attrition, la contamination entre groupes et les effets indésirables devraient être documentés.

### 24.3. Encouragement et traitement reçu

Si les personnes peuvent choisir de suivre une formation, l'assignation à une invitation ou à un encouragement peut fournir une variation exogène de participation. Une estimation instrumentale exige toutefois des hypothèses fortes : pertinence de l'instrument, exclusion, indépendance et monotonie. Ces hypothèses doivent être justifiées, pas simplement affirmées.

### 24.4. Expériences naturelles et différences de différences

Une réforme, une modification de politique d'information ou un changement institutionnel peut fournir un contexte quasi expérimental. Une différence de différences exige notamment une hypothèse de tendances parallèles, l'absence d'anticipation pertinente et l'absence de changements concomitants différentiels non contrôlés.

Les études événementielles doivent examiner les pré-tendances, la dynamique des effets et les limites liées aux traitements échelonnés. Un résultat de régression avant/après ne constitue pas automatiquement une expérience naturelle valide.

### 24.5. Résultats comportementaux

Les réponses d'enquête doivent, lorsque c'est possible, être reliées à des résultats observés : dépenses réalisées, épargne, recours au crédit, transitions d'emploi ou investissements. Les données doivent être reliées dans le respect des règles de confidentialité et des conditions des producteurs.

Les anticipations et les comportements sont deux objets distincts. Une personne peut déclarer vouloir épargner sans pouvoir le faire ; l'écart entre intention et réalisation est lui-même une question de recherche.

### Développement pédagogique — comprendre le mécanisme

Pour établir un effet causal, il faut identifier une variation du facteur étudié qui ne soit pas confondue avec d'autres changements. Une expérience d'information peut être utile si l'assignation est éthique, transparente et suffisamment contrôlée. Les effets doivent être mesurés sur des comportements ou résultats définis.

### Exemple concret

Des ménages sont répartis aléatoirement entre deux groupes. Le premier reçoit une fiche expliquant l'inflation et les taux d'intérêt ; le second reçoit une information neutre de longueur comparable. On mesure ensuite leur compréhension et leurs choix déclarés ou observés. La différence entre groupes peut estimer l'effet de l'information, sous réserve du respect du protocole.

### Ce que cet exemple ne prouve pas

Un changement de réponse après information ne prouve pas automatiquement un changement durable de comportement.
## Chapitre 25 — Critères de succès, critères d'échec et statut scientifique



### 25.1. Une discipline se construit par cumul de preuves

Un domaine de recherche devient scientifiquement solide lorsqu'il dispose de concepts précis, de mesures défendables, de méthodes explicites, d'une littérature cumulative, de résultats reproductibles, de réplications indépendantes et de critères permettant de réviser les théories.

Le nom d'un domaine, son ambition interdisciplinaire ou l'existence d'un logiciel ne suffisent pas à établir son statut scientifique. Psychobusiness doit être évalué selon les mêmes exigences que les autres programmes de recherche.

### 25.2. Les conditions minimales d'une revendication forte

Une revendication générale sur Psychobusiness nécessiterait au minimum :
1. un cadre théorique qui distingue les mécanismes concurrents ;
2. des instruments de mesure valides et comparables ;
3. une réplication sur plusieurs périodes et populations ;
4. une validation externe indépendante ;
5. une amélioration prédictive robuste face à des références compétitives ;
6. une identification causale pour toute revendication d'effet ;
7. une utilité pratique démontrée, sans préjudice disproportionné.

Ces conditions sont cumulatives. Une association significative dans une enquête ne suffit pas à les franchir.

### 25.3. Les critères d'échec doivent être préspécifiés

Un programme sérieux doit définir ce qui le conduirait à rejeter ou limiter une hypothèse. Exemples :
- absence de validité de la mesure ;
- échec de l'invariance entre pays ou vagues ;
- disparition du résultat avec une définition alternative raisonnable ;
- absence de gain hors échantillon par rapport à un benchmark fort ;
- échec de réplication indépendante ;
- absence de relation avec les comportements réalisés ;
- résultats incompatibles avec le mécanisme proposé.

Un résultat nul n'est pas un échec du chercheur ; il est une information sur les limites de l'hypothèse testée.

### 25.4. Le statut actuel de Psychobusiness

Les résultats disponibles montrent :
- des structures descriptives reproductibles dans plusieurs blocs CES ;
- des associations inter-blocs modestes, répétées dans certaines vagues ;
- un signal externe partiel entre connaissances financières et dispersion des anticipations dans la SCE américaine ;
- une association internationale groupée entre entropie individuelle et anticipation de dépenses ;
- un résultat confirmatoire français nul pour H1 et H2 ;
- une absence de gain prédictif matériel dans le holdout français WPIV ;
- un résultat temporel favorable pour certaines issues Background–Monthly, qui ne valide pas directement les mesures WPIV.

Le statut scientifique le plus exact est donc celui d'un **programme interdisciplinaire de recherche empirique en cours de structuration**, avec des sous-résultats prometteurs et des hypothèses importantes non soutenues. Il est prématuré de présenter Psychobusiness comme une théorie générale validée ou comme une discipline autonome déjà établie.

### 25.5. Une règle de progrès

Le progrès ne consiste pas à accumuler des coefficients significatifs. Il consiste à réduire l'incertitude sur les concepts, à améliorer les mesures, à obtenir des résultats qui résistent à des tests plus exigeants, à découvrir les limites de transportabilité et à identifier les mécanismes causaux lorsque les données le permettent.

La crédibilité future de Psychobusiness dépendra de sa capacité à publier ses résultats nuls, à corriger ses erreurs et à laisser les données contredire ses intuitions initiales.

### Développement pédagogique — comprendre le mécanisme

Un programme scientifique progresse lorsqu'il définit à l'avance ce qui compterait comme un succès, un échec ou un résultat indéterminé. Les critères peuvent porter sur la validité des mesures, la reproductibilité, la calibration, la valeur prédictive ajoutée et la généralisation. Il faut éviter de modifier le critère après avoir vu les résultats.

### Exemple concret

Avant un test, l'équipe décide qu'un modèle ne sera considéré comme amélioré que si son score prédictif dépasse un benchmark défini, avec un gain d'une ampleur jugée utile et stable dans plusieurs origines temporelles. Si le gain disparaît dans les tests, le critère n'est pas atteint.

### Ce que cet exemple ne prouve pas

Le statut scientifique doit être révisable ; il ne se décrète pas par l'ambition ou le nombre de chapitres.
