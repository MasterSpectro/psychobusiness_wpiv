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

## Chapitre 22 — Prévoir hors échantillon sans fuite d'information

### 22.1. Le principe du holdout temporel

Dans un holdout temporel, le modèle est entraîné sur une période passée et évalué sur une période future. Toutes les étapes de préparation — sélection des variables, imputation, standardisation, réglage des hyperparamètres et choix du modèle — doivent être réalisées sans consulter les résultats du test.

Le découpage aléatoire est souvent inadapté aux séries temporelles et aux panels. Il peut laisser des observations futures dans l'entraînement et créer une information qui ne serait pas disponible au moment réel de la prévision.

### 22.2. Le test Background–Monthly de la vague 73 à la vague 81

Un test distinct du modèle WPIV a été exécuté sur les vagues CES 73 et 81. Il entraîne des modèles sur la vague 73 et les évalue sur la vague 81, pour six issues dérivées des distributions d'anticipations de prix, de prix immobiliers et de revenus.

L'échantillon comprend 19 364 observations complètes à l'entraînement et 19 272 au test. Les deux vagues partagent 8 377 répondants ; 10 895 répondants du test ne sont pas présents dans l'entraînement. Les prédicteurs Background sont reliés aux résultats Monthly.

Sur l'ensemble du test, l'ajout des variables Background au modèle pays seul améliore le (R^2) pondéré pour les six issues, avec des gains de 0,27 à 4,09 points selon l'issue. Le résultat est plus nuancé parmi les 10 895 nouveaux répondants : le gain est de 4,09 points pour l'anticipation des prix, 4,72 pour l'incertitude des prix, 0,37 pour l'anticipation immobilière, 2,78 pour l'incertitude immobilière, presque nul pour l'anticipation des revenus et 3,46 pour l'incertitude des revenus.

Cette analyse constitue une validation temporelle interne du lien entre caractéristiques Background et anticipations Monthly. Elle ne teste pas directement l'entropie WPIV ni le désaccord collectif. Les résultats MAM reposent sur des milieux de classes ; les ERPS sont des mesures ordinales de dispersion. Le holdout reste dans la même enquête et la même source de données.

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

### 22.5. Horizons de prévision : court, moyen et long terme

La prévision prédictive mobilise des méthodes statistiques, probabilistes et algorithmiques pour estimer des valeurs, distributions ou événements futurs à partir d'informations historiques et actuelles. Dans Psychobusiness, elle doit tester si les mesures psychologiques apportent une information additionnelle sur des résultats économiques futurs, au-delà des références pertinentes.

Les horizons doivent être explicités. À titre de convention opérationnelle, le très court terme peut couvrir les jours à 3 mois, le court terme 3 à 12 mois, le moyen terme 1 à 3 ans et le long terme les périodes supérieures à 3 ans. Des fenêtres de 5 ans ou davantage peuvent être utiles pour des phénomènes structurels, sous réserve de données et d'une validation adaptées. Ces catégories ne sont pas des normes universelles : chaque protocole doit annoncer l'horizon exact.

**La fenêtre de 1 à 3 ans relève donc du moyen terme dans cette convention, et ne constitue pas une limite générale du long terme.** Un modèle validé à 12 mois ne peut pas être présenté comme validé à 5 ans sans évaluation spécifique à cet horizon.

### 22.6. Prévision, projection conditionnelle et scénarios

Une prévision statistique estime une cible future à partir d'informations disponibles. Une projection conditionnelle décrit ce qui se produirait sous des hypothèses spécifiées. Une prospective par scénarios explore plusieurs futurs cohérents, particulièrement lorsque les ruptures et les facteurs exogènes rendent une prévision ponctuelle fragile.

Les trois exercices ont des usages différents et ne doivent pas être présentés sous une même étiquette. Un scénario ne devient pas une prévision probabiliste parce qu'il est plausible ; une projection conditionnelle ne décrit pas nécessairement le futur le plus probable.

### 22.7. L'exigence de validation propre à chaque horizon

Les performances doivent être calculées séparément à chaque horizon et comparées à des références adaptées. L'incertitude sur les variables exogènes et les changements de régime s'accumule généralement avec le temps. À long terme, il peut être plus honnête de publier plusieurs trajectoires conditionnelles, des plages et des sensibilités que de produire une valeur ponctuelle trop précise.

Les prévisions dont la cible n'est pas encore observée restent « non évaluées ». Une simulation synthétique ou un scénario expert peut servir à explorer les mécanismes, mais ne démontre pas une capacité prédictive sur données réelles.

### 22.8. Faisabilité des horizons avec les sources togolaises

Les sources documentées pour le pilote togolais ont des structures différentes :

- Afrobarometer Togo Round 10 est une coupe transversale. Elle permet une analyse des perceptions et une prédiction transversale hors échantillon, mais pas le suivi futur des mêmes répondants.
- EHCVM 2018/19 et 2021/22 peuvent permettre une analyse de transition sur le sous-panel uniquement après vérification des identifiants, de l'attrition, de l'harmonisation et des poids. Les deux vagues saisonnières de l'édition 2021/22 ne sont pas des entretiens répétés des mêmes ménages.
- Global Findex comprend des vagues répétées mais irrégulières (2011, 2014, 2017, 2021 et 2024). Elles ne forment ni une série annuelle ni un panel individuel.
- Les séries BCEAO/INSEED peuvent soutenir des prévisions macroéconomiques si leur fréquence, leur historique, leurs dates de publication et leurs millésimes sont audités. Elles ne fournissent pas, à elles seules, une mesure psychologique.

Les enquêtes existantes ne démontrent donc pas encore une capacité prédictive togolaise à 12, 24, 36 et 60 mois. La matrice de faisabilité et les critères de passage au backtest sont détaillés dans le protocole PPM Togo multi-horizons.

### 22.9. La disponibilité réelle de l'information à la date de prévision

La date de collecte n'est pas la date de disponibilité publique. Une réponse recueillie en novembre 2024 mais diffusée en février 2026 ne pouvait pas être utilisée dans une prévision produite en décembre 2024. Chaque prédicteur doit être accompagné de sa période de référence, de sa date de disponibilité, de sa version et, si possible, de son millésime.

Le contrôle logiciel doit échouer lorsque la période de référence dépasse l'origine, que la publication est postérieure à l'origine, que la version révisée n'était pas disponible ou que la datation est inconnue. Une analyse utilisant des données révisées sans archives historiques doit être qualifiée de rétrospective ou pseudo-temps réel, pas de backtest temps réel.

### 22.10. Ce que le pilote togolais ne permet pas encore d'affirmer

Les données transversales peuvent démontrer une prédiction concurrente hors échantillon ; les vagues répétées peuvent tester une généralisation inter-vagues ; un panel vérifié peut étudier des transitions ; une série macro datée peut permettre une prévision temporelle. Aucun de ces résultats ne doit être automatiquement assimilé aux autres.

Les horizons de 12, 24, 36 et 60 mois constituent une grille de recherche, non une performance acquise. Une seule transition entre deux éditions ne suffit pas à démontrer une capacité robuste multi-horizons. L'effet prédictif additionnel des mesures psychologiques doit être testé à chaque horizon, face aux références économiques, sur les mêmes origines et avec une information réellement disponible.

### 22.11. Mesurer les performances séparément à chaque horizon

Une comparaison multi-horizons doit être construite sur des cas de prévision communs. Pour un horizon donné, les modèles conventionnels (B0 et B1) et les modèles enrichis (P1, P2 et P3) doivent être évalués sur les mêmes origines, les mêmes fenêtres cibles, les mêmes unités statistiques et les mêmes valeurs observées. Si un modèle ne peut produire une prévision pour un cas, il faut soit restreindre tous les modèles à l'intersection commune, soit déclarer explicitement que la comparaison n'est pas appariée. Comparer des scores calculés sur des échantillons différents peut confondre performance et composition de l'échantillon.

Les métriques complémentaires répondent à des questions différentes :

- la MAE mesure l'erreur absolue moyenne et reste exprimée dans l'unité de la cible ;
- la RMSE pénalise davantage les erreurs importantes ;
- le biais moyen indique si les prévisions sont systématiquement trop élevées ou trop faibles ;
- le score de compétence relatif à une référence, défini par (1 - E_{modèle}/E_{référence}), exprime le gain relatif d'erreur. Un score positif indique une erreur plus faible que celle de la référence ; un score négatif indique une dégradation.

Le score de compétence n'est pas défini lorsque l'erreur de la référence est nulle. Il ne faut pas remplacer cette situation par une valeur arbitraire. Les résultats doivent être présentés horizon par horizon : une bonne performance à 12 mois ne permet pas de conclure à une bonne performance à 36 ou 60 mois.

### 22.12. Comparaisons appariées et incertitude des scores

La différence entre le score d'un modèle enrichi et celui de sa référence doit être calculée sur les mêmes cas. Pour une métrique d'erreur, la différence « modèle enrichi moins référence » est favorable au modèle enrichi lorsqu'elle est négative. Cette comparaison appariée est plus informative qu'une simple juxtaposition de deux scores isolés.

Lorsque plusieurs origines temporelles sont disponibles, un bootstrap par blocs peut fournir une mesure exploratoire de l'incertitude en rééchantillonnant des groupes d'origines contiguës. Tous les cas appartenant à une origine doivent rester ensemble afin de préserver leur dépendance interne. Les fenêtres cibles chevauchantes, les origines irrégulièrement espacées, les ruptures structurelles et les dépendances de longue portée compliquent toutefois l'interprétation. Le choix de la longueur des blocs doit faire l'objet d'une analyse de sensibilité.

Un intervalle bootstrap n'est pas une garantie de validité. Il ne corrige ni une mauvaise mesure, ni une fuite temporelle, ni un biais de sélection, ni une source non représentative. Le seuil logiciel minimal de dix origines distinctes utilisé dans le prototype est un garde-fou opérationnel pour éviter de produire un intervalle manifestement fragile ; il ne constitue pas un seuil statistique universel et ne garantit pas la précision.

Les résultats doivent donc distinguer trois niveaux : score descriptif, incertitude estimée sous hypothèses explicites et validation prédictive indépendante. Même une différence prédictive robuste ne démontre pas un effet causal des variables psychologiques. Elle indique seulement une contribution prédictive additionnelle dans la population, la période, les horizons et le protocole effectivement étudiés.

## Chapitre 23 — Réplications indépendantes et validation externe

### 23.1. Les degrés de réplication

Une répétition d'analyse sur le même échantillon avec une autre formule constitue une sensibilité interne. Une nouvelle vague de la même enquête constitue une réplication temporelle, mais peut conserver une partie des mêmes répondants, instruments et biais. Un pays laissé de côté teste le transport géographique au sein du dispositif. Une enquête indépendante ou une collecte nouvelle offre une validation externe plus forte.

Le vocabulaire doit refléter le niveau réellement atteint. Les mots « réplication indépendante » et « validation externe » ne doivent pas être utilisés pour un simple changement de spécification.

### 23.2. Le pont NY Fed SCE

Le programme a exécuté une analyse sur la Survey of Consumer Expectations de la Federal Reserve Bank of New York. Les scores objectifs de numératie et de littératie financière sont négativement associés à l'intervalle interquartile de la distribution d'inflation à un an, dans les extractions 2020–2024 et 2025–2026.

Les corrélations de rang pondérées sont négatives dans les deux périodes, et les régressions ajustées sur la médiane d'inflation et des caractéristiques démographiques disponibles conservent le même signe. Ce résultat fournit une preuve externe partielle d'une relation entre connaissances financières et incertitude subjective.

Il ne s'agit pas d'une réplication exacte de la CES : Q9_iqr est une mesure différente de l'entropie et de l'ERPS, l'enquête est américaine et les poids/erreurs-types utilisés ne reproduisent pas intégralement le plan de sondage. Le résultat ne démontre pas que la littératie financière cause une réduction de l'incertitude.

### 23.3. Réplication par d'autres sources

Le dépôt prévoit d'autres ponts de validation, notamment l'European Social Survey (ESS) pour les mesures de confiance. Une analyse externe n'est considérée comme achevée que lorsque le fichier exact, sa licence, son dictionnaire, les règles d'appariement, l'échantillon, les pondérations et les résultats sont présents et vérifiés.

Une variable qui porte un nom similaire dans deux enquêtes peut mesurer des concepts différents. La validation doit porter sur la définition opérationnelle et les propriétés de la mesure, pas seulement sur l'étiquette.

### 23.4. Ce qu'une validation externe ne prouve pas

Une association qui se répète dans deux enquêtes augmente la plausibilité d'une relation, mais ne démontre pas une invariance psychométrique, une causalité ou une performance universelle. Les populations, les questionnaires, les modes de collecte, les périodes et les pondérations peuvent différer.

Il faut donc publier les convergences et les divergences, et ne pas agréger les coefficients comme s'ils provenaient d'un protocole identique.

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