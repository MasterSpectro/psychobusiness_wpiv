# Audit scientifique de Psychobusiness Working Paper III — France

**Date de l'audit :** 19 décembre 2026  
**Source examinée :** *Do Survey-Based Psychological Indicators Improve Out-of-Sample Unemployment Forecasts? Evidence from France — Psychobusiness Working Paper III*, version 11, décembre 2026, 9 pages.  
**Statut :** audit du contenu scientifique du manuscrit fourni ; il ne constitue ni une réplication indépendante ni une validation générale de Psychobusiness.

## 1. Question réellement étudiée

WP-III examine si six soldes agrégés de l'enquête mensuelle de conjoncture auprès des ménages (Camme/INSEE) améliorent la prévision du taux de chômage français à un trimestre, au-delà d'un modèle macroéconomique utilisant le chômage, la croissance du PIB et l'inflation.

La période de modélisation couvre 140 trimestres, de 1991T1 à 2025T4. L'évaluation glissante utilise 70 trimestres initiaux et 69 prévisions de test, approximativement de 2008T4 à 2025T4. Le travail porte sur une cible, un pays et un horizon.

Cette question est plus étroite que le cadre distributionnel de WP-II : elle porte sur des soldes agrégés et non sur la distribution des états psychologiques individuels.

## 2. Résultats rapportés et statut statistique

### 2.1 Exécution initiale

Le modèle « enquête + macro » atteint 65 succès sur 69 selon une tolérance de 5 % de la valeur observée (94,2 %), contre 62/69 pour le modèle macro (89,9 %) et 61/69 pour la persistance (88,4 %). Le manuscrit précise que ces écarts de trois ou quatre prévisions ne sont pas statistiquement distinguables. La tolérance relative est peu informative pour une série de niveau très persistante ; le taux de succès n'est donc pas une preuve suffisante de gain prédictif.

### 2.2 Réanalyse sous protocole fixé

Le protocole compare :
- M0 : ridge sur chômage, croissance du PIB et inflation ;
- M1 : M0 augmenté des six soldes d'enquête ;
- MN : persistance.

Sur les 69 origines :
- MAE : persistance 0,216 point ; M0 0,236 ; M1 0,201 ;
- RMSE de M1 relative à la persistance : 0,93 ;
- Clark–West M1 contre M0 : t = 2,13 ; p unilatéral = 0,017 ;
- Diebold–Mariano M1 contre persistance : p = 0,34 ;
- intervalle bootstrap à 95 % du gain de MAE M0–M1 : [−0,000 ; 0,082] point, touchant zéro.

Le test de Clark–West est pertinent pour modèles emboîtés, mais le manuscrit rappelle lui-même qu'un rejet peut survenir sans amélioration effective de la précision hors échantillon. Il ne doit donc pas être interprété isolément comme preuve d'un gain utile.

### 2.3 Placebo temporel

Le placebo décale circulairement le bloc des six variables d'enquête tout en conservant sa dépendance temporelle, le bloc macroéconomique et la cible. Sur les 124 décalages distincts :
- échantillon complet : gain RMSE observé 0,0610 point ; meilleur placebo 0,0496 ; p = 0,008 ;
- hors 2020–2021 : gain observé 0,016174 ; meilleur placebo 0,016168 ; p = 0,008.

Le résultat complet distingue le bloc observé des décalages considérés. Hors 2020–2021, le meilleur placebo reproduit pratiquement tout le gain observé ; le résultat ne démontre donc pas une forte spécificité du calendrier dans ce sous-échantillon. Le p minimal de 0,008 est déterminé par l'énumération exhaustive des 124 décalages et la correction +1.

### 2.4 Vérification postérieure et réplication géographique

Sur les trois trimestres publiés après l'échantillon d'estimation, la MAE de M1 est de 0,21 point, contre 0,17 pour la persistance. Trois observations ne permettent aucune inférence fiable, mais elles ne fournissent pas de confirmation positive.

Le manuscrit indique qu'une application inchangée en Allemagne ne reproduit pas le gain de précision. Ce résultat négatif est important pour la transportabilité et doit rester visible dans toute synthèse du programme.

## 3. Limites qui restreignent l'interprétation

1. Le protocole de réanalyse a été fixé après examen des résultats de l'échantillon : il s'agit d'une réanalyse mieux spécifiée, non d'un test indépendant préenregistré.
2. Le modèle macro M0 est moins performant que la persistance sur l'échantillon complet ; une partie du gain de M1 peut donc provenir de la faiblesse du comparateur.
3. Les origines de test sont temporellement dépendantes et peu nombreuses.
4. Les données sont des millésimes finaux révisés, pas des millésimes disponibles en temps réel.
5. Le test concerne un seul pays, une seule cible et un seul horizon.
6. Les paramètres et ruptures structurelles ne sont pas modélisés explicitement.
7. L'application allemande ne reproduit pas le gain.
8. Les soldes d'opinion sont des agrégats : dispersion, asymétrie, entropie et polarisation individuelles ne peuvent pas être calculées.
9. L'étude n'identifie aucun effet causal des états psychologiques sur le chômage.
10. L'auteur a développé le cadre et le logiciel évalués ; une réplication indépendante est nécessaire.

## 4. Ce que WP-III établit — et n'établit pas

| Proposition | État au vu du manuscrit |
|---|---|
| Les soldes d'enquête sont associés à une information conditionnelle sur le chômage futur en France | Indice suggestif, sous le protocole et l'échantillon étudiés |
| Le modèle augmenté bat le modèle macroéconomique | Appui statistique par Clark–West, avec réserves sur la sélection et le comparateur |
| Le modèle augmenté bat la persistance | Non établi statistiquement |
| Le gain est robuste hors 2020–2021 | Fragile : le meilleur placebo est presque égal au gain observé |
| Le gain se reproduit en Allemagne | Non |
| Les distributions psychologiques individuelles apportent une information supplémentaire | Non testé |
| Les états psychologiques causent le chômage | Non étudié |
| Psychobusiness est validé comme cadre général | Non |

## 5. Conséquences pour le programme de recherche

### 5.1 Séparer trois objets empiriques

Le programme doit garder distincts :
- **information agrégée :** les soldes d'enquête contiennent-ils une information prédictive additionnelle ?
- **information distributionnelle :** les distributions individuelles (dispersion, quantiles, asymétrie ou autres statistiques justifiées) ajoutent-elles une information au-delà de la moyenne et des références économiques ?
- **mécanismes causaux :** les croyances et perceptions modifient-elles les comportements et les résultats économiques, et par quels mécanismes ?

WP-III porte principalement sur le premier objet. Il ne peut pas servir de confirmation du deuxième ou du troisième.

### 5.2 Prochaine étape empirique admissible

Un test distributionnel doit être conçu avec des réponses individuelles autorisées et une unité clairement définie. Avant estimation, il faut fixer :
- population, unité d'analyse et horizon ;
- instrument, items et codage ;
- poids, attrition, identifiants et dépendances du plan ;
- statistiques distributionnelles calculables et leur justification ;
- comparateurs emboîtés : fondamentaux seuls, fondamentaux + moyenne/sentiment agrégé, puis ajout des statistiques distributionnelles ;
- une seule métrique primaire et une règle de décision substantielle ;
- validation temporelle hors échantillon et incertitude adaptée ;
- protocole daté avant examen des résultats et réplication indépendante.

Il ne faut pas réutiliser automatiquement les résultats WP-III comme hypothèse confirmée ni modifier les analyses confirmatoires WPIV/CES. Le test distributionnel doit être un protocole distinct, préspécifié et soumis aux conditions d'accès aux données.

### 5.3 Prévisions réflexives

WP-III n'étudie pas si la diffusion d'une prévision modifie les comportements. Ce mécanisme reste une question distincte : une prévision scellée et non diffusée doit être distinguée d'une prévision communiquée, de l'exposition effective, des réactions induites et du résultat ultérieur. Il ne faut pas attribuer à WP-III des résultats sur cette rétroaction.

## 6. Décision d'audit

**WP-III est une étude empirique exploratoire de valeur prédictive incrémentale d'indicateurs agrégés, avec résultats suggestifs mais non indépendants et non répliqués.** Elle montre une démarche de test et de correction statistique, mais ne valide ni la représentation distributionnelle de WP-II, ni une causalité psychologique, ni la généralité du cadre Psychobusiness.

Le résultat allemand défavorable, la comparaison non significative à la persistance et la quasi-égalité du meilleur placebo hors 2020–2021 doivent rester dans le registre des preuves. La suite doit être un test distributionnel individuel indépendant, non une extension rhétorique de la conclusion de WP-III.

## 7. Traçabilité de la source

Les résultats et limites ci-dessus proviennent du manuscrit fourni, notamment :
- pages 1–2 : résumé, question, données et limites des agrégats ;
- pages 3–5 : protocole, résultats initiaux, tests et placebos ;
- pages 6–7 : contrôle post-estimation, tableau de statut des affirmations, discussion et limites ;
- pages 8–9 : perspectives, conclusion, déclarations et références.

Aucun nouveau calcul n'a été effectué dans le cadre de cet audit. Les valeurs sont retranscrites du manuscrit ; elles ne constituent pas une réplication indépendante.

## 8. Garde-fous

- Aucun code PPM ni donnée CES n'est modifié.
- Aucune analyse confirmatoire WPIV/CES n'est modifiée.
- Aucun résultat de WP-III n'est présenté comme validation de WP-II ou du programme entier.
- Aucun effet causal n'est inféré d'une association prédictive.
- Les résultats défavorables et les limites sont conservés.
