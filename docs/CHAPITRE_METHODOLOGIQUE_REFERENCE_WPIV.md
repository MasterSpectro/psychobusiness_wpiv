# WP IV — chapitre méthodologique de référence

**Projet :** Psychobusiness  
**Étude :** WP IV — ECB Consumer Expectations Survey (France)  
**Version :** 1.0 — 17 décembre 2026  
**Statut :** protocole méthodologique pré-enregistrable ; aucune conclusion empirique n'est revendiquée par ce document.

## 1. Objet scientifique et périmètre

L'objectif du WP IV est de déterminer si la distribution des anticipations individuelles contient une information utile qui n'est pas résumée par sa seule moyenne, et si cette information améliore l'explication ou la prévision d'un résultat économique observé ultérieurement.

L'hypothèse principale est :

\[
H_{P2}: I(Y_{t+h};D_t\mid X_t,M_t,\mu_t)>0,
\]

où :

- \(Y_{t+h}\) est le résultat économique à l'horizon \(h\) ;
- \(D_t\) désigne les caractéristiques distributionnelles des anticipations individuelles à la date \(t\) ;
- \(X_t\) représente les covariables économiques conventionnelles ;
- \(M_t\) représente les covariables psychologiques ou comportementales retenues indépendamment de \(D_t\) ;
- \(\mu_t\) est la moyenne pondérée des anticipations individuelles.

Cette formulation est une hypothèse d'information conditionnelle. Elle ne constitue ni une hypothèse causale ni une affirmation selon laquelle toutes les caractéristiques distributionnelles seraient informatives.

Trois questions doivent rester distinctes :

1. **Mesurabilité :** l'hétérogénéité des anticipations est-elle mesurable de manière fiable dans les données ?
2. **Information :** la distribution apporte-t-elle une information qui n'est pas contenue dans sa moyenne ?
3. **Utilité hors période :** cette information améliore-t-elle de façon stable la prévision d'observations non utilisées pour l'estimation ?

Une réponse positive à la première question ne démontre pas les deux suivantes.

## 2. Unité d'analyse, population et temporalité

L'unité d'observation primaire est le répondant-vague, sous réserve de la structure exacte des fichiers et des identifiants confirmés dans les dictionnaires CES. Les agrégats distributionnels sont construits par vague et, lorsque le plan d'analyse le justifie, par sous-population définie avant estimation.

Les poids d'enquête doivent être ceux du fichier et de la fréquence considérés : poids mensuel pour le mensuel, poids trimestriel pour le trimestriel. Aucun poids ne doit être substitué à un autre sans justification documentée. La taille effective de l'échantillon est suivie en complément de l'effectif brut :

\[
n_{eff}=\frac{(\sum_i w_i)^2}{\sum_i w_i^2}.
\]

L'analyse principale 2026 porte sur l'instrument C1152 lorsque celui-ci est disponible et renseigné. L'audit initial indique que C1150 a été remplacé par C1152 à partir de la vague 31 et que C1150 est absent des vagues mensuelles 2026 examinées. Les résultats obtenus avec C1152 ne doivent donc pas être présentés comme directement comparables à ceux de C1150 sans protocole d'harmonisation documenté, validé et testé. La comparaison inter-instruments reste suspendue tant que le support commun n'est pas établi.

### 2.1 Disponibilité réelle de l'information

Pour toute prévision à une origine \(t\), une variable n'est admissible que si sa date de disponibilité publique est antérieure ou égale à cette origine. La période de référence de la variable doit également être achevée à cette date lorsque cela est requis par sa définition.

Une date de référence ancienne ne prouve pas qu'une donnée était déjà publiée. Les dates de disponibilité, millésimes, révisions et retards de publication doivent être conservés dans le registre des sources. En l'absence de date d'accessibilité vérifiable, la variable est exclue de la prévision principale plutôt que réputée disponible.

## 3. Construction des caractéristiques distributionnelles

Soit \(p_{ij}\) la probabilité attribuée par le répondant \(i\) à la catégorie \(j\), et \(w_i\) son poids d'enquête. Les valeurs C1152 observées sous forme de points de 0 à 100 doivent être divisées par 100 après vérification de leur domaine et de leur somme. Pour chaque répondant retenu :

\[
0\leq p_{ij}\leq 1,\qquad \left|\sum_{j=1}^{J}p_{ij}-1\right|\leq\varepsilon.
\]

La tolérance \(\varepsilon\) doit être fixée dans la configuration et justifiée par la précision de codage du questionnaire. Les réponses incomplètes, non numériques, hors domaine ou dont la somme ne respecte pas la règle sont journalisées avec un motif d'exclusion ; elles ne sont jamais corrigées silencieusement.

Les caractéristiques ci-dessous sont des familles de mesures candidates. Leur disponibilité dépend du questionnaire, du support des réponses et de la qualité des données.

### 3.1 Moyenne (référence centrale)

La moyenne pondérée de chaque catégorie est :

\[
\bar p_j=\frac{\sum_i w_i p_{ij}}{\sum_i w_i}.
\]

Elle constitue le résumé central de référence. Les caractéristiques supplémentaires doivent démontrer un apport au-delà de cette moyenne et des covariables économiques.

### 3.2 Dispersion

La dispersion mesure la variabilité des distributions individuelles autour de leur distribution moyenne. Elle peut être étudiée par des distances préspécifiées entre vecteurs individuels et vecteur moyen, ou par des moments calculés sur une variable dérivée dont l'interprétation est explicite.

Une variance élevée n'est pas, à elle seule, une preuve de polarisation. Le choix de la distance, sa normalisation et son traitement des catégories doivent être documentés avant l'estimation.

### 3.3 Asymétrie

L'asymétrie décrit une dissymétrie de la distribution d'une variable scalaire pertinente, par exemple une anticipation numérique dérivée des catégories lorsque le questionnaire permet une telle transformation valide. Elle n'est pas définie automatiquement pour tout vecteur de probabilités catégorielles. Toute transformation des catégories en valeurs doit être justifiée par le questionnaire et soumise à des analyses de sensibilité.

### 3.4 Entropie individuelle et entropie agrégée

L'entropie normalisée d'un répondant est :

\[
H_i=-\frac{\sum_{j=1}^{J}p_{ij}\log p_{ij}}{\log J}.
\]

Elle varie de 0 à 1 pour \(J>1\). Une entropie individuelle élevée signifie que le répondant répartit son attribution de probabilité entre plusieurs catégories ; elle ne signifie pas nécessairement qu'il est indécis au sens psychologique sans validation du construit.

L'entropie de la distribution moyenne est :

\[
H(\bar p)=-\frac{\sum_j\bar p_j\log\bar p_j}{\log J}.
\]

La moyenne pondérée des entropies individuelles est :

\[
\overline H_w=\frac{\sum_i w_i H_i}{\sum_i w_i}.
\]

Ces deux quantités répondent à des questions différentes : l'une caractérise l'incertitude moyenne des individus, l'autre la diversité de la distribution agrégée.

### 3.5 Désaccord distributionnel (écart de Jensen–Shannon)

L'écart :

\[
JSD_{gap}=H(\bar p)-\overline H_w
\]

mesure la différence entre l'entropie de la distribution moyenne et l'entropie individuelle moyenne, avec la même normalisation et les mêmes poids. Il renseigne sur le désaccord entre les distributions individuelles et ne doit pas être nommé « polarisation » sans validation supplémentaire. Sa stabilité doit être évaluée par vague, sous-population et choix de pondération.

### 3.6 Polarisation

La polarisation est un construit distinct de la dispersion. Elle suppose une structure de groupes ou de pôles séparés, définie par une mesure défendable (par exemple un modèle de mélange ou une distance intergroupes) et non par la seule valeur d'une variance ou d'une entropie. La mesure, le nombre de groupes, les critères d'identification et les tests de robustesse doivent être préspécifiés. En l'absence de support suffisant, cette caractéristique reste non estimée.

### 3.7 Concentration d'influence

La concentration d'influence ne peut être calculée qu'à partir d'une définition opérationnelle indépendante et défendable de l'influence. Le poids d'enquête représente le plan de sondage ; il ne mesure pas l'influence sociale d'un répondant. Assimiler poids statistique et influence serait une erreur de construit. En l'absence de mesure appropriée, cette dimension est exclue.

## 4. Architecture des modèles de comparaison

Les modèles sont emboîtés afin d'isoler l'apport incrémental des mesures psychologiques et distributionnelles. Les variables exactes de chaque bloc doivent être consignées dans la configuration et dans le manifeste de chaque exécution.

| Modèle | Contenu | Question évaluée |
|---|---|---|
| M0 | Référence outcome-only / modèle de persistance ou de niveau de base défini pour le résultat | Quel est le niveau de prévision minimal ? |
| M1 | M0 + covariables économiques conventionnelles disponibles à l'origine | Les déterminants économiques usuels améliorent-ils la référence ? |
| M2 | M1 + moyenne psychologique ou moyenne des anticipations pertinente | La mesure centrale ajoute-t-elle de l'information ? |
| M3 | M2 + caractéristiques distributionnelles préspécifiées | La distribution apporte-t-elle un gain au-delà de la moyenne ? |

M3 est le modèle principal de test de l'hypothèse distributionnelle. La comparaison décisive est M3 contre M2, et non M3 contre M0 uniquement. M0 et M1 sont nécessaires pour situer l'apport dans le paysage des modèles de référence.

Les modèles doivent utiliser le même échantillon d'évaluation lorsque cela est possible. Si les données manquantes entraînent des échantillons différents, les résultats sur échantillons communs et les résultats sur échantillons maximaux sont distingués. Toute modification de l'échantillon doit apparaître dans le rapport.

Les caractéristiques candidates ne sont pas toutes introduites automatiquement dans M3. La sélection doit être fondée sur la validité de mesure, la disponibilité temporelle, le support effectif et un plan de spécification préétabli. Les analyses exploratoires doivent être étiquetées comme telles.

## 5. Estimation et validation prédictive

### 5.1 Séparation temporelle

Le test principal repose sur une séparation chronologique. Les données futures ne doivent intervenir ni dans la sélection des variables, ni dans l'estimation des paramètres, ni dans la normalisation, ni dans le choix des hyperparamètres. Une séparation aléatoire ne peut remplacer le test temporel principal.

Le protocole doit préciser :
- l'origine de prévision ;
- la fenêtre d'estimation ;
- l'horizon \(h\) ;
- la ou les vagues de test ;
- les règles de ré-estimation ;
- un éventuel embargo lorsque les horizons se chevauchent.

Les résultats doivent être rapportés pour chaque origine ou fenêtre pertinente, et non uniquement sous la forme d'une moyenne qui masquerait l'instabilité.

### 5.2 Mesures de performance

Les métriques principales sont :

\[
MAE=\frac{1}{n}\sum_{t=1}^{n}|y_t-\hat y_t|,
\qquad
RMSE=\sqrt{\frac{1}{n}\sum_{t=1}^{n}(y_t-\hat y_t)^2}.
\]

La calibration doit être évaluée lorsque le type de résultat et la forme de la prévision s'y prêtent. Les métriques doivent être calculées sur exactement les mêmes observations de test pour les modèles comparés.

Le gain relatif de M3 par rapport à M2 peut être rapporté, par exemple :

\[
Gain_{MAE}=\frac{MAE_{M2}-MAE_{M3}}{MAE_{M2}}.
\]

Un gain positif ponctuel n'est pas suffisant : sa stabilité selon les origines, les horizons, les spécifications et les sous-échantillons pertinents doit être examinée.

### 5.3 Incertitude statistique

L'incertitude doit respecter la structure des données. Les erreurs-types regroupées au niveau du répondant sont utilisées lorsque la dépendance intra-répondant le justifie. Un bootstrap de panel ou de répondants doit préserver autant que possible les unités de dépendance et le plan d'enquête. Les intervalles et méthodes exactes sont rapportés ; ils ne sont pas remplacés par une seule valeur de performance.

## 6. Robustesse et falsification

Le plan de robustesse comprend au minimum :

1. **Qualité de mesure :** seuils alternatifs raisonnables de validité des vecteurs, documentation des exclusions et contrôle des sommes.
2. **Pondération :** comparaison pondérée/non pondérée clairement identifiée, sans présenter la seconde comme représentative de la population.
3. **Composition :** stabilité des résultats selon les vagues et sous-populations définies a priori, avec seuils d'effectif effectif.
4. **Temporalité :** audit des dates de disponibilité, des périodes de référence, des révisions et des retards de publication.
5. **Spécification :** comparaison des définitions candidates de dispersion et d'entropie ; analyses de sensibilité distinctes pour les mesures exploratoires.
6. **Instruments :** aucune fusion C1150/C1152 sans étude de comparabilité, support commun et validation documentée.
7. **Échantillon :** répétition sur un échantillon commun lorsque les modèles n'ont pas le même nombre d'observations.
8. **Falsification :** vérification qu'un gain apparent ne provient pas d'une fuite temporelle, d'une variable construite avec des données futures ou d'une modification non contrôlée de l'échantillon.

L'absence de gain hors période, l'instabilité du signe ou de l'ampleur, ou la disparition du gain après contrôle de la moyenne conduisent à ne pas retenir l'hypothèse d'une contribution distributionnelle robuste.

## 7. Interprétation et limites

Les résultats autorisent au plus trois types de conclusion, à rapporter séparément :

- **Validité de mesure :** les caractéristiques ont-elles été calculées de façon reproductible et défendable ?
- **Information incrémentale :** les caractéristiques distributionnelles sont-elles associées à une information conditionnelle supplémentaire dans le cadre statistique retenu ?
- **Gain prédictif :** améliorent-elles la prévision hors période par rapport à M2 et aux références économiques ?

Une amélioration prédictive n'établit pas un mécanisme causal. Une association conditionnelle n'établit pas davantage que la caractéristique psychologique provoque le résultat économique. Toute interprétation causale exigerait une stratégie d'identification distincte, des hypothèses explicites et des tests adaptés.

Les limites propres aux données d'enquête — erreurs de mesure, non-réponse, attrition, changements de questionnaire, poids, couverture et disponibilité temporelle — doivent être exposées. Les résultats d'une enquête européenne ne peuvent pas être extrapolés automatiquement au Togo ou à d'autres populations.

## 8. Gouvernance des données et reproductibilité

Les fichiers bruts sont conservés sans modification. Les étapes de transformation, recodage, exclusions, versions des dictionnaires, paramètres et dates de téléchargement sont consignés. Chaque exécution produit un manifeste, un journal d'exclusions et un rapport. Les microdonnées ne sont jamais publiées dans les sorties du projet.

Les conditions CES consignées dans le dépôt doivent être respectées : usage scientifique, absence de tentative de désanonymisation ou de rapprochement individuel, citation « ECB Consumer Expectations Survey », mention de remerciement prescrite et transmission d'une copie de la recherche à l'adresse indiquée par le fournisseur.

## 9. Critères de décision scientifique

| Niveau | Critère de clôture | Conclusion autorisée |
|---|---|---|
| A — Données | Sources, dictionnaires, vagues, poids et disponibilité audités | Base exploitable pour l'analyse spécifiée |
| B — Mesure | Constructions validées, exclusions traçables, support suffisant | Caractéristiques mesurables dans le périmètre audité |
| C — Modèles | M0–M3 estimés selon un protocole identique et documenté | Comparaison statistique interprétable |
| D — Prédiction | Test temporel hors période, métriques et incertitude rapportées | Gain prédictif ou absence de gain dans le périmètre étudié |
| E — Réplication | Réplication indépendante ou sur une autre période/population comparable | Robustesse externe limitée au périmètre répliqué |

Aucun niveau ne doit être déclaré atteint sur la base de simulations seules. Tant que les confirmations de données et de recodage listées dans la configuration ne sont pas réunies, le pipeline doit rester en statut bloqué ou exploratoire et ne doit pas produire de conclusion confirmatoire.

## 10. Relation avec l'ambition générale de Psychobusiness

Ce WP IV constitue un test empirique circonscrit de l'information contenue dans les distributions d'anticipations. Il ne suffit pas, à lui seul, à établir Psychobusiness comme discipline scientifique générale. Une telle ambition exige plusieurs études empiriques, des construits psychologiques validés, des comparaisons avec les théories économiques de référence, des réplications dans des contextes distincts et une délimitation explicite des domaines où l'approche apporte une valeur explicative ou prédictive.

La contribution de ce papier doit donc être formulée modestement : tester si des caractéristiques distributionnelles mesurées dans une enquête déterminée apportent une information prédictive supplémentaire, dans un cadre temporel et populationnel précisément défini.


## 9. Précision de l'issue primaire et de l'inférence

### 9.1 Alignement de l'horizon HICP

L'issue primaire est le taux annuel d'inflation HICP « all-items » de la France au mois calendaire situé douze mois après la vague CES. À la date cible (t+12), le taux annuel compare l'indice des prix de (t+12) à celui de (t). Cette définition correspond à une variation cumulée du niveau général des prix sur douze mois et doit être distinguée d'un taux mensuel ou d'une variation annuelle observée à la date de l'enquête.

L'alignement ne doit pas être réalisé à partir du seul numéro A0030. Il faut d'abord relier chaque vague à son intervalle effectif de terrain et à son mois de référence, puis établir une table de correspondance versionnée vers le mois HICP cible. Les vagues dont l'issue à (t+12) n'est pas encore publiée à la date de gel sont censurées pour l'évaluation principale ; elles ne sont ni imputées ni remplacées par une observation ultérieure.

### 9.2 Unité statistique et taille d'échantillon effective

Pour l'issue HICP agrégée, l'unité d'analyse et d'évaluation est le mois/la vague, et non le répondant. Le nombre de répondants contribue à la précision des caractéristiques distributionnelles estimées à chaque vague, mais ne transforme pas une série d'environ quelques dizaines de vagues en plusieurs milliers d'observations macroéconomiques indépendantes. Toute présentation de la taille de l'échantillon doit distinguer :
- le nombre de répondants admissibles par vague ;
- la taille effective de l'échantillon d'enquête par vague ;
- le nombre de vagues disposant de toutes les variables explicatives et de l'issue HICP observée.

La période C1152 postérieure à la vague 31 et le décalage de douze mois réduisent nécessairement le nombre d'origines de prévision évaluables. Le nombre exact d'observations doit être calculé à partir du calendrier de terrain et des dates de publication effectivement vérifiés, et non supposé à partir du nombre de lignes individuelles.

### 9.3 Dépendance temporelle et inférence

Les issues HICP à douze mois calculées pour des origines mensuelles successives se chevauchent fortement. Les erreurs de prévision peuvent donc être autocorrélées. Pour l'issue agrégée, le regroupement des erreurs par répondant n'est pas une correction pertinente : le répondant n'est pas l'unité d'observation de l'issue macroéconomique.

L'inférence sur les modèles agrégés doit prendre en compte la dépendance temporelle, par exemple avec des erreurs HAC/Newey–West et un choix de retard justifié par l'horizon chevauchant, ainsi qu'une analyse de sensibilité par bootstrap en blocs temporels. Compte tenu du faible nombre potentiel d'origines, les approximations asymptotiques doivent être présentées avec prudence et complétées par des résultats descriptifs origine par origine. Les comparaisons de pertes prédictives M3–M2 doivent utiliser les mêmes origines de test et une méthode de comparaison robuste à la dépendance temporelle.

Le regroupement par répondant peut rester pertinent pour une issue secondaire individuelle (par exemple une anticipation déclarée à la vague suivante), sous réserve de la structure réelle du panel et de l'attrition. Il ne doit pas être appliqué automatiquement à l'issue HICP agrégée.

### 9.4 Conséquence sur la complexité des modèles

Le faible nombre de vagues temporelles disponibles impose une parcimonie stricte. Le nombre de paramètres doit être limité et fixé avant l'évaluation ; les caractéristiques distributionnelles candidates ne doivent pas être introduites simultanément sans justification. Les modèles réguliers ou pénalisés ne peuvent être retenus que si leur réglage est réalisé à l'intérieur des fenêtres d'entraînement, sans accès aux origines de test. La validation croisée aléatoire est exclue comme preuve principale de généralisation temporelle.

Si le nombre d'origines indépendantes est insuffisant pour distinguer de façon crédible M2 et M3, le résultat doit être qualifié d'exploratoire ou d'indéterminé. Il vaut mieux conclure à une puissance empirique insuffisante que produire une estimation instable présentée comme une validation de Psychobusiness.
