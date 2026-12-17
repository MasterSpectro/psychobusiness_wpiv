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
