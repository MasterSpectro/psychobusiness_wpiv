# Psychobusiness — protocole empirique CES V1 (pré-enregistrement conditionnel)

**Statut :** protocole de recherche proposé ; non exécuté ; non confirmatoire à ce stade.  
**Date :** 2 janvier 2027.  
**Périmètre initial :** CES France, instrument C1152, vagues postérieures à son introduction.  
**Dépendance de sécurité :** branche issue de la PR #94, qui retire les microdonnées CES de l'arbre courant. Cela ne purge pas l'historique Git antérieur ; aucune microdonnée n'est ajoutée par ce protocole.

## 1. Question scientifique

La question primaire est de savoir si les caractéristiques de la distribution des anticipations individuelles apportent une information prédictive supplémentaire sur l'inflation future, au-delà de l'information contenue dans la moyenne de ces anticipations et dans les covariables économiques conventionnelles.

Hypothèse opérationnelle :

> À information disponible à la date de prévision identique, l'ajout de caractéristiques distributionnelles pré-spécifiées aux anticipations moyennes améliore-t-il la prévision hors échantillon de l'inflation HICP française à douze mois ?

Cette comparaison opérationnalise une partie de H_P2 :
\[
I(Y_{t+12};D_t\mid X_t,M_t,\mu_t)>0.
\]
Elle ne constitue pas, à elle seule, une estimation non paramétrique de l'information mutuelle conditionnelle. Elle teste un apport prédictif hors échantillon dans une famille de modèles définie.

## 2. Population, unité et période

- Population : répondants CES en France, selon les règles de couverture et d'éligibilité de la version officielle des fichiers.
- Unité d'analyse principale : pays-vague mensuelle (France, une observation agrégée par vague).
- Période instrumentale : vagues à partir de la vague 31, où C1152 remplace C1150.
- Instrument primaire : C1152_1 à C1152_10 uniquement.
- Aucune fusion C1150/C1152 dans l'analyse primaire. Toute harmonisation inter-instruments nécessitera un protocole distinct, une justification du support commun et des tests de sensibilité.
- Les données individuelles restent dans un environnement contrôlé autorisé ; aucun fichier individuel, identifiant ou extrait ligne à ligne ne doit être commité dans ce dépôt public.

La période exacte, les vagues retenues et les exclusions ne seront fixées qu'après inventaire des fichiers autorisés, contrôle du dictionnaire correspondant à chaque version et audit des dates de terrain.

**Gestion des vintages CES :** le guide ECB précise que les fichiers mensuels et trimestriels sont remplacés à chaque publication jusqu'à complétion des fichiers annuels, et que des fichiers plus anciens peuvent aussi être remplacés en cas de révision. Il faut donc conserver, dans l'environnement autorisé, chaque version effectivement utilisée avec date de téléchargement, date de publication, numéro/version du guide et empreinte SHA-256. Si les vintages historiques « tels que disponibles à l'époque » ne peuvent pas être reconstruits, l'expérience devra être décrite comme une validation temporelle sur données révisées, et non comme une simulation complète de prévision en temps réel.

## 3. Variables et construction des caractéristiques

### 3.1 Instrument C1152

Les dix valeurs sont des points de probabilité de 0 à 100. Pour une réponse valide, la somme doit être égale à 100 points, dans la tolérance définie par le guide officiel et vérifiée contre les données. La conversion en probabilités consiste à diviser chaque composante par 100.

Les valeurs spéciales, réponses manquantes, incohérences, doublons et éventuels cas hors champ doivent être journalisés séparément. Ne pas les convertir silencieusement en zéros.

### 3.2 Caractéristiques primaires

Pour chaque vague, calculer avec les poids d'enquête appropriés :

1. moyenne pondérée de la distribution probabiliste ;
2. entropie normalisée de la distribution moyenne ;
3. entropie individuelle moyenne pondérée ;
4. écart de Jensen-Shannon (entropie de la distribution moyenne moins entropie individuelle moyenne), interprété comme mesure de désaccord/disparité distributionnelle, et non comme polarisation ;
5. dispersion interindividuelle des anticipations, uniquement après définition explicite de la variable scalaire et de son support.

Les caractéristiques seront définies avant inspection des performances sur la période test. La polarisation ne sera pas assimilée à la variance ou à l'entropie. Aucun indice de concentration d'influence ne sera construit sans mesure défendable de l'influence.

### 3.3 Poids et effectifs

Utiliser le poids mensuel officiel documenté pour l'analyse mensuelle, sous réserve de vérification du guide de la version téléchargée. Rapporter l'effectif brut, le nombre de réponses valides, la part exclue, la somme des poids et l'effectif effectif :
\[
n_{eff}=\frac{(\sum_i w_i)^2}{\sum_i w_i^2}.
\]
Ne pas interpréter un grand nombre de répondants comme un grand nombre d'observations temporelles indépendantes : l'unité de prévision principale est la vague mensuelle.

## 4. Cible primaire et disponibilité temporelle

Cible primaire : taux annuel d’inflation HICP France. Le mois de référence de la vague est dérivé de l’identifiant **A0030 du module mensuel** : la numérotation commence à 4 pour avril 2020, donc \`survey_month = avril 2020 + (A0030 - 4) mois\`. Le mois cible primaire est \`survey_month + 12 mois calendaires\`.

Cette règle suit le mois de référence de la vague mensuelle, et non le mois de fin de terrain : plusieurs intervalles de terrain débordent sur le mois civil suivant. Les dates de terrain sont conservées pour l’audit de disponibilité, mais elles ne déplacent pas le mois de référence A0030. La date d’entretien individuelle n’étant pas disponible dans le calendrier agrégé, le ciblage est une convention de prévision au niveau vague, pas une reconstruction du jour exact auquel chaque répondant a formulé son attente.

Le calendrier officiel des vagues mensuelles 31–81 est transcrit depuis le guide ECB 2026 v10 (A0030, pages 58–60) dans \`config/ces_wave_calendar.json\`. Le script \`scripts/build_ces_wave_calendar.py\` vérifie la correspondance entre A0030, mois de référence et mois cible, sans accéder aux microdonnées. Sous cette convention, **41 mois cibles** (vagues 31–71, juillet 2023 à novembre 2026) sont couverts par l’extraction HICP actuelle ; les **10 cibles** des vagues 72–81 (décembre 2026 à septembre 2027) sont postérieures à l’extraction. Ce nombre de cibles couvertes n’est pas le nombre de prévisions utilisables.
Pour chaque origine t :
- associer A0030 à son mois de référence mensuel et à son intervalle de terrain documenté ;
- définir la date d’origine comme la date à laquelle les variables CES sont effectivement disponibles ;
- sélectionner l’observation HICP du mois A0030 + 12 mois calendaires ;
- n'utiliser que les valeurs et versions qui étaient disponibles à la date de prévision ;
- documenter les délais de publication, révisions et éventuelles différences entre première publication et dernière valeur révisée.

La série cible candidate est le jeu Eurostat `prc_hicp_minr` (DOI `10.2908/prc_hicp_minr`), qui remplace l'ancien jeu `prc_hicp_manr`, désormais arrêté. `prc_hicp_minr` fournit les indices mensuels, le taux annuel, le taux mensuel et le taux moyen sur douze mois ; la sélection primaire devra retenir France, HICP tous postes et taux annuel de variation. Au 17 décembre 2026, Eurostat indiquait une couverture jusqu'à novembre 2026. Les filtres identifiés dans la structure du jeu sont `freq=M`, `unit=RCH_A`, `coicop18=TOTAL` et `geo=FR`. Le calendrier de publication, les versions/vintages disponibles, les drapeaux et la politique de révision doivent être consignés dans le manifeste avant extraction. Ne pas continuer à utiliser `prc_hicp_manr` comme source active : la table ECOICOP 2 `prc_hicp_minr` regroupe les indicateurs mensuels sous la dimension `unit`. Un ancien CSV HICP français (`data/raw/fr_hicp_annual_rate.csv`) existe dans le dépôt, mais son dernier mois est décembre 2025 et il contient une note de remplacement de l'ancien jeu ICP en février 2026 ; il ne suffit donc pas pour couvrir les résultats 2026. La série actuelle devra être extraite et gelée avant analyse.

**Extraction HICP de contrôle effectuée le 2 janvier 2027 :** l'extracteur Eurostat a récupéré 371 périodes mensuelles de 1996-01 à 2026-11. Il a retourné 359 valeurs non manquantes ; les 12 mois manquants sont 1996-01 à 1996-12. 240 observations portent le drapeau `e` (« estimated » selon Eurostat), toutes entre 1997-01 et 2016-12 ; la fenêtre cible alignée 2023-07 à 2026-11 ne comporte aucune observation marquée `e`. Le CSV et son manifeste de provenance sont conservés dans un artefact GitHub Actions, non commité au dépôt : https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/53310327612/artifacts/18470558492. Le calendrier vague/date/target est désormais documenté pour les vagues 31–81. Cette extraction ne valide pas les vintages, les révisions, la disponibilité effective des microdonnées ni le nombre d'origines réellement prévisionnelles. Une vérification documentaire a toutefois établi six origines avec dates de diffusion CES et de première publication HICP explicites : vagues mensuelles 34–36 (microdonnées Q4 2022 publiées le 7 février 2023) et 46–48 (microdonnées Q4 2023 publiées le 6 février 2024). Pour ces six vagues, la diffusion CES précède strictement la publication HICP cible. Les dates, références et tests sont dans `config/ces_known_release_origins.json`. Il s'agit d'un minimum de six origines documentées, pas du nombre final : les 45 autres vagues restent à auditer et la validité effective des réponses C1152 n'a pas encore été contrôlée. L'intervalle entre la diffusion CES documentée et la première publication HICP cible est de 283 à 346 jours pour ces six origines ; il s'agit du délai d'information effectivement disponible après diffusion du fichier, pas de l'horizon de terrain.

Cette extraction courante ne doit pas servir seule de cible à un backtest prétendant reproduire les valeurs connues lors de la première publication. Eurostat met à disposition le jeu \`prc_hicp_fpd\` (ECOICOP v2), qui conserve les valeurs HICP telles que publiées initialement, et l'ancien jeu \`prc_hicp_fp\` (ECOICOP v1), désormais gelé.

L'extracteur ECOICOP2 \`scripts/fetch_eurostat_hicp_first_release.py\` a récupéré 35 valeurs non manquantes de 2024-01 à 2026-11 avec \`release=FIN\`, sans drapeau d'observation dans le CSV obtenu. Artefact : https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/53311707634/artifacts/18471566626 ; SHA-256 : \`a7ffd2b0ebab1ba95703b544e72c5112957fe483bc6142fb9cb02daff9e59cc9\`.

L'extracteur ECOICOP1 \`scripts/fetch_eurostat_hicp_legacy_first_release.py\` a récupéré 30 valeurs non manquantes de 2023-07 à 2025-12. Sur les 24 mois de recouvrement 2024-01 à 2025-12, les deux séries first-release sont identiques à la précision publiée (MAE=0, maximum=0). Les six cibles 2023-07 à 2023-12 sont conservées comme segment ECOICOP1 distinct.

Le fichier unifié prêt à l'analyse est généré par \`scripts/build_ces_hicp_first_release_targets.py\`. Il comporte exactement **41 lignes** (6 ECOICOP1 + 35 ECOICOP2), de 2023-07 à 2026-11, et échoue si le recouvrement ne correspond plus. Artefact : https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/53313197901/artifacts/18472490928 ; SHA-256 du CSV : \`ffa378fbf7bb42ecaaf508c48eaf632867563ea0668df1918df8ea19283c663a\`. Ce fichier remplace l'ancien assemblage de 40 mois fondé sur la date de fin de terrain.

Six origines candidates disposent maintenant de dates publiques explicites de diffusion CES et de première publication HICP : vagues mensuelles 34–36 et 46–48. La diffusion CES précède la publication HICP cible de 283 à 346 jours. Toutefois, le contenu des fichiers trimestriels historiques n’a pas été ouvert : la présence effective de chaque vague et des réponses C1152 reste à confirmer. Les 45 autres vagues restent à auditer ; les dates de diffusion CES ne seront pas extrapolées à partir de la seule cadence trimestrielle. Voir \`config/ces_known_release_origins.json\` et \`docs/PSYCHOBUSINESS_CES_RELEASE_VINTAGE_AUDIT_2027-01-02.md\`.

Eurostat signale par ailleurs une correction technique des données first-released de janvier 2026 le 3 mars 2026.


Cible secondaire envisagée : anticipation individuelle de prix à la vague suivante (C1120), uniquement si le dictionnaire, la continuité de mesure, les règles de panel et les conditions d'utilisation autorisent cette analyse. Elle ne sera pas substituée à la cible primaire.

## 5. Modèles pré-spécifiés

Les modèles doivent utiliser exactement les mêmes origines, cibles et horizons lorsqu'ils sont comparés.

- **M0 — référence naïve :** dernière valeur connue et/ou référence saisonnière simple si la saisonnalité est définissable et pré-spécifiée. Le choix exact entre persistance, moyenne expansive et référence saisonnière sera figé avant le test.
- **M1 — référence économique :** M0 augmenté de covariables macroéconomiques publiées et disponibles à la date d'origine. Liste, sources, transformations et retards à figer avant estimation.
- **M2 — moyenne psychologique :** M1 augmenté de la moyenne CES pondérée.
- **M3 — distribution psychologique :** M2 augmenté des caractéristiques distributionnelles définies à la section 3.2.

Contraste primaire : M3 contre M2.  
Contrastes secondaires : M2 contre M1 et M3 contre M1.  
M0 sert de benchmark de compétence prédictive ; il ne remplace pas le contraste primaire.

Aucun modèle ne peut recevoir une variable publiée après la date d'origine. Les transformations, standardisations, imputations et sélections de variables doivent être estimées dans les seules données d'entraînement de chaque origine.

## 6. Validation temporelle

- Pas de découpage aléatoire pour le test primaire.
- Utiliser une validation à origine glissante ou croissante, dans l'ordre chronologique.
- Les règles de fenêtre d'entraînement, le premier point test, les horizons et les exclusions doivent être définis après inventaire de la couverture et avant calcul des performances.
- Toute origine dont la cible n'était pas encore observable à la date de gel est exclue du test réalisé à cette date, sans imputation future.
- Les comparaisons sont strictement appariées par cible, horizon, origine et valeur observée.
- Un pays ou une période gardés à l'écart pourront servir de réplication, mais ne seront pas mélangés au test primaire France.

La taille de la période test et le nombre minimal d'origines doivent être justifiés par une analyse de puissance/simulation adaptée à la dépendance temporelle. Aucun seuil arbitraire ne sera présenté comme une règle scientifique universelle.

## 7. Critères d'évaluation et inférence

Mesures principales :
- MAE et RMSE hors échantillon ;
- gain apparié M2→M3 en MAE et RMSE ;
- intervalles d'incertitude par bootstrap temporel/blocs, avec longueur de bloc justifiée ;
- test Diebold-Mariano avec variance HAC, en documentant le recouvrement des horizons et les retards ;
- correction de Holm pour une famille secondaire de comparaisons définie à l'avance.

Rapporter systématiquement la taille d'effet, l'intervalle, le nombre d'origines et la stabilité temporelle. Une p-value n'est ni la probabilité que l'hypothèse soit vraie ni une mesure de l'importance économique. Si la variance HAC est dégénérée, ne pas forcer une conclusion.

La calibration et les intervalles de prévision seront ajoutés lorsque les sorties probabilistes et les modèles correspondants seront disponibles. Ils ne seront pas remplacés par des métriques d'erreur ponctuelle.

## 8. Analyses de robustesse

Prévoir, avant ouverture des résultats :
- sensibilité à la définition de la fenêtre d'entraînement ;
- sensibilité à la longueur des blocs bootstrap et aux retards HAC ;
- stabilité par sous-période ;
- sensibilité aux réponses invalides/manquantes et aux tolérances de somme ;
- sensibilité aux poids et à l'effectif effectif ;
- comparaison avec un modèle sans caractéristiques distributionnelles ;
- contrôle des révisions de la cible macroéconomique ;
- réplication sur une période ou une géographie non utilisée pour le développement, si les données et licences le permettent.

Les choix de robustesse ne doivent pas être sélectionnés après observation du résultat le plus favorable.

## 9. Règles d'interprétation et de réfutation

Un résultat en faveur de M3 exige au minimum :
1. un gain prédictif hors échantillon par rapport à M2 ;
2. un intervalle d'incertitude compatible avec un gain substantiel selon un seuil pratique fixé avant analyse ;
3. une stabilité temporelle raisonnable ;
4. l'absence de fuite d'information et une provenance vérifiée ;
5. une réplication ou une confirmation indépendante avant toute revendication forte.

Si M3 ne surpasse pas M2, si le gain est instable, ou si les intervalles restent trop larges, l'hypothèse d'un apport prédictif distributionnel n'est pas soutenue dans ce cadre et cette période. Un résultat nul n'est pas à masquer.

Même si M3 prédit mieux, cela ne prouve pas que les caractéristiques psychologiques sont causales, que les mécanismes théoriques sont corrects, ni que H1–H6 sont toutes validées. Il faudra des mesures et des tests distincts pour la validité des construits et les mécanismes explicatifs.

## 10. Conditions bloquantes avant toute exécution empirique

L'exécution est interdite tant que les éléments suivants ne sont pas documentés et vérifiés :

- [ ] accès et conditions d'utilisation de la version CES effectivement analysée ;
- [ ] fichiers CES autorisés conservés hors du dépôt public ;
- [ ] inventaire exact des vagues, dates de terrain, pays, colonnes et versions ;
- [ ] dictionnaire officiel correspondant à chaque version ;
- [ ] confirmation des poids et des règles d'échantillonnage ;
- [ ] traitement des valeurs spéciales et contrôle des vecteurs C1152 ;
- [ ] série HICP officielle, identifiant, calendrier de publication et politique de révision ;
- [ ] liste et disponibilité en temps réel de toutes les covariables M1 ;
- [ ] spécification exacte de M0–M3 et des transformations ;
- [ ] calendrier de validation et période test figés ;
- [ ] analyse de puissance/simulation temporelle et seuil d'intérêt pratique ;
- [ ] plan de correction de multiplicité et analyses de robustesse ;
- [ ] contrôle de confidentialité des sorties agrégées.

## 11. État de départ et prochaines actions

L'audit du dépôt au 2 janvier 2027 identifie des fichiers CES individuels 2022–2026 dans l'arbre public `main`, ainsi que des fichiers de métadonnées et un ancien CSV HICP. La PR #94, encore ouverte et en brouillon à la date de l'audit, propose de retirer les sept fichiers individuels de l'arbre courant ; la branche de sécurité dont dépend cette PR les retire, mais `main` n'est pas encore assaini. La PR #94 ne purge pas les blobs de l'historique antérieur, les forks ou les clones. La PR #96 est empilée sur cette branche de retrait et n'ajoute aucune microdonnée. Une extraction de la série HICP actuelle a été effectuée dans un artefact Actions (371 périodes, 359 valeurs, drapeaux conservés) ; elle ne constitue pas encore une estimation Psychobusiness. Le présent protocole reste une spécification de recherche, pas un résultat empirique.

Ordre de travail recommandé :
1. terminer la revue humaine de sécurité et décider séparément de la remédiation historique du dépôt ;
2. établir le manifeste de provenance des données et obtenir les fichiers dans un environnement de recherche autorisé ;
3. auditer la série HICP et les covariables en respectant les dates de disponibilité ;
4. exécuter les contrôles de qualité C1152 et produire un rapport d'exclusions ;
5. figer les spécifications M0–M3, la validation et les seuils pratiques ;
6. seulement ensuite lancer les comparaisons hors échantillon et publier tous les résultats.

**Aucune conclusion empirique sur Psychobusiness n'est revendiquée par ce document.**


## Sources documentaires officielles

- ECB, *Consumer Expectations Survey — Data and methodological information* (guide et conditions microdonnées, publication du 23 octobre 2026) : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- Eurostat, *Harmonised index of consumer prices (HICP) — ECOICOP ver.2, indices and rates of change, monthly data*, jeu `prc_hicp_minr`, DOI : https://doi.org/10.2908/prc_hicp_minr
- Eurostat, page du jeu `prc_hicp_minr` : https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_minr
- Eurostat, ancien jeu `prc_hicp_manr` (arrêté et remplacé) : https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_manr
