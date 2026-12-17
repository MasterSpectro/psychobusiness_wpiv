# PBM-TOGO-R10 — plan d'analyse préspécifié (pilote transversal)
**Version :** 0.1 — 17 décembre 2026  
**Statut :** préspécification documentaire ; estimation bloquée en attente du fichier microdonnées et de l'authentification du plan.

## 1. Question et périmètre

Parmi les citoyens togolais adultes interrogés par Afrobarometer en novembre 2024, quelles caractéristiques socio-économiques, évaluations de l'économie nationale et expériences de privation matérielle sont associées à leur anticipation de la situation économique nationale à 12 mois ?

- Unité : répondant individuel.
- Cible : Q6, anticipation subjective ordinale de l'économie nationale dans 12 mois.
- Population cible déclarée : citoyens togolais de 18 ans et plus.
- Structure : une seule coupe transversale de 1 200 répondants.
- Interprétation : associations contemporaines entre caractéristiques et anticipations déclarées.
- Non-objectifs : prévision de croissance réelle, précision ex post des anticipations, causalité, dynamique individuelle et transitions.

## 2. Hypothèses réfutables

Les hypothèses sont directionnelles mais non causales :

- **H1 — Évaluation actuelle :** une évaluation plus favorable de l'économie nationale actuelle (Q4A) est associée à une anticipation plus favorable (Q6).
- **H2 — Évaluation rétrospective :** une perception plus favorable de l'évolution économique nationale au cours des 12 derniers mois (Q5A) est associée à une anticipation plus favorable (Q6).
- **H3 — Privation vécue :** un niveau plus élevé de pauvreté vécue (LivedPoverty) est associé à une anticipation moins favorable (Q6), conditionnellement aux contrôles admissibles.
- **H4 — Conditions de vie personnelles (secondaire) :** les évaluations personnelles Q4B/Q5B présentent une association avec Q6 au-delà des caractéristiques socio-économiques et de Q4A/Q5A.

H1–H3 sont les hypothèses primaires du pilote. H4 est secondaire. Les tests, intervalles de confiance et résultats non significatifs doivent tous être rapportés. Les analyses par item Q7A–Q7E sont secondaires et ne remplacent pas le LPI principal.

## 3. Variables et codage gelés

### 3.1 Variable dépendante

`Q6` — 1 bien pires, 2 pires, 3 identiques, 4 meilleures, 5 bien meilleures. Sens positif : une valeur élevée signifie une anticipation plus optimiste. Les codes 8 (refus), 9 (NSP) et -1 (missing) sont non substantiels.

Le codebook rapporte 1 082 réponses substantielles, 1 refus et 117 NSP. Le taux de non-réponse Q6 est donc de 118/1 200 (9,83 %). Ce taux doit être recalculé sur le fichier brut et conservé comme diagnostic de mesure.

### 3.2 Prédicteurs principaux

- `Q4A` : évaluation actuelle de l'économie nationale, 1 très mal à 5 très bien.
- `Q5A` : évolution rétrospective de l'économie nationale, 1 bien pires à 5 bien meilleures.
- `LivedPoverty` : LPI Afrobarometer officiel, moyenne des cinq items Q7A–Q7E suivant la syntaxe officielle. Valeur élevée = privation plus fréquente.

Q4A et Q5A sont des items observés distincts ; ils ne seront pas fusionnés en une échelle. LPI est une mesure d'expérience matérielle rapportée, pas un score psychologique.

### 3.3 Référence socio-économique B1

Variables candidates documentées :
- `Q1` âge en années ;
- `Q101` sexe ;
- `Q96` niveau d'instruction (ordinal, catégories 0–9) ;
- `Q94A` statut d'emploi/recherche d'emploi ;
- `REGION` et `URBRUR` pour le contexte territorial ;
- `Q91A` emplacement des toilettes/latrine et `Q93A` raccordement au réseau électrique, comme contrôles principaux d'infrastructure du ménage.

Q94A est le contrôle principal d'emploi. Q94B est une sensibilité d'occupation : ne pas forcer simultanément les deux dans toutes les spécifications, car leurs univers et catégories sont partiellement imbriqués. Q91B (emplacement de l'eau) et Q92 (source principale d'eau) sont des sensibilités matérielles nominales/ordinales ; Q93B est conditionnel au raccordement Q93A et ne sera analysé que parmi les ménages raccordés. Q93C est une sensibilité sur l'existence d'une autre source d'électricité.

Aucune mesure directe de revenu monétaire du ménage n'est confirmée dans ce noyau. B1 est donc une référence socio-économique et d'infrastructure observée, pas un modèle complet de revenu/ richesse.

### 3.4 Codes spéciaux

Les codes non substantiels doivent être gérés variable par variable. Les codes 8 et 9 sont non-réponses pour Q4A/Q5A/Q6 et Q94A, mais 8 et 9 sont des catégories valides pour Q96 et Q94B. Ne jamais appliquer une règle globale « 8/9 = manquant » à tout le fichier.

## 4. Modèles comparatifs

Les comparaisons seront faites sur le même échantillon complet admissible pour toutes les spécifications, avec un second tableau indiquant les effectifs propres à chaque bloc.

| Modèle | Spécification | Rôle |
|---|---|---|
| B0 | Modèle nul / distribution marginale de Q6 | Référence de fréquence |
| B1 | Q1 + Q101 + Q96 + Q94A + REGION + URBRUR + Q91A + Q93A | Référence socio-économique et infrastructure du ménage |
| P1 | B1 + Q4A + Q5A | Valeur ajoutée des perceptions macroéconomiques |
| P2 | B1 + LivedPoverty | Valeur ajoutée de l'expérience matérielle |
| P3 | B1 + Q4A + Q5A + LivedPoverty | Modèle augmenté complet |
| S1 | P3 avec Q94B à la place de Q94A | Sensibilité occupationnelle |
| S2 | P3 avec Q4B/Q5B ajoutés | Extension personnelle secondaire |

Le modèle principal sera un logit ordinal à odds proportionnels si l'hypothèse est défendable. Vérifier l'hypothèse d'odds proportionnels ; si elle échoue, rapporter une spécification partielle ou généralisée justifiée, sans choisir le modèle uniquement sur la significativité. Un probit ordinal est une sensibilité. Ne pas coder Q6 comme une variable continue gaussienne par défaut.

Rapporter les coefficients en odds ratios et probabilités prédites marginales avec intervalles de confiance, les tailles d'échantillon, les catégories de référence, les diagnostics d'ajustement, AIC/BIC et les comparaisons imbriquées lorsque leurs conditions sont réunies. Les différences de log-vraisemblance ne seront comparées que sur des échantillons identiques.

## 5. Plan de données manquantes

1. Reproduire les fréquences de toutes les variables sur le fichier brut.
2. Comparer les profils observés des répondants Q6 et des non-répondants Q6.
3. Distinguer refus, NSP, non applicable, non posé et missing système.
4. Présenter l'analyse complete-case avec N exact et attrition par étape.
5. Ne pas imputer les NSP comme une réponse substantielle.
6. Toute imputation multiple éventuelle doit respecter le type ordinal/nominal, inclure des variables auxiliaires justifiées et être comparée à l'analyse complete-case. Elle ne sera pas faite tant que le mécanisme et la qualité des variables auxiliaires ne sont pas examinés.

## 6. Plan de sondage et inférence

Le codebook décrit un plan probabiliste stratifié et multi-degrés, stratifié par région et milieu urbain/rural, avec tirage PPS des PSU et poids nationaux `withinwt_ea`/`withinwt_hh`.

- `REGION × URBRUR` est la construction de strates candidate, à confirmer.
- L'identifiant PSU doit être identifié dans le fichier brut et confirmé par les métadonnées officielles.
- Les poids doivent être inspectés et choisis selon l'estimand et la documentation Afrobarometer.
- Ne pas utiliser REGION, préfecture, commune, village, enquêteur ou répondant comme substitut de PSU.
- Tant que PSU, strates et poids ne sont pas authentifiés ensemble, aucun résultat ne sera qualifié de « design-based » ni présenté comme une inférence nationale avec variance correcte.
- En l'absence de clé PSU, limiter le rapport à des descriptions pondérées/non pondérées clairement qualifiées et aux associations exploratoires avec réserve explicite sur l'incertitude d'échantillonnage.

## 7. Mesure, validité et interprétation

Ce pilote n'établit pas la validité psychométrique d'une échelle générale de « confiance économique », « optimisme » ou « sentiment économique ». Q4A, Q5A et Q6 sont des items à contenu proche mais à horizons différents ; les corrélations entre eux peuvent refléter cohérence d'opinion et méthode commune. LPI mesure des privations vécues. Les items doivent rester séparés, sauf modèle de mesure indépendant et justifié.

Les contrôles de validité de contenu se fondent sur le libellé exact du questionnaire. La validité externe ne peut pas être testée par Q6 seul : il faudrait une réalisation future observable alignée temporellement et géographiquement.

## 8. Comparaison prédictive : explicitement exclue pour ce pilote

Aucun split aléatoire, cross-validation ou pseudo-holdout de Q6 ne sera présenté comme preuve de prévision économique future. Les prédicteurs et la cible sont mesurés dans la même enquête et la cible porte sur une attente déclarée, pas sur un résultat futur observé.

Une véritable évaluation prédictive devra être conçue séparément avec :
- des enquêtes répétées ou un panel permettant de suivre les anticipations et leurs réalisations ;
- des données macroéconomiques réalisées et des dates d'information alignées ;
- des prédicteurs disponibles avant la période cible ;
- des origines de prévision et horizons préspécifiés ;
- un holdout temporel final ;
- des benchmarks économiques standard, calibration et métriques de prévision.

## 9. Critères d'arrêt

L'estimation reste bloquée tant que :
1. le fichier brut officiel et sa version ne sont pas téléchargés et hashés ;
2. les libellés et domaines des variables ne sont pas vérifiés sur les métadonnées du fichier ;
3. les poids ne sont pas vérifiés ;
4. la clé PSU et les strates ne sont pas authentifiées pour toute inférence design-based ;
5. la règle exacte de reproduction du LPI n'est pas comparée à la variable publiée.

La réussite des tests du script ou du workflow ne vaut pas preuve empirique. Les analyses ne doivent pas être lancées tant que le fichier microdonnées n'est pas effectivement disponible et audité.

## 10. Extensions psychosociales exploratoires — version 0.2

L'inspection documentaire a identifié deux blocs additionnels. Ils ne modifient pas les hypothèses primaires H1–H3 et ne doivent pas être interprétés comme des échelles validées.

### P4 — Perception de la performance économique gouvernementale

Items Q47A–Q47E : gestion de l'économie, amélioration des conditions de vie des pauvres, création d'emplois, stabilité des prix, réduction des inégalités. Échelle ordinale 1 (très mal) à 4 (très bien), avec codes de non-réponse 8/9 et non demandé 9994.

Les cinq items seront analysés séparément, puis dans un bloc conjoint si les effectifs et la colinéarité le permettent. Aucun score global ne sera construit à ce stade. Q47A est le plus proche du domaine macroéconomique de Q4A/Q5A ; les analyses devront documenter leur chevauchement conceptuel et la corrélation potentielle de méthode commune.

### P5 — Confiance institutionnelle

Items Q37A–Q37F : confiance envers le président, l'Assemblée nationale, la commission électorale, le conseil communal, le parti au pouvoir et les partis d'opposition. Échelle ordinale 0 (pas du tout confiance) à 3 (beaucoup confiance), codes 8/9 et 9994 non substantiels.

Chaque institution est traitée comme un indicateur distinct. Un facteur général de confiance ne sera estimé qu'en analyse de mesure séparée, après justification théorique, diagnostic de structure interne, validité discriminante et, si comparaison de groupes, invariance. Les résultats par item sont exploratoires et soumis à correction ou contrôle de multiplicité.

### Comparaisons exploratoires supplémentaires

| Modèle | Spécification | Statut |
|---|---|---|
| P4 | B1 + Q47A–Q47E | Exploratoire, performance publique perçue |
| P5 | B1 + Q37A–Q37F | Exploratoire, confiance institutionnelle |

P4 et P5 sont estimés séparément avant toute spécification combinée. Les analyses ne démontrent pas de médiation, de causalité institutionnelle ou d'effet sur l'économie réelle. Les blocs psychosociaux doivent être comparés à B1 sur un échantillon identique ; les pertes d'effectifs dues aux NSP sont rapportées.

**Aucune hypothèse primaire n'est ajoutée après inspection des fréquences.** Ces variables restent des extensions exploratoires préspécifiées dans cette version du protocole, et leur statut est conservé dans les rapports.


## 11. Conditions matérielles du ménage — version 0.3

Le benchmark B1 inclut désormais Q91A (emplacement des toilettes/latrine) et Q93A (raccordement au réseau CEET) comme contrôles principaux d'infrastructure. Le modèle P2 ajoute le LPI à cette référence enrichie afin de tester si l'expérience de privation apporte une information distincte des infrastructures observées.

Q91B et Q92 sont des sensibilités sur l'accès à l'eau ; Q93B est strictement conditionnel à Q93A et doit être analysé parmi les seuls ménages raccordés ; Q93C est une sensibilité sur les sources d'électricité alternatives. Les codes « non applicable » de Q93B/Q93C ne doivent pas être assimilés à des non-réponses ordinaires.

