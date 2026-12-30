# PSYCHOBUSINESS — Audit documentaire des sources de données
**Date de consultation :** 30 décembre 2026  
**Statut :** audit documentaire de disponibilité et de structure ; aucun fichier de microdonnées téléchargé ni analysé dans ce lot.

## 1. Conclusion opérationnelle

Il existe un ensemble de données suffisamment riche pour construire un programme empirique collectif, mais aucune base unique ne couvre à elle seule toutes les dimensions Psychobusiness.

- **CES (BCE)** : meilleure source pour le premier test collectif répété des anticipations des ménages, avec microdonnées individuelles et modules mensuels/trimestriels.
- **Eurostat / Business and Consumer Surveys (BCS)** : meilleure source complémentaire pour des séries mensuelles harmonisées d'opinions et de confiance, avec une profondeur temporelle et des indicateurs composites officiels.
- **EHCVM Togo 2021–2022** : source transversale riche pour les conditions matérielles, la consommation, l'emploi, l'épargne, le crédit, les chocs et les perceptions subjectives.
- **Global Findex Togo 2024 (édition 2025)** : source ciblée et documentée sur les comportements financiers ; utile pour une validation de construit et une comparaison, pas pour une prévision mensuelle.
- **Afrobarometer** : source pertinente pour opinions et confiance institutionnelle, mais le lot actuel ne certifie pas encore l'admissibilité du fichier Togo R10 ni l'accès à toutes les variables de plan de sondage.

## 2. CES — disponibilité et variables confirmées

La documentation officielle indique que les microdonnées CES sont publiées sur le site de la BCE depuis novembre 2022, selon une fréquence trimestrielle. Les fichiers individuels sont organisés en modules background, monthly et quarterly, séparés par année. Des variables non régulières supplémentaires ont été ajoutées aux modules mensuels en novembre 2024 et aux modules trimestriels en juillet 2026.

Variables documentées dans le guide et pertinentes pour le catalogue :
- **C6120** : anticipation numérique de la variation des dépenses du ménage sur les douze prochains mois ; variable mensuelle, en pourcentage, plage valide −100 à +100, code −999 « ne sait pas ». Si C6110 = 5 (« inchangé »), C6120 peut être prérempli à zéro.
- **C6110** : anticipation qualitative de la variation des dépenses du ménage sur les douze prochains mois.
- **C3220 / C3210** : anticipation numérique / qualitative du revenu du ménage.
- **C2120 / C2110** : anticipation numérique / qualitative des prix immobiliers.
- **C5111** : anticipation du taux d'intérêt hypothécaire.
- **C7110 / C7120** : perception passée / anticipation future de l'accès au crédit.
- **C8010_1-4 et C8011_1-5** : confiance dans les institutions.
- **E2010 / E2020** : anticipation qualitative / numérique des prix à cinq ans.
- **X6020_1-9** : changements de comportement de consommation en réponse aux prix généraux.

Le guide des statistiques agrégées de la BCE liste notamment les moyennes et médianes pour C6120, C3220, C2120 et C5111, ainsi que les soldes qualitatifs pour C6110, C3210, C2110 et C7120. Ces variables permettent d'étendre le premier noyau au-delà des seules anticipations de dépenses, sous réserve d'un audit de présence par vague et de disponibilité à l'origine de prévision.

**Décision CES :** prioriser C6120/C6110 pour le premier estimand collectif. Les autres variables sont des prédicteurs candidats, pas des variables automatiquement admissibles. Les changements d'instrument, de questionnaire et de fréquence doivent être enregistrés.

**Restriction :** les microdonnées CES sont destinées à la recherche scientifique. Les conditions d'utilisation de la version téléchargée doivent être vérifiées avant toute diffusion ; aucune microdonnée ne doit être intégrée à un produit commercial ou à une API commerciale.

## 3. Eurostat / BCS — profondeur temporelle et complémentarité

La documentation officielle décrit un programme harmonisé d'enquêtes mensuelles auprès des consommateurs et de plusieurs secteurs d'entreprises dans les pays de l'UE et pays candidats. Les questions consommateurs couvrent notamment situation financière, incertitude économique perçue, situation économique générale, prix, chômage, achats importants et épargne.

Les résultats sont diffusés sous forme de soldes (réponses positives moins négatives), d'indices et d'indicateurs de confiance, en version brute et corrigée des variations saisonnières. L'indicateur de confiance des consommateurs est calculé à partir des soldes de questions sur la situation financière passée et attendue, la situation économique générale attendue et les intentions d'achats importants. L'ESI est calculé depuis 1985. La documentation indique environ 32 000 consommateurs interrogés chaque mois dans l'UE.

**Décision BCS :** utiliser d'abord les séries officielles agrégées mensuelles comme benchmark externe et comme extension de prévision à court terme. Ne pas prétendre que les séries agrégées permettent de reconstruire les distributions individuelles ou les mécanismes de composition.

## 4. EHCVM Togo 2021–2022 — structure matérielle et sociale

Le catalogue de microdonnées de la Banque mondiale / INSEED identifie la version 02 comme données anonymisées pour diffusion publique, mise à jour le 20 novembre 2026. Le dictionnaire recense notamment :
- fichier ménage : 6 462 ménages, 43 variables ;
- fichier individu : 28 815 observations, avec modules éducation, santé et emploi ;
- consommation, agrégats de bien-être et pondérations ;
- épargne et crédit ;
- sécurité alimentaire, chocs et stratégies de survie ;
- agriculture, entreprises non agricoles, logement, actifs, transferts et pauvreté relative ;
- questionnaire communautaire et informations sur les services.

Les deux passages de collecte ont été conçus pour tenir compte de la saisonnalité de la consommation. Il s'agit d'une enquête riche, mais elle n'est pas une série mensuelle de comportements : elle convient à la description, à l'étude des hétérogénéités et à certains tests transversaux. Tout usage longitudinal doit d'abord auditer les identifiants et la comparabilité inter-vagues.

**Décision EHCVM :** utiliser comme terrain africain pour mesurer séparément ressources, consommation, emploi, épargne/crédit, chocs et perceptions subjectives. Ne pas fabriquer un indice global de pression sans validation.

## 5. Global Findex Togo — comportement financier

Le catalogue World Bank Global Findex 2025 pour le Togo décrit une enquête réalisée en 2024, avec un fichier de 1 000 cas et 199 variables. Les variables comprennent notamment le poids, le sexe, l'âge, l'éducation, le quintile de revenu, l'emploi, l'urbanicité, la détention de comptes, l'épargne, l'emprunt et les paiements.

**Décision Findex :** bon complément pour les construits d'inclusion et de résilience financière, mais une seule vague nationale ne permet pas d'estimer une dynamique mensuelle ou un modèle temporel robuste. Les analyses doivent respecter les poids et les marges d'erreur publiées.

## 6. Afrobarometer — statut d'admissibilité

La pertinence conceptuelle est forte pour les attitudes économiques, les évaluations des conditions de vie et la confiance institutionnelle. Toutefois, ce lot ne valide pas le plan de sondage de la version Togo R10, ni l'accès aux identifiants de PSU/strates et aux informations de variance nécessaires à l'inférence design-based.

**Décision Afrobarometer :** conserver en exploration descriptive jusqu'à vérification du questionnaire, du dictionnaire, des poids, des strates, des PSU et des conditions de diffusion. Ne pas reconstruire les identifiants de grappe à partir d'une variable de localisation ou d'un numéro de répondant.

## 7. Matrice de décision des sources

| Source | Unité dominante | Fréquence | Dimensions utiles | Usage initial autorisé |
|---|---|---|---|---|
| CES | Ménage / répondant | Mensuelle et trimestrielle | Anticipations, revenus, dépenses, crédit, confiance | Prévision collective répétée, sous réserve d'audit |
| Eurostat BCS | Soldes agrégés nationaux | Mensuelle / trimestrielle selon question | Confiance, prix, emploi, achats, incertitude | Benchmark et séries temporelles |
| EHCVM Togo | Ménage / individu / communauté | Enquête à deux passages | Conditions de vie, consommation, emploi, chocs, crédit | Analyse transversale et hétérogénéité |
| Global Findex Togo | Individu adulte | Vague 2024 | Inclusion, épargne, emprunt, paiements | Validation descriptive / comparative |
| Afrobarometer Togo R10 | Individu adulte | Vague d'enquête | Opinions, confiance, perceptions | Exploration sous réserve du plan de sondage |

## 8. Registre des sources officielles

1. BCE, CES — données et méthodologie : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
2. BCE, guide microdonnées CES : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
3. BCE, guide de calcul des statistiques agrégées : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.en.pdf
4. Eurostat, Business and Consumer Surveys : https://ec.europa.eu/eurostat/en/web/euro-indicators/information-data/business-consumer-surveys
5. Eurostat, métadonnées BCS : https://ec.europa.eu/eurostat/cache/metadata/en/ei_bcs_esms.htm
6. Commission européenne, séries temporelles BCS et API : https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/download-business-and-consumer-survey-data/time-series_en
7. Banque mondiale / INSEED, EHCVM Togo 2021–2022, version 02 : https://microdata.worldbank.org/catalog/6279
8. Banque mondiale, Global Findex 2025 Togo : https://microdata.worldbank.org/catalog/7986

## 9. Prochain lot d'exécution

1. Récupérer les dictionnaires CES, EHCVM et Findex correspondant exactement aux versions déclarées.
2. Vérifier les droits d'accès et les modalités de téléchargement avant toute acquisition.
3. Construire des manifestes de fichiers et des empreintes SHA-256 ; conserver les microdonnées hors du dépôt Git.
4. Produire un audit de schéma, de couverture, de valeurs manquantes, de poids et de clés de chaînage.
5. Générer des agrégats analytiques non identifiants uniquement dans l'environnement autorisé.
6. Développer les calculs CES-01 à CES-08 et les comparer aux statistiques officielles disponibles.
7. Évaluer les modèles uniquement après la porte d'admissibilité et le gel du protocole.

**Statut final du lot :** disponibilité documentaire confirmée pour CES, Eurostat/BCS, EHCVM Togo et Global Findex Togo. Téléchargement, schémas exacts, droits par version, qualité des variables et validation empirique restent des tâches distinctes non déclarées comme terminées.
