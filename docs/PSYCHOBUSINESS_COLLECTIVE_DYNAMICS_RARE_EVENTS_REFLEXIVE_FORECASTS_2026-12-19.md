# Psychobusiness — protocole de recherche sur les dynamiques collectives, les ruptures et les prévisions réflexives

Date : 19 décembre 2026  
Statut : protocole de recherche à examiner ; aucune hypothèse nouvelle validée et aucun résultat empirique.  
Dépendances : cadre historique/socio-économique/culturel, cadre pluraliste d'inférence, audit d'originalité PPM V2 et contrat H05.

## 1. Objet et décision de cadrage

Ce document précise comment étudier quatre phénomènes qui ne doivent pas être réduits à de simples prédicteurs supplémentaires :

1. les interactions et diffusions entre individus ;
2. les événements rares et les individus atypiques ;
3. les ruptures comportementales et changements de régime ;
4. les effets des prévisions diffusées sur les comportements qu'elles cherchent à prévoir.

Ces phénomènes sont déjà étudiés dans l'économie, la sociologie, l'économétrie des réseaux, la science des systèmes complexes et la méthodologie de la prévision. Leur présence dans Psychobusiness ne constitue donc pas une nouveauté en soi. L'objectif est de déterminer si leur traitement conjoint est nécessaire pour une question empirique délimitée et s'il améliore, de façon répliquée, l'explication ou la prévision.

**Décision centrale :** ne pas développer immédiatement un méga-modèle intégrant toutes ces dynamiques. Construire quatre modules conceptuellement séparés, définir les données minimales et tester leur valeur incrémentale par rapport à des références adaptées.

## 2. Module A — Interactions sociales, réseaux et diffusion

### 2.1 Mécanismes à distinguer

- **Effet contextuel :** les caractéristiques du groupe influencent l'individu, sans que le comportement moyen du groupe soit nécessairement la cause.
- **Effet endogène des pairs :** les comportements des personnes liées influencent le comportement de l'individu.
- **Effets corrélés :** les individus se ressemblent ou agissent de façon similaire parce qu'ils partagent un environnement, une sélection ou des facteurs non observés.
- **Diffusion simple :** une exposition à une source peut suffire à déclencher l'adoption.
- **Diffusion complexe :** l'adoption exige une confirmation, un renforcement ou plusieurs expositions indépendantes.
- **Coordination et cascades :** les décisions dépendent des attentes concernant les décisions des autres, et pas seulement de l'information directe.
- **Hétérogénéité d'influence :** la portée d'un individu dépend de sa position, de la confiance, de la crédibilité, de la visibilité et de la structure des liens ; elle ne se déduit pas de son seul caractère atypique.

Ces mécanismes ne sont pas équivalents. Une similarité entre amis ne prouve pas une influence : elle peut provenir de l'homophilie, de l'environnement commun ou de la simultanéité.

### 2.2 Problème d'identification

Le problème de réflexion de Manski montre qu'il est difficile de distinguer l'influence du comportement des pairs, l'influence des caractéristiques des pairs et les effets communs au groupe. Des données de réseau, des variations exogènes, des chocs différenciés, des panels ou des dispositifs randomisés peuvent améliorer l'identification, mais ne la garantissent pas automatiquement.

Le réseau lui-même peut être endogène : les individus choisissent leurs relations et peuvent modifier celles-ci après un choc ou un changement de comportement. Les liens doivent donc être datés et leur définition préspécifiée.

### 2.3 Données minimales

Pour une étude crédible, il faudrait, selon le mécanisme :
- des identifiants pseudonymisés stables et licitement accessibles ;
- des observations répétées dans le temps ;
- des liens ou groupes de référence mesurés avant ou pendant la période d'intérêt ;
- des dates d'exposition, d'adoption et de comportement ;
- les caractéristiques économiques et contextuelles communes ;
- une documentation de la sélection, des liens manquants et de la confidentialité.

Une enquête transversale sans réseau observé ne permet pas de reconstituer des interactions individuelles réelles. Une variable agrégée de confiance ou de comportement dans une région ne constitue pas un réseau.

### 2.4 Approches possibles

- modèles de réseaux et modèles d'interactions spatiales, si les liens sont observés et le modèle identifié ;
- modèles de durée/événement pour le temps jusqu'à l'adoption ;
- modèles de diffusion simple ou à seuil pour des mécanismes distincts ;
- expériences de terrain ou encouragements randomisés, si éthiques et réalisables ;
- modèles multiniveaux lorsque la structure hiérarchique réelle le justifie ;
- modèles à agents uniquement lorsque les règles micro sont explicites, confrontées à des données et comparées à des références plus simples.

Les modèles à agents ne doivent pas être utilisés pour transformer une hypothèse narrative en mécanisme prétendument démontré. Plusieurs micro-mécanismes peuvent produire les mêmes agrégats (équifinalité).

### 2.5 Critères de test

Comparer un modèle de base sans interaction à des modèles ajoutant séparément les effets contextuels, les interactions de réseau et les mécanismes de seuil. Mesurer la performance prospective et la calibration, mais aussi vérifier si les paramètres d'influence sont identifiables et stables. Les tests doivent inclure des réseaux placebo ou réassignés lorsque cela est approprié, des définitions alternatives des liens et une analyse de sensibilité à la sélection du réseau.

## 3. Module B — Événements rares, individus atypiques et queues de distribution

### 3.1 Distinctions indispensables

- **Observation atypique :** valeur éloignée du centre de la distribution selon une règle définie.
- **Individu atypique :** trajectoire ou profil peu fréquent, sans que cela implique une influence.
- **Événement rare :** événement dont la fréquence est faible dans la population et la période définies.
- **Événement extrême :** réalisation située dans une queue de distribution selon un seuil explicite.
- **Événement systémique :** événement dont les conséquences se propagent ou affectent plusieurs unités.
- **Événement imprévisible avec les informations disponibles :** ne doit pas être requalifié après coup en événement prévisible.

L'atypicité n'est pas synonyme d'importance. Un individu rare peut n'avoir aucune influence collective ; un acteur ordinaire dans une position centrale peut en avoir une grande.

### 3.2 Risques statistiques

Les événements rares entraînent peu d'exemples positifs, une grande incertitude sur les probabilités, une forte sensibilité aux changements de base rate et des compromis difficiles entre faux positifs et faux négatifs. Une bonne exactitude globale peut masquer l'échec total à détecter l'événement. Les probabilités doivent être évaluées et calibrées, et les coûts de décision explicités.

Le rééquilibrage artificiel des classes ou la suréchantillonnage peuvent aider l'apprentissage mais modifient la prévalence apparente ; toute probabilité doit être recalibrée sur une population cible pertinente. Le choix du seuil de décision dépend de l'usage et des coûts, pas d'un seuil universel.

### 3.3 Approches candidates

- modèles binaires adaptés aux faibles fréquences et régularisation ;
- modèles de durée/risque lorsque l'événement est daté ;
- méthodes de valeurs extrêmes uniquement si la variable et le seuil relèvent réellement d'une structure de queue extrême ;
- modèles de changement de régime ou de mélange lorsque l'hypothèse de régimes est justifiée ;
- analyse de scénarios et stress tests pour explorer les conséquences plausibles lorsque la prévision probabiliste est trop fragile.

La planification par scénarios complète la prévision ; elle ne fournit pas une probabilité validée. Les avis d'experts et les scénarios doivent être traçables et soumis à des évaluations rétrospectives quand cela est possible.

### 3.4 Reporting et validation

Rapporter la prévalence de référence, les effectifs positifs, la sensibilité, la spécificité, la précision, le rappel, les courbes précision-rappel, le score de Brier ou log loss, la calibration et les intervalles d'incertitude. L'AUC ROC seule est insuffisante pour un événement très rare. Comparer à des règles de base et à des stratégies de décision explicites.

Évaluer les performances sur plusieurs fenêtres temporelles et sous changements de prévalence. Les intervalles d'incertitude doivent respecter les dépendances et les unités d'échantillonnage. Aucun seuil ne doit être choisi après observation du jeu de test.

## 4. Module C — Ruptures, changements de régime et instabilité

### 4.1 Phénomènes distincts

- changement de niveau ;
- changement de tendance ;
- changement de variance ou de dispersion ;
- changement d'un coefficient ou d'une relation entre variables ;
- changement de composition de la population ;
- changement de mesure ou de questionnaire ;
- transition vers un autre régime dynamique.

Une rupture statistique ne dit pas à elle seule pourquoi la série a changé. Un choc économique, une réforme, une guerre, une pandémie, une modification de questionnaire, une sélection d'échantillon ou une erreur de collecte peuvent produire des signatures différentes mais parfois difficiles à distinguer.

### 4.2 Protocole

1. dater la source et les événements candidats avant d'examiner les résultats lorsque possible ;
2. distinguer les ruptures connues a priori des points de rupture détectés exploratoirement ;
3. choisir les méthodes de détection en fonction de la fréquence, de la dépendance et du type de rupture ;
4. quantifier les fausses alertes et les retards de détection sur des scénarios synthétiques adversariaux ;
5. évaluer les prévisions en temps réel avec uniquement les informations disponibles à chaque origine ;
6. comparer fenêtres glissantes, fenêtres expansives et modèles robustes aux ruptures ;
7. vérifier la stabilité par sous-groupe et la comparabilité des mesures ;
8. interpréter historiquement seulement après triangulation avec des sources externes.

Les simulations adversariales servent à tester le comportement de l'algorithme, pas à établir qu'une rupture réelle a eu lieu ni à valider l'explication historique.

### 4.3 Mesures de performance

Évaluer l'erreur de prévision avant et après rupture, le délai de détection, le taux de fausses alertes, la stabilité des paramètres et la calibration. Une méthode qui détecte rapidement mais produit trop de fausses alertes peut être inutilisable. Une méthode robuste qui réagit plus lentement peut être préférable selon le coût d'action.

## 5. Module D — Prévisions réflexives et rétroaction comportementale

### 5.1 Définition opérationnelle

Une prévision devient réflexive lorsque sa diffusion, sa réception ou son utilisation modifie les croyances, décisions ou interactions des agents et, par conséquent, l'événement prédit. La rétroaction peut être :

- **auto-réalisatrice :** la diffusion accroît la probabilité de l'événement annoncé ;
- **auto-invalidante :** la diffusion réduit sa probabilité ;
- **sans effet détectable :** la prévision n'est pas connue, crue ou suivie ;
- **hétérogène :** certains groupes réagissent, d'autres non, ou réagissent en sens opposés.

La connaissance par la population d'une prévision ne garantit donc pas qu'elle la fera dévier. Il faut observer l'exposition, la compréhension, la confiance, les actions et le résultat.

### 5.2 Schéma causal minimal

Distinguer au minimum :
1. l'information disponible avant la prévision ;
2. la prévision produite ;
3. sa diffusion et son exposition effective ;
4. la croyance ou interprétation des personnes exposées ;
5. les décisions prises en réaction ;
6. le comportement collectif finalement observé.

Le comportement observé après diffusion n'est plus nécessairement le résultat qui aurait été observé sans diffusion. Comparer simplement la prévision à l'événement réalisé peut donc mélanger la qualité du modèle et l'effet de l'intervention informationnelle.

### 5.3 Design empirique prioritaire

Si cela est éthique et faisable, l'effet de la diffusion doit être étudié par un protocole expérimental ou quasi expérimental approprié, sans priver les participants d'une information nécessaire à leur sécurité ou à leurs droits. Exemples possibles : assignation aléatoire de formats d'information non critiques, encouragements randomisés, déploiement échelonné ou variation exogène de l'accès. L'exposition réelle, les croyances et les comportements doivent être mesurés ; l'assignation ne doit pas être confondue avec la réception.

Quand une randomisation est impossible, les méthodes observationnelles exigent un raisonnement d'identification explicite et des analyses de sensibilité. Une comparaison avant/après simple ne suffit pas à identifier l'effet de la diffusion.

### 5.4 Protocole de prévision à double registre

Pour chaque étude où la diffusion est possible, archiver séparément :
- **prévision scellée / non diffusée :** prédiction enregistrée à l'origine, horodatée, avant toute exposition ;
- **prévision diffusée :** version, audience, canal, date et intensité de diffusion ;
- **réception :** exposition mesurée, compréhension, confiance et croyance déclarée ;
- **réponse :** décisions et actions après exposition ;
- **résultat :** cible observée et fenêtre de mesure ;
- **contexte :** interventions, politiques, événements concurrents et changements de mesure.

Le registre scellé permet d'évaluer la prévision produite avant diffusion. Il ne donne pas à lui seul le résultat contrefactuel sans diffusion. Ce dernier exige un groupe de comparaison ou un dessin causal crédible.

La gouvernance doit aussi préciser si la publication de la prévision est autorisée, à qui elle s'adresse, les risques de stigmatisation, de panique, d'auto-renforcement et de mauvaise utilisation. Les prévisions à fort impact ne doivent pas être publiées uniquement parce qu'elles sont statistiquement intéressantes.

## 6. Architecture commune sans fusion prématurée

Les quatre modules peuvent partager une infrastructure de données et de traçabilité, mais ne doivent pas être fusionnés en un estimateur unique avant preuve de nécessité.

| Module | Unité/données essentielles | Familles de méthodes candidates | Risque central |
|---|---|---|---|
| A. Interactions et réseaux | individus/organisations, liens datés, comportements répétés | économétrie des réseaux, modèles de diffusion, durée, expériences | endogénéité des liens et problème de réflexion |
| B. Rareté et atypie | événements datés, prévalence, exposition, queues de distribution | événements rares, survie, valeurs extrêmes, scénarios | faible base rate, mauvaise calibration, confusion atypie/influence |
| C. Ruptures | séries datées, vintages, mesures comparables | détection de ruptures, modèles à régimes, fenêtres glissantes | fausses alertes, ruptures de mesure, instabilité |
| D. Réflexivité | prévisions horodatées, exposition, croyances, actions, résultats | expérimentation, quasi-expérimentation, modèles dynamiques | endogénéité de la diffusion et contrefactuel non observé |

Une architecture commune peut fournir :
- horodatage et provenance des données ;
- registre des unités et niveaux d'observation ;
- versions de prévisions et dates de diffusion ;
- validation temporelle et suivi des changements de distribution ;
- reporting des tailles d'effet, intervalles et calibration ;
- journal des décisions, hypothèses et écarts au protocole.

Elle ne doit pas imposer une même vraisemblance, un même estimateur ou une même interprétation causale à tous les modules.

## 7. Plan de tests et règles d'élimination

Les questions suivantes sont des tests de conception, pas des hypothèses fondatrices nouvelles :

| Question testable | Résultat qui soutiendrait la pertinence du module | Résultat qui conduirait à le réduire ou l'écarter |
|---|---|---|
| Les liens sociaux apportent-ils une information prédictive au-delà des caractéristiques individuelles et contextuelles ? | gain hors échantillon stable, calibration et réplication | aucun gain, instabilité ou gain expliqué par la sélection/le contexte |
| L'influence des pairs est-elle identifiable ? | variation réseau et hypothèses d'identification défendables | réseau absent/endogène non traité, réflexion non résolue |
| Les indicateurs d'atypie anticipent-ils un événement ou une propagation ? | amélioration prospective avec précision utile et incertitude | simple description rétrospective ou faux positifs excessifs |
| Les procédures détectent-elles des ruptures réelles sans trop d'alertes ? | détection datée, stable et corroborée par sources externes | alertes nombreuses, instables ou liées à une rupture de mesure |
| La diffusion d'une prévision modifie-t-elle les décisions ? | effet estimé dans un dessin causal crédible | exposition inconnue, absence de contrefactuel ou effet non détectable |
| La prise en compte de la réflexivité améliore-t-elle l'évaluation des prévisions ? | comparaison documentée entre prévision scellée et résultat après diffusion, plus estimation de l'effet de diffusion | impossibilité de séparer qualité prédictive et intervention informationnelle |

Ne pas conserver un module uniquement parce qu'il est théoriquement intéressant. Il doit répondre à une question, disposer de mesures adéquates et améliorer l'inférence ou la décision dans un domaine défini.

## 8. Conséquences pour les travaux actuels

1. **H05/CES :** demeure une étude prospective individuelle ou répondant/ménage à horizon limité. Le protocole actuel ne contient pas de réseau social observé ni de diffusion expérimentale de prévisions. Il ne peut donc pas valider les modules A ou D. Les portes G0.1–G0.7 et les restrictions d'usage restent bloquantes.
2. **Afrobarometer Togo R10 :** enquête transversale exploratoire. Elle peut documenter des distributions et associations, mais ne permet pas à elle seule d'identifier une diffusion temporelle, un réseau, une rupture individuelle ou un effet de publication de prévisions.
3. **EHCVM :** les identifiants longitudinaux, la structure du panel, les poids et les plans d'échantillonnage doivent être authentifiés avant toute analyse inter-vagues.
4. **PPM V2 actuel :** le moteur inspecté est une séquence temporelle à temps unique par ligne, non un panel multi-unités, un modèle de réseau ou un modèle à agents. Ne pas prétendre qu'il prend déjà en charge ces phénomènes.
5. **Analyses confirmatoires WPIV/CES :** demeurent indépendantes et non modifiées.

## 9. Bibliographie de départ

Cette bibliographie est ciblée, non systématique. Elle sert à identifier des antériorités et des problèmes méthodologiques, pas à revendiquer une couverture exhaustive.

- Manski, C. F. (1993). “Identification of Endogenous Social Effects: The Reflection Problem.” *Review of Economic Studies*, 60(3), 531–542. https://doi.org/10.2307/2298123
- Bramoullé, Y., Djebbari, H. & Fortin, B. (2009). “Identification of Peer Effects through Social Networks.” *Journal of Econometrics*, 150(1), 41–55. https://doi.org/10.1016/j.jeconom.2008.12.021
- Bramoullé, Y., Djebbari, H. & Fortin, B. (2020). “Peer Effects in Networks: A Survey.” *Annual Review of Economics*, 12, 603–629. https://doi.org/10.1146/annurev-economics-020320-033926
- Centola, D. & Macy, M. (2007). “Complex Contagions and the Weakness of Long Ties.” *American Journal of Sociology*, 113(3), 702–734. https://doi.org/10.1086/521848
- Goodwin, P. & Wright, G. (2010). “The Limits of Forecasting Methods in Anticipating Rare Events.” *Technological Forecasting and Social Change*, 77(3), 355–368. https://doi.org/10.1016/j.techfore.2009.10.008
- Clements, M. P. & Hendry, D. F. (2006). “Forecasting with Breaks.” *Handbook of Economic Forecasting*, 1, 605–657. https://doi.org/10.1016/S1574-0706(05)01012-8
- Castle, J. L., Clements, M. P. & Hendry, D. F. (2016). “An Overview of Forecasting Facing Breaks.” *Journal of Business Cycle Research*, 12, 3–23. https://doi.org/10.1007/s41549-016-0005-2
- Grünberg, E. & Modigliani, F. (1954). “The Predictability of Social Events.” *Journal of Political Economy*, 62. (Référence signalée dans la bibliographie de Buck ; compléter les pages à partir de la notice éditoriale avant publication.)
- Buck, R. C. (1963). “Reflexive Predictions.” *Philosophy of Science*, 30(4), 359–369. https://doi.org/10.1086/287955
- “Self-fulfilling Prophecy in Practical and Automated Prediction” (2022). *Ethical Theory and Moral Practice*. https://doi.org/10.1007/s10677-022-10359-9

## 10. Conclusion

Les interactions collectives, les événements rares, les ruptures et les prévisions réflexives doivent être considérés comme quatre problèmes de recherche distincts, reliés par la temporalité et les rétroactions mais différents par leurs unités, données, estimands et méthodes d'identification.

La conséquence la plus importante pour Psychobusiness est une limite de portée : un modèle ne peut pas prétendre prévoir un comportement collectif si les interactions, les changements de régime ou l'effet de la diffusion de ses propres prévisions sont absents des données et non testés. Inversement, il ne faut pas ajouter ces modules à H05 sans nécessité empirique.

Ce protocole ne démontre aucune supériorité du PPM, aucune nouvelle théorie et aucune validité empirique. Il définit les conditions sous lesquelles ces phénomènes pourraient être étudiés, puis éliminés si les données ou l'identification sont insuffisantes.
