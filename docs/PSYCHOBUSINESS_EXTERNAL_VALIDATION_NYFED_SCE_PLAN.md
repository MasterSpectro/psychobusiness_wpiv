# Plan de validation externe — distributions d'anticipations (New York Fed SCE)

**Source indépendante :** Federal Reserve Bank of New York, Survey of Consumer Expectations (SCE), microdonnées publiques.  
**Fichiers identifiés :**
- Microdonnées récentes : https://www.newyorkfed.org/medialibrary/interactives/sce/sce/downloads/data/frbny-sce-public-microdata-latest.xlsx
- Archive 2020–2024 : https://www.newyorkfed.org/medialibrary/interactives/sce/sce/downloads/data/frbny-sce-public-microdata-20-24.xlsx
- Page de référence : https://www.newyorkfed.org/microeconomics/sce
- Méthodologie : https://www.newyorkfed.org/medialibrary/media/research/epr/2017/epr_2017_survey-consumer-expectations_armantier.pdf

## 1. Intérêt scientifique

Le SCE est une enquête mensuelle américaine sur panel rotatif. Il collecte des distributions subjectives de probabilité pour plusieurs résultats continus, notamment l'inflation, les revenus/earnings et les prix immobiliers. Les répondants attribuent des probabilités à des intervalles exhaustifs ; les microdonnées permettent de construire des mesures individuelles de tendance centrale et de dispersion des distributions. Le dispositif est donc particulièrement pertinent pour une validation externe de la partie probabiliste de Psychobusiness.

## 2. Correspondance conceptuelle avec CES

| CES / Psychobusiness | SCE | Correspondance |
|---|---|---|
| Distribution de prix / MAM prix | Density forecast d'inflation | Proche, mais inflation nationale ≠ prix perçus par le ménage |
| Distribution de croissance du revenu / MAM revenu | Density forecast d'earnings growth | Partielle : revenus du travail ≠ revenu total du ménage |
| Distribution des prix immobiliers / MAM logement | Density forecast de home-price growth | Forte au niveau du domaine, mais marché américain |
| ERPS / dispersion de la distribution | Q9_iqr (inflation), Q24_iqr (earnings), C1_iqr (prix immobiliers) | IQR directement disponible ; concepts de domaine à harmoniser |
| Variables Background de connaissances / attitudes | Numératie, caractéristiques et modules finance du SCE | Partielle ; pas d'équivalence automatique aux items CES |

Le questionnaire confirme que les items QNUM1, QNUM2, QNUM3, QNUM5 et QNUM6 évaluent des compétences numériques/probabilistes, tandis que QNUM8 et QNUM9 portent sur la littératie financière. Ces items sont posés aux nouveaux entrants du panel. Le fichier public contient également Q9_iqr (IQR de la distribution d'inflation à un an), Q24_iqr (IQR de la distribution des earnings des salariés) et C1_iqr (IQR de la distribution des prix immobiliers). QNUM et Q9 sont observés chez les nouveaux entrants ; Q24 et C1 sont réservés aux répondants récurrents. Le test direct connaissances–incertitude peut donc être conduit sur QNUM × Q9_iqr, mais pas directement sur QNUM × Q24_iqr/C1_iqr dans la même vague. Il ne permet pas de reproduire à l'identique les items CES ni les ponts complets Background–Monthly. Les différences de pays, de formulation et de domaine doivent rester explicites.

## 3. Analyses préspécifiées

1. Auditer les feuilles, les vagues, les libellés et les variables de distributions probabilistes ; les variables observées dans le classeur sont Q9_iqr/Q9_var, Q24_iqr et C1_iqr.
2. Construire séparément un score de numératie (QNUM1, QNUM2, QNUM3, QNUM5, QNUM6) et un score de littératie financière (QNUM8, QNUM9), sans supposer leur unidimensionnalité.
3. Reconstituer, lorsque les réponses brutes sont disponibles, les moments de distribution et une mesure de dispersion harmonisée (IQR ou écart-type) ; comparer à la mesure publiée par le SCE.
4. Tester la stabilité des distributions et de leurs mesures d'incertitude dans le temps.
5. Étudier les corrélations entre incertitude inflation, earnings et prix immobiliers, en distinguant corrélations intra-individu et interindividuelles si les identifiants panel le permettent.
6. Vérifier la robustesse à l'échantillon, aux pondérations et à la sélection des vagues.
6. Tester les associations avec numératie, revenu, éducation, situation financière et variables de comportement disponibles, sans les rebaptiser facteurs psychologiques.
8. Répéter les analyses sur l'archive 2020–2024 comme sensibilité temporelle.

## 4. Critères de décision

- Une structure de dispersion commune ou des relations stables entre distributions SCE soutiendraient la validité externe de la **mesure des anticipations probabilistes**, pas la validité universelle des ponts CCA CES.
- Une association avec la numératie ou la situation financière serait une association externe de domaine, pas une reproduction des facteurs de connaissance/attitudes du CES.
- Les résultats américains ne peuvent pas démontrer l'invariance interculturelle européenne.
- Les données récentes SCE doivent être archivées avec date de téléchargement, dictionnaire, empreinte SHA-256 et version de questionnaire.

## 5. État opérationnel

Les URL officielles sont identifiées. Le workflow de découverte télécharge le classeur public sur GitHub Actions et exporte uniquement son schéma (noms de feuilles, dimensions et en-têtes), jamais les microdonnées. L'analyse complète sera écrite après vérification des libellés et des colonnes réelles du fichier. La possibilité d'un test externe du pont connaissances–incertitude sera décidée uniquement après audit des variables de numératie/littératie.
