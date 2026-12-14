# Psychobusiness — Document fondateur V1

**Auteur :** Tété Etonam Kondo  
**Affiliation :** Independent Researcher, Togo  
**Programme :** Psychobusiness Research Programme  
**Version :** 1.0 — 14 décembre 2026  
**Statut :** cadre théorique initial, ouvert à la critique et à la révision  
**Nature :** document de cadrage scientifique ; il ne constitue pas une validation empirique de la discipline.

---

## Résumé

La Psychobusiness est proposée comme un programme de recherche consacré à l'étude des relations dynamiques entre les états psychologiques, les perceptions, les croyances, les attitudes et les anticipations distribués dans une population, d'une part, et les comportements et résultats économiques, d'autre part. Son hypothèse directrice est que les statistiques décrivant une population — au-delà de la seule moyenne — peuvent contenir une information explicative ou prédictive utile sur certains phénomènes économiques.

Le programme distingue trois niveaux d'analyse : individuel, collectif/intermédiaire et macroéconomique. Il ne présuppose ni l'existence d'un facteur psychologique général, ni celle d'une typologie universelle, ni la supériorité systématique des variables psychologiques sur les déterminants économiques et institutionnels. Il demande que chaque construit soit défini, mesuré et validé pour un usage déterminé.

La proposition centrale est testable : des caractéristiques de la distribution des états psychologiques collectifs peuvent-elles apporter une information incrémentale sur des comportements ou résultats économiques, conditionnellement aux variables économiques, institutionnelles et démographiques pertinentes ? Les réponses doivent être établies par des tests préenregistrés lorsque cela est possible, des comparaisons de modèles, des validations temporelles ou externes, des analyses de sensibilité et des tentatives explicites de réfutation.

**Mots-clés :** états psychologiques collectifs ; distributions ; hétérogénéité ; anticipations ; économie comportementale ; psychométrie ; économétrie ; prévision ; validation.

## 1. Fondements et statut scientifique

La Psychobusiness est développée comme un programme de recherche interdisciplinaire consacré aux relations entre les états psychologiques des individus, leur distribution au sein des populations et les phénomènes économiques. Son développement repose sur une problématique scientifique explicite, des concepts opérationnels, des méthodes transparentes et des résultats soumis à la critique.

La discipline dialogue avec plusieurs champs — économie comportementale, psychologie économique, psychométrie, économie expérimentale, sociologie économique, économétrie et sciences des données. Elle ne revendique pas leur remplacement. Son éventuelle originalité devra être établie par la précision de son objet, ses constructions formelles, ses protocoles et la valeur ajoutée démontrée de ses analyses distributionnelles et dynamiques.

Toute revendication de nouveauté doit être précédée d'une comparaison rigoureuse avec les travaux antérieurs. La Psychobusiness ne sera pas définie par une simple nouvelle terminologie appliquée à des phénomènes déjà connus, mais par des questions distinctives, des propositions réfutables, des mesures valides et une contribution empirique reproductible.

## 2. Définition de travail

**Psychobusiness :** programme scientifique interdisciplinaire qui étudie comment les états psychologiques et cognitifs observables ou mesurables des individus, leur distribution au sein des populations et leur évolution dans le temps sont associés aux comportements, anticipations, décisions et résultats économiques.

L'objet n'est pas « la psychologie de l'économie » au sens général. Il est l'étude structurée des relations entre :
1. les états individuels et leurs mesures ;
2. leur hétérogénéité et leur distribution dans des groupes et populations ;
3. les interactions, transmissions et changements éventuels entre individus ;
4. les comportements et résultats économiques observés ou anticipés ;
5. les institutions, ressources, incitations et contraintes qui conditionnent ces relations.

Cette définition est provisoire. Elle devra être comparée aux définitions et objets des disciplines voisines avant toute revendication de nouveauté.

## 3. Objet, unités et niveaux d'analyse

### 3.1 Niveau individuel

L'unité est une personne observée à une date ou vague donnée. Les variables peuvent porter sur les anticipations, la confiance, les perceptions, l'incertitude subjective, les connaissances, les attitudes face au risque, l'optimisme, la peur ou les intentions. Ces dimensions ne sont pas interchangeables et ne doivent pas être agrégées sans justification.

### 3.2 Niveau collectif ou intermédiaire

L'unité est un groupe défini par une règle observable et reproductible : pays, région, cohorte, groupe socio-économique, secteur, marché ou cellule temps-groupe. L'analyse porte sur la distribution des réponses et sur des statistiques telles que moyenne, dispersion, asymétrie, concentration, multimodalité ou polarisation, si leur définition est adaptée aux données.

### 3.3 Niveau macroéconomique

L'unité est une économie ou un système institutionnel observé dans le temps. Les indicateurs collectifs doivent être reliés à des résultats clairement définis : consommation, épargne, investissement, emploi, création d'entreprises, activité, inflation, crédit ou autres variables. Une corrélation entre agrégats ne permet pas, à elle seule, d'inférer un mécanisme individuel.

### 3.4 Règle anti-erreur écologique

Les propriétés d'un agrégat ne décrivent pas nécessairement chaque individu. Une relation au niveau pays ne doit pas être interprétée comme une relation individuelle sans données et stratégie d'identification adaptées. Les analyses doivent préciser leur niveau d'inférence.

## 4. Architecture conceptuelle et mathématique initiale

### 4.1 États individuels

Soit un vecteur d'états mesurés pour l'individu i au temps t :

\[
\psi_{i,t}=(\psi_{i,t}^{(1)},\ldots,\psi_{i,t}^{(K)})
\]

Les composantes peuvent être continues, ordinales, catégorielles ou probabilistes. Leur nature, leur unité, leur période de référence, leur population cible et leurs propriétés de mesure doivent être documentées. Le vecteur n'est pas supposé latent ou unidimensionnel par défaut.

### 4.2 Distribution de population

La distribution empirique pondérée des états individuels est représentée par :

\[
\mathcal P_t=\sum_{i=1}^{n_t} w_{i,t}\,\delta_{\psi_{i,t}},
\qquad w_{i,t}\geq 0,\quad \sum_i w_{i,t}=1.
\]

Ici, \(\delta_{\psi_{i,t}}\) est une masse de Dirac au point \(\psi_{i,t}\), et les poids sont normalisés dans la population et la période considérées. Le plan de sondage, la non-réponse, les pondérations et les changements de composition doivent être pris en compte.

### 4.3 Résumé distributionnel

Un vecteur de résumés peut être écrit :

\[
\Psi_t=(\mu_t,D_t,S_t,H_t,\Pi_t,C_t,\ldots).
\]

Les symboles désignent des familles de statistiques, non des mesures universelles déjà validées :

- \(\mu_t\) : moyenne ou centre, si pertinent ;
- \(D_t\) : dispersion, avec définition adaptée à l'échelle ;
- \(S_t\) : asymétrie, uniquement si l'échelle et la distribution le permettent ;
- \(H_t\) : entropie, définie pour une distribution discrète ou une discrétisation justifiée ;
- \(\Pi_t\) : polarisation, à opérationnaliser selon une définition théorique explicite ;
- \(C_t\) : concentration, qui exige de définir l'objet concentré (réponses, poids, exposition ou influence).

Aucune formule unique ne convient à toutes les variables. Pour des items ordinaux, les statistiques de rang, les proportions par catégorie ou les modèles ordinaux peuvent être préférables à des moments calculés comme si l'échelle était métrique. L'entropie dépend du découpage des catégories ; une densité continue exige une définition distincte. La polarisation n'est pas synonyme de variance. La concentration de l'influence ne peut être estimée sans données relationnelles ou de réseau appropriées.

### 4.4 Dynamique couplée

Une représentation générale, à préciser selon le dispositif empirique, est :

\[
X_{t+1}=F(X_t,\Psi_t,M_t,\varepsilon^X_{t+1}),
\]
\[
\Psi_{t+1}=G(\Psi_t,X_t,M_t,\varepsilon^\Psi_{t+1}),
\]

où \(X_t\) désigne les résultats ou comportements économiques, \(M_t\) les variables institutionnelles, démographiques et contextuelles, et les termes \(\varepsilon\) les innovations non observées. Ces équations expriment une possibilité de rétroaction, pas une causalité démontrée. L'identification de F et G requiert des hypothèses et des données adaptées.

## 5. Proposition scientifique centrale

La question centrale est :

**Les propriétés de la distribution et de la dynamique des états psychologiques d'une population apportent-elles une information explicative ou prédictive supplémentaire sur certains comportements et résultats économiques, au-delà des variables économiques, institutionnelles et démographiques usuelles ?**

Une formulation prédictive incrémentale possible est :

\[
I(Y_{t+h};\Psi_t\mid X_t,M_t)>0,
\]

où I désigne l'information conditionnelle, Y un résultat défini à horizon h, X l'information économique de référence et M les contrôles contextuels. Cette expression est une cible conceptuelle. Elle n'est pas un résultat empirique et son estimation dépend de la taille de l'échantillon, de la stratégie de validation, de la mesure et de l'estimateur retenu.

Une comparaison opérationnelle oppose :
- M0 : variables de référence économiques, institutionnelles et démographiques ;
- M1 : M0 augmenté de mesures psychologiques individuelles ;
- M2 : M1 augmenté de statistiques distributionnelles collectives ;
- M3 : modèles dynamiques ou d'interaction, uniquement si les données permettent de les identifier.

La valeur ajoutée doit être jugée hors échantillon ou sur un échantillon de validation, avec métriques définies à l'avance et incertitude des différences de performance. Une amélioration dans l'échantillon d'estimation ne suffit pas.

## 6. Hypothèses de recherche générales

Les hypothèses suivantes sont des familles de questions, pas des affirmations acquises.

- **H1 — Hétérogénéité informative :** à moyenne comparable, certaines caractéristiques de dispersion ou de forme de la distribution psychologique peuvent être associées à des différences de comportements ou de résultats économiques.
- **H2 — Information incrémentale :** des mesures distributionnelles peuvent améliorer l'explication ou la prévision au-delà des variables de référence.
- **H3 — Dépendance au contexte :** les associations peuvent varier selon les institutions, les ressources, les groupes, les périodes et les chocs.
- **H4 — Dynamique et rétroaction :** les états psychologiques et les résultats économiques peuvent évoluer conjointement ; la direction et l'ampleur des relations doivent être identifiées empiriquement.
- **H5 — Hétérogénéité des mécanismes :** les relations peuvent différer entre individus et groupes ; un effet moyen nul peut masquer des relations opposées ou localisées.

Chaque étude doit sélectionner un nombre limité d'hypothèses, définir les variables et résultats avant estimation, préciser les critères d'exclusion, et prévoir les tests de robustesse et les résultats qui conduiraient à rejeter l'hypothèse.

## 7. Programme de mesure et psychométrie

La mesure précède l'agrégation. Pour chaque variable, un dictionnaire doit indiquer : construit visé, item source, formulation exacte, modalités, échelle, population éligible, vague, période de référence, taux de réponse, données manquantes, pondération, transformations et limites.

Les règles suivantes s'appliquent :
1. Ne pas assimiler une question isolée à un construit latent sans preuve de validité.
2. Distinguer confiance interpersonnelle, confiance institutionnelle et confiance économique.
3. Distinguer optimisme, attentes favorables et probabilités subjectives.
4. Distinguer incertitude individuelle et désaccord entre répondants.
5. Tester invariance et comparabilité avant les comparaisons entre pays, langues ou périodes.
6. Documenter la fidélité lorsque pertinente, sans réduire la validité à l'alpha de Cronbach.
7. Ne construire un score composite que si le modèle de mesure et son usage sont justifiés.

Une typologie exploratoire issue de méthodes multivariées reste descriptive jusqu'à validation externe, stabilité et utilité démontrées.

## 8. Méthodologie empirique

Chaque étude suit un protocole reproductible :

1. question et hypothèse ;
2. source, droits et provenance des données ;
3. dictionnaire des variables et comparabilité ;
4. population cible, unité d'analyse et plan d'échantillonnage ;
5. prétraitement, pondérations et gestion des valeurs manquantes ;
6. description des distributions ;
7. modèle de référence ;
8. modèle augmenté ;
9. validation temporelle, géographique ou externe ;
10. tests de robustesse et analyses de sensibilité ;
11. limites d'identification et explications concurrentes ;
12. archivage des scripts, versions, paramètres, journaux et résultats agrégés.

Les études transversales, panels individuels, séries temporelles et panels pays ne répondent pas aux mêmes questions. Les résultats doivent être étiquetés comme descriptifs, associatifs, prédictifs ou causaux. Le vocabulaire causal est réservé aux designs et hypothèses d'identification appropriés.

## 9. Réfutabilité et critères de réussite

La Psychobusiness doit pouvoir échouer sur des tests précis. Une hypothèse d'information incrémentale sera affaiblie ou rejetée si, dans des validations adéquates :
- les mesures distributionnelles n'améliorent pas la performance hors échantillon ;
- le gain disparaît face à des références correctement spécifiées ;
- les résultats ne se reproduisent pas dans les échantillons ou périodes annoncés ;
- les mesures sont instables, non comparables ou insuffisamment valides ;
- les associations sont expliquées par la composition, la sélection, les tendances ou des variables omises plausibles ;
- les résultats dépendent de choix arbitraires de discrétisation, pondération ou spécification.

Un résultat nul ou contradictoire est un résultat scientifique à conserver. Il ne doit pas être masqué par une nouvelle définition post hoc du construit.

## 10. Programme de recherche et articulation des travaux existants

Le programme est organisé en volets séparés :

- **WP-I — Fondations conceptuelles :** définitions, périmètre, littérature et propositions.
- **WP-II — Cadre statistique :** « Psychobusiness: A Statistical Framework for Collective Psychological States and Economic Dynamics », à maintenir comme document de référence théorique et statistique, sous réserve de révision par la présente V1.
- **WP-III — Validation empirique ciblée :** protocoles spécifiques, dont PBM-TOGO-001 ; aucune généralisation avant réplication.
- **WP-IV — CES :** analyses sur l'incertitude subjective, le désaccord et les anticipations de dépenses. Les estimations françaises de référence actuellement documentées ne soutiennent pas H1/H2 aux seuils usuels dans les modèles pondérés principaux. Les résultats internationaux restent exploratoires et doivent demeurer distincts du benchmark français.
- **Programme multivarié CES :** structures exploratoires entre connaissances, attitudes, perceptions et anticipations ; il ne justifie pas à lui seul une échelle générale, une typologie universelle ou un indice global.

Les résultats de ces volets ne doivent pas être fusionnés dans un score général ni présentés comme une validation globale de la discipline. Chaque article garde son échantillon, son protocole, ses variables, ses estimations et ses limites.

## 11. Données et infrastructures

Sources envisagées selon disponibilité, licence et comparabilité : CES de la BCE, Afrobarometer, EHCVM, Global Findex, statistiques nationales et séries macroéconomiques documentées. Leur présence dans une liste ne signifie pas qu'elles sont déjà intégrées ou analysées. Toute étude doit établir l'accès effectif, la provenance, la version, les licences, les périodes et les variables comparables.

Les identifiants directs, données personnelles et microdonnées sensibles ne doivent pas être publiés dans les artefacts. Les dépôts doivent privilégier les scripts, métadonnées, agrégats autorisés et instructions de reproduction.

## 12. Gouvernance scientifique et agents spécialisés

L'architecture de travail comprend :
- Agent directeur : planification, coordination, arbitrage et cohérence ;
- Agent théorique : concepts, définitions, propositions et revue des disciplines voisines ;
- Agent épistémologie : originalité, portée, statut des connaissances et critères de preuve ;
- Agent psychométrie : instruments, validité, invariance et mesure ;
- Agent mathématique : formalisation, propriétés et conditions d'identifiabilité ;
- Agent données : provenance, dictionnaires, qualité et comparabilité ;
- Agent économétrie : estimation, inférence, validation et robustesse ;
- Agent critique : réfutation, biais, explications concurrentes et résultats contradictoires ;
- Agent applications : traduction prudente vers les décisions économiques et les outils ;
- Agent d'audit scientifique : vérification indépendante des sources, calculs, codes, affirmations et versions.

Les rôles, entrées, sorties et critères de validation sont définis dans `research_architecture/`. La présence de spécifications ne signifie pas que des agents autonomes persistants sont déjà en fonctionnement. Leur exécution par modèles nécessite un runtime, des accès et une supervision explicitement configurés.

## 13. Éthique, limites et responsabilité

Les états psychologiques sont des mesures imparfaites, dépendantes du contexte, de la langue, de la formulation et du moment. Leur utilisation peut entraîner stigmatisation, surveillance ou manipulation. Les applications doivent respecter la minimisation des données, la confidentialité, la transparence, l'équité et la finalité annoncée. Une prédiction au niveau d'un groupe ne doit pas servir automatiquement à décider du sort d'un individu.

## 14. Conclusion et statut de la V1

La Psychobusiness est ici définie comme un programme de recherche testable centré sur les états psychologiques mesurés, leurs distributions collectives et leurs relations dynamiques avec les phénomènes économiques. Sa contribution éventuelle ne sera établie ni par son nom, ni par l'ampleur de son ambition, ni par une accumulation de modèles, mais par des définitions précises, des mesures valides, des prédictions réfutables, des résultats reproductibles et une valeur ajoutée démontrée.

**Statut final de cette version :** fondation de travail V1. Les définitions, résumés mathématiques et hypothèses sont des propositions à soumettre à revue critique. Aucun résultat empirique présenté dans les travaux associés ne constitue une validation générale de la Psychobusiness.

---

## Références et politique bibliographique

Cette V1 n'intègre pas encore une revue systématique ni une bibliographie exhaustive. Les références devront être ajoutées après vérification de chaque source primaire, de ses métadonnées et de la proposition précise qu'elle soutient. Aucune référence ne doit être créée à partir d'une citation secondaire non contrôlée.


## Annexe A — Protocole statistique minimal pour les études distributionnelles

Cette annexe précise les exigences minimales d'une étude qui prétend tester l'apport propre des caractéristiques distributionnelles collectives. Elle ne remplace pas le protocole spécifique à chaque jeu de données.

### A.1 Unité d'analyse et alignement

Avant toute estimation, le protocole doit déclarer une unité d'analyse primaire unique, par exemple individu-vague, groupe-vague, entreprise-période ou pays-année. La variable cible, les prédicteurs, les covariables et les poids doivent être définis à cette même échelle ou reliés par une règle d'agrégation explicite.

Pour une analyse groupe-temps, chaque ligne représente un groupe g à une période t. Les variables psychologiques collectives sont calculées exclusivement à partir des répondants éligibles du groupe g et de la vague t, avec les poids et le plan d'enquête appropriés. Les résultats économiques doivent être mesurés à une date cohérente avec l'horizon annoncé. Toute information indisponible à la date de prédiction est exclue afin d'éviter la fuite temporelle.

Le protocole doit rapporter le nombre de groupes, de périodes et de cellules groupe-temps, ainsi que les tailles d'échantillon individuelles et effectives par cellule. Le nombre de répondants ne doit pas être confondu avec le nombre d'unités indépendantes pour l'inférence au niveau agrégé.

### A.2 Spécification des modèles emboîtés

Pour une cible Y_{g,t+h}, une architecture comparative possible est :

- M0 : Y expliqué/prédit par les covariables économiques, institutionnelles, démographiques et temporelles préspécifiées ;
- M1 : M0 augmenté par les résumés psychologiques individuels disponibles à l'échelle pertinente ;
- M2 : M1 augmenté par un ensemble préspécifié de statistiques de distribution calculées pour le groupe g à la date t ;
- M3 : M2 augmenté par des retards, interactions ou termes dynamiques préspécifiés.

Les modèles doivent partager la même cible, le même échantillon d'évaluation, le même horizon et le même ensemble d'informations disponibles à la date de prévision. Si l'ajout d'une variable entraîne des observations manquantes, les comparaisons principales doivent être répétées sur un échantillon commun ; les résultats sur échantillons différents sont rapportés séparément.

L'ordre M0–M3 est un dispositif de diagnostic, non une hiérarchie universelle. Dans certains plans, M1 n'est pas estimable ou n'a pas de sens au niveau agrégé. Le protocole doit alors expliquer la comparaison pertinente sans fabriquer une équivalence artificielle.

### A.3 Estimation des statistiques collectives

Pour chaque statistique collective, le dictionnaire doit indiquer : construit ou propriété visée, formule exacte, échelle admissible, pondération, traitement des valeurs manquantes, taille minimale de cellule, sensibilité aux modalités rares et méthode d'estimation de l'incertitude.

Les distributions d'items ordinaux doivent être décrites au minimum par les proportions pondérées de modalités et leur incertitude. Un score moyen ne sera ajouté que si le traitement quasi métrique de l'échelle est justifié. Pour les variables continues, les résumés robustes (quantiles, écart interquartile, médiane) peuvent compléter ou remplacer les moments classiques selon la distribution.

L'entropie discrète est calculée sur une partition explicitée et stable. Les analyses de sensibilité aux regroupements de catégories sont obligatoires lorsque les catégories rares ou la discrétisation peuvent modifier substantiellement le résultat. Une mesure de polarisation doit être choisie sur une justification théorique, et ne doit jamais être renommée « polarisation » si elle ne mesure que la dispersion.

### A.4 Incertitude d'échantillonnage et inférence à deux niveaux

Les statistiques collectives sont des estimations issues d'échantillons. Leur incertitude doit être conservée. Selon le plan de sondage, utiliser les poids de réplication fournis, une linéarisation adaptée ou un bootstrap respectant les strates et grappes. Une rééchantillonnage naïf des individus est inapproprié si le plan est complexe.

Lorsque le nombre de groupes-temps est suffisant, l'inférence au second niveau doit tenir compte de la dépendance pertinente (par exemple regroupement des erreurs au niveau où les chocs sont partagés). Lorsque les groupes sont peu nombreux, les limites des estimateurs asymptotiques et des erreurs-types clusterisées doivent être explicitées ; des méthodes adaptées aux petits nombres de grappes peuvent être nécessaires.

Une analyse en deux étapes qui traite les agrégats estimés comme parfaitement observés risque de sous-estimer l'incertitude. Les solutions possibles incluent l'utilisation de poids de réplication pour propager l'incertitude dans l'ensemble de la procédure, un bootstrap imbriqué respectant le plan ou un modèle hiérarchique conjoint. La méthode retenue doit être documentée et testée par simulation ou sensibilité lorsque cela est faisable.

### A.5 Validation prédictive

Le critère principal d'information incrémentale est défini avant l'analyse comme une différence de performance hors échantillon entre un modèle augmenté et son modèle de référence. La métrique dépend de la cible : erreur quadratique ou absolue pour une cible continue, score de Brier ou log-loss pour une probabilité, métrique de classement pour une cible ordinale ou de rang si elle est justifiée.

La validation doit respecter la structure de dépendance et le temps : séparation chronologique pour les prévisions temporelles, séparation par groupe géographique lorsque la généralisation géographique est revendiquée, et séparation par unité lorsque des observations répétées pourraient autrement apparaître dans les deux ensembles. Toute normalisation, sélection de variables, imputation ou réglage d'hyperparamètres est effectuée dans les plis d'entraînement seulement.

Le rapport fournit la différence de score entre modèles, son incertitude, la distribution des performances sur les plis ou périodes, et les résultats d'une référence simple. Une amélioration sur l'échantillon d'entraînement ou une significativité d'un coefficient ne suffit pas à établir un gain prédictif. L'information mutuelle conditionnelle demeure une caractérisation théorique ou une analyse complémentaire, sauf si son estimateur, sa stabilité et son protocole d'inférence ont été validés pour le cas étudié.

### A.6 Dynamique et interprétation causale

Un modèle dynamique ou avec retards peut améliorer la description ou la prévision sans identifier un effet causal. Toute affirmation causale doit spécifier le traitement ou choc, le résultat, le contrefactuel, les hypothèses d'identification, les facteurs de confusion, la temporalité et les tests de falsification pertinents. La seule présence de retards, d'effets fixes ou d'une antériorité temporelle ne garantit pas l'identification.

À défaut d'une stratégie d'identification crédible, employer les termes « association », « relation conditionnelle » ou « amélioration prédictive », et non « effet » ou « impact causal ».

### A.7 Préspécification et décision

Avant d'accéder aux résultats principaux, archiver : question, hypothèse primaire, cible, unité, horizon, population, critères d'inclusion, variables, transformations, modèles, métrique principale, validation, traitement des valeurs manquantes, tests de robustesse et seuils de décision. Distinguer les analyses confirmatoires des analyses exploratoires.

Les critères de décision doivent inclure la taille minimale d'un gain pertinent, l'incertitude, la stabilité entre périodes/groupes et les coûts de complexité. Un gain statistiquement détectable mais négligeable ou instable ne sera pas décrit comme une contribution prédictive substantielle.

### A.8 Tableau de statut des affirmations

Chaque résultat rapporté reçoit un statut explicite :

- descriptif : caractérise un échantillon ou une distribution ;
- associatif : décrit une relation conditionnelle sans identification causale ;
- prédictif : améliore une métrique sur des données non utilisées pour l'ajustement ;
- causal : repose sur une stratégie d'identification explicitée et défendue.

Aucun résultat ne passe automatiquement d'un statut au suivant.


## Annexe B — Positionnement provisoire par rapport aux champs voisins

Cette matrice sert à organiser la comparaison bibliographique. Elle ne prétend pas établir une frontière disciplinaire définitive ni une priorité historique.

| Champ voisin | Objets et acquis pertinents | Question complémentaire proposée par le programme Psychobusiness | Limite à respecter |
|---|---|---|---|
| Économie comportementale | Décisions économiques, biais, préférences, heuristiques et effets du contexte | Les distributions de plusieurs états psychologiques dans une population améliorent-elles la compréhension ou la prévision de résultats agrégés ? | Ne pas revendiquer comme nouveau l'effet d'un biais individuel déjà documenté |
| Psychologie économique | Relations entre processus psychologiques et comportements économiques | Quelle information est perdue lorsque l'on résume les états psychologiques par des moyennes ou scores individuels ? | Le domaine couvre déjà un vaste ensemble de relations psychologie-économie |
| Recherche sur les anticipations subjectives | Mesure des croyances et attentes, hétérogénéité des croyances et décisions des ménages | Les formes de distribution, le désaccord et leurs changements apportent-ils un gain robuste au-delà des niveaux et caractéristiques individuels ? | Ne pas présenter l'usage des anticipations subjectives comme une nouveauté |
| Psychométrie | Construction, validation et comparabilité des mesures | Quelles propriétés de la distribution d'un construit mesuré sont comparables et interprétables entre groupes et périodes ? | Une statistique calculable n'est pas nécessairement un construit valide |
| Statistique des distributions et mesure de la polarisation | Dispersion, inégalité, entropie, polarisation et concentration | Quelles propriétés sont pertinentes pour des états psychologiques et lesquelles prédisent des résultats économiques précis ? | Ne pas confondre dispersion, inégalité, désaccord, polarisation et concentration |
| Économétrie multiniveau et données de panel | Décomposition des variations individuelles, contextuelles et temporelles | Les mesures distributionnelles ajoutent-elles une information distincte des effets individuels, contextuels et temporels ? | Éviter les inférences écologiques et les erreurs-types incompatibles avec le plan |

### B.1 Revendication distinctive à mettre à l'épreuve

La revendication la plus défendable à ce stade est la suivante :

**La Psychobusiness propose un programme intégré de comparaison empirique dans lequel les distributions de construits psychologiques mesurés — et leurs évolutions — sont traitées comme des objets statistiques explicites, puis évaluées pour leur information incrémentale sur des comportements et résultats économiques, au-delà des niveaux individuels et des covariables de référence.**

Cette formulation est une proposition de positionnement, non une preuve d'originalité. Elle devra être confrontée à une revue ciblée des travaux sur les croyances hétérogènes, le désaccord, les distributions d'anticipations, l'économétrie multiniveau et la prévision macroéconomique.

### B.2 Conditions minimales pour soutenir une contribution originale

Une revendication de contribution sera recevable uniquement si le programme démontre au moins :
1. un objet précisément défini qui n'est pas simplement un renommage d'un construit existant ;
2. une mesure adaptée et suffisamment comparable ;
3. une hypothèse qui distingue la contribution distributionnelle des effets de niveau et de composition ;
4. un test qui peut échouer, avec protocole et métrique annoncés ;
5. une validation indépendante ou une réplication dans une population, période ou source distincte ;
6. une comparaison explicite avec les meilleures spécifications issues des champs voisins.

En l'absence de ces éléments, la Psychobusiness doit être décrite comme un cadre de recherche interdisciplinaire en développement, et non comme une discipline ayant établi une théorie distincte.
