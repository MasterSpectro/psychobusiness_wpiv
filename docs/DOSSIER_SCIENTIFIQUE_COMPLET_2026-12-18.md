# DOSSIER SCIENTIFIQUE CONSOLIDÉ — PSYCHOBUSINESS

**Auteur : Tété Etonam Kondo (T.E. KONDO)**  
**État des travaux : 18 décembre 2026**  
**Dépôt de référence : `MasterSpectro/psychobusiness_wpiv`**  
**Nature : rapport scientifique de synthèse, distinct du livre**

## Objet du dossier

Ce document rassemble l'état du programme scientifique, les résultats empiriques disponibles, les limites méthodologiques, le statut du logiciel et les décisions de recherche. Il ne constitue pas une déclaration de validation globale de Psychobusiness. Il doit servir de document de référence pour le pilotage scientifique, la revue externe et l'actualisation du livre.

## 1. Définition et ambition scientifique

Psychobusiness est proposé comme un programme interdisciplinaire de recherche empirique étudiant les relations entre connaissances économiques et financières, croyances, perceptions, attitudes, confiance, incertitude subjective, anticipations, contraintes matérielles et décisions économiques.

Son objet n'est pas de réduire les comportements à la psychologie individuelle. Les ressources, les institutions, les prix, le marché du travail, les réseaux sociaux, les chocs et les contraintes structurelles font partie du système explicatif. Les dimensions psychologiques et sociales sont des variables candidates dont la mesure et la contribution doivent être testées.

Le programme doit pouvoir produire des résultats positifs, nuls ou contradictoires. Il ne doit pas être protégé contre la réfutation par une définition trop large.

## 2. Ce qui compterait comme preuve

La validation est graduelle et non substituable :
1. qualité descriptive des données et des appariements ;
2. validité des mesures et des construits ;
3. reproductibilité sous rééchantillonnage et spécifications raisonnables ;
4. transportabilité entre périodes, pays et populations ;
5. valeur prédictive hors échantillon face à des références compétitives ;
6. identification causale lorsque le dispositif le permet ;
7. utilité décisionnelle, équité et sécurité des applications.

Un niveau ne prouve pas le suivant. Un coefficient significatif ne valide pas un construit ; une bonne prédiction ne prouve pas un mécanisme causal ; une simulation ne constitue pas une preuve empirique.

## 3. Architecture conceptuelle et analytique

L'architecture est modulaire plutôt que fondée sur un facteur psychologique global. Elle distingue :
- connaissances et littératie économique/financière ;
- croyances et représentations ;
- perceptions de la situation personnelle et collective ;
- confiance interpersonnelle et institutionnelle ;
- attitudes face au risque et horizon de planification ;
- anticipations ponctuelles et probabilistes ;
- incertitude individuelle ;
- désaccord collectif ;
- ressources, contraintes et contexte institutionnel ;
- décisions déclarées et comportements observés.

Les variables observées, les indicateurs construits et les variables latentes doivent rester distincts. Un indice composite n'est autorisé que si sa structure, son invariance, sa fiabilité et sa validité sont défendables pour l'usage visé.

## 4. Données et stratégie empirique

### 4.1 Consumer Expectations Survey — BCE

La CES permet d'étudier les relations entre caractéristiques Background et anticipations Monthly/Quarterly, avec un panel de consommateurs dans onze pays de la zone euro sur les vagues récentes. Les modules ont des fréquences, poids et univers différents. Les appariements et périodes doivent être exacts. Les poids WGT, WGT_Q et WGT_T ne sont pas interchangeables.

Les résultats disponibles comprennent :
- ACM Background et Monthly avec stabilité descriptive entre vagues ;
- MFA équilibrée exploratoire ;
- deux premières associations canoniques Background–Monthly modestes, reproduites sur les vagues 73, 76 et 81, avec bootstrap répondant et analyses leave-one-country-out ;
- tests temporels et entre pays montrant une valeur prédictive partielle et dépendante de l'issue ;
- CFA ordinale de confiance institutionnelle non convaincante, conduisant à conserver les cinq items séparément.

Ces analyses soutiennent des structures et relations interblocs, mais pas un facteur psychologique général.

### 4.2 WPIV — anticipations de dépenses

Le protocole WPIV teste la relation entre incertitude individuelle U_it, désaccord collectif D_loo/D_gt et espérance de dépense au mois suivant. Le modèle français pondéré est la référence confirmatoire ; les analyses internationales sont secondaires/exploratoires. Les estimations doivent distinguer variation intra-individuelle, variation entre personnes, agrégats de groupe et période.

### 4.3 NY Fed Survey of Consumer Expectations

Le pont externe NY Fed SCE examine la relation entre connaissances financières/numératie et dispersion des anticipations d'inflation. Il constitue une convergence conceptuelle partielle, non une réplication exacte des mesures CES ou WPIV.

### 4.4 Données africaines et Togo

La validation au Togo exige un protocole propre. EHCVM/INSEED, Afrobarometer et Global Findex doivent être audités quant aux instruments, vagues, univers, pondérations, strates, grappes, identifiants et possibilités longitudinales. Afrobarometer Togo R10 est un pilote exploratoire. Il ne faut pas imputer des PSU ou strates absents pour prétendre à une inférence fondée sur le plan de sondage.

## 5. Résultats empiriques : synthèse

### 5.1 Structures multivariées CES

- ACM Background : profils de contributions stables en split-half ; cela établit une reproductibilité descriptive, pas une échelle psychologique.
- ACM Monthly : profils de contributions stables sur plusieurs vagues.
- CCA Background–Monthly : deux associations canoniques modestes répliquées sur les vagues 73, 76 et 81 ; les résultats LOCO sont positifs dans les onze pays pour les deux ponts.
- MFA : première recherche de dimensions communes, sans facteur global partagé fort identifié.
- Confiance institutionnelle : CFA unidimensionnelle non acceptée ; les cinq items restent séparés.
- NY Fed SCE : lien connaissances–incertitude soutenu partiellement, avec des mesures distinctes.

### 5.2 WPIV français : résultat confirmatoire non soutenu

Les hypothèses H1 et H2 ne sont pas soutenues dans la spécification française pondérée gelée. Le coefficient de U_it est négatif mais non significatif ; D_loo n'est pas significatif. Le modèle ne doit pas être présenté comme une démonstration d'effet.

### 5.3 Sensibilité internationale hors France — A1.1

| Cohorte d'origine | Pays conservés | N | β(U_it), M2 | p | β(U_it), M3 | p | β(D_loo), M3 | p |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Six pays | BE, DE, ES, IT, NL | 571 085 | −0,4037 | 0,000105 | −0,3947 | 0,000155 | −0,00549 | 0,711 |
| Onze pays | AT, BE, DE, EL, ES, FI, IE, IT, NL, PT | 592 784 | −0,2228 | 0,0435 | −0,2241 | 0,0495 | −0,00594 | 0,667 |

L'association U_it reste négative après exclusion de la France, mais dépend de la cohorte. D_loo demeure non significatif. Ce résultat est exploratoire et n'annule pas le résultat confirmatoire français.

### 5.4 Sensibilité aux bornes extrêmes — A1.2

| Spécification | N | β(U_it) | SE | p | β(D_loo) | SE | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Référence pondérée | 140 352 | −0,25491 | 0,17864 | 0,1536 | +0,00750 | 0,02988 | 0,8019 |
| Bornes −100/+100 exclues | 140 287 | −0,22579 | 0,17717 | 0,2025 | +0,01309 | 0,03633 | 0,7186 |

Le contrôle de reproduction est exact sur l'effectif et le coefficient de référence. La conclusion ne change pas : aucune hypothèse confirmatoire n'est soutenue à 5 %.

### 5.5 NY Fed SCE — bootstrap des scores A2.2

999 réplications bootstrap répondant réussies ont été vérifiées par score et période.

| Période | Score | Moyenne pondérée | SE bootstrap | IC 95 % |
|---|---|---:|---:|---:|
| 2025–2026 | Numératie | 3,6346 | 0,04509 | [3,5448 ; 3,7230] |
| 2025–2026 | Littératie financière | 1,7156 | 0,01852 | [1,6791 ; 1,7486] |
| 2025–2026 | Total exploratoire | 5,3502 | 0,05434 | [5,2410 ; 5,4551] |
| 2020–2024 | Numératie | 3,6342 | 0,01981 | [3,5947 ; 3,6727] |
| 2020–2024 | Littératie financière | 1,6995 | 0,00906 | [1,6824 ; 1,7177] |
| 2020–2024 | Total exploratoire | 5,3337 | 0,02391 | [5,2877 ; 5,3792] |

Ce bootstrap répondant est une approximation et non une estimation de variance design-based SCE. Le total à sept items reste exploratoire.

### 5.6 WPIV : diagnostics d'identification sur échantillon commun

Échantillon français commun : 140 352 observations, 13 475 répondants, 77 vagues.

| Modèle | Variables ajoutées | R² within | Gain |
|---|---|---:|---:|
| M0 | Contrôles et effets fixes | 0,024719 | — |
| M1 | + C1120 | 0,025095 | +0,000376 |
| M2 | + U_it | 0,025154 | +0,0000588 |
| M3 | + μ_loo et D_loo | 0,025162 | +0,00000752 |

Tests incrémentaux : C1120 p = 0,184 ; U_it p = 0,154 ; bloc groupal p = 0,960. Avec covariance répondant × cellule quintile-vague : U_it p = 0,161 ; D_loo p = 0,785.

U_it varie chez 86,3 % des répondants disposant d'au moins deux observations. Sa corrélation partielle pondérée avec C1120 après contrôles et effets fixes est −0,132. Ces diagnostics indiquent une séparabilité statistique partielle mais pas un apport explicatif incrémental démontré. L'effectif efficace minimal après complete-case est 88,85, malgré un seuil de 100 appliqué en amont lors de la construction des cellules.

## 6. Statut des portes d'analyse

| Analyse | Statut au 18-12-2026 | Commentaire |
|---|---|---|
| A1.1 exclusion France | Clôturée | Sensibilité vérifiée |
| A1.2 valeurs extrêmes | Clôturée | Contrôle de reproduction réussi |
| A1.3 non pondéré | Clôturée | Selon protocole |
| A2.1 pénalités CCA | Partielle | Tableau complet hors échantillon restant |
| A2.2 bootstrap SCE | Clôturée | Bootstrap répondant approximatif |
| Identification économique WPIV | Exécutée | Apport incrémental non démontré |
| Validité psychométrique globale | Non acquise | Pas d'échelle générale validée |
| Causalité | Non établie | Pas d'identification causale globale |
| Réplication externe complète | Non acquise | NY Fed pont conceptuel partiel |
| Validation Togo | À construire | Audit et protocole nationaux nécessaires |

## 7. PPM V2 et simulations : rôle et limites

Le PPM V2 constitue le cœur méthodologique envisagé pour évaluer la valeur prédictive des dimensions psychologiques et sociales au-delà des références économiques. Les simulations multi-graines servent à tester le comportement de l'estimateur sous des mécanismes générateurs connus, notamment sous hypothèse nulle, mesure bruitée et scénarios adversariaux.

Elles peuvent détecter des erreurs logicielles, des biais de sélection ou une inflation des faux positifs. Elles ne prouvent pas que les variables réelles mesurent les construits annoncés ni que le modèle fonctionne dans la population. Les résultats Monte-Carlo doivent être interprétés comme validation du comportement algorithmique dans les DGP spécifiés, non comme preuve empirique de Psychobusiness.

La preuve empirique exige des données observées indépendantes, une mesure valide, des comparaisons aux benchmarks, une validation temporelle, une incertitude sur les différences de performance et une réplication.

## 8. Architecture du logiciel

Le logiciel doit être un instrument de recherche traçable, non une machine à produire un score universel. Chaque fonction doit indiquer :
- niveau de maturité (descriptif, exploratoire, mesure validée, prédictif, causal) ;
- source et version des données ;
- unité d'analyse, période, univers et critères d'inclusion ;
- définition des variables et transformations ;
- pondérations et limites du plan de sondage ;
- méthode, hypothèses et benchmarks ;
- incertitude, calibration et domaine de validité ;
- avertissements et conditions d'utilisation.

Les analyses WPIV confirmatoires restent séparées et gelées. Les modules exploratoires ne doivent pas réécrire les analyses confirmatoires. Les microdonnées et identifiants ne doivent pas être exportés.

## 9. Programme de recherche prioritaire

1. Achever A2.1 : grille de pénalités CCA, validation interne sans fuite et comparaison hors échantillon des paramètres.
2. Comparer les prédictions Background à des benchmarks démographiques, socio-économiques et macroéconomiques solides, avec rolling-origin.
3. Estimer l'incertitude des différences de performance et vérifier la calibration.
4. Répliquer les relations dans une source indépendante avec variables réellement comparables.
5. Construire le protocole Togo après audit EHCVM/INSEED, Afrobarometer et Global Findex ; documenter les plans de sondage et les temporalités.
6. Préenregistrer les hypothèses, les issues primaires, les seuils d'amélioration utile et les règles d'arrêt.
7. Développer le logiciel à partir des indicateurs validés, avec provenance et incertitude.
8. Réviser le livre après revue scientifique indépendante et clarification des droits de données.

## 10. Gouvernance, éthique et droits

Aucune microdonnée individuelle ni aucun identifiant ne doit apparaître dans les documents publics. Les résultats doivent être agrégés et contrôlés contre les risques de réidentification. Les scores ne doivent pas servir à refuser un crédit, fixer un taux, profiler une personne ou manipuler ses perceptions sans validation, base légale, analyse d'équité et contrôle humain.

La publication d'un ouvrage ou d'un produit commercial fondé sur des résultats dérivés de microdonnées CES nécessite une clarification écrite des droits et conditions BCE applicables. Les conditions NY Fed doivent également être vérifiées. Les références bibliographiques, DOI, éditions et citations doivent faire l'objet d'une vérification finale.

## 11. Conclusion générale

Les résultats justifient la poursuite de Psychobusiness comme programme de recherche empirique multidimensionnel. Ils montrent qu'il est possible d'étudier conjointement connaissances, perceptions, attitudes et anticipations avec des méthodes reproductibles, et que certaines relations interblocs présentent une stabilité intéressante.

Cependant, les résultats WPIV français sont négatifs pour les hypothèses confirmatoires principales, les gains explicatifs incrémentaux sont faibles, les facteurs latents généraux ne sont pas validés, la valeur prédictive est partielle et dépend de l'issue, et la validation externe reste incomplète.

La formulation scientifique correcte est donc : **Psychobusiness est un programme de recherche empirique interdisciplinaire, falsifiable et en construction. Sa valeur ajoutée doit encore être démontrée par des mesures valides, des comparaisons prédictives compétitives, des réplications indépendantes et des validations contextuelles, notamment au Togo.**

## 12. Documents de référence et traçabilité

- Manuscrit complet : `book/PSYCHOBUSINESS_MANUSCRIPT_COMPLETE_2026-12-18.md`.
- Synthèse empirique actualisée : `docs/PSYCHOBUSINESS_EMPIRICAL_SYNTHESIS.md`.
- Statut des analyses : `docs/EMPIRICAL_ANALYSES_STATUS_2026-12-12.md`.
- Diagnostics WPIV : `docs/WPIV_ECONOMIC_IDENTIFICATION_DIAGNOSTICS_RUN_49729106214.md`.
- Sensibilités A1.1/A1.2 : `docs/REVIEWER_SENSITIVITIES_A1_1_A1_2_RUN_49725222077.md`.
- Bootstrap NY Fed SCE : `docs/NYFED_SCE_EXTERNAL_BRIDGE_RUN_49724893316.md`.
- Registre des preuves : `book/REGISTRE_DES_PREUVES.md`.
- Checklist de publication : `book/FINAL_PUBLICATION_CHECKLIST.md`.

---
**Note de statut :** document complet pour le pilotage scientifique au 18 décembre 2026 ; il ne certifie ni la validation scientifique globale ni l'autorisation de publication commerciale.


# ANNEXES TECHNIQUES — EXTRAITS DES RAPPORTS DE CONTRÔLE

# Psychobusiness — synthèse de la démonstration empirique (CES, état au 10 décembre 2026)

**Statut scientifique :** résultats exploratoires reproductibles et associations inter-blocs documentées ; la validation d'un construit psychologique global, d'une typologie et d'un indice composite n'est pas acquise.

## 1. Question et proposition empirique

Psychobusiness étudie comment les perceptions économiques, les anticipations subjectives, les connaissances financières, les attitudes de confiance, les préférences et les contextes socio-économiques s'organisent et sont associés aux anticipations économiques des ménages.

La proposition testable n'est pas que « la psychologie détermine l'économie ». Elle est plus limitée et falsifiable :

> Les anticipations économiques déclarées par les ménages sont associées à plusieurs dimensions observables de leur rapport à l'économie ; ces associations peuvent être mesurées, reproduites dans le temps et comparées entre pays, sous réserve de la qualité des instruments et de la comparabilité des mesures.

Le programme distingue quatre niveaux qui ne doivent pas être confondus :
1. **Indicateurs observés** : réponses aux items CES.
2. **Structures multivariées** : axes ou dimensions statistiques exploratoires.
3. **Construits latents** : dimensions psychologiques exigeant une validation de mesure spécifique.
4. **Indices ou profils Psychobusiness** : produits analytiques dérivés, qui ne seront envisagés qu'après validation des niveaux précédents.

## 2. Données, périmètre et qualité

Le programme utilise les microdonnées CES de la BCE : module Background, Monthly et, lorsque les univers le permettent, Quarterly. Les analyses documentées sont fondées sur les fichiers et vagues indiqués dans chaque rapport technique.

### 2.1 Contrôles techniques franchis

- Le fichier Background audité contient 169 785 identifiants distincts non vides, sans doublon d'identifiant ni conflit pays.
- Les 158 347 identifiants observés dans les fichiers Monthly 2022–2026 sont retrouvés dans le Background audité ; aucun identifiant Monthly du périmètre testé n'est absent du Background.
- La jointure technique est vérifiée sur l'identifiant répondant, avec contrôle du pays. Le niveau individu-vague reste la clé d'analyse des observations répétées.
- Les modules et leurs pondérations sont distincts : Monthly `WGT`, Quarterly `WGT_Q`, Topical `WGT_T`. Les poids ne sont pas interchangeables.
- L'incohérence entre le CSV Background courant (169 785) et le tableau de dénombrement des métadonnées (157 951) est reproduite dans la diffusion BCE consultée. Le nombre 157 951 n'est donc pas utilisé comme dénominateur du CSV courant ; la provenance et l'horodatage doivent rester documentés.
- Les réponses spéciales, les univers conditionnels, les grilles probabilistes et les changements de codage sont traités séparément. Les grilles probabilistes anciennes et nouvelles ne sont pas fusionnées sans harmonisation documentée.

Ces contrôles autorisent les analyses portant sur les blocs et échantillons explicitement audités. Ils ne signifient pas que toutes les variables CES peuvent être combinées dans une matrice unique.

## 3. Résultats multivariés par bloc

### 3.1 Background : attitudes, connaissances et décisions

L'ACM sur dix variables Background utilise 165 882 observations complètes. Les cinq premiers axes expliquent 18,44 % de l'inertie. Les réponses aux quatre questions objectives de connaissance financière et leurs modalités « Don't know » dominent les premiers axes ; la confiance, l'inégalité perçue, l'horizon de planification et les décisions financières contribuent davantage à d'autres axes.

La solution est reproductible entre deux moitiés stratifiées par pays : les corrélations des profils de contributions sur les cinq premiers axes vont de 0,994 à 1,000. Les profils des trois premiers axes sont globalement plus cohérents entre pays que les axes ultérieurs. L'exclusion des « Don't know » donne une inertie cumulée proche (18,27 %), mais élimine environ 34 % des observations et peut introduire un biais de sélection.

**Interprétation :** le Background présente une structure descriptive multidimensionnelle reproductible dans l'échantillon, mais les axes ne sont pas encore des facteurs psychologiques validés et ne doivent pas recevoir de noms substantiels définitifs.

### 3.2 Connaissances financières : mesure subjective et réponses objectives

Les quatre items objectifs corrigés selon les clés officielles donnent un KR-20 de 0,462. La corrélation de Spearman entre auto-évaluation et nombre de réponses correctes est de 0,204. Les items ont des corrélations positives mais modestes.

**Décision :** ne pas présenter les quatre questions comme une échelle unidimensionnelle validée de littératie financière. Conserver séparément auto-évaluation, réponses correctes et « Don't know ». Le nombre de bonnes réponses peut être utilisé comme prédicteur descriptif, avec cette réserve explicite.

### 3.3 Anticipations qualitatives Monthly

Une ACM pondérée sur treize items qualitatifs est reproductible sur les vagues 73, 76, 79, 80 et 81, avec 19 268 à 20 111 observations par vague, onze pays et 60 catégories observées. Les cinq premiers axes expliquent entre 30,37 % et 31,23 % de l'inertie. Les corrélations des profils de contributions entre vague 81 et les vagues précédentes vont de 0,914 à 0,998.

Une sensibilité par rangs ordinaux a également été menée sur la vague 81. Elle confirme qu'une représentation ordinale complémentaire est possible, mais sa variance expliquée n'est pas directement comparable à l'inertie de l'ACM et certains axes sont moins stables.

**Interprétation :** le bloc qualitatif présente une structure descriptive temporellement reproductible ; ce résultat ne constitue pas un test formel d'invariance longitudinale.

### 3.4 Confiance institutionnelle

Les cinq évaluations de confiance institutionnelle (0–10) sont disponibles aux vagues 74, 77 et 80, et non à la vague 81. Sur les répondants complets, l'alpha standardisé varie de 0,9392 à 0,9406 ; la première composante explique 80,56 % à 80,91 % de la variance des rangs. Les matrices de corrélations pondérées et les contributions de la première composante se reproduisent fortement entre vagues.

**Interprétation :** bloc observé fortement cohérent et temporellement reproductible. La forte cohérence peut aussi signaler une redondance des items ; elle ne remplace pas une CFA/IRT ordinale ni un test d'invariance.

### 3.5 Distributions probabilistes d'anticipations

Sur la vague 81, les intersections valides des vecteurs de probabilité prix, prix immobiliers et revenus sont élevées. Le bloc MAM–ERPS à six caractéristiques (trois approximations de changement attendu et trois mesures ERPS d'incertitude ordinale) présente une structure PCA pondérée claire : PC1 est dominée par les trois mesures ERPS ; les composantes suivantes distinguent surtout les anticipations de prix, de prix immobiliers et de revenus. La solution est très proche entre pondération et non-pondération, et les profils de contributions se reproduisent entre deux moitiés stratifiées.

La représentation ERPS est retenue comme mesure d'incertitude ordinale car elle accepte les distributions clairsemées et multimodales. Les changements attendus MAM restent des approximations par milieux de classes, et non les moments officiels obtenus par ajustement triangulaire ou bêta généralisé BCE.

**Interprétation :** les réponses probabilistes contiennent une structure commune d'incertitude subjective, distincte des niveaux d'anticipation attendue. Il s'agit de caractéristiques statistiques de distributions d'anticipations, pas encore de dimensions psychologiques.

## 4. Pont empirique entre Background et anticipations économiques

### 4.1 Vague 81 : associations inter-blocs

La fusion Background–Monthly vague 81 fournit 20 035 correspondances techniques et 19 272 cas complets dans onze pays. Les modèles pondérés incluent des effets fixes pays et des blocs de variables Background.

Le pouvoir explicatif pondéré en échantillon est modeste : R² de 3,41 % à 6,95 % selon l'issue. Les contributions conditionnelles sont différenciées :
- confiance et inégalité perçue : bloc le plus contributif pour l'approximation de variation attendue des prix (partial R² = 2,70 %) ;
- connaissances financières : bloc le plus contributif pour l'incertitude ERPS des prix (2,99 %), des prix immobiliers (2,57 %) et des revenus (2,69 %) ;
- risque, planification et contrôle des décisions : contributions plus faibles dans cette spécification.

Le holdout aléatoire 70/30 stratifié par pays conserve des R² pondérés positifs sur les six issues (2,15 % à 6,22 %), mais inférieurs aux R² d'entraînement. C'est une validation interne à la même vague, et non une validation temporelle ou externe.

### 4.2 Réplication temporelle

Les modèles Background–Monthly sont répétés sur les vagues 73, 76 et 81, avec 19 272 à 19 422 cas complets par vague et onze pays. Les blocs de confiance/inégalité expliquent conditionnellement 2,24 % à 2,70 % de la variation de l'approximation d'anticipation des prix. Le coefficient de confiance généralisée est négatif dans les trois vagues. Le bloc de connaissances est le plus grand bloc conditionnel dans les six modèles d'incertitude ERPS, avec des partial R² allant de 2,01 % à 3,03 %.

Les R² globaux restent modestes (environ 3,4 % à 8,8 %). Les répondants peuvent se répéter entre vagues : il s'agit d'une réplication temporelle des associations, pas d'échantillons indépendants.

### 4.3 Hétérogénéité entre pays

Les corrélations descriptives non ajustées montrent une hétérogénéité réelle, notamment pour les connaissances et l'incertitude. Les modèles ajustés avec rangs pondérés intra-pays montrent, en vague 81, des pentes négatives de confiance vers l'anticipation des prix dans les onze pays, et des pentes positives de l'accord avec l'énoncé sur les inégalités vers l'anticipation des prix dans les onze pays. Les pentes de connaissance vers les trois incertitudes ERPS sont négatives dans les onze pays dans ces modèles ajustés.

Les interactions pays sont détectables, mais n'ajoutent que 0,33 % à 0,47 % de R² partiel. Les p-values HC3 ne constituent pas une inférence complète tenant compte du plan de sondage CES. Les résultats indiquent des intensités nationales différentes, pas onze types psychologiques nationaux.

## 5. Synthèse de la preuve disponible

| Proposition | État des preuves | Conclusion autorisée |
|---|---|---|
| Les réponses économiques CES sont multidimensionnelles | Soutien descriptif dans plusieurs blocs | Plusieurs structures statistiques observables existent |
| Certaines structures sont reproductibles | Soutien split-half et temporel dans les blocs testés | Les profils ne semblent pas être de simples artefacts d'une seule vague ou moitié |
| Les caractéristiques Background sont liées aux anticipations | Soutien sur vague 81 et répétition sur vagues 73/76/81 | Associations inter-blocs modestes mais répétées |
| Les associations sont identiques dans tous les pays | Non | Les directions ajustées peuvent être communes, mais les amplitudes varient |
| Les connaissances financières forment une échelle validée | Non | Les items et réponses « Don't know » doivent rester séparés |
| Une typologie universelle des ménages est établie | Non testé | Aucune typologie ne doit être publiée à ce stade |
| Un indice Psychobusiness global est validé | Non | Aucun score global ne doit être calculé ou commercialisé |
| Psychobusiness démontre une causalité psychologique | Non | Les résultats sont associatifs et descriptifs |

## 6. Conclusion scientifique provisoire

Les analyses CES apportent un soutien empirique initial à la proposition centrale de Psychobusiness : les anticipations économiques déclarées ne sont pas isolées des attitudes, connaissances et perceptions des répondants. Plusieurs blocs observés présentent des structures multivariées reproductibles, et certaines associations entre caractéristiques Background et anticipations Monthly sont modestes mais répétées dans le temps et dans les onze pays.

La démonstration est donc **plus avancée qu'une simple intuition**, mais elle reste une démonstration exploratoire d'associations et de structures descriptives. Elle ne valide pas encore une théorie causale, une échelle psychométrique générale, des profils de ménages ni un indice composite.

La formulation scientifique défendable à ce stade est :

> **Psychobusiness est un cadre empirique d'analyse multidimensionnelle des relations entre attitudes, connaissances, perceptions et anticipations économiques des ménages. Les premiers résultats CES montrent des structures observables reproductibles et des associations inter-blocs répliquées, dont l'ampleur et la stabilité varient selon les dimensions, les issues et les pays.**

## 7. Travaux requis avant une démonstration forte

1. **Validation temporelle prédictive stricte :** réalisée avec entraînement sur la vague 73 et test sur la vague 81. Le run GitHub Actions 48588071969 a réussi sans alerte de matrice de rang déficient. Sur 19 364 cas complets d'entraînement et 19 272 cas de test, 8 377 répondants sont communs aux deux vagues et 10 895 répondants du test n'étaient pas observés dans la vague 73. Sur ces 10 895 nouveaux répondants, le modèle Background + pays conserve un R² pondéré positif pour les six issues (1,77 % à 4,03 %). Le gain de R² de test par rapport au modèle pays seul est de +4,09 points pour l'anticipation des prix, +4,72 points pour l'incertitude prix, +0,37 point pour l'anticipation immobilière, +2,78 points pour l'incertitude immobilière, environ +0,01 point pour l'anticipation des revenus et +3,46 points pour l'incertitude des revenus. Ce résultat constitue une validation temporelle interne prometteuse, mais pas une validation externe indépendante ; le gain est très faible pour l'anticipation des revenus et modeste pour les autres issues. Rapport et artefact : [workflow 48588071969](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588071969).
2. **Mesure ordinale formelle :** CFA/IRT ou modèles latents catégoriels, avec corrélations polychorïques lorsque les distributions et catégories le permettent ; vérifier la convergence et la stabilité des solutions.
3. **Invariance pays-vagues :** tester successivement l'invariance configurationnelle, métrique et scalaire avant toute comparaison des moyennes latentes. Si l'invariance échoue, rapporter les différences de fonctionnement des items et limiter les comparaisons.
4. **Validation externe :** relier les dimensions à des résultats non utilisés pour les construire, définis à l'avance, et vérifier le gain par rapport à des modèles de référence.
5. **Profils :** ne lancer les classifications qu'après validation des dimensions ; comparer classes latentes et méthodes de clustering, avec bootstrap, stabilité, taille minimale et validation sur échantillon réservé.
6. **Pondérations et incertitude :** documenter le plan d'échantillonnage, comparer pondérations et non-pondérations et, si les variables de plan sont disponibles, produire une inférence tenant compte du plan CES. HC3 seul ne suffit pas.
7. **Reproductibilité :** conserver les scripts, versions, graines, manifestes, rapports agrégés et contrôles de confidentialité. Ne publier aucune ligne, identifiant, score individuel ou prédiction individuelle.

## 8. Références méthodologiques

- Watkins, M. W. (2018). *Exploratory Factor Analysis: A Guide to Best Practice*. Journal of Black Psychology, 44(3), 219–246. https://doi.org/10.1177/0095798418771807
- *Psychological, psychiatric, and behavioral sciences measurement scales: best practice guidelines for their development and validation* (2024). Frontiers in Psychology. https://doi.org/10.3389/fpsyg.2024.1494261
- *One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6757227/
- *Measurement Invariance Conventions and Reporting: The State of the Art and Future Directions for Psychological Research*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5145197/
- Krüger, F. & Pavlova, L. (2023). *Quantifying subjective uncertainty in survey expectations*. International Journal of Forecasting. https://doi.org/10.1016/j.ijforecast.2023.06.001
- European Central Bank (2026). *Consumer Expectations Survey: Guide to the computation of aggregate statistics*. https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.en.pdf


## 9. Première recherche de dimensions communes entre blocs — MFA vague 81

Le workflow [48593858030](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593858030) a exécuté une analyse factorielle multiple équilibrée entre les dix variables catégorielles Background et les six caractéristiques probabilistes Monthly (MAM et ERPS pour prix, prix immobiliers et revenus). L'échantillon comprend 19 272 cas complets liés dans onze pays (96,19 % des répondants Monthly de la vague 81).

Les cinq premiers axes expliquent 19,24 % de l'inertie combinée. Le premier axe reçoit 29,7 % de variance propre du bloc Background, 56,5 % du bloc Monthly et 13,8 % de covariance interblocs. Malgré cette contribution des deux blocs, la corrélation entre leurs scores projetés n'est que de 0,168 (pondérée) et 0,191 (non pondérée). Les axes 2 à 5 sont largement dominés par un seul bloc et présentent des covariances interblocs faibles ou négatives. La solution pondérée et non pondérée est proche.

**Décision :** cette première MFA ne met pas en évidence de dimension commune forte entre Background et anticipations probabilistes. Elle soutient une architecture modulaire. Ce résultat n'annule pas les associations prédictives interblocs observées dans les régressions et les holdouts ; il indique que celles-ci ne se résument pas à un axe latent partagé dominant dans cette représentation.

Rapport détaillé : [MFA Background–Monthly vague 81](psychobusiness_block_balanced_mfa_wave81.md). Le test suivant est une CCA régularisée avec pénalisation choisie exclusivement dans l'échantillon d'entraînement, corrélations canoniques sur un test réservé et permutations intra-pays. Cette étape est en cours ; aucune dimension commune n'est nommée avant ses résultats.


## 10. CCA régularisée et stabilité temporelle des ponts interblocs

Le workflow matriciel [48595219004](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219004) a répliqué la CCA régularisée sur les vagues 73, 76 et 81, avec trois partitions par vague, centrage intra-pays et permutations intra-pays. Les échantillons complets liés comptent respectivement 19 364, 19 422 et 19 272 observations.

Les deux premières corrélations canoniques test pondérées sont :
- vague 73 : 0,273 et 0,179 ;
- vague 76 : 0,236 et 0,150 ;
- vague 81 : 0,258 et 0,175.

Les deux premières associations sont significatives dans les trois partitions de chacune des vagues (p ≤ 0,002 ; p ajustée Holm ≤ 0,006). Les sous-espaces de chargements à deux dimensions sont très proches entre vagues : cosinus principaux de 0,937 à 0,975 pour Background et de 0,964 à 0,999 pour Monthly. Les axes individuels se redistribuent davantage à la vague 76 ; la comparaison porte donc sur le sous-espace, pas sur les numéros d'axes.

**Décision :** deux ponts statistiques interblocs montrent une stabilité temporelle encourageante. Ils ne constituent pas des facteurs psychologiques réflexifs validés, et ne justifient aucun indice global. Le test leave-one-country-out des directions canoniques reste à faire.

Rapport : [stabilité temporelle de la CCA, vagues 73/76/81](psychobusiness_regularized_cca_temporal.md).

## 11. Confiance institutionnelle — CFA ordinale : facteur non validé

Le workflow corrigé [48599386585](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48599386585) a appliqué l'identification Wu–Estabrook et estimé séparément les modèles à un facteur. Le RMSEA robuste est de 0,322 dans l'ensemble vague 80, avec une médiane de 0,287 entre pays, 0,313 entre groupes temporels et 0,321 en split-half. Les CFI/TLI sont relativement élevés et les SRMR faibles, mais les indices d'ajustement absolu sont contradictoires ; le RMSEA reste très élevé dans chaque groupe national.

Les tests d'invariance rejettent plusieurs contraintes, notamment entre pays. Les résidus multigroupes sont modestes (maximum inférieur à 0,08), sans toutefois compenser l'insuffisance d'ajustement global.

**Décision :** le facteur réflexif unique de confiance institutionnelle n'est pas validé. Les cinq items c8011_1 à c8011_5 sont conservés comme variables observées distinctes, sans score latent, classement national ou comparaison de moyennes latentes.

Rapport : [CFA ordinale révisée et décision finale](monthly_wave80_trust_cfa_invariance.md).


## 12. Transportabilité interculturelle des ponts CCA

Le workflow leave-one-country-out [48595757401](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595757401) a entraîné les directions canoniques sur dix pays et les a testées dans le onzième, à tour de rôle. Les deux premières corrélations test pondérées ont des médianes de 0,244 et 0,179 ; elles sont positives et significatives après correction de Holm dans les onze pays. La sensibilité non pondérée donne des médianes de 0,238 et 0,171, également positives et significatives dans les onze pays.

La congruence médiane entre les profils de structure des pays exclus et le profil global est de 0,974/0,967 pour les deux composantes Background et 0,995/0,974 pour Monthly. Le centrage du pays test utilise ses moyennes marginales de blocs, mais jamais sa covariance interblocs pour estimer les directions. Il s'agit donc d'un test de transport des relations intra-pays, non d'une prédiction individuelle sans calibration locale.

**Décision :** les deux ponts statistiques interblocs passent les tests de partition, de temps et de transportabilité entre pays. Ils ne deviennent pas pour autant des facteurs psychologiques réflexifs ou des relations causales. La validation externe indépendante et la théorie des construits restent nécessaires.

Rapport : [validation leave-one-country-out CCA](psychobusiness_loco_cca_wave81.md).


## 13. Transport interculturel et temporel combiné

Le workflow [48596078524](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596078524) a répliqué le leave-one-country-out dans les vagues 73, 76 et 81. Pour la première composante, les médianes des corrélations test par pays sont 0,228, 0,231 et 0,244 ; les onze pays sont positifs et significatifs après correction de Holm à chaque vague. Pour la deuxième composante, les médianes sont 0,184, 0,178 et 0,179 ; les onze pays sont positifs et dix ou onze sont significatifs selon la vague.

**Décision :** les deux ponts interblocs sont transportables entre pays et stables dans le temps au sein du panel CES, sous réserve du centrage local des blocs dans le pays test. La troisième composante n'est pas retenue. Il s'agit de relations statistiques robustes, pas de facteurs psychologiques universels.

Rapport : [LOCO CCA sur les vagues 73/76/81](psychobusiness_loco_cca_temporal.md).


## 14. Validité externe du bloc de confiance institutionnelle

L'audit d'ancrages externes [48596460570](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596460570), sur 19 268 cas complets de la vague 80, montre des corrélations de rang pondérées intra-pays positives entre les cinq items institutionnels et la confiance généralisée b4100 (r = 0,283–0,310 ; IC bootstrap 95 % positifs). Les associations avec la perception des inégalités b4150 sont faibles et négatives (r = −0,023 à −0,102).

**Décision :** soutien convergent/discriminant externe préliminaire ; la confiance institutionnelle est reliée à la confiance généralisée sans s'y réduire, et reste distincte de la perception des inégalités. Les deux ancrages étant des items uniques, cette analyse ne remplace pas une validation discriminante entre facteurs latents.

Rapport : [validité externe du bloc institutionnel](monthly_wave80_trust_external_anchor_validity.md).


## 15. Incertitude bootstrap des ponts CCA

Le bootstrap stratifié par pays (199 réplications par vague et par régime de pondération) a réussi sur les vagues 73, 76 et 81. Les intervalles 95 % des deux premières corrélations canoniques hors échantillon restent entièrement positifs dans les six configurations pondérées/non pondérées. La troisième composante est faible et moins stable, avec des intervalles pondérés contenant zéro dans les trois vagues.

Après alignement des directions à la structure de référence, les profils dominants de connaissances et d'anticipations probabilistes conservent des intervalles de structure cohérents. Les catégories secondaires plus instables sont exclues de toute interprétation nominale.

**Décision :** la robustesse des deux ponts est renforcée par l'incertitude bootstrap, sans transformer ces associations en facteurs latents ou en relations causales. Le bootstrap conditionne sur les onze pays CES et ne constitue pas une validation externe indépendante.

Rapport : [bootstrap CCA sur trois vagues](psychobusiness_cca_bootstrap_validation.md).


## 16. Décision CFA révisée et validation externe NY Fed SCE

L'audit final CFA à un groupe et multigroupe ne valide pas le facteur réflexif unique de confiance institutionnelle : les RMSEA robustes restent très élevés (médiane nationale 0,287 ; groupes temporels 0,313 ; split-half 0,321), malgré des CFI/TLI élevés et des SRMR faibles. Les résidus restent modestes, mais l'ajustement absolu est contradictoire. Les cinq évaluations institutionnelles sont donc conservées comme variables observées distinctes, sans score latent ni comparaison de moyennes nationales.

À l'inverse, le pont « connaissances objectives ↔ incertitude anticipative » reçoit un soutien externe partiel dans le NY Fed SCE. Dans les périodes 2020–2024 (8 184 nouveaux répondants complets) et 2025–2026 (1 551), les corrélations pondérées entre scores de numératie/littératie et l'IQR des anticipations d'inflation sont négatives, avec IC bootstrap 95 % entièrement négatifs. Les régressions pondérées conservent ce signe après contrôle de l'âge, de l'éducation, du revenu, de la région et de la médiane anticipée d'inflation Q9_cent50. Une sensibilité utilisant log(Q9_var), avec les mêmes contrôles, confirme les six coefficients négatifs pour les trois scores dans les deux périodes. Le soutien externe partiel est donc robuste à deux mesures de dispersion. Cette analyse ne reproduit pas la CCA CES exacte et ne démontre aucune causalité.

Rapport : [validation externe NY Fed SCE](psychobusiness_nyfed_sce_external_bridge_validation.md).


## 7. Mise à jour du test WPIV longitudinal — run 49599603940 (15 décembre 2026)

Le pipeline complet a terminé avec succès et ses rapports agrégés ont été audités dans `docs/WPIV_RUN_49599603940_RESULTS_AUDIT.md`. Cette exécution porte sur 231 240 lignes françaises auditées, 15 110 répondants dans le panel construit et 140 352 observations complètes pour les modèles principaux.

### Résultat français confirmatoire

Dans la spécification pondérée gelée, H1 (`U_it`) n'est pas soutenue : β = −0,2549, SE = 0,1786, p = 0,1536. H2 (`D_gt`) n'est pas soutenue : β = +0,00750, SE = 0,0299, p = 0,8019. Le test conjoint donne χ²(2) = 2,096, p = 0,3507. Les sensibilités à double regroupement ne changent pas cette conclusion (p = 0,161 pour U et p = 0,785 pour D).

### Test prédictif

Sur 12 825 observations temporellement tenues à l'écart, M3 obtient MAE = 3,3071 contre 3,3105 pour M0, mais RMSE = 7,5808 contre 7,5733. L'écart de MAE est d'environ 0,10 % et le RMSE se dégrade légèrement. Aucune amélioration prédictive matérielle n'est démontrée.

### Résultats internationaux

Les modèles groupés donnent une association négative de U_it : six pays β = −0,3642 (p = 0,000062), onze pays β = −0,2404 (p = 0,0183). Le désaccord D_gt n'est pas soutenu dans ces modèles (p = 0,764 et p = 0,792). Les tests de dispersion des coefficients nationaux ne détectent pas d'hétérogénéité statistiquement nette, sans prouver l'équivalence des pays. Les résultats par pays restent souvent imprécis ; ils doivent être qualifiés d'exploratoires. Une sensibilité stricte recalculant l'effectif effectif dans l'échantillon M3 exact conserve l'association négative groupée de U_it, mais ne soutient toujours pas D_gt.

### Interprétation

La preuve disponible est asymétrique : le signal international de U_it mérite réplication, mais le test confirmatoire français est nul et le holdout ne montre pas de gain prédictif utile. Les données disponibles ne démontrent pas une théorie causale générale ni un indice Psychobusiness global. Le programme doit maintenant privilégier la réplication indépendante, la validation externe, les tests prédictifs rolling-origin et la clarification de la comparabilité des instruments.


## 8. Validation prédictive supplémentaire — Background–Monthly

Le holdout temporel strict vague 73 → vague 81 (run 49724879009) utilise 19 364 observations d'entraînement et 19 272 de test, dont 10 895 nouveaux répondants absents de la vague d'entraînement. Le modèle Background + pays améliore le R² pondéré sur les six issues par rapport au modèle pays seul, mais les gains varient fortement : parmi les nouveaux répondants, ils sont de +4,09 points pour l'anticipation des prix, +4,72 pour l'incertitude prix, +0,37 pour l'anticipation immobilière, +2,78 pour l'incertitude immobilière, presque nul pour l'anticipation des revenus et +3,46 pour l'incertitude des revenus. Rapport : `docs/BACKGROUND_MONTHLY_TEMPORAL_HOLDOUT_RUN_49724879009.md`.

## 9. Validation leave-one-country-out

Le run 49725489963 entraîne chaque modèle sur dix pays et le teste sur le pays entièrement laissé de côté. Avec un benchmark démographique, l'ajout de variables Background améliore le R² pondéré sur quatre issues sur six : anticipation des prix (+0,0284), incertitude prix (+0,0215), incertitude immobilière (+0,0170) et incertitude revenus (+0,0166). Il n'améliore pas les anticipations immobilières ni les anticipations de revenus. Rapport : `docs/LOCO_BACKGROUND_MONTHLY_RUN_49725489963.md`.

Ces deux tests soutiennent la valeur prédictive de certaines caractéristiques Background pour certaines distributions d'anticipations dans la CES. Ils ne démontrent pas que toutes les dimensions Psychobusiness prédisent tous les résultats, et ne valident pas directement les mesures WPIV U_it/D_gt. Le LOCO reste une validation géographique interne à la même enquête et les différences de performance n'ont pas encore d'intervalles d'incertitude.


## 10. Sensibilité aux panels dynamiques

Le run 49724872292 vérifie les retards et estime des modèles sans résultat retardé ainsi que plusieurs spécifications différence-GMM. Le modèle pondéré sans C6120_t donne β(U_it)=−0,324, p=0,085 ; la version non pondérée donne p=0,008, confirmant une sensibilité aux poids. Quatre spécifications GMM sur cinq échouent au diagnostic AR(2) et/ou Hansen. La seule spécification avec diagnostics non rejetés ne soutient ni U_it (p=0,772) ni D_gt (p=0,771). Cette analyse ne modifie pas la spécification confirmatoire et ne fournit aucune preuve causale. Voir `docs/WPIV_DYNAMIC_PANEL_BIAS_RUN_49724872292.md`.


## 11. CCA : deux ponts statistiques reproduits sur trois vagues

Les réexécutions MasterSpectro des vagues 73, 76 et 81 ont réussi 199 réplications bootstrap par vague. Les deux premières corrélations canoniques pondérées WGT de test sont respectivement 0,292/0,234, 0,238/0,148 et 0,264/0,177 ; leurs intervalles bootstrap à 95 % sont entièrement positifs. La troisième composante est faible et son intervalle pondéré inclut zéro.

Le LOCO CCA transporte les deux premières directions dans les onze pays sur les trois vagues. La première composante est significative après Holm dans 11/11 pays pour chaque vague ; la deuxième dans 10/11 pays en vagues 73 et 76, et 11/11 en vague 81. Ces résultats soutiennent deux ponts statistiques interblocs, non des facteurs latents ou une causalité. Rapport : `docs/CCA_BOOTSTRAP_LOCO_MASTERSPECTRO_2026-12-16.md`.

## 12. Connaissance financière : cohérence interne faible

Le run 49726995545 a audité 168 185 répondants. Le KR-20 des quatre items objectifs est 0,462 et la corrélation entre autoévaluation et score objectif est ρ=0,204. Le score ne doit pas être présenté comme une échelle unidimensionnelle validée ; les items et les réponses « ne sait pas » doivent rester distingués. Rapport : `docs/FINANCIAL_KNOWLEDGE_RUN_49726995545.md`.

## 13. Confiance institutionnelle : cohérence descriptive élevée, invariance non établie

Le bloc C8011 de la vague 80 présente 18 679 cas complets, 80,91 % de variance sur le premier axe et alpha standardisé 0,941. La CFA ordinale WLSMV a des diagnostics mixtes : RMSEA robuste élevé pour le modèle configural, indices absolus plus favorables après contraintes, mais tests de différence qui rejettent certaines contraintes de seuils entre pays et vagues. L'égalité des charges est mieux soutenue temporellement que par pays. Il n'est pas justifié de construire un score latent unique ou de comparer des moyennes latentes. Rapports : `docs/INSTITUTIONAL_TRUST_BLOCK_WAVE80_RUN_49727001894.md` et `docs/ORDINAL_CFA_TRUST_INVARIANCE_RUN_49727008359.md`.


---

# Mise à jour de la synthèse — 17 décembre 2026

Cette section actualise les conclusions précédentes à partir des artefacts vérifiés le 17 décembre 2026. Elle prévaut sur tout statut antérieur des analyses A1.1, A1.2, A2.2 et du diagnostic économique WPIV.

## A. Robustesse internationale sans la France — A1.1

Le workflow 49725222077 a réestimé les cohortes internationales sans inclure la France. L'association de l'entropie individuelle U_it avec l'espérance de dépense suivante reste négative : β = −0,3947 (p = 0,000155) dans la cohorte de cinq pays issue du panel de six pays, et β = −0,2241 (p = 0,0495) dans la cohorte de dix pays issue du panel de onze pays. Le désaccord D_loo n'est significatif dans aucune des deux cohortes (p = 0,711 et p = 0,667).

**Interprétation :** le signal négatif international de U_it ne dépend pas uniquement de la présence de la France, mais son amplitude et sa significativité sont sensibles à la composition de la cohorte. Il reste exploratoire et ne compense pas l'absence de confirmation dans l'estimation française primaire.

## B. Sensibilité aux valeurs extrêmes — A1.2

Après exclusion des réponses C1120 exactement égales à −100 ou +100, le coefficient français U_it est β = −0,2258 (SE = 0,1772 ; p = 0,2025), contre β = −0,2549 (p = 0,1536) dans la référence. D_loo reste non significatif (β = +0,0131 ; p = 0,7186). Le contrôle de reproduction retrouve exactement le N et le coefficient H1 de référence avant exclusion.

**Interprétation :** la sensibilité ne modifie pas la conclusion confirmatoire française. Le signe reste négatif, mais l'incertitude statistique demeure importante.

## C. Incertitude des scores SCE — A2.2

Le bootstrap répondant du NY Fed SCE a produit 999 réplications réussies pour les scores de numératie, de littératie financière et le total exploratoire à sept items, dans les deux extractions (2020–2024 et 2025–2026). Les moyennes pondérées, erreurs-types et intervalles percentiles sont consignés dans `docs/NYFED_SCE_EXTERNAL_BRIDGE_RUN_49724893316.md`.

**Interprétation :** l'incertitude d'échantillonnage des moyennes de scores est désormais documentée par le bootstrap approximatif prévu. Ce n'est pas une variance design-based du plan SCE. Le score total reste exploratoire et n'est pas une échelle unidimensionnelle validée.

## D. Diagnostic économique WPIV sur échantillon commun

Le workflow 49729106214 a réestimé M0–M3 sur le même échantillon français (N = 140 352 ; 13 475 répondants ; 77 vagues). L'ajout de U_it à M1 augmente le R² within de seulement 0,0000588 et le test incrémental donne p = 0,154. L'ajout du bloc groupal à M2 augmente le R² within de 0,00000752 et le test joint donne p = 0,960. La corrélation partielle pondérée entre U_it et C1120 après contrôles et effets fixes est −0,132 ; 86,3 % des répondants répétés présentent une variation de U_it. La covariance répondant × cellule quintile-vague ne change pas les conclusions (p = 0,161 pour U_it ; p = 0,785 pour D_loo).

**Interprétation :** U_it est statistiquement séparable de C1120 et varie dans le temps chez la majorité des répondants observés plusieurs fois, mais son apport explicatif incrémental n'est pas démontré pour l'issue WPIV. D_loo n'apporte pas d'information incrémentale détectable dans cette spécification. Le détail et la réserve sur l'effectif efficace post-complete-case figurent dans `docs/WPIV_ECONOMIC_IDENTIFICATION_DIAGNOSTICS_RUN_49729106214.md`.

## E. État consolidé de la preuve

| Dimension scientifique | État au 17 décembre 2026 | Conclusion |
|---|---|---|
| Structures multivariées descriptives Background et Monthly | Reproductibilité interne et temporelle documentée | Structures statistiques observables, pas facteurs latents validés |
| Deux ponts CCA Background–Monthly | Bootstrap, trois vagues et LOCO positifs | Relations interblocs reproductibles dans la CES, non causales |
| Pont connaissances–incertitude | Soutien externe partiel NY Fed SCE | Convergence conceptuelle partielle, non réplication exacte |
| Confiance institutionnelle | CFA ordinale à facteur unique non convaincante | Cinq items conservés séparément |
| WPIV France U_it → C6120(t+1) | Non significatif ; gain de R² très faible sur même échantillon | H1 non confirmée dans le test français |
| WPIV France D_loo → C6120(t+1) | Non significatif ; test groupal conjoint p = 0,960 | H2 non confirmée |
| WPIV international sans France | U_it négatif et significatif dans les cohortes étudiées | Association exploratoire dépendante de la cohorte |
| Typologie générale et indice Psychobusiness global | Non validés | Ne pas construire ni commercialiser de score global |

## F. Décision scientifique et ordre des travaux

La formulation la plus défendable reste celle d'un **programme de recherche empirique multidimensionnel** étudiant les relations entre attitudes, connaissances, perceptions, contextes et anticipations économiques. La preuve est plus forte pour l'existence de structures descriptives et de deux ponts statistiques interblocs dans la CES que pour l'effet incrémental des mesures WPIV sur les anticipations de dépense.

L'objectif n'est pas de confirmer Psychobusiness à tout prix. Le programme doit pouvoir conclure qu'une hypothèse est non soutenue, qu'un construit n'est pas validé ou qu'un modèle n'améliore pas les références.

### Prochaines priorités

1. **A2.1 — CCA :** compléter l'évaluation hors échantillon de chaque pénalité de régularisation, avec le même protocole de partitions externes et des métriques comparables. Tant que ce tableau n'existe pas, la sélection du paramètre reste insuffisamment documentée.
2. **Benchmarks prédictifs plus exigeants :** comparer les variables Background à des références démographiques, économiques et macroéconomiques préspécifiées, avec validation rolling-origin et incertitude sur les différences de performance.
3. **Réplication indépendante :** tester les relations dans une source indépendante comportant des variables comparables ; distinguer validation de construit, transportabilité et prédiction.
4. **Validation au Togo :** construire un protocole distinct avec les sources nationales et régionales disponibles (notamment EHCVM/INSEED et Afrobarometer), après audit des questionnaires, des univers, des vagues et des possibilités de suivi. Ne pas transposer directement les scores CES ou SCE.
5. **Mesure :** conserver les items observés tant que la structure factorielle, la validité convergente/discriminante, l'invariance et l'incertitude des scores ne sont pas établies.
6. **Logiciel :** implémenter les indicateurs comme modules traçables, avec provenance, définition, domaine de validité, incertitude et avertissements. Ne pas afficher un « indice Psychobusiness » global avant validation.
7. **Livre :** distinguer clairement les propositions théoriques, les résultats empiriques, les hypothèses non confirmées et les applications pratiques ; ne pas présenter les résultats exploratoires comme des lois établies.

**Statut de clôture :** les sensibilités A1.1, A1.2, A1.3 et A2.2 sont clôturées selon leurs protocoles respectifs ; A2.1 reste partielle. Les diagnostics économiques WPIV sont documentés. Les articles ne sont pas prêts à soumettre et la validation scientifique globale de Psychobusiness n'est pas acquise.


---

# Empirical analyses status — 12 December 2026

**Branch:** `research/psychobusiness-multivariate-validation`  
**Purpose:** evidence-based status of the five reviewer-objection analyses listed in `PRE_SUBMISSION_AUDIT_PLAN_2026-12-11.md`.  
**Rule:** only a reproducible model output or a documented independent calculation can close an analysis. Existing prose is not treated as a new empirical result.

## Results verified from existing artifacts

### A1.3 — Exact unweighted WPIV H1 estimate

**Status: Verified.**

Source: successful WPIV pipeline run [48654085370](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370), artifact `wpiv-audit-reports`, file `20261210T214202Z/unweighted_sensitivity.json`, individual-sample M2.

- Same complete-case sample as the weighted reference: N = 140,352 observations.
- Unweighted H1 coefficient on normalized entropy: β = −0.348292.
- Respondent-clustered standard error: 0.157518.
- 95% Wald interval (normal approximation): [−0.657027, −0.039558].
- p = 0.027028.
- This is a re-estimation of the same panel without WGT, not an independent replication. The survey-weighted primary estimate remains β = −0.2549, p = 0.154.

The WPIV manuscript, writing pack and pre-submission audit table have been updated with the exact estimate.

### A2.1 — Regularization-penalty grid: partial evidence only

**Status: In progress; not closed.**

Source: successful CCA run [48595219038](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595219038), artifact `psychobusiness_regularized_cca_wave81.json`.

The artifact records inner-validation first-component correlations for penalties 0.01, 0.03, 0.1, 0.3, 1.0 and 3.0 across three outer partitions. The best inner-validation penalty varies by split:
- Weighted: 3.0, 0.01, 1.0.
- Unweighted: 0.3, 0.01, 0.1.

Held-out canonical-correlation medians are 0.2579 and 0.1752 for the first two weighted components, and 0.2825 and 0.1847 unweighted. These are the selected-model test summaries, not a full held-out performance comparison for every penalty. A local audit of the three inner-validation splits gives mean first-component correlations across λ = 0.01, 0.03, 0.1, 0.3, 1 and 3 of 0.2125, 0.2127, 0.2134, 0.2144, 0.2145 and 0.2120 weighted; and 0.2462, 0.2462, 0.2462, 0.2457, 0.2421 and 0.2350 unweighted. The selected λ varies across splits (weighted 3, 0.01, 1; unweighted 0.3, 0.01, 0.1), consistent with a relatively flat objective at lower penalties and no single stable optimum. The article now reports this descriptive sensitivity. The artifact does not provide component-wise outer-test correlations for every candidate λ, so the full held-out penalty comparison remains open. A supplementary country-level meta-analysis excluding France was also calculated from stored country estimates, but it is not a substitute for the exact pooled leave-France-out regression (details in `SUPPLEMENTARY_AUDIT_CALCULATIONS_2026-12-12.md`).

## Analyses still requiring new calculations

### A1.1 — International cohorts excluding France

**Status: Open; reproducible implementation added, not executed.** The current six- and eleven-country international estimates include France. A new script, `scripts/run_pending_reviewer_sensitivities.py`, downloads the official 2020–2021 monthly CES files when absent (matching the existing WPIV pipeline's source URLs), refreshes the aggregate comparability audit, and reuses the frozen cross-country loader, country-wave grouping and fixed-effects estimator to estimate both cohorts after excluding France. It reports pooled country-wave FE estimates directly; it does not substitute a meta-analysis of country-specific coefficients.

### A1.2 — Endpoint-excluded / trimmed sensitivity

**Status: Open; reproducible implementation added, not executed.** The same script runs the frozen French WPIV pipeline twice: the baseline and a sensitivity in which C1120 values exactly equal to −100 or +100 are set missing before group means and dispersion are constructed. The panel rows are retained to preserve consecutive-wave outcome linkage. It exports exclusion counts, complete-case sizes and weighted H1/H2 estimates, and includes a check against the frozen H1 baseline (N = 140,352; β = −0.2549088251).

### A2.2 — Standard errors / confidence intervals for the total SCE score

**Status: Open; reproducible implementation added, not executed.** The SCE bridge script now computes 999 respondent-level nonparametric bootstrap replicates for each weighted mean score (numeracy, financial literacy and the seven-item exploratory total). It reports the point estimate, bootstrap standard error and percentile interval. This is explicitly labelled an approximate respondent-bootstrap interval, not a design-based SCE variance estimate; it does not account for panel recruitment, calibration, stratification or replicate-weight variance.

## Execution and manuscript decision

The repository branch contains the large CES monthly CSVs for 2022–2026 and the Background CSV under `data/raw/`; the official 2020–2021 monthly files are downloaded at execution time by the existing workflow and now by the new sensitivity runner when absent. The connector can inspect repository metadata and retrieve existing workflow artifacts, but the multi-hundred-megabyte row-level files are not mounted in the local Python runtime, and the connector has not provided a way to stream them into that runtime for direct estimation. The SCE workbooks are downloaded by the existing analysis script when it is run in its configured environment. No new GitHub Actions workflow was triggered for this audit.

Accordingly, only A1.3 is closed from existing output; A2.1 remains partially evidenced; A1.1, A1.2 and A2.2 remain open until the new scripts are executed and their outputs independently checked. The two manuscripts must remain empirical working drafts and must not be labelled submission-ready until the remaining analyses and other release gates are completed. No uncomputed result has been inserted into either article.


## Update — 17 décembre 2026 : exécution des sensibilités A1.1 et A1.2

Source : workflow réussi [49725222077](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49725222077), artefact `psychobusiness-pending-reviewer-sensitivities` (ID 16968856810). Le JSON a été téléchargé et contrôlé directement. Les fichiers mensuels CES 2020–2026 et le module Background ont été audités ; les résultats ci-dessous proviennent des estimations agrégées de l'artefact.

### A1.1 — Cohortes internationales sans la France

**Statut : exécuté et vérifié.** Il s'agit de réestimations groupées avec effets fixes pays × vague, pondération WGT et erreurs-types clusterisées par répondant ; ce ne sont pas des méta-analyses de coefficients pays.

| Cohorte de référence | Pays conservés | N H1 | β(U_it), M2 | p | β(U_it), M3 | p | β(D_loo), M3 | p |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Cohorte de six pays, France exclue | BE, DE, ES, IT, NL (5 pays) | 571 085 | −0,4037 | 0,000105 | −0,3947 | 0,000155 | −0,00549 | 0,711 |
| Cohorte de onze pays, France exclue | AT, BE, DE, EL, ES, FI, IE, IT, NL, PT (10 pays) | 592 784 | −0,2228 | 0,0435 | −0,2241 | 0,0495 | −0,00594 | 0,667 |

Le coefficient de l'incertitude individuelle reste négatif dans les deux cohortes sans la France ; sa significativité dépend de la composition de la cohorte et de la période disponible. Le coefficient de désaccord collectif reste non significatif dans les deux modèles. Ces résultats soutiennent une association conditionnelle exploratoire pour U_it, pas une causalité ni une généralisation universelle.

### A1.2 — Exclusion des valeurs extrêmes −100/+100 de C1120

**Statut : exécuté et vérifié.** Les valeurs exactement égales à −100 ou +100 sont rendues manquantes avant la construction des statistiques de groupe. Le panel conserve les lignes afin de ne pas casser les liens temporels.

| Spécification | N | β(U_it) | p | β(D_loo) | p |
|---|---:|---:|---:|---:|---:|
| Référence pondérée | 140 352 | −0,25491 | 0,1536 | +0,00750 | 0,8019 |
| −100/+100 exclus | 140 287 | −0,22579 | 0,2025 | +0,01309 | 0,7186 |

Le contrôle de reproduction confirme exactement l'effectif de référence (140 352) et le coefficient H1 de référence (−0,2549088251, tolérance 10⁻⁸). L'exclusion retire 65 observations de l'échantillon complet estimé ; 162 lignes contenant une valeur extrême sont identifiées dans les données de caractéristiques. Les conclusions H1/H2 ne changent pas : aucun coefficient n'est significatif à 5 % dans cette sensibilité.

### État révisé des cinq analyses

- **A1.1 : clôturée** — réestimation groupée hors France réalisée.
- **A1.2 : clôturée** — sensibilité aux bornes réalisée et contrôle de reproduction réussi.
- **A1.3 : clôturée** — estimation non pondérée exacte déjà vérifiée.
- **A2.1 : partielle** — grille de pénalisation CCA documentée, mais comparaison complète hors échantillon pour chaque pénalité toujours absente.
- **A2.2 : ouverte** — erreurs-types et IC du score SCE total par bootstrap répondant (999 réplications prévues) non encore vérifiés dans un artefact.

**Décision éditoriale :** intégrer A1.1 et A1.2 au supplément de robustesse et à la synthèse empirique, sans transformer les manuscrits en articles prêts à soumettre. A2.1, A2.2, l'audit d'identification économique et les conditions de diffusion restent des portes de contrôle.


### Update — 17 décembre 2026 : clôture de A2.2

Source : workflow réussi [49724893316](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49724893316), artefact `nyfed-sce-external-bridge-validation` (ID 16964653748), téléchargé et vérifié directement.

**A2.2 : clôturée pour l'estimation bootstrap répondant prévue.** Les deux extractions SCE (2025–2026, N = 1 551 nouveaux répondants complets ; archive 2020–2024, N = 8 184) comportent 999 réplications bootstrap réussies pour chacun des trois scores pondérés. Le score exploratoire à sept items présente :
- 2025–2026 : moyenne pondérée 5,3502 ; SE bootstrap 0,05434 ; IC95 % [5,2410 ; 5,4551].
- 2020–2024 : moyenne pondérée 5,3337 ; SE bootstrap 0,02391 ; IC95 % [5,2877 ; 5,3792].

Les scores de numératie et de littératie financière sont également documentés avec leurs SE et IC dans `NYFED_SCE_EXTERNAL_BRIDGE_RUN_49724893316.md`. Ces intervalles sont des approximations bootstrap au niveau répondant, non des variances design-based SCE.

**État révisé :** A1.1, A1.2, A1.3 et A2.2 sont clôturées selon leurs protocoles respectifs ; A2.1 demeure partielle, car la comparaison hors échantillon pour chaque pénalité CCA n'est pas encore disponible. Les diagnostics d'identification économique sur l'échantillon M3 commun restent à exécuter et examiner. Les manuscrits restent des drafts empiriques.


### Update — 17 décembre 2026 : diagnostics d'identification économique exécutés

Source : pipeline WPIV réussi [49729106214](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49729106214), artefact `wpiv-audit-reports` (ID 16970198853), fichier `economic_identification_diagnostics.json`, téléchargé et inspecté directement.

**Diagnostic exploratoire : exécuté et vérifié.** M0–M3 ont été réestimés sur le même échantillon français (N = 140 352 ; 13 475 répondants ; 77 vagues). Les gains de R² within sont très faibles : M0→M1 +0,000376 ; M1→M2 +0,0000588 ; M2→M3 +0,00000752. Les tests incrémentaux donnent p = 0,184 pour C1120, p = 0,154 pour U_it et p = 0,960 pour le bloc groupal (μ_loo, D_loo). La covariance répondant × cellule quintile-vague conserve des résultats non significatifs (p = 0,161 pour U_it ; p = 0,785 pour D_loo).

U_it est empiriquement variable (86,3 % des répondants ayant au moins deux observations présentent une variation) et sa corrélation partielle pondérée avec C1120 après contrôles et effets fixes est −0,132. La matrice transformée est de rang complet (11/11), nombre de condition 3,55. Ces diagnostics soutiennent une séparabilité statistique partielle, mais pas une validité psychométrique ni un effet explicatif incrémental démontré.

Précision : l'effectif efficace minimal des cellules analytiques après complete-case est 88,85, alors que le seuil 100 a été appliqué à la construction des statistiques de groupe avant cette restriction. Cette différence est désormais explicitée dans le rapport.

Rapport complet : `WPIV_ECONOMIC_IDENTIFICATION_DIAGNOSTICS_RUN_49729106214.md`.

### État révisé des analyses de contrôle

- A1.1, A1.2, A1.3 : clôturées.
- A2.2 : clôturée pour le bootstrap répondant approximatif prévu ; aucune variance design-based SCE n'est revendiquée.
- A2.1 : partielle ; le tableau complet des performances hors échantillon pour chaque pénalité CCA reste à produire.
- Diagnostics d'identification économique WPIV : exécutés et documentés ; ils ne soutiennent pas H1/H2 dans l'échantillon français.
- Les manuscrits restent des drafts empiriques ; aucune preuve de causalité ou de validation globale de Psychobusiness n'est revendiquée.


---

# WPIV — diagnostics d'identification économique sur l'échantillon commun M0–M3

**Date de vérification :** 17 décembre 2026  
**Exécution :** [WPIV pipeline 49729106214](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49729106214)  
**Artefact :** `wpiv-audit-reports` (ID 16970198853), fichier `economic_identification_diagnostics.json`  
**Statut :** diagnostics exploratoires exécutés avec succès ; spécification confirmatoire inchangée.

## 1. Échantillon et objectif

Les modèles M0, M1, M2 et M3 ont été réestimés sur le même échantillon complet français : **140 352 observations, 13 475 répondants, 77 vagues** (vagues 4–80). Cette comparaison corrige une limite du tableau historique où M2 et M3 pouvaient être rapportés sur des échantillons différents.

Les diagnostics examinent la variation intra-individuelle, la séparabilité empirique de l'entropie et de l'espérance ponctuelle, l'apport incrémental des blocs, la variation résiduelle du désaccord et une covariance à deux dimensions. Ils restent exploratoires et n'altèrent pas le protocole principal.

## 2. Modèles emboîtés sur échantillon commun

| Modèle | Variables ajoutées | R² within | Gain de R² within |
|---|---|---:|---:|
| M0 | Contrôles + effets fixes répondant et vague | 0,024719 | — |
| M1 | + C1120 (espérance ponctuelle) | 0,025095 | +0,000376 |
| M2 | + U_it (entropie individuelle) | 0,025154 | +0,0000588 |
| M3 | + moyenne et écart-type leave-one-out du groupe | 0,025162 | +0,00000752 |

Tests de Wald incrémentaux, avec covariance clusterisée par répondant :

| Ajout testé | χ² | ddl | p |
|---|---:|---:|---:|
| C1120 conditionnellement à M0 | 1,766 | 1 | 0,184 |
| U_it conditionnellement à M1 | 2,036 | 1 | 0,154 |
| Moyenne + désaccord conditionnellement à M2 | 0,081 | 2 | 0,960 |

Les gains de R² within sont très faibles et les blocs ajoutés ne sont pas significatifs aux seuils conventionnels. Le modèle ne met donc pas en évidence d'apport explicatif incrémental net des variables psychologiques/distributionnelles dans cette spécification française.

## 3. Estimations M2/M3

| Variable | M2 β | SE répondant | p | M3 β | SE répondant | p |
|---|---:|---:|---:|---:|---:|---:|
| U_it | −0,25491 | 0,17864 | 0,1536 | −0,25479 | 0,17845 | 0,1533 |
| μ_loo | — | — | — | −0,00205 | 0,11105 | 0,9853 |
| D_loo | — | — | — | +0,00750 | 0,02988 | 0,8019 |

La covariance à deux dimensions (répondant et cellule quintile de revenu × vague) donne :

| Variable | SE deux dimensions | p |
|---|---:|---:|
| U_it | 0,18182 | 0,1611 |
| μ_loo | 0,10039 | 0,9837 |
| D_loo | 0,02754 | 0,7855 |

Le changement de covariance ne modifie pas la conclusion.

## 4. Séparabilité et variation des construits

- Corrélation pondérée intra-échantillon brute entre U_it et C1120 : **−0,181**.
- Corrélation partielle pondérée après contrôles et effets fixes répondant/vague : **−0,132**.
- Écart-type résiduel de U_it après C1120, contrôles et effets fixes : **0,1458**.
- 11 111 répondants ont au moins deux observations ; **86,3 %** d'entre eux présentent une variation intra-individuelle de U_it.
- La matrice des 11 régresseurs résidualisés et standardisés est de rang complet (11/11) ; son nombre de condition est **3,55**.

Ces éléments indiquent que U_it n'est ni une copie exacte de C1120 ni une variable sans variation intra-individuelle. Ils établissent une séparabilité statistique partielle, pas une validité de construit psychométrique ou une identification causale.

## 5. Variation du désaccord et niveau de regroupement

- 385 cellules quintile × vague sont observées.
- Les 385 cellules présentent une variation de D_loo.
- Médiane des effectifs par cellule dans l'échantillon analytique : 364 ; minimum : 156.
- Médiane de l'effectif efficace dans l'échantillon analytique : 242,79 ; minimum : 88,85.
- Écart-type pondéré de D_loo après effets fixes répondant et vague : 0,9915.

**Précision sur le seuil d'effectif efficace :** le seuil de 100 est appliqué lors de la construction des statistiques de groupe sur les cellules C1120 valides avant la restriction complete-case de l'issue et des contrôles. Après cette restriction, l'effectif efficace minimal descend à 88,85. Ce point doit être signalé dans toute interprétation et toute réestimation future ; il ne faut pas prétendre que les 385 cellules analytiques ont toutes un N effectif supérieur à 100.

## 6. Conclusion autorisée

Le diagnostic améliore la transparence du modèle :

1. M0–M3 sont désormais comparés sur un échantillon strictement identique.
2. U_it présente une variation intra-individuelle et une corrélation partielle limitée avec C1120 ; sa séparabilité statistique est plausible.
3. L'ajout de U_it n'améliore presque pas le R² within et son test incrémental n'est pas significatif.
4. Les variables de groupe ajoutent encore moins d'information ; leur test joint donne p = 0,960.
5. Le regroupement des erreurs-types au niveau répondant × cellule ne change pas les conclusions.

**Décision :** les données françaises de cette spécification ne démontrent pas un apport explicatif incrémental de U_it ou D_loo pour l'espérance de dépense au mois suivant. Cela ne prouve pas un effet nul dans tous les contextes, ni ne réfute les autres dimensions de Psychobusiness. Le résultat est spécifique à ce construit, cette issue, cette enquête, cette population et cette fenêtre temporelle.

Ces estimations sont des associations conditionnelles. Elles ne résolvent pas l'endogénéité, les chocs individuels variables dans le temps, l'attrition, l'erreur de mesure ni l'identification causale. Les résultats internationaux et les analyses CCA ne doivent pas être fusionnés avec ce test WPIV en une conclusion générale.

## 7. Reproductibilité et confidentialité

L'artefact du workflow contient des statistiques agrégées uniquement. Aucun identifiant de répondant ni résidu individuel n'est publié. Le pipeline confirmatoire et ses formules restent inchangés. Le champ `pooled_within_person_sd_unweighted` a ensuite été renommé dans le script pour rendre explicite le caractère non pondéré de cette statistique descriptive ; ce renommage ne modifie pas les estimations du présent artefact.


---

# Psychobusiness — rapport des sensibilités empiriques A1.1 et A1.2

**Date de vérification :** 17 décembre 2026  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Branche :** `research/psychobusiness-multivariate-validation`  
**Exécution :** [GitHub Actions 49725222077](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49725222077)  
**Artefact :** `psychobusiness-pending-reviewer-sensitivities` (16968856810)

## 1. Exclusion de la France dans les cohortes internationales

Les estimations sont des régressions groupées pondérées WGT, avec effets fixes pays × vague et erreurs-types clusterisées par répondant. Elles excluent la France au niveau des données avant estimation.

| Cohorte d'origine | Pays effectivement inclus | Observations H1 | U_it en M2 | p | U_it en M3 | p | D_loo en M3 | p |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Six pays | BE, DE, ES, IT, NL | 571 085 | −0,4037 | 0,000105 | −0,3947 | 0,000155 | −0,00549 | 0,7112 |
| Onze pays | AT, BE, DE, EL, ES, FI, IE, IT, NL, PT | 592 784 | −0,2228 | 0,04346 | −0,2241 | 0,04953 | −0,00594 | 0,6668 |

Le signal négatif de U_it subsiste après exclusion de la France, mais sa taille et sa significativité varient selon la cohorte. D_loo n'est pas significatif dans les deux cohortes. La cohorte « six pays » devient une cohorte de cinq pays et celle de onze pays une cohorte de dix pays après exclusion.

## 2. Sensibilité aux valeurs extrêmes de C1120

La sensibilité retire les valeurs exactement égales à −100 ou +100 de la construction des régressions et des statistiques de groupe, sans supprimer les lignes du panel source.

| Modèle | N | β(U_it) | SE | p | β(D_loo) | SE | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Référence | 140 352 | −0,25491 | 0,17864 | 0,1536 | +0,00750 | 0,02988 | 0,8019 |
| Bornes exclues | 140 287 | −0,22579 | 0,17717 | 0,2025 | +0,01309 | 0,03633 | 0,7186 |

Le contrôle de reproduction retrouve exactement l'effectif et le coefficient H1 du modèle de référence. La sensibilité ne change pas la conclusion : H1 et H2 ne sont pas confirmées au seuil de 5 %.

## 3. Portée scientifique

Ces résultats ferment deux objections de robustesse, pas la démonstration générale de Psychobusiness. Ils renforcent la transparence sur la dépendance des résultats à la composition des cohortes et au traitement des valeurs extrêmes.

Ils ne prouvent ni une causalité, ni l'existence d'un construit psychologique général. Les coefficients internationaux restent exploratoires ; les erreurs-types clusterisées par répondant ne constituent pas une inférence complète fondée sur l'ensemble du plan d'enquête.

## 4. Portes encore ouvertes

1. A2.1 : compléter les comparaisons de performance hors échantillon sur toute la grille de pénalisation CCA.
2. A2.2 : exécuter et vérifier le bootstrap des scores SCE, notamment l'erreur-type et l'intervalle du score total exploratoire.
3. Examiner les diagnostics d'identification économique sur l'échantillon français M3 commun aux modèles M0–M3.
4. Conserver la distinction entre association prédictive, validité de mesure et identification causale.
5. Maintenir les manuscrits au statut de drafts empiriques jusqu'à la fermeture des contrôles et des conditions de diffusion des données CES.

**Confidentialité :** ce rapport ne contient que des statistiques agrégées. Aucun identifiant de répondant ni aucune microdonnée individuelle n'est reproduit.


---

# NY Fed SCE — audit de la validation externe partielle

**Run :** [49724893316](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49724893316)  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Date d'exécution :** 16 décembre 2026  
**Conclusion CI :** success  
**Artefact :** `nyfed-sce-external-bridge-validation`, ID 16964653748.

## 1. Question

Le test examine si les connaissances objectives en numératie et en littératie financière sont associées à l'incertitude subjective sur l'inflation dans la Survey of Consumer Expectations (SCE) de la Federal Reserve Bank of New York. Il s'agit d'une validation externe partielle d'une relation entre deux familles de variables, et non d'une réplication exacte des analyses CES ou d'une validation globale de Psychobusiness.

La mesure d'incertitude SCE est l'intervalle interquartile de la distribution probabiliste d'inflation à un an (`Q9_iqr`). Elle n'est pas la même formule que l'entropie CES `U_it` ni que la mesure ERPS.

## 2. Sources et échantillons

Deux classeurs publics SCE ont été téléchargés et hachés :

| Source | Période des dates | Lignes du classeur | Répondants nouveaux avec QNUM complet | N de régression complète |
|---|---|---:|---:|---:|
| Dernier fichier | 2025-01 à 2026-01 | 13 726 | 1 551 | 1 534 |
| Archive | 2020-01 à 2024-12 | 71 976 | 8 184 | 8 083 |

Les questions QNUM étant administrées aux nouveaux répondants, le script conserve une première réponse complète par personne. Les régressions contrôlent la médiane de l'anticipation d'inflation `Q9_cent50` ainsi que les catégories d'âge, d'éducation, de revenu et de région.

## 3. Associations pondérées

### 3.1 Corrélations de rang pondérées

| Période | Score | Spearman pondéré avec Q9_iqr | IC bootstrap 95 % |
|---|---|---:|---:|
| 2025–2026 | Numératie (5 items) | −0,443 | [−0,489 ; −0,383] |
| 2025–2026 | Littératie financière (2 items) | −0,341 | [−0,400 ; −0,277] |
| 2025–2026 | Score exploratoire 7 items | −0,471 | [−0,515 ; −0,417] |
| 2020–2024 | Numératie (5 items) | −0,377 | [−0,403 ; −0,351] |
| 2020–2024 | Littératie financière (2 items) | −0,307 | [−0,335 ; −0,280] |
| 2020–2024 | Score exploratoire 7 items | −0,406 | [−0,431 ; −0,382] |

Les 999 réplications bootstrap par période ont convergé pour les trois scores. Les intervalles sont des intervalles percentiles bootstrap au niveau répondant ; ils ne constituent pas des variances fondées sur le plan d'enquête SCE.

### 3.2 Régressions pondérées ajustées

Dans l'archive 2020–2024 (N = 8 083), les coefficients associés aux scores sont :
- Numératie : β = −1,624 ; SE HC3 = 0,093 ; IC95 % [−1,806 ; −1,442] ; p = 1,86×10⁻⁶⁸.
- Littératie financière : β = −2,580 ; SE HC3 = 0,220 ; IC95 % [−3,012 ; −2,148] ; p = 1,11×10⁻³¹.
- Score exploratoire sept items : β = −1,443 ; SE HC3 = 0,075 ; IC95 % [−1,590 ; −1,296] ; p = 3,04×10⁻⁸².

Dans le fichier le plus récent (N = 1 534), les coefficients restent négatifs :
- Numératie : β = −1,784 ; SE HC3 = 0,163 ; p = 7,95×10⁻²⁸.
- Littératie financière : β = −2,605 ; SE HC3 = 0,466 ; p = 2,22×10⁻⁸.
- Score exploratoire sept items : β = −1,555 ; SE HC3 = 0,144 ; p = 3,57×10⁻²⁷.

Les sensibilités utilisant `log1p(Q9_var)` donnent également des coefficients négatifs. Les résultats sont cohérents en signe entre les deux extractions SCE.

## 4. Interprétation autorisée

Les résultats soutiennent une relation externe partielle : dans les échantillons SCE étudiés, les répondants ayant de meilleurs scores objectifs de numératie et de littératie financière déclarent en moyenne une distribution d'anticipations d'inflation moins dispersée, même après contrôle de la médiane de leur prévision et de caractéristiques démographiques disponibles.

Cette relation est compatible avec l'idée que les capacités de traitement de l'information financière sont liées à l'incertitude subjective. Elle ne permet pas d'affirmer que la littératie cause une baisse de l'incertitude : les facteurs non observés, la sélection des nouveaux répondants et les limites des instruments peuvent contribuer à l'association.

## 5. Limites essentielles

1. La SCE est une enquête américaine ; le résultat ne démontre pas l'invariance entre pays ni la transportabilité à l'Afrique de l'Ouest.
2. `Q9_iqr` est un analogue conceptuel de dispersion, pas l'entropie CES ni la mesure ERPS.
3. Les questions QNUM sont posées aux nouveaux répondants ; l'analyse conserve une première réponse complète par personne.
4. Le score total à sept items reste exploratoire ; aucune échelle unidimensionnelle de littératie financière n'est validée par cette analyse.
5. Les régressions pondérées utilisent des erreurs-types HC3 ; elles ne reproduisent pas toute la variance du plan SCE.
6. Les intervalles bootstrap ne tiennent pas compte du recrutement du panel, de la calibration, de la stratification ni de poids répliqués.
7. Il ne s'agit pas d'une réplication exacte de l'ACM/CCA CES ni de la relation WPIV H1/H2.
8. Aucune causalité n'est identifiée.

## 6. Décision

**Preuve externe partielle obtenue.**

Le pont NY Fed SCE constitue un élément indépendant et utile pour la dimension « connaissances financières ↔ incertitude subjective ». Il renforce la plausibilité empirique d'un sous-mécanisme du programme Psychobusiness, mais ne valide ni une théorie globale, ni un indice composite, ni une relation causale.

L'étape suivante est une réplication indépendante avec un score de connaissance préspécifié, une mesure d'incertitude définie à l'avance, une inférence tenant compte du plan d'enquête et, si possible, des comportements économiques ultérieurs.


## 7. Bootstrap des moyennes pondérées des scores — vérification de l'artefact

Le contrôle direct de l'artefact `nyfed_sce_external_bridge_validation.json` confirme 999 réplications répondant réussies pour chaque score et chaque période. Les IC sont des intervalles percentiles à 95 %.

| Période | Score | Moyenne pondérée | Erreur-type bootstrap | IC bootstrap 95 % |
|---|---|---:|---:|---:|
| 2025–2026 | Numératie (5 items) | 3,6346 | 0,04509 | [3,5448 ; 3,7230] |
| 2025–2026 | Littératie financière (2 items) | 1,7156 | 0,01852 | [1,6791 ; 1,7486] |
| 2025–2026 | Total exploratoire (7 items) | 5,3502 | 0,05434 | [5,2410 ; 5,4551] |
| 2020–2024 | Numératie (5 items) | 3,6342 | 0,01981 | [3,5947 ; 3,6727] |
| 2020–2024 | Littératie financière (2 items) | 1,6995 | 0,00906 | [1,6824 ; 1,7177] |
| 2020–2024 | Total exploratoire (7 items) | 5,3337 | 0,02391 | [5,2877 ; 5,3792] |

L'estimand est la moyenne pondérée parmi les premiers enregistrements QNUM complets liés à `Q9_iqr`. À chaque réplication, les répondants sont rééchantillonnés avec remise et le poids WGT est conservé. Ces erreurs-types et intervalles quantifient la variabilité de ce bootstrap répondant ; ils ne sont pas des estimations de variance fondées sur le plan complexe SCE. Le score total reste exploratoire et n'est pas présenté comme une échelle unidimensionnelle validée.

**Décision A2.2 : clôturée au niveau de l'estimation bootstrap approximative prévue.** Une estimation design-based resterait une extension méthodologique distincte et ne doit pas être confondue avec ce résultat.
