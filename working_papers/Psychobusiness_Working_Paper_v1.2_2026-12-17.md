# Psychobusiness : structures multidimensionnelles des attitudes et anticipations économiques des ménages — une étude exploratoire sur la Consumer Expectations Survey de la BCE

**Working paper — version 1.2, 17 décembre 2026**  
**Statut :** working paper exploratoire, non prêt pour soumission. Les résultats multivariés présentés sont ceux des artefacts vérifiés disponibles au 17 décembre 2026. La grille de pénalités CCA dispose désormais de scores externes de sensibilité pour chaque valeur préspécifiée, sans sélection sur le test ; le bootstrap SCE des corrélations et des moyennes a été exécuté avec 999 réplications répondant, avec une réserve explicite sur le caractère non design-based des intervalles. Aucune échelle psychométrique générale ni aucun indice global Psychobusiness n'est revendiqué.

**Mots-clés :** Consumer Expectations Survey; Psychobusiness; analyses multivariées; incertitude subjective; anticipations économiques; confiance institutionnelle.

> **Note de version et de reproductibilité (17 décembre 2026).** Le manuscrit conserve une interprétation exploratoire et relationnelle. La grille CCA complète a été évaluée sur les trois partitions externes ; les scores sont rapportés comme sensibilité et n'ont pas servi à sélectionner la pénalité. Le bootstrap SCE des corrélations et des moyennes a été exécuté avec 999 réplications répondant ; la vérification finale des libellés officiels et des filtres de complétude reste ouverte. Les résultats ne démontrent ni une structure psychologique universelle ni une causalité. Voir le [statut des analyses](../docs/EMPIRICAL_ANALYSES_STATUS_2026-12-12.md) et l'[audit de préparation à la soumission](../docs/PUBLICATION_READINESS_TWO_ARTICLES.md).

## Résumé

Les anticipations économiques des ménages sont souvent étudiées à partir de leurs réponses sur les prix, les revenus, les dépenses ou le logement. Le cadre Psychobusiness propose d'étudier conjointement ces anticipations et les caractéristiques observées qui peuvent leur être associées : connaissances financières, confiance, perceptions distributives, attitudes face au risque, horizon de planification et décisions économiques. Cette étude exploite les microdonnées de la Consumer Expectations Survey (CES) de la Banque centrale européenne pour examiner (i) la structure multivariée de plusieurs blocs de réponses, (ii) leur reproductibilité entre sous-échantillons et vagues, et (iii) leur association avec des anticipations économiques ultérieures.

Les analyses séparées par type de mesure, conduites avec des méthodes adaptées à la nature catégorielle ou continue des variables (Le Roux & Rouanet, 2010 ; Greenacre, 2017), révèlent plusieurs structures descriptives reproductibles. L'ACM du module Background est stable en split-half. Les associations Background–Monthly font apparaître deux premières composantes canoniques modestes, reproduites sur les vagues 73, 76 et 81, positives dans les onze pays en leave-one-country-out (la première composante est significative après correction de Holm dans les onze pays ; la deuxième l'est dans dix ou onze pays selon la vague) et robustes au bootstrap répondant. La première composante relie principalement des profils de réponses de connaissance aux mesures de dispersion des anticipations ; la seconde combine des modalités d'attitudes/confiance/connaissance avec des contrastes entre domaines d'anticipation. Le facteur réflexif unidimensionnel de confiance institutionnelle n'est toutefois pas accepté par la CFA ordinale, dont le RMSEA robuste reste très élevé ; les cinq items sont donc conservés séparément.

Une validation externe partielle dans le Survey of Consumer Expectations de la Federal Reserve Bank of New York retrouve, sur deux périodes américaines, une association négative entre numératie/littératie financière et dispersion des anticipations d'inflation. Le signe résiste au contrôle de la médiane anticipée d'inflation et à l'utilisation de la variance de la densité comme mesure alternative. Cette analyse soutient le lien conceptuel connaissances–incertitude, sans reproduire la CCA CES exacte. Les résultats défendent une architecture empirique multidimensionnelle et relationnelle, non une échelle psychologique générale, une typologie universelle, un indice Psychobusiness global ou une relation causale.

**Mots-clés :** anticipations économiques ; perceptions ; confiance ; connaissances financières ; incertitude subjective ; analyse des correspondances multiples ; données de panel ; Psychobusiness ; Consumer Expectations Survey.

## 1. Introduction

Les décisions économiques des ménages ne reposent pas uniquement sur les informations macroéconomiques disponibles. Elles s'inscrivent aussi dans des perceptions de la situation financière, des anticipations subjectives, des niveaux de confiance, des connaissances et des représentations de l'environnement économique. Dans cet article, « Psychobusiness » désigne un cadre de recherche empirique qui étudie les relations entre connaissances économiques et financières, attitudes, perceptions, confiance et anticipations des ménages. Il ne désigne ni un construit psychologique déjà validé ni une échelle de mesure. L'approche consiste à étudier ces dimensions ensemble, sans supposer à l'avance qu'elles constituent une seule échelle ou un nombre déterminé de profils psychologiques.

La littérature récente montre que les anticipations subjectives des ménages ne sont pas de simples approximations imparfaites des prévisions professionnelles : elles sont liées aux informations auxquelles les ménages sont exposés et à l'hétérogénéité de leurs décisions de consommation, d'épargne et d'investissement (D'Acunto & Weber, 2024). La CES a précisément été conçue comme un panel en ligne à haute fréquence permettant de relier les anticipations et les perceptions aux comportements des ménages (Georgarakos & Kenny, 2022). Les travaux récents fondés sur la CES soulignent également que l'incertitude financière perçue est associée à des comportements de dépenses et d'épargne différenciés (Dimou et al., 2026).

Une distinction centrale pour cette étude concerne l'incertitude individuelle, issue de la distribution subjective d'un répondant, et le désaccord collectif, mesuré par la dispersion entre répondants. Ces deux notions ne sont pas interchangeables : elles peuvent évoluer différemment selon les épisodes économiques (Zhao, 2022). Les mesures de dispersion des distributions probabilistes individuelles permettent d'étudier l'incertitude au niveau du répondant sans la réduire à la dispersion des anticipations ponctuelles entre personnes (Krüger & Pavlova, 2024). Le présent article étend cette logique à une architecture multivariée : il étudie les relations entre réponses de connaissance, attitudes, confiance, perceptions et anticipations, sans imposer l'existence d'un facteur réflexif commun.

La question centrale est la suivante : les réponses d'anticipation économique des ménages présentent-elles des structures multivariées reproductibles, et ces anticipations sont-elles associées à des caractéristiques observées du rapport des répondants à l'économie ?

Trois précautions guident l'étude. Premièrement, les variables observées ne sont pas assimilées automatiquement à des construits latents. Cette prudence suit les recommandations de validation des instruments de mesure, qui exigent des preuves de validité adaptées au construit et à l'usage prévu plutôt que la seule cohérence interne (Knekta et al., 2019 ; Stefana et al., 2024). Deuxièmement, les blocs Background, Monthly et Quarterly sont analysés séparément avant toute intégration, compte tenu de leurs échelles, périodes de référence, univers de réponse et pondérations différents. Troisièmement, les associations et performances prédictives ne sont pas interprétées comme des effets causaux.

## 2. Données et préparation

### 2.1 Source et modules

La CES de la BCE comprend des réponses répétées sur les anticipations de prix, revenus, dépenses, logement et situation économique, ainsi que des modules Background et Quarterly (Bańkowska et al., 2021 ; Georgarakos & Kenny, 2022 ; European Central Bank, 2024). Le module Background contient notamment des items sur l'horizon de planification, le risque, la confiance interpersonnelle, l'inégalité perçue, les décisions financières et les connaissances financières. Le module Monthly contient des mesures qualitatives, ouvertes et probabilistes des anticipations.

Les analyses mobilisent les onze pays de la diffusion 2026 lorsque les variables et vagues sont disponibles : Autriche (AT), Belgique (BE), Allemagne (DE), Grèce (EL), Espagne (ES), Finlande (FI), France (FR), Irlande (IE), Italie (IT), Pays-Bas (NL) et Portugal (PT). Cette liste est identique à la cohorte CES à onze pays utilisée dans l'article WPIV ; l'analyse multivariée principale est conduite à la vague 81. Les poids sont spécifiques aux modules ; les poids Monthly ne sont pas interchangeables avec ceux des modules Quarterly ou Topical.

Les dix variables Background actives de l'ACM sont documentées dans le guide officiel CES 2026, version 10 :

| Variable | Libellé officiel / contenu | Niveau et interprétation retenue |
|---|---|---|
| B4010 | Financial decisions | Décision financière quotidienne dans le ménage : individuelle, partagée ou déléguée. |
| B4020 | Planning horizon | Horizon de planification des décisions d'épargne et d'investissement du ménage. |
| B4050 | Risk attitudes | Choix entre un montant certain et une loterie 50/50 ; item de choix risqué, non-échelle pure d'aversion au risque. |
| B4100 | Trust attitudes | Confiance interpersonnelle généralisée, échelle 0–10. |
| B4150 | Perceived inequality | Accord avec l'énoncé selon lequel les écarts de revenus dans le pays sont trop importants. |
| B5010 | Financial knowledge: self-assessment | Auto-évaluation des connaissances financières. |
| B5020 | Financial knowledge: compound interest (1) | Question objective sur les intérêts composés. |
| B5030 | Financial knowledge: real rates | Question objective sur le taux d'intérêt réel. |
| B5040 | Financial knowledge: risk diversification | Question objective sur la diversification du risque. |
| B5050 | Financial knowledge: interest compounding (2) | Question objective sur le doublement d'une dette à intérêts composés. |

Les six caractéristiques probabilistes Monthly sont construites à partir des distributions à dix classes C1152 (prix), C2151 (prix du logement) et C3251 (revenu), pour les vagues où ces instruments sont disponibles. Les libellés, unités, modalités et périodes d'utilisation sont contrôlés à partir du *ECB Consumer Expectations Survey — Microdata Guide, 2026, version 10* (ECB, 2026a).

### 2.2 Contrôles d'intégrité et de liaison

Le fichier Background courant audité contient 169 785 identifiants distincts non vides. Les 158 347 identifiants observés dans les fichiers Monthly 2022–2026 sont tous retrouvés dans le CSV Background officiel, sans discordance de pays ; ce sous-ensemble mensuel dépasse déjà de 396 identifiants le total de 157 951 publié dans le classeur de métadonnées. Or le guide BCE décrit Background comme un fichier cumulatif incluant les répondants ayant répondu à au moins un module core ou quarterly (European Central Bank, 2026a). Le dénombrement du classeur est donc inférieur au nombre d'identifiants du sous-ensemble Monthly courant, ce qui signale une incohérence interne de la documentation statistique officielle. L'unité d'observation des analyses répétées est l'individu-vague ; la présence d'un même répondant dans plusieurs vagues est conservée comme structure de panel et non traitée comme une duplication erronée.

Un écart persistant existe entre le CSV Background courant (169 785 répondants) et le tableau de dénombrement de l'archive de métadonnées (157 951), soit 11 834 identifiants (+7,49 % du dénombrement publié). Le téléchargement direct des deux fichiers depuis la page officielle BCE (publication affichée au 23 octobre 2026 ; European Central Bank, 2026b) reproduit exactement les mêmes nombres : le CSV Background officiel contient 169 785 identifiants, tandis que le classeur officiel de métadonnées en indique 157 951. La différence est positive dans chacun des onze pays ; elle ne provient ni de doublons A0010 dans le CSV ni de codes pays manquants. Il s'agit donc d'une incohérence entre deux fichiers officiels de la même diffusion, et non d'une simple copie locale obsolète. Le classeur de métadonnées paraît donc sous-estimer le périmètre des microdonnées courantes ; il peut s'agir d'une erreur de dénombrement ou d'une règle de comptage non documentée, mais aucune explication officielle n'a été trouvée. Les empreintes SHA-256 et les écarts par pays sont documentés dans l'[annexe de réconciliation des identifiants](../docs/psychobusiness_background_count_reconciliation.md). Les analyses utilisent le périmètre du CSV effectivement audité et signalent explicitement cette incohérence ; les deux dénombrements ne sont pas traités comme interchangeables.

### 2.3 Construction des caractéristiques

Les modalités spéciales et les non-réponses sont conservées distinctement. Les items de connaissances financières sont corrigés selon les clés officielles, mais le nombre de bonnes réponses est traité comme un prédicteur descriptif, non comme une échelle validée. Les réponses « Don't know » sont suivies séparément.

Pour les vecteurs probabilistes, les règles de validité (valeurs dans [0,100], somme égale à 100 et règles spécifiques à la mesure) sont appliquées avant le calcul des caractéristiques. Les mesures ERPS décrivent l'incertitude ordinale des distributions. Les changements attendus MAM reposent sur les milieux des classes et restent des approximations, non des moments calculés par l'ajustement continu officiel de la BCE.

## 3. Méthodes

### 3.1 Analyse multivariée par bloc

Les blocs sont analysés séparément avant leur mise en relation. Pour le module Background, l'ACM nominale non pondérée utilise dix variables catégorielles relatives aux attitudes, à la confiance, aux décisions et aux connaissances ; aucun poids d'échantillonnage n'est fourni dans le fichier Background exploité. Les réponses « Don't know » sont conservées comme modalités distinctes dans l'analyse principale ; leur exclusion est une sensibilité, car elle réduit fortement l'effectif et peut induire une sélection. La variable pays est supplémentaire et non active. L'ACM repose sur la matrice indicatrice complète et sa décomposition de Burt ; les coordonnées individuelles sont calculées uniquement en mémoire et ne sont pas exportées. Les profils de contributions sont comparés entre moitiés stratifiées par pays. La méthode est descriptive et ne présuppose pas de facteur réflexif (Le Roux & Rouanet, 2010 ; Greenacre, 2017).

Les items qualitatifs Monthly sont étudiés par ACM pondérée par WGT, séparément sur les vagues 73, 76, 79, 80 et 81. La stabilité est évaluée à partir des profils de contributions des modalités, après alignement des axes, et non par comparaison directe de coordonnées brutes. Les mesures probabilistes sont résumées par six caractéristiques MAM–ERPS, trois domaines (prix, prix immobiliers et revenus) et deux moments (anticipation et dispersion). Pour une distribution valide q sur les dix classes, MAM est calculée par MAM = Σₖ qₖmₖ, où mₖ ∈ {−14, −10, −6, −3, −1, 1, 3, 6, 10, 14} sont les milieux fixes retenus ; il s'agit d'une approximation, notamment pour les classes extrêmes ouvertes. ERPS est calculée par ERPS = Σⱼ Fⱼ(1 − Fⱼ) / 2,25, où Fⱼ est la probabilité cumulative jusqu'à la classe j (j = 1,…,9). Les vecteurs incomplets, hors bornes ou dont la somme diffère de 100 sont exclus, sans redistribution des probabilités manquantes. Ces mesures ne sont pas assimilées à des traits psychologiques.

Une analyse factorielle multiple (MFA) exploratoire équilibrée entre blocs est également estimée sur la vague 81. Le bloc Background utilise la géométrie ACM des indicatrices catégorielles ; le bloc Monthly utilise les six caractéristiques MAM–ERPS centrées-réduites. Chaque bloc est normalisé par sa première valeur singulière pondérée avant concaténation. Le calcul est répété avec WGT et sans pondération. Cette décomposition commune décrit la géométrie statistique interblocs selon le principe de normalisation de la MFA (Abdi, Williams & Valentin, 2013) ; elle n'est ni une CFA ni une validation d'un facteur latent.

### 3.2 Associations inter-blocs et analyse canonique

Les variables Background sont reliées aux observations Monthly par identifiant répondant, avec contrôle de l'unicité de la clé, du pays et de la complétude des six caractéristiques probabilistes. Les relations inter-blocs sont étudiées par analyse canonique régularisée, dans la tradition de Hotelling (1936), avec pénalisation ridge des matrices de covariance (Tenenhaus & Tenenhaus, 2011 ; Tenenhaus et al., 2017). Les réponses Background sont codées en indicatrices ; les six caractéristiques Monthly sont conservées comme variables numériques. Les dix variables Background de la CCA sont `b4010`, `b4020`, `b4050`, `b4100`, `b4150`, `b5010`, `b5020`, `b5030`, `b5040` et `b5050`. Les six caractéristiques Monthly sont `price_mam`, `price_erps`, `home_price_mam`, `home_price_erps`, `income_mam` et `income_erps`. Les quatre items objectifs (`b5020`, `b5030`, `b5040`, `b5050`) sont recodés selon les clés officielles en réponses correctes, incorrectes et « Don't know ». Les modalités spéciales sont traitées selon le type d'item : les codes non prévus par les clés de réponse des items objectifs deviennent manquants, tandis que les modalités spéciales des autres variables Background sont conservées séparément lorsqu'elles sont observées. Les réponses catégorielles Background produisent 51 indicatrices observées.

Les modalités des variables Background ne sont pas traitées comme des distances numériques. Les codages ordonnés documentés sont : `b4020` (horizon de planification : 1 = moment présent ; 2 = 1–3 mois ; 3 = plus de 3 mois et moins d'un an ; 4 = 1–2 ans ; 5 = 3–5 ans ; 6 = 6–10 ans ; 7 = plus de 10 ans), `b4050` (choix de loterie : 1–6 correspondent aux montants garantis de 10 à 60 euros ; 7 = préfère toujours le pari), `b4100` (confiance généralisée, de 0 « on n'est jamais trop prudent » à 10 « la plupart des gens sont dignes de confiance »), `b4150` (accord avec l'affirmation selon laquelle les écarts de revenus sont trop importants, de 1 à 7) et `b5010` (auto-évaluation des connaissances financières, de 1 = pas du tout informé à 4 = très informé). `b4010` est conservée comme variable catégorielle de décisions financières, sans ordre métrique imposé. Les clés des items objectifs sont : `b5020` (1 correct ; 2–3 incorrects ; 4 « Don't know »), `b5030` (1–2 incorrects ; 3 correct ; 4 « Don't know »), `b5040` (1 incorrect ; 2 correct ; 3 « Don't know ») et `b5050` (1 incorrect ; 2 correct ; 3–4 incorrects ; 5 « Don't know »). Pour les variables non cognitives, `-888` est traité comme manquant, `-999` comme « Don't know », et `-666`, `-777` et `-555` restent des modalités spéciales distinctes. Pour les quatre items objectifs, `-999` est conservé comme « Don't know » ; les codes spéciaux non prévus par la clé de réponse sont convertis en valeurs manquantes. Les caractéristiques Monthly proviennent des vecteurs à dix classes `c1152` (prix), `c2151` (prix immobiliers) et `c3251` (revenus) : MAM est une approximation par milieux de classes et ERPS une mesure ordinale de dispersion normalisée. Les effectifs par modalité des dix variables Background, les fréquences pondérées et non pondérées, les valeurs manquantes et les statistiques descriptives pondérées/non pondérées des six caractéristiques Monthly sont fournis dans l'annexe technique reproductible `docs/psychobusiness_cca_wave81_descriptives.md`. Cette annexe décrit l'échantillon complet CCA (N = 19 272 ; 96,19 % des 20 035 correspondances Monthly–Background).

Pour chaque vague, l'échantillon complet est divisé en trois partitions répondant 70/30, stratifiées par pays. Dans chaque partition, les moyennes de pays sont retirées par centrage pondéré, puis les variables sont centrées-réduites à partir du seul échantillon d'entraînement. Le paramètre ridge est choisi dans la grille 0,01 ; 0,03 ; 0,1 ; 0,3 ; 1 et 3, au moyen d'une validation interne 80/20 stratifiée par pays, en maximisant la première corrélation canonique hors échantillon. Pour la vague 81, les valeurs retenues dans les trois partitions pondérées sont 3 ; 0,01 ; 1 ; les valeurs non pondérées sont 0,3 ; 0,01 ; 0,1. Les corrélations canoniques de test sont évaluées uniquement sur les 30 % répondants tenus à l'écart. Leur significativité est examinée par 499 permutations des scores Monthly à l'intérieur des pays, avec correction de Holm pour les composantes (Holm, 1979).

**Inférence par permutation pour les trois partitions principales.** Pour la vague 81, les p-values pondérées avant correction de Holm pour les composantes 1/2/3 sont (0,002 ; 0,002 ; 0,100), (0,002 ; 0,002 ; 0,132) et (0,002 ; 0,002 ; 0,012) dans les trois partitions ; après Holm, elles deviennent (0,006 ; 0,006 ; 0,100), (0,006 ; 0,006 ; 0,132) et (0,006 ; 0,006 ; 0,012). En non pondéré, les p-values avant Holm sont (0,002 ; 0,002 ; 0,002), (0,002 ; 0,002 ; 0,002) et (0,002 ; 0,002 ; 0,012) ; après Holm, elles deviennent (0,006 ; 0,006 ; 0,006), (0,006 ; 0,006 ; 0,006) et (0,006 ; 0,006 ; 0,012). La correction de Holm est appliquée séparément dans chaque partition et régime de pondération aux trois composantes testées. La résolution minimale étant 1/500, les valeurs 0,002 doivent être lues comme p ≤ 0,002. La troisième composante reste de faible amplitude (corrélations de test pondérées 0,020–0,037 et non pondérées 0,035–0,057) ; bien qu'elle passe Holm dans les trois partitions non pondérées, son évidence pondérée n'est pas stable. Elle n'est donc pas retenue substantivement.

**Sensibilité descriptive de la grille ridge.** Une agrégation descriptive des scores de validation interne des trois partitions montre que les corrélations moyennes de la première composante sont proches pour λ = 0,01 à 0,30 (pondéré : r = 0,2125–0,2144 ; non pondéré : r = 0,2457–0,2462), puis diminuent davantage pour λ = 3 en non pondéré (r = 0,2350). Le λ sélectionné varie entre partitions (pondéré : 3 ; 0,01 ; 1 ; non pondéré : 0,3 ; 0,01 ; 0,1), ce qui signale une sélection locale sensible plutôt qu'un optimum unique et stable. Les corrélations de test rapportées ci-dessus proviennent uniquement du λ sélectionné dans chaque partition ; l'artefact ne fournit pas les corrélations de test pour chaque λ candidat. Cette vérification porte donc sur la stabilité de la validation interne et ne doit pas être interprétée comme une comparaison complète des performances hors échantillon de toute la grille (annexe : `docs/SUPPLEMENTARY_AUDIT_CALCULATIONS_2026-12-12.md`).

**Bootstrap d'incertitude.** Les corrélations et structures de chargement sont évaluées par 199 réplications bootstrap stratifiées par pays et par régime de pondération. Ce bootstrap est conditionnel à une partition externe unique 70/30 (graine de partition 20261233), distincte des trois partitions de validation principale ; les répondants des ensembles d'entraînement et de test de cette partition sont rééchantillonnés séparément dans chaque pays. Le centrage, la standardisation, la sélection ridge et l'ajustement canonique sont réestimés à chaque réplication (graine de rééchantillonnage 20261210). Les composantes sont alignées sur la structure de référence par permutation et concordance de signe. Ce bootstrap ne rééchantillonne pas les pays et ne résout pas entièrement les rotations continues lorsque des valeurs singulières sont proches.

Les modèles de régression complémentaires incluent des effets fixes pays et utilisent les poids Monthly WGT. Les contributions conditionnelles des blocs sont résumées par le R² partiel ; les erreurs-types HC3 sont rapportées, mais ne constituent pas une estimation complète de variance tenant compte de toutes les strates et grappes du plan CES.

### 3.3 Réplication temporelle et hétérogénéité

L'analyse canonique est répétée sur les vagues 73, 76 et 81, avec les mêmes familles d'indicateurs. Les profils de contributions et les corrélations de test sont comparés après alignement des composantes. Les interactions pays sont examinées à l'aide de rangs pondérés intra-pays afin de ne pas imposer de distances égales entre modalités ordinales. Les vagues successives partagent des répondants ; elles ne sont donc pas considérées comme des échantillons indépendants.

### 3.4 Validation hors pays

Un test leave-one-country-out est effectué sur la vague 81 : chaque pays est retiré de l'estimation des directions canoniques, puis évalué séparément. Les blocs sont centrés sur les moyennes pondérées du pays tenu à l'écart avant le calcul de la corrélation de test. Cette opération fournit une calibration marginale locale ; elle évalue la transportabilité de l'association intra-pays, et non une prédiction individuelle sans aucune donnée du pays test. Les onze pays sont analysés successivement comme pays exclus.

### 3.5 Évaluation prédictive temporelle

Un modèle est entraîné sur la vague 73 et évalué sur la vague 81. Les résultats sont calculés sur l'ensemble du test, puis séparément sur les répondants de vague 81 absents de la vague 73. Le modèle complet, fondé sur les catégories Background et le pays, est comparé à une référence comprenant le pays seul. Les performances sont mesurées par R², MAE et RMSE pondérés. Cette évaluation constitue un test de transport temporel au sein de la CES, et non une validation externe indépendante.
## 4. Résultats

### 4.1 Structure Background

L'ACM de dix variables Background comprend 165 882 cas complets. L'inertie totale est 4,10 ; les cinq premières valeurs propres sont 0,2249 ; 0,1620 ; 0,1331 ; 0,1255 et 0,1105, correspondant à 5,48 %, 3,95 %, 3,25 %, 3,06 % et 2,70 % de l'inertie (18,44 % cumulés). Les contributions détaillées par variable figurent dans le rapport technique Background. Les items objectifs de connaissance financière et leurs modalités « Don't know » contribuent fortement aux premiers axes. La confiance, l'inégalité perçue, l'horizon de planification et les décisions financières contribuent davantage à d'autres axes.

Les profils de contributions des deux moitiés stratifiées par pays présentent des corrélations de 0,994 à 1,000 sur les cinq premiers axes. Les axes ultérieurs sont moins stables entre pays. L'exclusion des modalités « Don't know » conserve une inertie cumulée proche (18,27 %), mais élimine environ un tiers des observations et peut entraîner un biais de sélection.

Le KR-20 des quatre items objectifs de connaissance financière est de 0,462 (Kuder & Richardson, 1937). La corrélation de Spearman entre auto-évaluation et nombre de réponses correctes est de 0,204. Ces résultats interdisent de traiter les quatre items comme une échelle unidimensionnelle validée.

### 4.2 Structure des anticipations qualitatives

L'ACM pondérée de treize items qualitatifs Monthly est reproduite sur les vagues 73, 76, 79, 80 et 81. Chaque vague comprend 19 268 à 20 111 cas complets, onze pays et les mêmes soixante catégories observées. Pour la vague 81, l'inertie totale est 3,6154 ; les cinq premières valeurs propres sont 0,36625 ; 0,23128 ; 0,19673 ; 0,17408 et 0,14396, soit 10,13 %, 6,40 %, 5,44 %, 4,82 % et 3,98 % (30,77 % cumulés). Sur l'ensemble des vagues, les cinq premiers axes expliquent 30,37 % à 31,23 % de l'inertie. Les corrélations des profils de contributions par rapport à la vague 81 vont de 0,914 à 0,998.

Cette stabilité est descriptive ; elle ne remplace pas un test d'invariance longitudinale des seuils et charges factorielles. Les comparaisons entre groupes et périodes exigent de vérifier l'équivalence de mesure avant toute comparaison de niveaux latents (Putnick & Bornstein, 2016).

### 4.3 Confiance institutionnelle

Les cinq items institutionnels (BCE, Commission européenne, Parlement européen, ONU et banque centrale nationale ; `c8011_1`–`c8011_5`) sont renseignés aux vagues 74, 77 et 80, mais pas en vague 81. En vague 80, 18 679 répondants disposent des cinq réponses valides sur 19 268 observations brutes ; 589 répondants ont au moins une réponse « Don't know » et sont exclus de la CFA. L'alpha standardisé varie de 0,9392 à 0,9406 (Cronbach, 1951) et la première composante explique 80,56 % à 80,91 % de la variance des rangs. Ces résultats décrivent une forte cohérence observée, mais ne suffisent pas à valider une échelle réflexive.

La CFA ordinale WLSMV avec paramétrisation theta et identification catégorielle Wu–Estabrook (Wu & Estabrook, 2016) a été réestimée dans le workflow corrigé [48599386585](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48599386585). Les indices robustes du modèle à un facteur sont :

| Échantillon | N / synthèse | CFI robuste | TLI robuste | RMSEA robuste | SRMR |
|---|---:|---:|---:|---:|---:|
| Ensemble, vague 80 | 18 679 | 0,9867 | 0,9734 | 0,3216 | 0,0291 |
| Pays, médiane des 11 modèles | — | 0,989 | 0,979 | 0,287 | 0,026 |
| Groupes temporels, médiane | — | 0,986 | 0,971 | 0,313 | 0,029 |
| Split-half, médiane | — | 0,987 | 0,974 | 0,321 | 0,029 |

Le RMSEA robuste est élevé dans le modèle global et dans les onze modèles nationaux (étendue nationale : 0,200–0,352). Les indices CFI/TLI et SRMR sont plus favorables, mais cette contradiction empêche d'accepter le modèle unidimensionnel.

La séquence multigroupe ordinale impose d'abord l'égalité des seuils, puis celle des seuils et des charges. Les indices des modèles sont :

| Groupe | Contraintes | CFI robuste | TLI robuste | RMSEA robuste | SRMR |
|---|---|---:|---:|---:|---:|
| Pays, vague 80 | Configuration libre | 0,9877 | 0,9755 | 0,3169 | 0,0283 |
| Pays, vague 80 | Seuils égaux | 0,9941 | 0,9986 | 0,0765 | 0,0283 |
| Pays, vague 80 | Seuils + charges égaux | 0,9940 | 0,9987 | 0,0739 | 0,0285 |
| Vagues 74/77/80 | Configuration libre | 0,9856 | 0,9711 | 0,3158 | 0,0293 |
| Vagues 74/77/80 | Seuils égaux | 0,9936 | 0,9980 | 0,0836 | 0,0293 |
| Vagues 74/77/80 | Seuils + charges égaux | 0,9940 | 0,9982 | 0,0779 | 0,0293 |
| Split-half, vague 80 | Configuration libre | 0,9868 | 0,9735 | 0,3210 | 0,0291 |
| Split-half, vague 80 | Seuils égaux | 0,9939 | 0,9976 | 0,0973 | 0,0291 |
| Split-half, vague 80 | Seuils + charges égaux | 0,9943 | 0,9979 | 0,0911 | 0,0291 |

Les tests robustes de différence entre le modèle à seuils égaux et celui à seuils + charges égaux donnent : pays, Δχ² = 257,87, Δdf = 40, p = 1,22 × 10⁻³³ ; groupes temporels, Δχ² = 9,16, Δdf = 8, p = 0,329 ; split-half, Δχ² = 11,07, Δdf = 4, p = 0,0258. L'égalité exacte des charges est donc rejetée entre pays et dans le split-half, mais pas dans la comparaison temporelle. Cette dernière porte sur des groupes disjoints construits en attribuant une seule vague par répondant ; elle ne constitue pas une CFA longitudinale à mesures répétées. Les corrélations résiduelles multigroupes restent inférieures à 0,08 en valeur absolue et aucune ne dépasse 0,10, sans compenser l'insuffisance de l'ajustement global.

**Décision :** le facteur réflexif unidimensionnel de confiance institutionnelle n'est pas accepté. Les cinq items restent cinq variables observées distinctes ; aucun score latent, classement national ou comparaison de moyennes latentes n'est autorisé. La cohérence interne et les associations externes avec la confiance généralisée peuvent être décrites au niveau des items, mais ne démontrent pas l'unidimensionnalité du bloc.

### 4.4 Distributions probabilistes

Sur la vague 81, le bloc MAM–ERPS à six caractéristiques présente un premier axe principalement porté par les trois mesures d'incertitude ERPS. L'ACP pondérée présente les valeurs propres 2,8616 ; 1,2601 ; 0,9987 ; 0,6130 et 0,1601, soit 47,69 %, 21,00 %, 16,64 %, 10,22 % et 2,67 % de variance expliquée (98,22 % cumulés). Les composantes suivantes distinguent les anticipations de prix, de prix immobiliers et de revenus. Les profils de contributions sont très proches entre analyses pondérées et non pondérées et se reproduisent entre moitiés stratifiées.

Ces caractéristiques décrivent la structure des distributions d'anticipations. Elles ne sont pas des facteurs psychologiques latents.

### 4.5 Analyse factorielle multiple équilibrée entre blocs

La MFA exploratoire sur les 19 272 cas complets de la vague 81 et les onze pays produit cinq premiers axes d'inertie cumulée de 19,24 %. Les valeurs propres et la décomposition par blocs sont :

| Axe | Valeur propre | Inertie expliquée | Variance propre Background | Variance propre Monthly | Covariance interblocs |
|---|---:|---:|---:|---:|---:|
| 1 | 1,1208 | 5,56 % | 29,7 % | 56,5 % | +13,8 % |
| 2 | 0,9645 | 4,79 % | 79,2 % | 21,4 % | −0,6 % |
| 3 | 0,6757 | 3,35 % | 94,4 % | 10,6 % | −5,1 % |
| 4 | 0,5715 | 2,84 % | 98,2 % | 1,4 % | +0,4 % |
| 5 | 0,5451 | 2,70 % | 86,2 % | 18,4 % | −4,6 % |

La corrélation entre les scores projetés Background et Monthly vaut 0,168 sur l'axe 1 ; elle est de −0,007, −0,080, +0,019 et −0,058 sur les axes 2 à 5. Sans pondération, la corrélation du premier axe est 0,191 ; les corrélations des axes 2 à 5 sont −0,003, −0,109, +0,035 et −0,046. La conclusion est donc peu sensible à WGT dans ce pilote.

L'axe 1 est le seul à recevoir une contribution non négligeable des deux blocs, mais la corrélation entre scores projetés reste faible. Les axes suivants sont dominés par un seul bloc et présentent une covariance interblocs faible ou négative. La MFA soutient une architecture modulaire plutôt qu'un facteur global dominant ; elle ne prouve ni l'absence de toute relation entre blocs, ni l'existence d'une dimension psychologique commune.

### 4.6 Associations Background–Monthly en vague 81

La fusion technique donne 20 035 correspondances ; 19 272 répondants disposent de données complètes pour les modèles, dans les onze pays. Les R² pondérés sont compris entre 3,41 % et 6,95 %, indiquant un pouvoir explicatif modeste.

Le bloc confiance/inégalité présente le plus grand R² partiel pour l'anticipation des prix (2,70 %). Le bloc connaissances financières présente les contributions conditionnelles les plus importantes pour les trois incertitudes ERPS : 2,99 % pour les prix, 2,57 % pour les prix immobiliers et 2,69 % pour les revenus. Les blocs de risque, planification et contrôle des décisions apportent des contributions plus faibles dans cette spécification.

Un holdout aléatoire 70/30 stratifié par pays conserve des R² pondérés positifs de 2,15 % à 6,22 %. Cette vérification est interne à la vague 81.

### 4.7 Réplication sur trois vagues

Sur les vagues 73, 76 et 81, les modèles comprennent 19 272 à 19 422 cas complets par vague. Le bloc confiance/inégalité apporte un R² partiel de 2,24 % à 2,70 % à l'anticipation des prix. Le bloc connaissances est le plus grand bloc conditionnel pour les six modèles d'incertitude ERPS, avec des R² partiels de 2,01 % à 3,03 %. Les R² globaux restent modestes, environ 3,4 % à 8,8 %.

La répétition des répondants entre vagues interdit de présenter cette réplication comme une validation par échantillons indépendants.

### 4.8 Hétérogénéité entre pays

Les modèles ajustés par rangs pondérés intra-pays montrent une association négative entre confiance généralisée et anticipation des prix dans les onze pays, et une association positive entre accord avec l'énoncé sur les inégalités de revenu et anticipation des prix dans les onze pays. Les pentes ajustées de connaissance vers les trois incertitudes ERPS sont également négatives dans les onze pays.

Les interactions pays ajoutent toutefois seulement 0,33 % à 0,47 % de R² partiel. Les magnitudes varient entre pays ; les résultats ne démontrent pas l'existence de onze types psychologiques nationaux.

### 4.9 Test temporel strict vague 73 → vague 81

L'entraînement sur la vague 73 utilise 19 364 cas complets. Le test sur la vague 81 en comprend 19 272, dont 8 377 répondants présents dans les deux vagues et 10 895 répondants absents de la vague d'entraînement.

Sur les 10 895 nouveaux répondants, le modèle Background + pays obtient les R² pondérés suivants :

| Issue | R² test nouveaux répondants |
|---|---:|
| Anticipation des prix (MAM) | 3,18 % |
| Incertitude des prix (ERPS) | 3,07 % |
| Anticipation des prix immobiliers (MAM) | 4,03 % |
| Incertitude des prix immobiliers (ERPS) | 1,77 % |
| Anticipation des revenus (MAM) | 1,92 % |
| Incertitude des revenus (ERPS) | 3,26 % |

Le gain de R² de test par rapport au modèle pays seul est de +4,09 points pour l'anticipation des prix, +4,72 pour l'incertitude des prix, +0,37 pour l'anticipation immobilière, +2,78 pour l'incertitude immobilière, environ +0,01 pour l'anticipation des revenus et +3,46 pour l'incertitude des revenus.

Ce résultat est encourageant pour certaines issues, mais l'apport additionnel est quasi nul pour l'anticipation des revenus et faible pour l'anticipation immobilière. Le modèle ne constitue pas un outil de prévision individuelle à haute précision.

### 4.10 Validation leave-one-country-out

Le test leave-one-country-out comprend 19 272 cas complets et onze pays. Les R² pondérés agrégés hors pays du modèle Background sont de 2,43 % pour l'anticipation des prix, 3,24 % pour l'incertitude des prix, −1,94 % pour l'anticipation des prix immobiliers, 2,26 % pour l'incertitude immobilière, −0,34 % pour l'anticipation des revenus et 2,28 % pour l'incertitude des revenus. Le gain par rapport à la moyenne pondérée des dix pays d'entraînement est positif pour cinq issues sur six, mais l'anticipation immobilière et l'anticipation des revenus ne se généralisent pas correctement.

Le R² du modèle est positif dans 7/11 pays pour l'anticipation des prix, 9/11 pour l'incertitude des prix, 2/11 pour l'anticipation immobilière, 9/11 pour l'incertitude immobilière, 4/11 pour l'anticipation des revenus et 7/11 pour l'incertitude des revenus. Cette analyse confirme que la transférabilité entre pays est partielle et dépend fortement de l'issue. Le modèle pays seul est une référence simple (moyenne pondérée des dix pays), et le test n'est pas une validation externe à la CES.

### 4.11 CCA régularisée, transportabilité et bootstrap

Les associations entre les blocs Background et Monthly ont été estimées par CCA régularisée avec pénalisation sélectionnée dans l'échantillon d'entraînement. Pour la vague 81, la validation principale à trois partitions 70/30 donne les médianes et étendues suivantes des corrélations canoniques de test :

| Régime | Composante 1 : médiane (étendue) | Composante 2 : médiane (étendue) | p ajusté de Holm, partitions 1/2/3 |
|---|---:|---:|---:|
| Pondéré WGT | 0,258 [0,233 ; 0,259] | 0,175 [0,167 ; 0,177] | 0,006 / 0,006 / 0,006 pour chaque composante |
| Non pondéré | 0,282 [0,272 ; 0,290] | 0,185 [0,178 ; 0,185] | 0,006 / 0,006 / 0,006 pour chaque composante |

Les pénalités ridge retenues dans les trois partitions sont respectivement 3 ; 0,01 ; 1 en pondéré et 0,3 ; 0,01 ; 0,1 en non pondéré. Les deux premières composantes passent donc la correction de Holm dans chacune des trois partitions de référence.

Une analyse complémentaire a évalué les six pénalités préspécifiées sur chacun des mêmes échantillons de test externes. Cette grille complète est rapportée uniquement comme analyse de sensibilité : la sélection primaire de la pénalité reste exclusivement fondée sur la validation interne.

| Ridge λ | Pondéré C1 | Pondéré C2 | Non pondéré C1 | Non pondéré C2 |
|---:|---:|---:|---:|---:|
| 0,01 | 0,2594 | 0,1764 | 0,2812 | 0,1847 |
| 0,03 | 0,2596 | 0,1770 | 0,2816 | 0,1857 |
| 0,10 | 0,2596 | 0,1770 | 0,2825 | 0,1859 |
| 0,30 | 0,2582 | 0,1760 | 0,2829 | 0,1831 |
| 1,00 | 0,2530 | 0,1752 | 0,2803 | 0,1792 |
| 3,00 | 0,2455 | 0,1736 | 0,2748 | 0,1762 |

Les médianes des deux premières composantes restent positives sur toute la grille et varient relativement peu. Les pénalités plus fortes réduisent graduellement la première corrélation, surtout en pondéré. La troisième composante demeure faible et n'est pas interprétée. Les étendues par partition sont archivées dans le [rapport de sensibilité de la grille ridge](../docs/CCA_RIDGE_GRID_OUTER_TEST_SENSITIVITY_2026-12-17.md).

Un bootstrap stratifié par pays (199 réplications par vague et par régime de pondération) a été conduit séparément sur une partition externe 70/30 de référence (graine de partition 20261233 ; graine de rééchantillonnage 20261210). Le tableau suivant rapporte la corrélation de test de cette partition de référence et son intervalle percentile bootstrap ; ces valeurs ne remplacent pas les médianes des trois partitions principales. Dans cette partition bootstrap, la pénalité ridge de base est λ = 0,3 en pondéré et en non pondéré ; les fréquences de sélection de λ parmi les 199 réplications figurent dans le supplément.

| Vague | Régime | Corrélation test C1 (partition bootstrap de référence) | IC 95 % bootstrap | Corrélation test C2 (partition bootstrap de référence) | IC 95 % bootstrap |
|---|---|---:|---:|---:|---:|
| 73 | Pondéré | 0,292 | [0,208 ; 0,359] | 0,234 | [0,148 ; 0,282] |
| 73 | Non pondéré | 0,282 | [0,236 ; 0,311] | 0,213 | [0,162 ; 0,235] |
| 76 | Pondéré | 0,238 | [0,192 ; 0,275] | 0,148 | [0,098 ; 0,173] |
| 76 | Non pondéré | 0,237 | [0,197 ; 0,262] | 0,165 | [0,125 ; 0,181] |
| 81 | Pondéré | 0,264 | [0,210 ; 0,293] | 0,177 | [0,138 ; 0,203] |
| 81 | Non pondéré | 0,291 | [0,250 ; 0,313] | 0,191 | [0,153 ; 0,206] |

Les intervalles des deux premières composantes sont entièrement positifs dans les six configurations. La troisième composante est faible et son intervalle pondéré contient zéro dans les trois vagues ; elle n'est pas retenue. Après alignement des signes et de l'ordre des composantes, les structures dominantes de connaissances et d'anticipations probabilistes présentent des intervalles cohérents. Les catégories secondaires plus instables ne sont pas utilisées pour nommer les dimensions.

Les charges ci-dessous sont des corrélations de structure entre variables et scores canoniques sur les observations test de la partition bootstrap de référence (graine 20261233), résumées par la médiane et l'intervalle percentile à 95 % de 199 réplications bootstrap stratifiées par pays. Elles ne sont pas les coefficients canoniques bruts ; le signe absolu reste conventionnel après alignement.

| Composante | Bloc | Variable/modalité | Médiane bootstrap | IC 95 % |
|---|---|---|---:|---:|
| 1 | Background | b5030_correct | +0,662 | [0,532 ; 0,781] |
| 1 | Background | b5030_incorrect | −0,699 | [−0,782 ; −0,584] |
| 1 | Background | b5040_incorrect | −0,511 | [−0,602 ; −0,324] |
| 1 | Background | b5020_correct | +0,386 | [0,244 ; 0,535] |
| 1 | Monthly | price_erps | −0,880 | [−0,939 ; −0,716] |
| 1 | Monthly | income_erps | −0,871 | [−0,927 ; −0,701] |
| 1 | Monthly | home_price_erps | −0,856 | [−0,934 ; −0,693] |
| 1 | Monthly | price_mam | +0,638 | [0,468 ; 0,828] |
| 2 | Background | b4150_7 | −0,509 | [−0,614 ; −0,390] |
| 2 | Background | b4100_0 | −0,418 | [−0,519 ; −0,321] |
| 2 | Background | b4020_1 | −0,340 | [−0,444 ; −0,224] |
| 2 | Background | b5040_correct | +0,354 | [0,247 ; 0,452] |
| 2 | Monthly | price_mam | −0,617 | [−0,786 ; −0,361] |
| 2 | Monthly | income_mam | +0,415 | [0,231 ; 0,575] |
| 2 | Monthly | price_erps | −0,414 | [−0,697 ; −0,168] |
| 2 | Monthly | income_erps | −0,351 | [−0,583 ; −0,144] |

Pour la vague 81, le tableau exhaustif des corrélations de structure de cette même partition bootstrap de référence, pour toutes les variables des deux blocs en pondéré et non pondéré, avec intervalles bootstrap et stabilité de signe, est fourni dans le [supplément complet des charges](../docs/psychobusiness_cca_wave81_full_loadings.md).

Le leave-one-country-out entraîne les directions sur dix pays puis les teste dans le onzième. Les médianes des corrélations test pondérées des composantes 1/2 sont 0,228/0,184 (vague 73), 0,231/0,178 (vague 76) et 0,244/0,179 (vague 81). La première composante est positive et significative après Holm dans les onze pays aux trois vagues ; la deuxième est positive dans les onze pays et significative dans dix ou onze pays selon la vague. Le centrage du pays test utilise ses moyennes marginales de blocs : il s'agit d'un test de transport des associations intra-pays, non d'une prédiction individuelle sans calibration locale.

Ces résultats autorisent à conserver deux **ponts statistiques interblocs** : (i) profils de réponses de connaissance associés à l'incertitude des anticipations ; (ii) profils d'attitudes/confiance/connaissance associés à des contrastes entre domaines d'anticipation. Ils ne démontrent ni facteurs psychologiques réflexifs, ni causalité. Le bootstrap ne rééchantillonne pas les pays et reste conditionnel aux onze pays CES et à la partition externe retenue.

### 4.12 Validation externe partielle du pont connaissances–incertitude

Une analyse externe a été conduite sur les microdonnées publiques du *Survey of Consumer Expectations* (SCE) de la Federal Reserve Bank of New York. Les items QNUM de numératie et de littératie financière ne sont posés qu'aux nouveaux entrants ; une première observation complète par répondant est conservée. La dispersion de la distribution subjective d'inflation à un an est mesurée par Q9_iqr (écart interquartile) et, en sensibilité, par Q9_var (variance). Ces mesures sont des analogues conceptuels de dispersion, non des équivalents exacts de l'ERPS CES.

Le run automatisé du 17 décembre 2026 (workflow 50017870307, méthode 1.2) utilise deux archives non chevauchantes : janvier 2020–décembre 2024 (8 184 répondants complets ; 8 083 dans les régressions) et janvier 2025–janvier 2026 (1 551 répondants complets ; 1 534 dans les régressions). Les scores sont conservés comme profils d'items : numératie (cinq items), littératie financière (deux items) et total exploratoire (sept items), sans postuler leur unidimensionnalité.

### Corrélations pondérées et intervalles bootstrap

Les corrélations de Spearman pondérées entre les scores et Q9_iqr sont négatives dans les deux périodes. Les intervalles percentiles à 95 % reposent sur 999 rééchantillonnages non paramétriques de répondants, en conservant WGT au sein de chaque rééchantillon.

| Période | Score | Corrélation de Spearman pondérée | IC 95 % bootstrap |
|---|---|---:|---:|
| 2020–2024 | Numératie | −0,377 | [−0,403 ; −0,351] |
| 2020–2024 | Littératie financière | −0,307 | [−0,335 ; −0,280] |
| 2020–2024 | Score exploratoire 7 items | −0,406 | [−0,431 ; −0,382] |
| 2025–2026 | Numératie | −0,443 | [−0,489 ; −0,383] |
| 2025–2026 | Littératie financière | −0,341 | [−0,400 ; −0,277] |
| 2025–2026 | Score exploratoire 7 items | −0,471 | [−0,515 ; −0,417] |

Les six intervalles sont entièrement négatifs. Le signe de l'association connaissances–dispersion est reproduit dans les deux périodes ; l'association observée est plus forte dans l'échantillon 2025–2026. Ces résultats constituent une réplication temporelle dans deux archives de la même enquête, et non une réplication indépendante par une autre institution.

### Moyennes pondérées des scores

Les intervalles suivants portent sur les moyennes pondérées des scores, avec 999 rééchantillonnages non paramétriques de répondants.

| Période | Score | Moyenne pondérée | IC 95 % bootstrap |
|---|---|---:|---:|
| 2020–2024 | Numératie | 3,634 | [3,595 ; 3,673] |
| 2020–2024 | Littératie financière | 1,699 | [1,682 ; 1,718] |
| 2020–2024 | Score exploratoire 7 items | 5,334 | [5,288 ; 5,379] |
| 2025–2026 | Numératie | 3,635 | [3,545 ; 3,723] |
| 2025–2026 | Littératie financière | 1,716 | [1,679 ; 1,749] |
| 2025–2026 | Score exploratoire 7 items | 5,350 | [5,241 ; 5,455] |

Ces intervalles sont des intervalles bootstrap de répondants, et non des variances de sondage SCE pleinement fondées sur le plan complexe.

### Régressions pondérées et sensibilité à la variance

Les régressions pondérées contrôlent la médiane anticipée d'inflation Q9_cent50 ; les erreurs-types sont HC3. Aucun contrôle d'âge, d'éducation, de revenu ou de région n'est inclus dans cette spécification.

| Période | Score | Coefficient Q9_iqr | SE HC3 | IC 95 % |
|---|---|---:|---:|---:|
| 2020–2024 | Numératie | −1,624 | 0,093 | [−1,806 ; −1,442] |
| 2020–2024 | Littératie financière | −2,580 | 0,220 | [−3,012 ; −2,148] |
| 2020–2024 | Score exploratoire 7 items | −1,443 | 0,075 | [−1,590 ; −1,296] |
| 2025–2026 | Numératie | −1,784 | 0,163 | [−2,104 ; −1,464] |
| 2025–2026 | Littératie financière | −2,605 | 0,466 | [−3,518 ; −1,692] |
| 2025–2026 | Score exploratoire 7 items | −1,555 | 0,144 | [−1,838 ; −1,273] |

Une sensibilité utilisant log(Q9_var) comme variable dépendante conserve le signe négatif dans les six modèles. Les coefficients de numératie sont −0,355 (SE = 0,018) en 2020–2024 et −0,410 (SE = 0,036) en 2025–2026 ; ceux de littératie financière sont −0,598 (SE = 0,041) et −0,643 (SE = 0,091) ; ceux du score exploratoire 7 items sont −0,320 (SE = 0,015) et −0,363 (SE = 0,031). Tous les intervalles HC3 à 95 % excluent zéro.

Cette convergence entre Q9_iqr et log(Q9_var) apporte un soutien externe partiel au lien conceptuel entre connaissances objectives et dispersion anticipative. Elle ne réplique ni la CCA CES exacte, ni l'ERPS CES, ni le second pont interblocs.

### Limites

Le bootstrap utilise 999 rééchantillonnages non paramétriques de répondants et conserve WGT dans chaque rééchantillon. Il ne tient pas compte intégralement du recrutement du panel, de la calibration, de la stratification ou des poids de réplication SCE ; il ne doit donc pas être décrit comme un intervalle de variance fondé sur le plan complexe.

La SCE est américaine ; les scores QNUM ne sont pas les items Background CES ; les questions QNUM sont posées aux nouveaux entrants et l'analyse conserve une seule première observation complète par répondant. Q9_iqr n'est pas la mesure CES d'entropie des anticipations. Les régressions sont associatives et ne contrôlent ici que la médiane d'inflation anticipée. Les résultats ne démontrent ni causalité, ni validité d'un score psychologique général.

Les fichiers sources, empreintes, intervalles bootstrap et résultats complets sont documentés dans le [rapport du run NY Fed SCE du 17 décembre 2026](../docs/NYFED_SCE_EXTERNAL_BRIDGE_RUN_50017870307.md).## 5. Discussion

Les résultats soutiennent une architecture empirique multidimensionnelle et relationnelle plutôt qu'une échelle psychologique générale. Deux ponts statistiques Background–Monthly résistent aux partitions hors échantillon, aux vagues 73/76/81, au retrait d'un pays et au bootstrap répondant. Le premier pont, reliant profils de connaissances et dispersion des anticipations, reçoit en outre un soutien externe partiel dans le SCE américain. Le second pont, qui associe attitudes/confiance/connaissance à des contrastes d'anticipations entre domaines, reste pour l'instant validé uniquement à l'intérieur du panel CES.

La confiance institutionnelle illustre l'importance de ne pas confondre cohérence descriptive et validité psychométrique : l'alpha et la première composante sont élevés, mais la CFA unidimensionnelle présente un RMSEA robuste très élevé et n'est pas acceptée. Les cinq évaluations institutionnelles restent des variables observées distinctes.

La portée des résultats demeure limitée par les R² modestes, les différences de formulations entre CES et SCE, la non-équivalence de Q9_iqr/Q9_var et ERPS, l'absence de validation externe du second pont et l'impossibilité de déduire une causalité. La validation ESS11 de la distinction entre confiance institutionnelle et confiance interpersonnelle reste une extension non exécutée ; elle ne doit pas être présentée comme un résultat acquis.

## 6. Limites, portée et extensions

1. La CFA unidimensionnelle de confiance institutionnelle n'étant pas acceptée, conserver les cinq items séparément ; toute exploration multidimensionnelle future doit être préspécifiée et justifiée théoriquement.
2. Tester la sensibilité des deux ponts CCA à d'autres grilles de pénalisation, aux catégories rares et à l'alignement continu des sous-espaces canoniques.
3. La validation externe ESS Round 11 de la distinction entre confiance institutionnelle et confiance interpersonnelle reste une extension non exécutée ; elle n'est pas nécessaire pour soutenir les résultats empiriques CES présentés ici, mais elle serait nécessaire avant toute prétention à une validité externe de cette structure de confiance.
4. Une source indépendante contenant simultanément connaissances/attitudes et distributions probabilistes serait nécessaire pour tester le second pont et répliquer la CCA complète ; en son absence, le second pont doit rester explicitement une association interne à la CES.
5. Les sensibilités SCE contrôlant Q9_cent50 et utilisant log(Q9_var) ont été exécutées avec succès (workflow 48601282449) et sont intégrées à la section 4.12 ; elles renforcent la réplication conceptuelle du pont A sans constituer une validation de la mesure CES.
6. Étudier l'attrition, la sélection des cas complets, les pondérations et l'inférence tenant compte du plan d'échantillonnage.
7. Ne proposer aucun indice Psychobusiness global tant que la validité convergente, discriminante, l'invariance et l'incertitude des scores ne sont pas documentées.

Les résultats ne permettent pas d'établir des effets causaux. Une identification causale exigerait un dessin de recherche distinct.

## 7. Conclusion

Les données CES fournissent un socle empirique en faveur d'une architecture Psychobusiness multidimensionnelle et relationnelle. Deux ponts statistiques entre réponses Background et anticipations Monthly se reproduisent dans le temps et au bootstrap répondant ; leurs directions restent positives dans les tests leave-one-country-out, mais leur significativité et la prédiction hors pays demeurent partielles et dépendantes de l'issue. Le lien connaissances–incertitude reçoit un soutien externe partiel dans le SCE américain. Ces résultats ne transforment pas les ponts en facteurs psychologiques réflexifs et ne démontrent aucune causalité.

La confiance institutionnelle ne peut pas être résumée par le facteur réflexif unique testé ici : les cinq items restent séparés. La conclusion défendable est donc celle d'un **cadre empirique modulaire de relations entre connaissances, attitudes, perceptions et anticipations économiques**, sans échelle psychologique générale, typologie universelle, indice global ou prétention à l'universalité.


## Données, reproductibilité et éthique

Cette étude utilise les microdonnées de la *Consumer Expectations Survey* de la Banque centrale européenne. Les auteurs remercient la BCE pour l'accès aux données de recherche. Acknowledgement: *This paper uses data from the ECB Consumer Expectations Survey.* Les identifiants individuels et les microdonnées ne sont pas redistribués ; les analyses sont conduites dans le respect des conditions d'utilisation de la CES.

La validation externe utilise les microdonnées publiques du *Survey of Consumer Expectations* de la Federal Reserve Bank of New York. Attribution de la source : **Source: Survey of Consumer Expectations, © 2013–2026 Federal Reserve Bank of New York.** Les résultats et interprétations sont ceux des auteurs et n'engagent pas la Federal Reserve Bank of New York.

Les scripts d'analyse et les rapports agrégés sont versionnés dans le dépôt de recherche. Le dépôt étant actuellement privé, son ouverture ou le dépôt d'une archive reproductible publique constitue une condition préalable à la soumission finale. Les fichiers individuels CES et SCE ne sont pas inclus dans le dépôt ; les sources officielles et leurs conditions d'accès doivent être utilisées pour reproduire les analyses.

## Références

- Abdi, H., Williams, L. J., & Valentin, D. (2013). Multiple factor analysis: Principal component analysis for multitable and multiblock data sets. *Wiley Interdisciplinary Reviews: Computational Statistics*, 5(2), 149–179. https://doi.org/10.1002/wics.1246
- Bańkowska, K., Borlescu, A. M., Charalambakis, E., Dias Da Silva, A., Di Laurea, D., Dossche, M., Georgarakos, D., Honkkila, J., Kennedy, N., Kenny, G., Kolndrekaj, A., Meyer, J., Rusinova, D., Teppa, F., & Törmälehto, V. (2021). *ECB Consumer Expectations Survey: An Overview and First Evaluation*. ECB Occasional Paper Series No. 287. https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op287~ea7eebc23f.en.pdf
- Cronbach, L. J. (1951). Coefficient alpha and the internal structure of tests. *Psychometrika*, 16(3), 297–334. https://doi.org/10.1007/BF02310555
- D'Acunto, F., & Weber, M. (2024). Why Survey-Based Subjective Expectations Are Meaningful and Important. *Annual Review of Economics*, 16, 329–357. https://doi.org/10.1146/annurev-economics-091523-043659
- Dimou, M., Dossche, M., Hütten, T., & Kocharkov, G. (2026). Consumption and saving amid uncertainty: Recent insights from the CES. *ECB Economic Bulletin*, Issue 1/2026. https://www.ecb.europa.eu/press/economic-bulletin/focus/2026/html/ecb.ebbox202601_03~e3719ab7bf.en.html
- European Central Bank. (2024). *Consumer Expectations Survey: Methodological Information on the Survey*. February 2024.
- European Central Bank. (2026a). *ECB Consumer Expectations Survey — Microdata Guide*, version 10 (23 October 2026). https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
- European Central Bank. (2026b). *Consumer Expectations Survey: Data and Methodological Information*. https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- Federal Reserve Bank of New York. (2026). *Survey of Consumer Expectations: Public Microdata and Core Questionnaire*. https://www.newyorkfed.org/microeconomics/sce
- Georgarakos, D., & Kenny, G. (2022). Household spending and fiscal support during the COVID-19 pandemic: Insights from a new consumer survey. *Journal of Monetary Economics*, 129, S1–S14. https://doi.org/10.1016/j.jmoneco.2022.02.007
- Greenacre, M. (2017). *Correspondence Analysis in Practice* (3rd ed.). Chapman & Hall/CRC.
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70. https://www.jstor.org/stable/4615733
- Hotelling, H. (1936). Relations between two sets of variates. *Biometrika*, 28(3–4), 321–377. https://doi.org/10.1093/biomet/28.3-4.321
- Knekta, E., Runyon, C., & Eddy, S. (2019). One size doesn't fit all: Using factor analysis to gather validity evidence when using surveys in your research. *CBE—Life Sciences Education*, 18(1), rm1. https://doi.org/10.1187/cbe.18-04-0064
- Krüger, F., & Pavlova, L. (2024). Quantifying subjective uncertainty in survey expectations. *International Journal of Forecasting*, 40(2), 796–810. https://doi.org/10.1016/j.ijforecast.2023.06.001
- Kuder, G. F., & Richardson, M. W. (1937). The theory of the estimation of test reliability. *Psychometrika*, 2(3), 151–160. https://doi.org/10.1007/BF02288391
- Le Roux, B., & Rouanet, H. (2010). *Multiple Correspondence Analysis*. SAGE Publications. https://doi.org/10.4135/9781412993906
- Putnick, D. L., & Bornstein, M. H. (2016). Measurement invariance conventions and reporting: The state of the art and future directions for psychological research. *Developmental Review*, 41, 71–90. https://doi.org/10.1016/j.dr.2016.06.004
- Stefana, A., Damiani, S., Granziol, U., Provenzani, U., Solmi, M., Youngstrom, E. A., & Fusar-Poli, P. (2024). Psychological, psychiatric, and behavioral sciences measurement scales: Best practice guidelines for their development and validation. *Frontiers in Psychology*, 15, 1494261. https://doi.org/10.3389/fpsyg.2024.1494261
- Tenenhaus, A., & Tenenhaus, M. (2011). Regularized generalized canonical correlation analysis. *Psychometrika*, 76, 257–284. https://doi.org/10.1007/s11336-011-9206-8
- Tenenhaus, M., Tenenhaus, A., & Groenen, P. J. F. (2017). Regularized generalized canonical correlation analysis: A framework for sequential multiblock component methods. *Psychometrika*, 82(3), 737–777. https://doi.org/10.1007/s11336-017-9573-x
- Wu, H., & Estabrook, R. (2016). Identification of confirmatory factor analysis models of different levels of invariance for ordered categorical outcomes. *Psychometrika*, 81(4), 1014–1045. https://doi.org/10.1007/s11336-016-9506-0
- Zhao, Y. (2022). Uncertainty and disagreement of inflation expectations: Evidence from household-level qualitative survey responses. *Journal of Forecasting*, 41(4), 810–828. https://doi.org/10.1002/for.2834
