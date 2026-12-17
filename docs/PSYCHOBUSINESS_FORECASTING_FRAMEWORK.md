# Psychobusiness — Cadre scientifique de prévision prédictive

**Statut :** document méthodologique de cadrage, version 1.0  
**Date :** 17 décembre 2026  
**Portée :** cadre transversal à intégrer aux travaux théoriques, empiriques, logiciels et éditoriaux de Psychobusiness.  
**Nature des conclusions :** ce document définit un programme de recherche. Il ne constitue pas, à lui seul, une validation empirique de Psychobusiness.

## 1. Définition opérationnelle

La prévision prédictive désigne l'utilisation de méthodes statistiques, probabilistes et algorithmiques pour estimer des valeurs, des distributions ou des événements futurs à partir de données historiques et actuelles. Elle cherche à exploiter les tendances, les dépendances, les régularités et les incertitudes observées, sans confondre projection et certitude.

Dans Psychobusiness, cette démarche est étendue à l'étude des mécanismes psychologiques, sociaux et économiques qui influencent les perceptions, les anticipations, les décisions et les comportements. L'objet n'est donc pas seulement de projeter une variable financière : il est d'évaluer si des informations psychologiques et comportementales mesurées apportent une information prédictive supplémentaire sur des résultats économiques observables.

Une prévision n'est pas une intuition, une extrapolation arbitraire ni une simple corrélation présentée comme une loi. Elle doit être confrontée à des données qui n'ont pas servi à son estimation, comparée à des références simples et évaluée dans des conditions reproductibles.

## 2. Objet scientifique de Psychobusiness

Psychobusiness étudie les relations entre trois ensembles :

1. **États psychologiques et représentations collectives** : perceptions de la situation économique, confiance, inquiétude, optimisme, pessimisme, attentes, sentiment de contrôle, perception des risques et représentations de l'avenir.
2. **Comportements et décisions** : consommation, épargne, investissement, recours au crédit, création ou développement d'activité, intentions d'achat, décisions d'embauche, prise de risque et ajustements de comportement.
3. **Résultats économiques et organisationnels** : dépenses, épargne effective, activité, emploi, revenus, ventes, investissement, défaut, création/cessation d'entreprise et indicateurs macroéconomiques.

Ces ensembles sont liés à des facteurs de contexte : prix, inflation, taux d'intérêt, emploi, politiques publiques, conditions de financement, saisonnalité, chocs, institutions et caractéristiques des populations. Les variables psychologiques ne doivent jamais être interprétées indépendamment de ces conditions.

### 2.1. Une ambition plus large que la prévision financière

La prévision financière est un domaine d'application, non la définition exhaustive de Psychobusiness. Le programme doit aussi étudier :

- les mécanismes par lesquels les perceptions deviennent des intentions puis des comportements ;
- les écarts entre attentes déclarées et réalisations ;
- l'hétérogénéité des réactions entre groupes et contextes ;
- la formation, la diffusion et la transformation des anticipations collectives ;
- la stabilité ou la rupture des relations psychologiques et économiques dans le temps ;
- les conditions dans lesquelles les mesures psychologiques améliorent réellement une prévision.

## 3. Formalisation générale

On peut représenter la cible prédictive par :

\[
P(Y_{t+h}\mid X_t, M_t, \Psi_t, C_t, \mathcal{I}_t)
\]

où :

- (Y_{t+h}) désigne le résultat à prévoir à l'horizon (h) ;
- (X_t) regroupe les informations économiques et comportementales observées à la date (t) ;
- (M_t) représente les mesures psychologiques observées ou estimées ;
- \(\Psi_t\) représente les structures, distributions ou mécanismes psychologiques collectifs étudiés ;
- (C_t) représente le contexte institutionnel, démographique et macroéconomique ;
- \(\mathcal{I}_t\) représente l'information effectivement disponible à la date de prévision ;
- (h) est l'horizon de prévision.

La notation (P(\cdot)\) rappelle que la cible pertinente peut être une distribution conditionnelle et non seulement une valeur ponctuelle. Une prévision utile doit, lorsque les données le permettent, communiquer une estimation centrale, un intervalle ou une distribution d'incertitude.

Cette formulation est un cadre général. Les variables effectivement incluses doivent être déterminées par le protocole de chaque étude, les dictionnaires des sources et la disponibilité temporelle réelle des données.

## 4. Mesurer les états psychologiques collectifs

Les réponses individuelles ne doivent pas être automatiquement assimilées à un état psychologique collectif homogène. Une moyenne peut masquer une polarisation, une asymétrie ou des sous-populations ayant des perceptions opposées.

Selon la qualité des items et les propriétés des échantillons, les mesures candidates peuvent inclure :

- moyenne et médiane ;
- variance et écart-type ;
- quantiles et asymétrie ;
- dispersion et polarisation ;
- entropie, lorsque la distribution et les catégories permettent une interprétation défendable ;
- proportions d'individus dans des catégories de réponse ;
- facteurs latents, seulement si la structure de mesure est suffisamment étayée ;
- indicateurs de transition entre états, lorsque des données longitudinales adéquates existent.

Ces mesures ne sont pas interchangeables. Leur choix doit être justifié par le niveau de mesure, la distribution des réponses, le plan d'échantillonnage et la question scientifique. Un indice composite global ne doit pas être construit par simple addition de variables hétérogènes.

## 5. Trois questions scientifiques à distinguer

Toute étude doit séparer explicitement :

### Q1 — Mesurabilité

Les dimensions psychologiques ciblées sont-elles observables et mesurables de manière suffisamment fiable dans la source considérée ? Cela implique l'examen des items, de leur formulation, de leur codage, des non-réponses, des poids, des effets de plan et, lorsque cela est pertinent, de la cohérence interne et de l'invariance de mesure.

### Q2 — Information explicative ou associative

Les mesures psychologiques présentent-elles des associations reproductibles avec les comportements ou résultats économiques ? Les associations doivent être caractérisées par leur ampleur, leur incertitude, leur stabilité et leur dépendance au contexte.

Une association, même robuste, ne démontre pas à elle seule un mécanisme causal.

### Q3 — Gain prédictif

Les mesures psychologiques améliorent-elles les prévisions de résultats futurs par rapport à des modèles de référence qui utilisent déjà l'information économique disponible ? Le gain doit être démontré hors échantillon, sur des périodes ou groupes non utilisés pour ajuster le modèle.

Une variable peut être associée à un résultat sans améliorer la prévision. À l'inverse, un prédicteur utile n'est pas nécessairement une cause.

## 6. Architecture de comparaison des modèles

Chaque étude prédictive doit comparer les informations psychologiques à des références transparentes et suffisamment fortes.

- **M0 — Référence naïve :** persistance, moyenne historique ou autre règle simple adaptée à la cible.
- **M1 — Référence économique :** variables économiques et comportementales disponibles à la date de prévision.
- **M2 — Extension psychologique :** M1 augmenté des mesures psychologiques préspécifiées.
- **M3 — Modèle enrichi :** interactions, non-linéarités ou structures supplémentaires justifiées par une hypothèse et évaluées avec une procédure de validation qui limite le surajustement.

Les étiquettes M0–M3 sont un cadre de comparaison, non une obligation d'utiliser quatre modèles identiques dans toutes les études. Les définitions exactes, variables, transformations et hyperparamètres doivent être consignés avant l'évaluation finale.

La complexité supplémentaire n'est justifiée que si elle apporte un gain reproductible et pertinent. En l'absence de gain, le modèle plus simple doit être privilégié.

## 7. Validation prédictive et prévention des fuites d'information

Le protocole minimal comprend :

1. séparation stricte entre informations disponibles à la date de prévision et informations révélées ultérieurement ;
2. validation temporelle, de préférence par origine glissante lorsque la structure des données le permet ;
3. réglage des hyperparamètres à l'intérieur des seuls échantillons d'entraînement ;
4. validation imbriquée lorsque la sélection de modèle ou de variables le nécessite ;
5. comparaison à M0 et M1 ;
6. évaluation sur des périodes, vagues ou groupes tenus à l'écart ;
7. intervalles d'incertitude et calibration lorsque la cible probabiliste le permet ;
8. analyses de sensibilité, de stabilité et de dérive ;
9. journalisation des exclusions, versions de données, paramètres et graines aléatoires ;
10. publication des résultats négatifs et des échecs de réplication.

Les découpages doivent respecter le plan d'enquête, les grappes, les poids et la dépendance temporelle. Une validation aléatoire conventionnelle peut être inadéquate lorsque les observations sont temporellement dépendantes ou que des unités liées se retrouvent des deux côtés de la séparation.

## 8. Mesures de performance

Les métriques doivent correspondre à la nature de la cible :

- **Cible continue :** MAE, RMSE, erreur relative si elle est pertinente, et comparaison à la référence.
- **Cible binaire ou catégorielle :** log-loss, score de Brier, AUC en complément et mesures de calibration adaptées.
- **Prévision probabiliste ou distributionnelle :** score probabiliste propre, couverture des intervalles et calibration.
- **Prévision de séries temporelles :** erreurs par horizon, stabilité entre fenêtres et performance face aux ruptures.

Aucune métrique isolée ne suffit. Les résultats doivent inclure l'incertitude des différences de performance et leur pertinence substantielle. Un gain statistique faible ne doit pas être présenté comme une amélioration opérationnelle majeure.

## 9. Prévision, explication et causalité : trois niveaux distincts

| Niveau | Question | Ce qui peut être conclu |
|---|---|---|
| Description | Que constate-t-on ? | Distribution, évolution, différences observées |
| Association / explication statistique | Quelles variables covarient ? | Relations conditionnelles et régularités observées |
| Prévision | Que peut-on anticiper avec l'information disponible ? | Performance hors échantillon dans un domaine de validité défini |
| Causalité | Que changerait une intervention sur un facteur ? | Effet causal uniquement avec une stratégie d'identification appropriée |

Un bon score prédictif ne démontre ni causalité ni universalité. Les conclusions causales exigent une question causale explicite, un estimand, des hypothèses d'identification et une stratégie adaptée (expérimentation, quasi-expérimentation ou autre méthode défendable).

## 10. Domaine de validité, dérive et incertitude

Les relations apprises peuvent changer avec l'inflation, les politiques publiques, les institutions, les crises, les technologies, les générations ou les conditions d'enquête. Le modèle doit donc être surveillé pour :

- dérive des distributions des variables ;
- dérive de la relation entre prédicteurs et cible ;
- changements de formulation ou de mode de collecte ;
- changements de composition de l'échantillon ;
- ruptures économiques et institutionnelles ;
- détérioration de la calibration ou des performances.

Lorsque le contexte sort du domaine d'apprentissage, le système doit signaler la limite, élargir l'incertitude ou s'abstenir de produire une prévision trop précise.

## 11. Application au contexte togolais et africain

Les données d'Afrobarometer, de l'EHCVM, de Global Findex et les séries macroéconomiques officielles peuvent contribuer au programme, mais elles ne sont pas automatiquement fusionnables.

Avant toute analyse, chaque source doit faire l'objet d'un contrat de données documentant :

- producteur, version, pays, période et population cible ;
- plan d'échantillonnage, poids, strates et grappes ;
- unité d'observation et identifiants disponibles ;
- dictionnaire, libellés et codages ;
- disponibilité réelle des variables et des vagues ;
- règles de confidentialité et conditions d'accès ;
- transformations, harmonisations et ruptures de comparabilité.

Les données agrégées de sources différentes ne doivent pas être fusionnées comme si elles décrivaient les mêmes individus. Les analyses multi-sources doivent préciser leur niveau d'inférence et leur stratégie d'harmonisation.

## 12. Règles de rédaction et de communication

Toute publication ou rapport doit indiquer :

- la cible et l'horizon exacts ;
- la date à laquelle la prévision aurait été produite ;
- les informations réellement disponibles à cette date ;
- le protocole de validation et les modèles de référence ;
- les métriques, incertitudes et résultats négatifs ;
- les limites de généralisation ;
- la distinction entre association, prévision et causalité.

Il faut éviter les formulations « Psychobusiness prédit l'économie » ou « la psychologie détermine l'économie » lorsqu'elles excèdent les résultats disponibles. Préférer une formulation vérifiable : « Dans ce jeu de données, pour cette cible et cet horizon, l'ajout des mesures psychologiques a amélioré / n'a pas amélioré la performance hors échantillon par rapport à la référence spécifiée. »

## 13. Critères de progression scientifique

Le programme ne sera considéré comme empiriquement étayé que si plusieurs conditions convergent :

1. mesures valides et documentées ;
2. résultats reproductibles sur des données réelles ;
3. gain prédictif hors échantillon face à des références pertinentes ;
4. robustesse aux choix raisonnables de spécification ;
5. réplication sur d'autres périodes, populations ou sources indépendantes ;
6. domaine de validité clairement délimité ;
7. résultats négatifs et limites rendus publics.

Un résultat simulé démontre le comportement d'un algorithme sous un mécanisme simulé ; il ne prouve pas que ce mécanisme existe dans la population réelle. Les résultats exploratoires ne deviennent pas confirmatoires par leur seule répétition.

## 14. Documents de référence internes

Ce cadre doit être lu avec les protocoles et audits empiriques du dépôt, notamment :

- `docs/EMPIRICAL_ANALYSES_STATUS_2026-12-12.md` ;
- `docs/ECONOMIC_IDENTIFICATION_AUDIT.md` ;
- `docs/psychobusiness_loco_cca_temporal.md` ;
- `docs/psychobusiness_regularized_cca_temporal.md` ;
- les contrats et audits de données propres à Afrobarometer, EHCVM et Global Findex.

Ces documents ont des statuts différents. Leurs résultats ne doivent pas être fusionnés sans vérifier leur échantillon, leur version, leur cible, leur protocole et leur statut de validation.

---
**Conclusion :** Psychobusiness est un programme d'étude des interactions entre psychologie collective, comportements et économie. La prévision prédictive en est une composante importante, mais sa valeur scientifique dépend de la mesure, de la validation indépendante, de la comparaison à des références et de la délimitation honnête de ce que les données permettent de conclure.
