# Standard de reporting — tailles d’effet et intervalles de confiance

Date : 19 décembre 2026  
Statut : proposition méthodologique à examiner ; ne constitue pas une validation empirique.

## 1. Décision générale

Psychobusiness adopte une hiérarchie de reporting centrée sur l'ampleur des effets et leur incertitude. Les tailles d'effet et leurs intervalles de confiance (IC), généralement à 95 %, constituent les résultats quantitatifs principaux. Les valeurs p ne sont ni un critère autonome de vérité, ni un filtre automatique pour conserver ou éliminer une hypothèse.

Cette règle ne signifie pas que la valeur p doit toujours être supprimée. Elle peut être fournie en complément lorsque le plan d'analyse la prévoit, mais elle ne doit jamais remplacer l'estimation, l'IC, l'évaluation de la pertinence pratique et l'examen des hypothèses du modèle.

## 2. Contenu minimal de chaque résultat

Pour chaque association, différence ou comparaison de modèles, rapporter autant que pertinent :
1. l'estimand et l'unité d'analyse ;
2. la taille d'effet sur une échelle interprétable, avec unités ;
3. l'IC à 95 % et la méthode utilisée pour le construire ;
4. l'effectif réellement analysé, les exclusions et les données manquantes ;
5. les ajustements, pondérations, regroupements et structure d'échantillonnage ;
6. les diagnostics, analyses de sensibilité et limites d'identification ;
7. la pertinence substantielle, au regard d'un seuil minimal d'intérêt défini avant l'analyse lorsque c'est possible.

Un IC décrit l'incertitude d'échantillonnage sous le modèle et le plan de calcul retenus. Il n'intègre pas automatiquement les biais de mesure, les biais de sélection, les erreurs de spécification ou les confusions non mesurées. Il ne doit pas être présenté comme une garantie que la vraie valeur a 95 % de probabilité de se trouver dans l'intervalle.

## 3. Choix des tailles d'effet

### 3.1 Variables continues
- Différence de moyennes ou contraste marginal, dans les unités d'origine.
- Coefficient de régression accompagné de son interprétation et, si utile, d'un effet standardisé.
- Pour une amélioration prédictive : différence de performance hors échantillon, par exemple Δ log loss ou Δ RMSE, avec IC apparié.

### 3.2 Variables binaires
- Différence de risques / probabilités (points de pourcentage).
- Risque relatif ou odds ratio si adapté, sans les confondre.
- Probabilités prédites et contrastes marginaux pour faciliter l'interprétation.
- Pour la prévision : Brier score, log loss, calibration-in-the-large, pente de calibration ; AUC en complément et non comme mesure unique.

### 3.3 Variables ordinales et latentes
- Pour les items ordinaux, utiliser des effets compatibles avec le modèle et l'échelle, en documentant les hypothèses.
- Ne pas transformer automatiquement des items observés en traits latents. Toute échelle ou construit latent exige un argument de validité et une analyse de mesure.
- Rapporter l'incertitude de mesure lorsqu'elle est estimable.

### 3.4 Effets de groupe, de contexte et d'interaction
- Rapporter les contrastes conditionnels ou marginaux et leurs IC.
- Pour les interactions, montrer les effets simples / contrastes aux niveaux pertinents, pas seulement le coefficient d'interaction.
- Pour les données hiérarchiques ou d'enquête, respecter les unités de randomisation, grappes, strates et poids officiels disponibles.

## 4. Comparaison des modèles prédictifs

L'apport de variables psychosociales ne sera pas établi par la seule significativité de leurs coefficients. Il doit être mesuré par la différence de performance entre modèles comparables, évalués sur les mêmes observations et les mêmes origines temporelles.

Rapporter :
- la différence de score entre modèle de référence et modèle enrichi ;
- un IC de cette différence, obtenu par une méthode respectant la dépendance temporelle, les grappes ou le plan d'enquête ;
- les scores absolus de chaque modèle ;
- la calibration et la stabilité des résultats selon les horizons, périodes et sous-groupes préspécifiés.

Un bootstrap naïf sur des observations dépendantes est inadéquat. Pour une prévision temporelle, envisager un bootstrap par blocs ou une méthode adaptée aux origines de prévision ; pour un plan complexe, utiliser les unités de rééchantillonnage compatibles avec le plan officiel. Le protocole exact doit être préspécifié et justifié.

## 5. Règles d'interprétation

- Ne pas assimiler « IC excluant zéro » à « effet important ».
- Ne pas assimiler « IC incluant zéro » à « absence d'effet ».
- Examiner si l'IC exclut des effets substantiellement importants, s'il reste compatible avec des effets opposés ou s'il est simplement trop large pour conclure.
- Définir, lorsque le domaine le permet, une zone d'effet négligeable / un seuil minimal d'intérêt avant l'analyse ; ne pas choisir ce seuil après avoir vu les résultats.
- Si l'objectif est de conclure à l'équivalence ou à l'absence d'effet pertinent, employer une procédure d'équivalence/non-infériorité appropriée plutôt qu'une valeur p non significative.
- Corriger ou contrôler la multiplicité lorsque de nombreux résultats, hypothèses ou sous-groupes sont testés ; distinguer analyses principales, secondaires et exploratoires.
- Préserver les résultats nuls, imprécis et contradictoires ; ne pas sélectionner les résultats selon leur valeur p.

## 6. Incertitude de prévision : distinction essentielle

L'IC d'un paramètre ou d'une taille d'effet n'est pas un intervalle de prédiction pour une observation future. Psychobusiness doit distinguer :
- IC des paramètres / effets ;
- IC de la performance moyenne hors échantillon ;
- intervalle de prédiction pour une nouvelle observation ;
- intervalle de prévision agrégé ou trajectoire future.

La couverture et la calibration des intervalles de prévision doivent être évaluées séparément sur des données temporelles tenues à l'écart.

## 7. Application à H05 et au PPM

Pour H05 (cible binaire potentielle), privilégier les différences de risque/probabilité et leurs IC pour interpréter les associations ; pour comparer les modèles, rapporter les différences appariées de Brier score et de log loss avec incertitude, ainsi que la calibration. AUC et PR-AUC restent secondaires et dépendent de la prévalence.

Pour PPM, les coefficients ne suffisent pas à démontrer un apport. La comparaison avec les benchmarks doit porter sur les gains hors échantillon, leur incertitude, leur stabilité temporelle et leur calibration. Les IC ne réparent pas une unité mal définie, une mesure invalide, une fuite temporelle ou un échantillon non représentatif.

Aucune règle ne permet de déclarer H05 validée avant franchissement des portes G0.1–G0.7 du contrat H05. Aucune microdonnée CES ne doit être consultée ou téléversée dans le cadre de ce lot documentaire.

## 8. Formulation type dans les publications

« L'estimation du contraste était de X unités (IC à 95 % : [L ; U]). L'intervalle est compatible avec [interprétation substantielle]. La conclusion porte sur l'ampleur et la précision estimées dans cet échantillon et sous les hypothèses du modèle ; elle ne constitue pas, à elle seule, une preuve causale. »

Pour une comparaison prédictive :

« Le modèle enrichi a modifié le score Brier de Δ par rapport au benchmark (IC à 95 % : [L ; U]), calculé sur les mêmes origines et observations de test. La calibration et la stabilité temporelle ont également été examinées. »

## 9. Références méthodologiques à intégrer à la bibliographie

- Wasserstein, R. L., & Lazar, N. A. (2016). The ASA Statement on p-Values: Context, Process, and Purpose. *The American Statistician*, 70(2), 129–133.
- Cumming, G. (2014). The new statistics: Why and how. *Psychological Science*, 25(1), 7–29.
- Lakens, D. (2017). Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses. *Social Psychological and Personality Science*, 8(4), 355–362.
- Greenland, S., Senn, S. J., Rothman, K. J., et al. (2016). Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. *European Journal of Epidemiology*, 31, 337–350.

---
Ce document fixe une orientation de reporting ; les méthodes de calcul des IC doivent être adaptées et préspécifiées pour chaque estimand, plan d'échantillonnage et structure de dépendance.
