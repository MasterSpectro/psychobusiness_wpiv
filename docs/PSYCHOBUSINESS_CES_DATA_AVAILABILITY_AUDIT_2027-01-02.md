# Psychobusiness — audit de disponibilité CES–HICP
**Date de l'audit :** 2 janvier 2027  
**Branche d'analyse documentaire :** `research/ces-empirical-preregistration-v1-2027-01-02`  
**Portée :** arborescences Git, métadonnées déjà versionnées, documentation ECB/Eurostat et configuration de recherche.  
**Restriction :** aucune microdonnée CES individuelle n'a été téléchargée, lue ou traitée dans cet audit.

## 1. Résumé exécutif

L'audit identifie une base de recherche potentiellement exploitable, mais l'exécution empirique reste bloquée par la gouvernance des microdonnées, les versions historiques manquantes, l'alignement des dates et une incohérence entre configurations existantes.

**Conclusion actuelle :**
- les fichiers individuels CES 2022–2026 sont encore présents dans l'arborescence publique de `main` au moment de l'audit ;
- la PR #94 propose leur retrait de l'arbre courant, mais elle est encore ouverte et en brouillon ; elle n'a pas été fusionnée ;
- la branche de sécurité `security/remove-tracked-ces-microdata-2027-01-02`, sur laquelle est empilée la PR #96, ne contient plus ces CSV individuels dans `data/raw/` ;
- cette suppression ne purge pas les blobs de l'historique Git antérieur, les forks ou les clones ;
- un CSV HICP français existe, mais il s'agit d'une ancienne extraction interrompue en décembre 2025, avec un avertissement explicite de remplacement du jeu ICP de l'ECB en février 2026 ;
- le jeu Eurostat actuel `prc_hicp_minr` est la source cible à privilégier ; ses dimensions de sélection sont identifiées ;
- le nombre exact d'origines CES réellement utilisables ne peut pas encore être certifié sans analyser les fichiers autorisés dans un environnement contrôlé et établir les dates de publication effectives.

Aucune estimation empirique n'a été effectuée et aucune hypothèse de Psychobusiness n'est déclarée validée.

## 2. État des fichiers CES dans Git

### 2.1 Arbre public `main`

L'inventaire GitHub de `main` montre les fichiers suivants dans `data/raw/` :

- `ecb.CES_data_2022_monthly.en.csv`
- `ecb.CES_data_2023_monthly.en.csv`
- `ecb.CES_data_2024_monthly.en.csv`
- `ecb.CES_data_2025_monthly.en.csv`
- `ecb.CES_data_2026_monthly.en.csv`
- `ecb.CES_data_2026_quarterly.en.csv`
- `ecb.CES_data_background.en.csv`

Ces fichiers sont des microdonnées individuelles. Ils ne sont pas nécessaires pour versionner le code, les dictionnaires ou les statistiques agrégées. Ils n'ont pas été téléchargés dans le cadre du présent audit.

**État de sécurité :** la PR #94 (`security: retirer les microdonnées CES suivies du dépôt public`) est ouverte, draft, non fusionnée. Tant qu'elle n'est pas fusionnée ou qu'une autre mesure n'est pas prise, les fichiers listés restent présents dans l'arbre public `main`. Il faut considérer qu'ils sont accessibles publiquement. Une fusion de la PR #94 ne suffirait pas à elle seule à effacer les anciens blobs de l'historique.

### 2.2 Branche de recherche

La branche `security/remove-tracked-ces-microdata-2027-01-02` retire les sept CSV individuels de `data/raw/`. Elle conserve :
- `ecb.CES_metadata.en.zip` ;
- les trois classeurs de métadonnées sous `data/metadata/` ;
- `fr_hicp_annual_rate.csv`.

La PR #96 est construite au-dessus de cette branche de retrait. Ne pas rebaser le protocole sur `main` ni réintroduire les microdonnées.

### 2.3 Conditions ECB

Les conditions affichées par l'ECB pour les microdonnées CES limitent leur usage à des fins scientifiques (ou à l'appui de mesures/décisions concernant une entité particulière) et interdisent leur divulgation ou emploi à des fins commerciales. Elles interdisent également la désanonymisation et le rapprochement destiné à identifier des répondants. Les publications doivent citer la source et inclure la mention officielle ; une copie de la recherche doit être envoyée à l'ECB.

Conséquence opérationnelle : l'étude CES doit rester un travail scientifique séparé. Les microdonnées CES et les sorties qui permettraient de les divulguer ne doivent pas être intégrées à un produit commercial Psychobusiness Engine. Conserver les fichiers individuels dans un environnement de recherche autorisé, hors Git et hors diffusion commerciale.

## 3. Couverture et structure des variables CES

Le document `DATA_AUDIT_2026.md` déjà présent sur `main` rapporte pour la France :
- module mensuel 2026 : 27 626 lignes, vagues 73 à 81, poids `WGT`, variables `C1152_1-10` ;
- module trimestriel 2026 : 9 119 lignes, vagues 73, 76 et 79, poids `WGT_Q` ;
- fichier background : 24 457 lignes France.

Ce sont les chiffres consignés dans l'audit antérieur ; ils n'ont pas été recalculés dans le présent lot.

Le même audit documente :
- identifiants `A0010`, `A0020`, `A0030` ;
- C1152 composé de dix réponses en points de probabilité de 0 à 100 ;
- contrôle de somme attendu à 100 avant conversion en probabilités ;
- C1150 remplacé par C1152 à partir de la vague 31 (juillet 2022) ;
- poids mensuel `WGT` et poids trimestriel `WGT_Q`.

Le guide ECB décrit ces poids comme des poids transversaux par vague, calibrés sur l'âge, le genre et la région, et construits en combinant des échantillons probabilistes et non probabilistes. Ils ne doivent pas être traités sans justification comme des poids de panel longitudinal. Pour une agrégation mensuelle, employer le poids correspondant à chaque vague et vérifier les règles exactes du guide de la version utilisée.

**Couverture historique encore à certifier :** la présence des fichiers annuels 2022–2025 dans `main` est constatée, mais leurs nombres de répondants France, leurs vagues, leurs colonnes, leurs taux de complétude C1152 et leurs effectifs effectifs n'ont pas été recalculés ici. Ne pas extrapoler les chiffres de 2026 à ces fichiers.

## 4. Calendrier de publication et nature du backtest

L'ECB indique que les microdonnées CES sont publiées selon un calendrier trimestriel. Les fichiers mensuels et trimestriels sont remplacés à chaque nouvelle publication jusqu'à complétion des fichiers annuels ; des fichiers plus anciens peuvent aussi être remplacés en cas de révision.

Il faut distinguer :
1. date de terrain de la vague ;
2. date à laquelle le fichier microdata correspondant devient accessible ;
3. date à laquelle le fichier est effectivement acquis et gelé par l'équipe de recherche ;
4. date de publication de l'observation HICP cible.

L'origine de prévision ne peut pas être assimilée automatiquement à la date de terrain. Elle doit être fixée à la date où le chercheur aurait réellement pu accéder à la mesure CES. Si la cible est l'inflation du mois situé douze mois après le terrain, le délai effectif entre disponibilité du prédicteur et réalisation de la cible sera inférieur à douze mois. Ce délai doit être calculé pour chaque vague et rapporté.

Faute d'archives complètes des versions CES disponibles à chaque date historique, une validation sur les fichiers actuels ne sera pas un backtest strictement « real-time ». Elle devra être qualifiée de validation temporelle pseudo-hors-échantillon sur données CES révisées, avec ce biais de vintage explicitement reconnu.

## 5. Audit de la série HICP déjà versionnée

Le fichier `data/raw/fr_hicp_annual_rate.csv` est présent dans `main` et dans la branche de sécurité. Il fait 88 831 octets. Son en-tête indique notamment :
- fréquence mensuelle ;
- France (`FR`) ;
- HICP tous postes (`000000`) ;
- taux annuel de variation (`ANR`) ;
- source agence Eurostat, dans l'ancien format de données ICP de l'ECB.

L'extrait visible couvre de janvier 1997 à décembre 2025. La ligne de décembre 2025 est accompagnée d'une note signalant qu'à compter du 4 février 2026 l'ECB arrêtera le jeu courant « Indices of Consumer Prices - ICP » et le remplacera par un nouveau jeu HICP pour refléter les changements méthodologiques Eurostat. Le fichier existant est donc une extraction historique utile pour contrôle, mais il ne doit pas être considéré comme la source active complète pour 2026–2027.

Ne pas fusionner mécaniquement cet ancien CSV avec la nouvelle série sans examiner les définitions, les classifications, les unités, les recouvrements et les ruptures méthodologiques.

## 6. Série cible officielle à utiliser

Le jeu actuel identifié est :

- Eurostat : `prc_hicp_minr`
- Titre : HICP ECOICOP version 2, indices et taux de variation mensuels
- DOI : `10.2908/prc_hicp_minr`
- Dimensions à sélectionner pour la cible primaire :
  - `freq=M` : mensuel ;
  - `unit=RCH_A` : taux annuel de variation ;
  - `coicop18=TOTAL` : tous postes ;
  - `geo=FR` : France.

Au 17 décembre 2026, la couverture affichée par Eurostat allait de janvier 1996 à novembre 2026. Le jeu rassemble dans une seule table les anciens jeux mensuels d'indices et de taux de variation ; la dimension `unit` permet de choisir le taux annuel. Les valeurs et leurs drapeaux de qualité doivent être conservés.

Endpoint API candidat à reproduire dans le manifeste :
`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_minr?freq=M&unit=RCH_A&coicop18=TOTAL&geo=FR&lang=en`

La requête doit être testée, les paramètres validés contre la structure officielle du jeu, puis l'extraction gelée avec date, URL, métadonnées et empreinte SHA-256. La réforme de classification ECOICOP version 2 et les changements de base doivent être documentés comme risque de rupture ; ne pas supposer que le simple nom « HICP » garantit une continuité parfaite.

### Extraction contrôlée réalisée

Un extracteur Python sans dépendance externe a été ajouté (`scripts/fetch_eurostat_hicp.py`), avec tests du parseur JSON-stat et workflow GitHub Actions. L'exécution du 2 janvier 2027 (run `53310327612`) a réussi et a produit un artefact téléchargeable, sans commiter le CSV dans le dépôt : https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/53310327612/artifacts/18470558492

Résultat de l'extraction (1996-01 à 2026-11) :
- 371 périodes mensuelles retournées ;
- 359 valeurs non manquantes ;
- 12 mois manquants, de 1996-01 à 1996-12 ;
- 240 observations marquées `e` (estimées), toutes entre 1997-01 et 2016-12 ;
- 119 observations non marquées ;
- aucune observation `e` dans la fenêtre cible potentielle 2023-07 à 2026-11.

Selon la nomenclature Eurostat, le drapeau `e` signifie « estimated ». Il doit être conservé et interprété, et non supprimé silencieusement. Pour notre fenêtre potentielle CES C1152 à t+12, l'absence de drapeau `e` est un point favorable, mais ne dispense pas de vérifier les autres ruptures, la première publication, les révisions et le calendrier exact des vagues.

La politique générale Eurostat autorise en principe la réutilisation commerciale et non commerciale de ses données statistiques, sous réserve d'indiquer la source et de signaler les modifications ; les exceptions propres à chaque produit restent applicables. Cela distingue la série HICP agrégée des microdonnées CES, dont les conditions ECB interdisent l'usage commercial.

## 7. Incohérences à résoudre avant exécution

Les fichiers de configuration actuels contiennent une discordance de niveau d'analyse :
- `config/outcome.yml` définit comme cible primaire l'inflation HICP à t+12 ;
- `config/study.yml` définit `test_horizon: next_wave` et `primary_model: M3` ;
- `config/variables.yml` prévoit aussi des variables individuelles et des poids mensuels/trimestriels ;
- `config/research_spec.yml` prévoit une validation temporelle mais mentionne `panel_bootstrap` et `clustered_standard_errors`.

Le clustering par répondant et un horizon « prochaine vague » peuvent être pertinents pour un estimand individuel longitudinal, mais ne définissent pas à eux seuls l'incertitude d'une prévision macroéconomique pays-vague HICP. Pour la cible HICP agrégée, la dépendance temporelle des erreurs de prévision doit être traitée explicitement. Cette incohérence est signalée ici ; les fichiers de configuration WP_IV existants ne sont pas modifiés dans ce lot, afin de préserver les analyses confirmatoires et leurs contrats.

Autre point à vérifier : `min_effective_n: 100` et `entropy_base: 6` dans `config/study.yml`. Le premier doit être justifié pour l'estimation des statistiques de chaque vague ; le second doit être clarifié (base logarithmique ou autre convention) et ne doit pas être confondu avec le nombre de catégories C1152, qui est dix. Aucune valeur n'est changée automatiquement.

## 8. Disponibilité effective des origines et horizon

Le nombre d'origines utilisables ne peut pas être déterminé uniquement à partir du nombre de vagues ou de la couverture HICP. Pour chaque vague CES, il faut joindre :
- pays et identifiant de vague ;
- intervalle exact de terrain ;
- date de publication / accès du fichier microdata ;
- date de gel locale de la version ;
- cible HICP à douze mois du terrain ;
- date de première publication de cette cible ;
- valeur et drapeau Eurostat ;
- délai effectif entre disponibilité CES et publication HICP.

À la date de cet audit, Eurostat couvrait jusqu'à novembre 2026, mais cela ne rend pas les vagues CES 2026 automatiquement évaluables à t+12. Le mapping vague-date et le délai de publication doivent être calculés avant de compter les origines. Les origines sans cible publiée à la date de gel sont exclues du test correspondant.

## 9. Conditions de levée des blocages

- [ ] PR #94 revue et décision de sécurité prise ; l'arbre public `main` ne doit plus contenir les CSV individuels.
- [ ] Plan distinct de remédiation des blobs historiques, forks et clones ; ne pas déclarer la purge accomplie sans vérification.
- [ ] Microdonnées obtenues et traitées uniquement dans un environnement autorisé, hors dépôt public.
- [ ] Inventaire des vagues France 2022–2026, à partir des métadonnées et des fichiers autorisés.
- [ ] Validation du dictionnaire et du codage de C1152 pour toutes les versions utilisées.
- [ ] Contrôle des sommes, valeurs spéciales, doublons, manquants, poids et effectifs effectifs par vague.
- [ ] Dates de terrain et dates de disponibilité microdata documentées pour chaque vague.
- [ ] Extraction Eurostat `prc_hicp_minr` avec filtres exacts et drapeaux conservés.
- [ ] Contrôle de continuité et de rupture entre ancien CSV ICP et nouveau HICP ECOICOP 2.
- [ ] Réconciliation de l'horizon HICP t+12 avec `test_horizon: next_wave` dans une spécification de recherche séparée, sans modifier les analyses confirmatoires WP_IV.
- [ ] Pré-enregistrement de la fenêtre d'entraînement, du premier point test, des métriques et du seuil d'intérêt pratique.
- [ ] Qualification honnête du test comme pseudo-real-time si les vintages historiques CES ne sont pas disponibles.

## 10. Décision

**Statut : données prometteuses, audit partiel, exécution empirique bloquée.**

Le prochain lot technique doit construire un manifeste de disponibilité et un validateur de provenance/calendrier à partir des métadonnées non sensibles et de la série HICP officielle. Les calculs sur microdonnées CES seront lancés uniquement dans l'environnement de recherche autorisé et après résolution du statut public des fichiers.

## Sources officielles

- ECB, CES — Data and methodological information : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- ECB, CES microdata guide (23 October 2026) : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
- Eurostat, dataset `prc_hicp_minr` : https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_minr
- Eurostat, HICP ECOICOP 2 information note : https://ec.europa.eu/eurostat/databrowser-backend/api/public/explanatory-notes/get/Info_note_HICP_COICOP18_20260128.pdf
- Eurostat, API data access guide : https://ec.europa.eu/eurostat/web/user-guides/data-browser/api-data-access
