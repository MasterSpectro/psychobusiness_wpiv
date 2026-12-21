# Psychobusiness : fondements interdisciplinaires et architecture méthodologique

**Version :** 1.0 — 17 décembre 2026  
**Statut :** cadre méthodologique de recherche proposé ; validation empirique progressive requise  
**Périmètre :** programme scientifique Psychobusiness, pilote Togo, documentation et spécifications des pipelines WPIV.

## Résumé

Psychobusiness est conçu comme un programme interdisciplinaire visant à étudier les mécanismes psychologiques, sociaux et économiques qui influencent les comportements et les phénomènes économiques. Il articule mesure descriptive, analyse explicative, identification causale lorsque les conditions le permettent, prédiction et prospective. Il ne se réduit ni à un outil de prévision financière ni à une nouvelle étiquette appliquée à des méthodes existantes.

Sa contribution éventuelle devra être établie par des constructions théoriques explicites, des mesures valides, des hypothèses réfutables, des comparaisons équitables avec les approches de référence et des validations reproductibles. Aucune originalité disciplinaire, validité d'indice ou supériorité prédictive n'est présumée.

## 1. Positionnement et objet scientifique

L'objet de Psychobusiness est l'étude des interactions entre dispositions et perceptions individuelles, contextes sociaux, contraintes matérielles, institutions et comportements économiques. Les phénomènes étudiés peuvent concerner notamment la consommation, l'épargne, l'endettement, l'emploi, les anticipations, la vulnérabilité et l'adaptation aux chocs.

Le programme poursuit quatre objectifs complémentaires :

1. Décrire les distributions, évolutions et inégalités des perceptions et comportements.
2. Étudier les relations et mécanismes susceptibles de relier les facteurs psychologiques, sociaux et économiques aux comportements.
3. Évaluer si ces facteurs améliorent la prévision d'événements ou de résultats observables.
4. Construire des projections et scénarios conditionnels utiles à la réflexion stratégique et aux politiques publiques.

Psychobusiness mobilise des disciplines établies. Il ne prétend pas les remplacer. Son éventuelle originalité résidera dans une intégration théorique et empirique cohérente, dans la qualité de ses mesures, dans ses protocoles de validation et dans la démonstration d'une valeur ajoutée qui ne soit pas déjà fournie par les méthodes existantes.

## 2. Six fondements disciplinaires

### 2.1 Psychologie économique
Étudie les perceptions, croyances, attentes, émotions, préférences, représentations du risque et processus cognitifs associés aux décisions économiques. Les construits psychologiques doivent être définis avant leur mesure et distingués des réponses observées.

### 2.2 Économie comportementale
Étudie les écarts entre les modèles de décision normatifs et les comportements observés, notamment sous contraintes d'information, de temps, de ressources ou d'attention. Les biais ou mécanismes comportementaux ne doivent pas être attribués à une population sans mesure adaptée.

### 2.3 Économétrie
Fournit des méthodes d'estimation des relations économiques, de traitement des données transversales, longitudinales et temporelles, ainsi que des stratégies d'identification. Une association économétrique ne constitue pas automatiquement un effet causal.

### 2.4 Statistique et psychométrie
Contribuent à l'échantillonnage, à l'estimation, à la quantification de l'incertitude, à la construction d'échelles, à l'analyse de variables latentes et à l'évaluation de la qualité des mesures. La psychométrie est nécessaire lorsque l'objet est un construit latent mesuré par plusieurs items.

### 2.5 Science des données et apprentissage automatique
Fournissent des outils de préparation, d'intégration, de modélisation, de détection de structures et de validation prédictive. Leur utilisation est conditionnée par la qualité, la représentativité, la taille et la structure des données. Une augmentation du volume de données ne garantit pas une amélioration des performances.

### 2.6 Prévision et prospective
La prévision estime des résultats futurs à partir d'informations disponibles à une origine donnée. La prospective explore plusieurs futurs plausibles sous des hypothèses explicites. Ces démarches se complètent mais ne sont pas équivalentes : un scénario conditionnel n'est pas une prévision ponctuelle et une simulation n'est pas une observation.

Ces six fondements sont transversaux : aucun ne correspond exclusivement à un seul niveau de connaissance.

## 3. Trois niveaux scientifiques et une démarche prospective

La notation ci-dessous décrit la nature de la question scientifique, non la famille de variables utilisée.

| Niveau | Question | Produits possibles |
|---|---|---|
| **M0 — Descriptif** | Que constate-t-on ? | Distributions, tendances, profils, indices descriptifs, comparaisons |
| **M1 — Explicatif et identification** | À quels facteurs le phénomène est-il associé et quels mécanismes ou effets peut-on identifier ? | Associations ajustées, modèles multiniveaux, médiation, stratégies causales justifiées |
| **M2 — Prédictif** | Que peut-on anticiper à partir des informations disponibles ? | Probabilités, classifications, prévisions ponctuelles ou probabilistes, évaluations hors échantillon |

La prospective constitue une démarche complémentaire qui mobilise les résultats de M0, M1 et M2 pour construire des trajectoires conditionnelles et des scénarios. Elle ne transforme pas une hypothèse en fait et ne doit pas être présentée comme une quatrième preuve empirique.

**Règles de non-confusion :**
- Une variable associée à un résultat dans M1 n'améliore pas nécessairement la prédiction en M2.
- Une bonne performance prédictive ne démontre pas un mécanisme causal.
- Une simulation démontre les conséquences des hypothèses programmées, pas la réalité de ces hypothèses.
- Un indice calculé n'est pas, de ce seul fait, un construit psychologique validé.

## 4. Six familles de modèles

Les familles sont des catégories de méthodes complémentaires et non des compartiments exclusifs. Le choix d'un modèle doit être motivé par la cible, le plan de données, la fréquence, l'horizon, la taille effective de l'échantillon et les hypothèses vérifiables.

### A. Modèles de séries temporelles
Naïf, naïf saisonnier, moyenne historique, moyennes mobiles, ETS, ARIMA, SARIMA, modèles structurels et modèles à espace d'état. Ils servent à analyser des observations ordonnées dans le temps. ARIMA n'intègre pas automatiquement toute saisonnalité ; un terme saisonnier ou une autre spécification doit être justifié. Les comparateurs simples sont obligatoires.

### B. Modèles économétriques
Régressions linéaires et régularisées, modèles logistiques et multinomiaux, modèles de panel, VAR et modèles à correction d'erreur lorsque les propriétés des séries et les conditions d'identification le permettent. Une régression logistique estime typiquement une probabilité de classe ou d'événement, non une valeur continue sans transformation appropriée.

### C. Apprentissage automatique
Random Forest, gradient boosting, XGBoost ou équivalents, SVM et réseaux neuronaux. La complexité doit être proportionnée au volume et à la structure des données. Les transformations, sélections de variables et réglages sont ajustés dans les seules données d'entraînement de chaque pli.

### D. Modèles probabilistes et de risque
Modèles bayésiens, modèles de survie, modèles de transition entre états, régressions probabilistes et modèles hiérarchiques. Ils permettent de représenter l'incertitude, les événements, les durées et l'hétérogénéité. La calibration des probabilités doit être évaluée.

### E. Modèles de scénarios et de simulation
Monte-Carlo, analyses de sensibilité, scénarios conditionnels, simulations de chocs et modèles dynamiques de systèmes. Les hypothèses, distributions d'entrée, dépendances et règles de transition doivent être documentées. Les sorties sont des conséquences conditionnelles du modèle, non des observations.

### F. Modèles hybrides et combinaisons
Économétrie + apprentissage automatique, séries temporelles + variables comportementales, modèles bayésiens + enquêtes, combinaisons et ensembles de prévisions. Une combinaison ne sera retenue que si elle apporte un gain robuste face à des références simples, sur des échantillons et origines identiques.

## 5. Comparaison centrale : économique, comportemental et hybride

Pour tester la valeur ajoutée des facteurs comportementaux, Psychobusiness préspécifie trois blocs de prédicteurs :

| Modèle comparatif | Contenu |
|---|---|
| **P0 — Économique** | Variables économiques et sociodémographiques pertinentes : revenu, emploi, prix, consommation, éducation, contexte et autres variables disponibles |
| **P1 — Comportemental** | Perceptions, confiance, attentes, attitudes et comportements mesurés |
| **P2 — Hybride** | Combinaison des blocs P0 et P1 |

Les blocs doivent être définis avant l'évaluation, avec une cible et un estimand prédictif explicites. Les trois modèles utilisent autant que possible les mêmes observations, les mêmes origines de prévision, les mêmes règles de prétraitement et un budget de réglage comparable. Les références naïves et les modèles de base pertinents sont ajoutés comme challengers.

Hypothèse principale : **l'ajout de variables psychologiques et comportementales aux variables économiques traditionnelles améliore-t-il de manière mesurable, robuste et reproductible la prévision d'un phénomène économique ou social ?**

Cette hypothèse peut être rejetée, confirmée pour certaines cibles seulement ou dépendre du contexte et de l'horizon. Un gain moyen isolé ne suffit pas : il faut examiner sa stabilité entre origines, sous-groupes, choix de poids, spécifications et sources indépendantes.

Pour les résultats continus, rapporter notamment MAE et RMSE. Pour les probabilités, rapporter des scores propres (Brier, log-loss), la calibration et, lorsque pertinent, AUC-ROC ou AUC-PR. Présenter les incertitudes et les différences de performance, pas uniquement un classement ponctuel.

## 6. Horizons temporels : prévision et prospective

Les horizons ci-dessous sont des conventions opérationnelles de Psychobusiness, pas des normes universelles. Ils doivent être adaptés à la fréquence et à la disponibilité réelle des observations.

| Horizon | Intervalle opérationnel | Questions typiques |
|---|---:|---|
| Très court terme | Jusqu'à 3 mois | Signaux conjoncturels, indicateurs à fréquence élevée |
| Court terme | Plus de 3 à 12 mois | Évolution immédiate des prix, de la confiance ou de certains comportements |
| Moyen terme | Plus de 1 à 3 ans | Tendances économiques et comportementales intermédiaires |
| Long terme | Plus de 3 à 10 ans | Transformations structurelles et trajectoires socio-économiques |
| Très long terme | Au-delà de 10 ans | Mutations démographiques, sociales, institutionnelles et économiques |

Les frontières exactes peuvent être ajustées selon le calendrier d'observation, mais toute modification doit être versionnée et documentée. La prospective stratégique est **transversale** : elle peut porter sur 5, 10, 20, 30 ans ou davantage et ne constitue pas simplement une catégorie de prévision supplémentaire.

Il faut distinguer :
- **Prévision** : estimation d'un résultat futur à partir d'informations disponibles à l'origine, avec une évaluation rétrospective possible.
- **Projection conditionnelle** : trajectoire obtenue sous des hypothèses explicites (par exemple, croissance, inflation ou politique inchangées).
- **Scénario prospectif** : description cohérente d'un futur possible parmi plusieurs futurs.
- **Simulation** : calcul des conséquences des règles et paramètres spécifiés.

Plus l'horizon est éloigné, plus les incertitudes structurelles, les changements de régime et les hypothèses dominent. Les projections à long terme doivent donc privilégier les plages, sensibilités et scénarios conditionnels plutôt qu'une valeur ponctuelle artificiellement précise.

La fréquence des données limite la fréquence des prévisions : deux vagues d'enquête espacées ne permettent pas de fabriquer une série mensuelle comportementale par interpolation. Les séries d'enquête transversales répétées ne sont pas des panels individuels.

## 7. Indicateurs et indice Psychobusiness : protocole de validation

Les dimensions candidates peuvent inclure :
- perception de la situation économique ;
- confiance et anticipations économiques ;
- pression ou contraintes financières ressenties ;
- capacité d'adaptation aux chocs ;
- orientation et comportements d'épargne ;
- vulnérabilité comportementale.

Ce sont des **construits candidats**, pas des indices validés. Chaque dimension nécessite une définition conceptuelle, un domaine de contenu, des items ou variables observables, une règle de codage et une population de référence.

Trois objets doivent rester distincts :
1. **Indicateur observé** : variable directement mesurée ou statistique dérivée.
2. **Échelle psychométrique** : instrument conçu pour mesurer un construit latent au moyen d'items, dont la structure et les propriétés doivent être étudiées.
3. **Indice composite** : agrégation de plusieurs variables ou dimensions selon une règle explicite, avec analyse de sensibilité aux pondérations.

Le processus de validation inclut, selon le construit : validité de contenu, structure factorielle, cohérence et fidélité adaptées, validité convergente et discriminante, invariance de mesure entre groupes ou périodes, stabilité temporelle et sensibilité aux changements. Une forte cohérence interne ne suffit pas à démontrer la validité.

Ne pas agréger automatiquement les dimensions en un score global. La pondération, la direction, la gestion des données manquantes, la comparabilité et l'interprétation doivent être justifiées. L'incertitude de mesure doit être propagée dans les analyses explicatives et prédictives lorsque cela est faisable.

## 8. Conditions de validité et garde-fous

### 8.1 Données et représentativité
Documenter la population cible, le plan d'échantillonnage, les pondérations, les strates, les grappes, les non-réponses, l'attrition, les changements de questionnaire et les limites d'accès. Un échantillon volumineux mais biaisé ne garantit pas une inférence valide.

### 8.2 Temps et fuite d'information
Pour chaque origine de prévision, une variable n'est admissible que si sa valeur et sa version étaient réellement disponibles à cette date. Distinguer période de référence, date d'entretien, publication, disponibilité, téléchargement et révision. Utiliser des validations chronologiques et des transformations ajustées uniquement sur l'entraînement.

### 8.3 Causalité
Toute interprétation causale requiert un estimand, un graphe ou une justification du mécanisme, des hypothèses d'identification et des analyses de sensibilité. Le contrôle statistique d'un ensemble de covariables ne garantit pas l'absence de confusion.

### 8.4 Incertitude
Rapporter les incertitudes d'échantillonnage, de mesure, de spécification, de paramètres et de prévision selon le cas. Pour les enquêtes complexes, ne pas assimiler des erreurs-types naïves à une variance conforme au plan de sondage.

### 8.5 Reproductibilité et réfutabilité
Versionner données autorisées, dictionnaires, scripts, paramètres, graines, environnements, manifestes, règles d'exclusion et résultats agrégés. Les données individuelles confidentielles ne doivent pas être commitées. Les hypothèses, critères de succès et critères d'échec doivent être définis avant les analyses confirmatoires.

## 9. Traduction dans les pipelines logiciels

Tout pipeline Psychobusiness qui produit une analyse explicative, une prédiction ou un scénario doit conserver au minimum les éléments suivants :

- identifiant de l'étude, question, cible et population ;
- niveau scientifique M0/M1/M2 et, le cas échéant, statut prospectif ;
- bloc prédictif P0/P1/P2 ;
- familles de modèles et références comparées ;
- sources, versions, empreintes, périodes de référence et dates de disponibilité ;
- fréquence, origine(s), horizon(s), séparation chronologique et embargo ;
- transformations, variables, provenance et règles d'exclusion ;
- pondérations et plan d'échantillonnage lorsqu'ils s'appliquent ;
- métriques, calibration, incertitude et résultats par pli/origine ;
- graine, version de code, environnement et statut de validation ;
- limites, données manquantes et classification de la preuve.

Le pipeline doit refuser ou signaler explicitement une prévision si la date de disponibilité d'une variable est postérieure à l'origine, si une transformation utilise le jeu de test, si les fenêtres cible/prédicteurs se chevauchent avec fuite, ou si la fréquence des données ne permet pas l'horizon demandé.

Les modules de prévision et de simulation doivent étiqueter séparément les sorties observées, estimées, prédites, projetées et simulées. Un scénario ne doit jamais être exporté comme une observation.

## 10. Programme empirique prioritaire pour le Togo

Le Togo constitue le terrain pilote, mais les sources disponibles n'ont pas toutes la même structure :
- Afrobarometer : enquêtes transversales permettant des analyses descriptives et certaines validations géographiques si les variables de plan sont accessibles ; une seule vague ne constitue pas une validation de prévision temporelle.
- EHCVM : potentiel pour l'analyse du bien-être, des ménages et, sous vérification des identifiants, de la cohorte entre éditions. Les vagues saisonnières ne doivent pas être confondues avec un panel de mêmes ménages.
- Global Findex : éditions répétées, mais échantillons transversaux distincts ; ne pas les traiter comme panel individuel.
- BCEAO EDEN et sources macroéconomiques : séries potentiellement utiles, sous contrôle des définitions, fréquences, révisions et dates de disponibilité.
- Rapports INSEED : sources d'indicateurs agrégés et de documentation, pas des microdonnées ménages.

La première étape empirique consiste à établir la couverture temporelle et les contrats de données, puis à sélectionner des cibles réellement observables. La disponibilité de microdonnées ou de séries longues ne doit jamais être présumée. Les analyses exploratoires existantes, y compris les résultats négatifs ou mixtes, doivent rester visibles dans le registre de preuves.

## 11. Hypothèses falsifiables et critères de décision

Exemples d'hypothèses préenregistrables :
- H1 : une ou plusieurs dimensions comportementales présentent une validité de mesure suffisante dans la population et la période étudiées.
- H2 : les variables comportementales sont associées à une cible économique après ajustement défini, sans interprétation causale automatique.
- H3 : P2 améliore les scores prédictifs hors échantillon par rapport à P0 et P1 pour une cible et un horizon spécifiés.
- H4 : le gain de P2 demeure stable dans les analyses de sensibilité et sur une validation temporelle ou externe indépendante.
- H5 : l'amélioration est suffisamment importante pour être utile, et pas seulement statistiquement détectable.

Un résultat nul, négatif, instable ou non répliqué doit être rapporté. Si P2 ne surpasse pas P0, la conclusion doit être limitée à la cible, à la population, aux données, à la période et aux horizons étudiés. Cela ne prouve ni l'inutilité générale des facteurs comportementaux ni la validité générale de Psychobusiness.

## 12. Conclusion et statut scientifique

Psychobusiness est ici défini comme un programme interdisciplinaire en construction, organisé autour de la mesure, de l'explication, de la prédiction et de la prospective. Ses six fondements disciplinaires, ses familles de modèles, ses horizons et ses indicateurs constituent un cadre de travail testable, non une certification de validité.

La question centrale reste empirique : **dans quelles conditions l'intégration de facteurs psychologiques et comportementaux apporte-t-elle une information explicative ou prédictive supplémentaire par rapport aux variables économiques classiques ?**

La réponse doit être établie cible par cible et horizon par horizon, par des mesures valides, des comparaisons équitables, des données admissibles et des réplications indépendantes. La portée scientifique de Psychobusiness dépendra des résultats obtenus, y compris lorsque ceux-ci conduisent à rejeter certaines hypothèses.

## Annexe A — Matrice de décision minimale

| Question | Méthode privilégiée | Validation minimale |
|---|---|---|
| Décrire une perception | Statistiques descriptives, pondérations d'enquête | Contrôle du questionnaire, non-réponses, plan de sondage |
| Étudier une association | Régression adaptée, modèle multiniveau si nécessaire | Spécification, diagnostics, confusion potentielle |
| Identifier un effet causal | Stratégie d'identification justifiée | Hypothèses, placebo/sensibilité, limites |
| Prévoir une valeur continue | Baselines, ETS/ARIMA, régression ou ML selon données | Origines chronologiques, MAE/RMSE, incertitude |
| Prévoir un événement | Logistique, survie, modèles probabilistes/ML | Brier/log-loss, calibration, métriques de classe |
| Explorer un futur conditionnel | Scénarios, sensibilité, Monte-Carlo | Hypothèses explicites, plages, traçabilité |

## Annexe B — Règles de vocabulaire

- **Observé** : directement présent dans les données recueillies.
- **Dérivé** : calculé à partir de données observées selon une transformation documentée.
- **Estimé** : paramètre ou quantité inférée par un modèle.
- **Prédit** : résultat futur ou hors échantillon estimé à partir d'informations disponibles.
- **Projeté** : trajectoire conditionnelle sous hypothèses.
- **Simulé** : résultat produit par un système de règles et d'entrées simulées.
- **Causal** : interprétation soutenue par une stratégie d'identification et ses hypothèses, pas par la seule prédiction ou association.


## 13. Intégration des travaux antérieurs : mesure, distribution, prévision et décision

Les échanges scientifiques antérieurs ont proposé une chaîne de production de connaissance en cinq opérations : (1) mesure des réponses et des états observables ; (2) estimation des distributions individuelles et collectives ; (3) évaluation prédictive ; (4) simulation de trajectoires conditionnelles ; (5) information de la décision. Cette chaîne est une architecture opérationnelle de travail, distincte des niveaux M0–M2 et des blocs comparatifs P0–P2.

La décision ne doit pas être automatisée par le seul score d'un modèle. Elle suppose un contexte institutionnel, une fonction de perte explicite, l'examen des groupes affectés, des contraintes juridiques et une responsabilité humaine identifiable.

Le programme PPM décrit dans le document compagnon formalise l'hypothèse selon laquelle les distributions psychologiques peuvent contenir une information supplémentaire à la moyenne. Il utilise les blocs D0–D3 pour isoler progressivement l'apport des caractéristiques distributionnelles. D0–D3 ne remplacent ni M0–M2 ni P0–P2.

### 13.1 Mesures individuelles et collectives

Une distribution collective peut être construite à partir de réponses individuelles seulement si l'instrument, l'échantillonnage, les poids et le support de réponse le permettent. Les moyennes, dispersions, asymétries, entropies et mesures de désaccord ne sont pas interchangeables. Le document PSYCHOBUSINESS_PSYCHOLOGICAL_DISTRIBUTION_MODEL_V1.md définit les formules candidates et leurs limites.

Les données d'enquête ne donnent pas accès à des relations dyadiques ou à un réseau d'influence A(i,j) si ces relations n'ont pas été recueillies. Toute hypothèse de contagion ou d'influence sociale doit être traitée comme une hypothèse nécessitant un autre dispositif empirique.

### 13.2 Prévision quantitative et mathématiques prédictives

La prévision quantitative combine des cibles clairement définies, des variables admissibles à une origine, un modèle statistique ou algorithmique, une validation temporelle et une quantification de l'incertitude. Le modèle ne doit pas être choisi parce qu'il est sophistiqué, mais parce qu'il améliore une référence crédible et satisfait les diagnostics.

Pour les cibles continues, les erreurs de prévision et leur distribution doivent être examinées. Pour les événements, il faut évaluer les probabilités et leur calibration. Pour les trajectoires longues, les ruptures structurelles et les révisions des séries doivent être considérées. La valeur d'une prévision dépend de son utilité décisionnelle, qui doit être évaluée séparément de sa seule précision statistique.

### 13.3 De la prévision à la décision

Une sortie prédictive peut informer une décision, mais ne détermine pas mécaniquement l'action optimale. Une règle de décision doit expliciter les conséquences des faux positifs et faux négatifs, les coûts, les contraintes, les seuils et les populations concernées. Les recommandations doivent être accompagnées d'une analyse de sensibilité et d'une explication de l'incertitude.

## 14. Historique scientifique et statut des preuves

Les work packages WP I à WP IV et les résultats historiques sont consignés dans PSYCHOBUSINESS_EVIDENCE_LEDGER_AND_WORK_PACKAGE_HISTORY_V1.md. Le registre conserve notamment les résultats rapportés pour WP III (six soldes Camme/INSEE) avec leurs limites : protocole post-résultats, révisions possibles des données, comparaison à la persistance, absence de réplication allemande confirmée et absence de validation indépendante.

Ces résultats ne sont pas présentés ici comme une démonstration de la théorie Psychobusiness. Ils constituent des éléments historiques à réauditer. Les simulations PPM ne sont pas des données empiriques. Les résultats synthétiques doivent rester séparés des observations et des validations hors échantillon.

L'échelle de preuve E0–E5 du registre doit être utilisée pour qualifier chaque résultat : proposition, simulation, analyse exploratoire, validation temporelle, réplication externe ou accumulation de réplications. Aucun résultat ne change de niveau sans artefact vérifiable.

## 15. Programme de recherche Togo et contrats de données

La feuille de route PSYCHOBUSINESS_TOGO_DATA_TO_MODEL_ROADMAP_V1.md décrit les variables candidates, les rôles respectifs d'EHCVM, Afrobarometer, Global Findex, BCEAO EDEN et des sources officielles, ainsi que les couches RAW, HARMONIZED et ANALYTICAL.

La disponibilité d'une source ne signifie pas que ses microdonnées ont été acquises ou analysées. Les enquêtes transversales répétées ne sont pas des panels individuels ; les vagues saisonnières EHCVM ne doivent pas être supposées suivre les mêmes ménages ; les rapports agrégés ne sont pas des microdonnées. Les clés, poids, strates, grappes, licences, versions et dates de disponibilité doivent être audités avant toute analyse.

Les horizons de prévision doivent être limités par la fréquence réelle des observations. Il est interdit de fabriquer une fréquence mensuelle ou annuelle d'indicateurs psychologiques à partir de vagues espacées sans modèle et hypothèses documentés.

## 16. Ordre de développement scientifique et logiciel

L'ordre recommandé est :
1. auditer les sources, les versions, les droits d'accès, les unités statistiques et les métadonnées temporelles ;
2. stabiliser les contrats RAW → HARMONIZED → ANALYTICAL et les dictionnaires ;
3. établir les statistiques descriptives pondérées et la qualité des mesures ;
4. auditer et reproduire les résultats historiques WP III ;
5. valider les caractéristiques distributionnelles PPM sur données appropriées ;
6. établir des baselines et une validation temporelle pour les cibles observables ;
7. comparer P0/P1/P2 et, pour les études PPM, D0/D1/D2/D3 ;
8. seulement ensuite développer les scénarios prospectifs et la couche d'aide à la décision.

Chaque étape peut être bloquée par des limites de données. Le projet doit enregistrer explicitement ces blocages plutôt que les contourner par interpolation, hypothèses cachées ou données synthétiques présentées comme réelles.



## 17. Systèmes dynamiques, physique statistique et horizons historiques longs

Les systèmes dynamiques, la physique statistique, la théorie du chaos et la cliodynamique peuvent enrichir Psychobusiness. Ils ne constituent toutefois ni des lois universelles du comportement humain ni des preuves automatiques de prévisibilité à long terme. Ils sont traités ici comme des cadres théoriques et des familles d'outils complémentaires, mobilisés uniquement lorsqu'une question, des données et un mécanisme les justifient.

### 17.1 Systèmes dynamiques et non-stationnarité

Une représentation dynamique peut distinguer un vecteur d'états observables, des facteurs contextuels et des chocs :

```text
x(t+1) = F[x(t), z(t), θ(t)] + ε(t)
```

où x(t) représente les états étudiés, z(t) le contexte mesuré, θ(t) les paramètres et ε(t) les perturbations. Cette écriture est un schéma de travail, non une équation structurelle déjà identifiée. Les paramètres peuvent évoluer, les relations peuvent changer de régime et les chocs peuvent avoir des effets transitoires ou persistants.

Les modèles discrets, continus, stochastiques, à retards ou à états multiples sont des options concurrentes. Leur choix dépend de la fréquence des données, de la nature des variables et de la possibilité d'identifier les transitions. Une équation dynamique ne doit pas être présentée comme stable sur plusieurs siècles sans preuve de stabilité des mécanismes et des paramètres.

### 17.2 Théorie du chaos : diagnostic de limites, non stabilisation magique

La théorie du chaos peut aider à examiner la sensibilité aux conditions initiales, les attracteurs, les bifurcations et les limites de prévisibilité d'un système non linéaire. Elle ne permet pas, à elle seule, de stabiliser une équation ni de prolonger une prévision déterministe sur des siècles.

Avant de parler de chaos, il faut distinguer non-linéarité, bruit, changement de régime, instabilité paramétrique et véritable dynamique chaotique. Les diagnostics doivent être adaptés aux séries disponibles et comparés à des processus nuls plausibles ; une apparence irrégulière ne prouve pas le chaos.

Lorsque la sensibilité aux conditions initiales est établie, l'horizon de prévisibilité peut être limité même si le modèle décrit correctement certaines dynamiques. La sortie pertinente devient alors probabiliste ou scénarisée, avec des incertitudes qui s'élargissent dans le temps.

### 17.3 Physique statistique et phénomènes collectifs

La physique statistique offre des concepts utiles pour étudier des distributions, des interactions locales, des paramètres d'ordre, des phénomènes d'agrégation, des cascades et d'éventuelles transitions de régime. Les analogies avec les systèmes de particules sont méthodologiques : les personnes disposent d'intentions, d'informations, d'institutions et d'une capacité d'adaptation qui ne se réduisent pas au comportement de particules physiques.

Une transition de phase sociale ou économique ne doit être affirmée qu'après avoir défini :
- le système et ses frontières ;
- les unités et interactions observables ;
- le paramètre de contrôle et le paramètre d'ordre ;
- les signatures empiriques attendues ;
- les explications concurrentes, notamment changement de composition, choc commun ou artefact de mesure.

La métaphore de « masse critique » ne fournit pas un seuil numérique universel. Les seuils doivent être estimés dans un système précis, avec incertitude et tests de sensibilité.

### 17.4 Réseaux, influence et acteurs atypiques

Un individu atypique n'est pas nécessairement influent. Une influence disproportionnée dépend potentiellement de la position dans le réseau, de la centralité pertinente, de la crédibilité, de l'accès aux ressources, du pouvoir institutionnel, de la visibilité et de l'exposition des autres acteurs.

Les effets individuels peuvent être négligeables dans un agrégat, tandis que certains acteurs peuvent modifier les trajectoires lorsqu'ils occupent une position stratégique. Il faut donc distinguer atypicité statistique, pouvoir d'influence, diffusion et propagation systémique. Les modèles de réseau exigent des liens observés et datés ; des données agrégées sans relations dyadiques ne permettent pas de reconstruire un réseau réel.

### 17.5 Cliodynamique et histoire quantitative

La cliodynamique et l'histoire économique quantitative peuvent aider à étudier les interactions de long terme entre démographie, ressources, inégalités, institutions, élites, capacité étatique, conflits, innovations et transformations sociales. Elles fournissent des cadres comparatifs et des hypothèses à tester, non une horloge historique universelle.

Les cycles observés dans certains contextes ne doivent pas être généralisés à toutes les sociétés. Les séries historiques sont souvent hétérogènes, incomplètes et affectées par des changements de définition, de frontières, de sources et de qualité documentaire. Toute analyse doit dater les événements, documenter les proxys, comparer des explications concurrentes et signaler les ruptures de mesure.

### 17.6 Taille d'échantillon et stabilité collective

Il n'existe pas de taille minimale universelle de population ou d'échantillon à partir de laquelle les variations individuelles « s'annulent » et un modèle collectif devient stable. La précision d'une proportion sous échantillonnage aléatoire simple est une question différente de la stabilité des paramètres, de la calibration et de la performance prédictive d'un modèle.

La taille effective dépend notamment du plan de sondage, des pondérations, des grappes, de la dépendance entre observations, de la rareté des événements, de l'hétérogénéité et de la qualité de mesure. Un seuil opérationnel doit être déterminé par des diagnostics préspécifiés : stabilité des estimands et des paramètres, sensibilité à la composition, analyses par sous-échantillons, validation temporelle ou géographique, incertitude des prédictions et taux d'échec des modèles. Les seuils obtenus ne valent que pour la cible, le contexte et le protocole étudiés.

### 17.7 Réflexivité : prévisions scellées et prévisions diffusées

L'absence de connaissance de la prévision par la population n'est pas une condition générale de validité. Il faut distinguer au minimum :
- une prévision scellée ou non diffusée, qui sert de référence prospective ;
- une prévision communiquée, avec mesure de l'exposition réelle ;
- la compréhension, la crédibilité et l'usage de cette information ;
- les réactions comportementales et institutionnelles après exposition.

La diffusion peut renforcer, affaiblir ou ne pas modifier la dynamique prévue. Le sens et l'ampleur de la rétroaction doivent être mesurés plutôt que supposés. Une comparaison crédible exige, selon le cas, un groupe non exposé, une variation de communication, un calendrier précis ou une autre stratégie d'identification. La connaissance d'une prévision ne provoque pas automatiquement une déviation.

### 17.8 Conséquence pour les prévisions à plusieurs décennies ou siècles

Au-delà des horizons couverts par des observations comparables, Psychobusiness ne doit pas promettre une trajectoire précise de comportements collectifs. Les projections de très long terme doivent être formulées comme des scénarios conditionnels et probabilistes, avec :
- hypothèses explicites sur la démographie, les institutions, les technologies, les ressources et les normes ;
- paramètres variables ou ruptures possibles ;
- plusieurs régimes et trajectoires alternatives ;
- incertitude de mesure, de modèle et de scénario ;
- analyses de sensibilité et points de bascule possibles ;
- séparation stricte entre données historiques, estimations, projections et simulations.

La validation d'un modèle sur quelques années ne justifie pas son extrapolation sur plusieurs siècles. Les horizons lointains servent d'abord à explorer les conséquences d'hypothèses et les vulnérabilités des trajectoires, non à annoncer un futur certain.

### 17.9 Règle d'intégration au programme

Ces cadres ne sont pas ajoutés automatiquement au noyau de chaque étude. Ils deviennent admissibles seulement si le mécanisme visé est mesurable, si les données ont la structure temporelle et relationnelle requise, si les modèles sont comparés à des références plus simples et si leurs prédictions ou implications peuvent être réfutées. La contribution propre de Psychobusiness reste à démontrer par des résultats empiriques reproductibles, et non par l'addition de théories prestigieuses.
