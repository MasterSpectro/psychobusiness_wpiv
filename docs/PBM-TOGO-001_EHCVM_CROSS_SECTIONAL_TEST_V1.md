# PBM-TOGO-001 — Test transversal EHCVM de l'apport des perceptions subjectives au-delà des fondamentaux économiques

**Version :** 0.1 — pré-enregistrement de faisabilité  
**Date :** 17 décembre 2026  
**Statut :** protocole candidat fondé sur les dictionnaires publics ; aucune microdonnée téléchargée ou analysée dans cette étape.  
**Source :** EHCVM Togo 2021/22, catalogue public TGO_2021_EHCVM-2_v02_M.

## 1. Question scientifique

Les évaluations subjectives du niveau de vie, de la pauvreté et de la position relative du ménage contiennent-elles une information prédictive supplémentaire sur le niveau de bien-être économique mesuré par l'indicateur EHCVM, au-delà des caractéristiques démographiques, professionnelles, patrimoniales et contextuelles observables ?

Ce test constitue une première mise à l'épreuve limitée de Psychobusiness. Il n'évalue ni une causalité psychologique ni une prévision future. Il examine si des mesures subjectives ajoutent une information hors échantillon dans une coupe transversale nationale.

## 2. Structure de données et population

Le catalogue EHCVM 2021/22 décrit une enquête nationale représentative d'environ 6 100 ménages, avec unités ménage, individu et communauté. Le fichier de couverture et plusieurs fichiers agrégés affichent 6 462 ménages. Le terrain a été réalisé en deux passages saisonniers : octobre 2021–janvier 2022 et avril–juillet 2022. Chaque passage couvre une moitié distincte de l'échantillon. Les passages saisonniers ne sont donc pas deux observations répétées des mêmes ménages.

Le module de pauvreté subjective `s20a_me_tgo2021` comprend 6 462 observations et 17 variables. Le fichier `ehcvm_welfare_tgo2021` comprend 6 462 observations et 45 variables. La correspondance des unités et les clés de fusion seront vérifiées avant toute estimation.

Le répondant du module subjectif est identifié par `s20q00`, qui indique la personne sélectionnée aléatoirement pour cette section. Il ne faut pas assimiler automatiquement ce répondant au chef de ménage.

## 3. Variables candidates documentées

### 3.1. Cible objective candidate

`pcexp` — « indicateur de bien-être » dans `ehcvm_welfare_tgo2021`. Le dictionnaire public le décrit comme une variable continue. Sa définition technique, son unité, ses déflateurs et son mode exact de construction doivent être vérifiés dans la documentation de bien-être avant de figer la cible.

Variables de construction et d'audit à ne pas injecter automatiquement comme prédicteurs : `dali` (consommation annuelle alimentaire), `dnal` (consommation annuelle non alimentaire), `dtot` (consommation annuelle totale du ménage), `zref` (seuil national de pauvreté), `def_spa`, `def_temp`, `monthly_cpi` et autres déflateurs. Si `pcexp` est construit à partir de ces agrégats, leur inclusion dans B1 serait une fuite mécanique ou une tautologie.

### 3.2. Variables subjectives

Le dictionnaire public de `s20a_me_tgo2021` confirme :
- `s20aq01` : perception du pays comme pays pauvre ;
- `s20aq02` : niveau de vie compte tenu du revenu du ménage ;
- `s20aq03` : niveau de vie comparé aux voisins de la localité ;
- `s20aq04` : niveau de vie comparé aux habitants de la capitale ;
- `s20aq05` : rang sur une échelle de bien-être ;
- `s20aq06` : montant minimum mensuel nécessaire à un niveau de vie décent.

Ces items représentent des dimensions distinctes : perception macro de pauvreté, évaluation de son niveau de vie, comparaison sociale et seuil monétaire subjectif. Ils ne seront pas additionnés dans un indice global sans examen de la structure dimensionnelle, de la cohérence conceptuelle et de la validité.

### 3.3. Références économiques et démographiques

Le dictionnaire public identifie notamment :
- caractéristiques du chef de ménage : `hgender`, `hage`, `heduc`, `hdiploma`, `hactiv7j`, `hactiv12m`, `hbranch`, `hsectins`, `hcsp` ;
- taille et composition : `hhsize`, `eqadu1`, `eqadu2` ;
- contexte : `region`, `milieu`, `zae`, `vague`, `month` ;
- actifs et logement : variables du fichier `ehcvm_menage_tgo2021` à sélectionner après inspection des modalités ;
- chocs : `sh_id_demo`, `sh_co_natu`, `sh_co_eco`, `sh_id_eco`, `sh_co_vio` et autres catégories documentées ;
- emploi individuel, salaire et compte bancaire : `activ7j`, `activ12m`, `salaire`, `bank`, après agrégation cohérente au niveau du ménage.

La sélection définitive des variables B1 dépendra de l'audit de disponibilité, des périodes de référence, des valeurs manquantes et de l'absence de recouvrement mécanique avec la construction de `pcexp`.

## 4. Modèles concurrents

Tous les modèles doivent être évalués sur les mêmes ménages, avec les mêmes partitions, les mêmes poids d'évaluation et la même cible.

- **B0 — démographie et contexte :** composition du ménage, âge/genre/éducation du chef, région, milieu, zone agroécologique, saison.
- **B1 — fondamentaux économiques :** B0 plus emploi, salaire/revenus admissibles, actifs/logement et chocs économiques ou naturels, sans inclure les composantes directes de la cible.
- **P1 — apport subjectif individuel :** B1 + `s20aq01` et `s20aq02`.
- **P2 — comparaison sociale et bien-être perçu :** P1 + `s20aq03`, `s20aq04`, `s20aq05` et `s20aq06`.
- **P3 — extensions :** interactions et non-linéarités préspécifiées, uniquement après validation de P1/P2 et réglage imbriqué dans les données d'entraînement.

Une comparaison supplémentaire peut isoler chaque item subjectif afin de déterminer si un éventuel gain provient d'une seule mesure. Les résultats ne doivent pas dépendre du choix opportuniste d'un seul algorithme.

## 5. Validation hors échantillon

La validation doit respecter le plan de sondage et la dépendance géographique. La partition primaire doit retenir des grappes/PSU entières dans les plis de test, et non répartir aléatoirement des ménages d'une même grappe entre entraînement et test. Les poids d'enquête sont utilisés pour les métriques de population ; leur rôle dans l'ajustement des modèles sera fixé après inspection de la documentation et comparé à une estimation non pondérée en sensibilité.

Mesures candidates :
- MAE et RMSE sur `log(pcexp)`, si la définition et la distribution confirment une transformation logarithmique appropriée ;
- MAE et RMSE sur l'échelle originale comme analyse de sensibilité ;
- calibration et erreurs par sous-groupes région/milieu, avec effectifs effectifs publiables.

Les intervalles de différence entre B1 et P1/P2 doivent tenir compte du regroupement par grappe, par exemple par bootstrap de grappes. Les hyperparamètres et transformations sont estimés exclusivement dans les données d'entraînement. Un score en échantillon ne constitue pas un résultat prédictif.

## 6. Hypothèses et règles de décision

- **H1 — apport subjectif :** P1 améliore la prédiction hors échantillon de `pcexp` par rapport à B1.
- **H2 — apport de comparaison sociale :** P2 améliore la prédiction par rapport à P1.
- **H3 — robustesse :** les gains éventuels persistent raisonnablement aux pondérations, transformations, exclusions et familles de modèles préspécifiées.

Les gains seront quantifiés par différences appariées de MAE/RMSE et par score de compétence relativement à B1. Le seuil d'importance pratique doit être défini avant d'examiner les résultats. Les intervalles d'incertitude, effectifs bruts et effectifs effectifs seront rapportés.

Issues possibles : contribution soutenue, contribution faible, absence de contribution, ou résultat indéterminé. Une amélioration prédictive ne démontre pas que la perception cause le niveau de bien-être. Une absence de gain réfute uniquement les propositions testées avec ces mesures, cette cible et cette population.

## 7. Contrôles bloquants avant analyse

1. Télécharger la version autorisée des fichiers EHCVM et enregistrer le numéro de version, la date de téléchargement et les conditions d'accès.
2. Vérifier l'unicité des identifiants dans `s20a_me_tgo2021` et `ehcvm_welfare_tgo2021`, puis la fusion par clés officielles (`grappe`, `menage`, `vague` ou `hhid` selon documentation).
3. Vérifier le nombre de ménages appariés, les doublons, les réponses manquantes et les filtres du module subjectif.
4. Lire le manuel technique de construction du bien-être et confirmer l'interprétation de `pcexp`, les unités, la base des prix et les déflateurs.
5. Vérifier le rôle du poids `poids`, la variable `panel`, les strates et les grappes ; ne pas traiter `panel` comme un poids longitudinal sans documentation.
6. Inspecter les valeurs manquantes et modalités de chaque item subjectif, notamment le répondant sélectionné `s20q00`.
7. Construire B1 sans variables utilisées dans la construction de `pcexp`.
8. Figer les plis par grappe, les transformations, les métriques et le seuil d'importance pratique avant les résultats.
9. Respecter les conditions de confidentialité, citation et non-réidentification. Ne pas publier les microdonnées ni des cellules permettant une identification.

## 8. Portée exacte des conclusions

Cette étude est transversale. Elle peut tester une association conditionnelle et une contribution prédictive hors échantillon au niveau des ménages. Elle ne peut pas établir :
- une évolution individuelle future ;
- un effet causal des perceptions sur le revenu ou la consommation ;
- une prévision à 12, 24, 36 ou 60 mois ;
- une loi psychologique universelle ;
- une validation complète du cadre Psychobusiness.

Le test sera considéré comme une première étude empirique locale, non comme la preuve finale de la discipline.

## 9. Sources de documentation

- World Bank Microdata Library / INSEED. [EHCVM Togo 2021–2022 — catalogue](https://microdata.worldbank.org/catalog/6279).
- [Dictionnaire du module de pauvreté subjective s20a](https://microdata.worldbank.org/catalog/6279/data-dictionary/F38).
- [Dictionnaire du fichier de couverture et des identifiants de liaison](https://microdata.worldbank.org/catalog/6279/data-dictionary/F1).
- [Dictionnaire du fichier de pondérations](https://microdata.worldbank.org/catalog/6279/data-dictionary/F55).
- [Dictionnaire du fichier individuel](https://microdata.worldbank.org/catalog/6279/data-dictionary/F52).
- [Dictionnaire du fichier de bien-être](https://microdata.worldbank.org/catalog/6279/data-dictionary/F57).
- World Bank Microdata Library / INSEED. [EHCVM Togo 2018–2019 — catalogue](https://microdata.worldbank.org/catalog/4298).


## 10. Amendement méthodologique — unité d'analyse, contenu des construits et validation

**Statut :** amendement pré-analytique du 17 décembre 2026. Il précise les conditions de validité sans lever les blocages documentaires ni autoriser l'analyse des microdonnées.

### 10.1. Unité d'analyse et répondant sélectionné

La cible candidate `pcexp` est un indicateur de bien-être au niveau du ménage, tandis que les réponses du module subjectif sont fournies par la personne sélectionnée pour la section, repérée par `s20q00`. Le répondant ne doit pas être assimilé au chef de ménage ni à un répondant collectif représentant automatiquement tous les adultes.

Avant fusion :
1. établir, à partir des questionnaires et dictionnaires, si `s20q00` est un numéro individuel de roster et comment il se relie à la clé individuelle officielle ;
2. vérifier que chaque ménage possède au plus une réponse valide pour le module, que la sélection aléatoire a été respectée et que les ménages sans répondant admissible sont décrits ;
3. vérifier les clés ménage entre module subjectif et fichier welfare, sans jointure sur une clé seulement supposée ;
4. conserver séparément les caractéristiques du chef de ménage et celles du répondant sélectionné ; inclure les caractéristiques du répondant comme contrôles de composition lorsque leur disponibilité est confirmée.

L'estimand primaire est la prédiction de l'indicateur de bien-être du ménage à partir des réponses du répondant sélectionné dans ce ménage. Le poids ménage officiel est le candidat pour les métriques de population de ménages. Ne pas multiplier ou ajuster ce poids par la taille du ménage sans changer explicitement l'estimand vers une population d'individus et documenter la probabilité de sélection du répondant. Les poids d'ajustement des modèles et les poids d'évaluation doivent être distingués.

### 10.2. Séparation des construits subjectifs

Les six questions ne forment pas une seule échelle psychologique. La hiérarchie confirmatoire proposée est désormais :

- **S1 — auto-évaluation économique du ménage :** `s20aq02`. C'est le test primaire, mais son contenu (« niveau de vie compte tenu du revenu ») peut recouvrir conceptuellement la mesure objective de consommation. Un gain prédictif sera interprété comme information déclarative complémentaire, pas comme preuve d'un mécanisme psychologique.
- **S2 — comparaison sociale :** `s20aq03` et `s20aq04`, testés d'abord séparément puis conjointement. Leur référence sociale différente doit être préservée.
- **S3 — position subjective de bien-être :** `s20aq05`, analysée comme item ordinal selon les modalités exactes du questionnaire.
- **S4 — seuil monétaire jugé nécessaire :** `s20aq06`, analysé séparément avec unité, période, valeurs extrêmes et cohérence monétaire vérifiées ; aucune winsorisation globale ne sera décidée après lecture des résultats.
- **S0 — perception de la pauvreté du pays :** `s20aq01`, dimension macro-subjective distincte ; secondaire exploratoire, pas composante de l'échelle de perception du ménage.

Le modèle de référence B1 est comparé à B1+S1 ; ensuite seulement, les ajouts S2, S3 et S4 sont évalués dans un ordre préspécifié. S0 est ajouté séparément comme extension. Le regroupement en facteur latent ou score composite est interdit dans l'analyse primaire ; une éventuelle analyse psychométrique est un chantier distinct et devra tester structure dimensionnelle, invariance et fiabilité avant tout score.

### 10.3. Contrôle du recouvrement avec la cible

La relation entre `s20aq02` et `pcexp` peut refléter une proximité de contenu, une information sur les ressources, une erreur de mesure ou une combinaison de ces mécanismes. Trois analyses sont à distinguer :
1. **validité convergente descriptive :** association de l'item avec `pcexp`, sans interprétation causale ;
2. **validité prédictive incrémentale :** gain hors échantillon par rapport à B1 sur ménages et partitions identiques ;
3. **robustesse de contenu :** comparer les résultats avec une cible alternative admissible seulement si une définition officielle indépendante et non tautologique est disponible.

Les variables qui entrent dans la construction de `pcexp` (`dali`, `dnal`, `dtot`, déflateurs, seuils et dérivés) restent exclues des prédicteurs primaires. Les variables de taille et d'équivalence adulte ne sont retenues que si leur rôle n'introduit pas de dépendance mécanique avec la formule officielle de la cible.

### 10.4. Validation par grappes : prérequis du plan de sondage

La validation par grappes doit être stratifiée selon les strates officielles et grouper toutes les observations d'une même PSU dans le même pli. Or, le champ officiel de strate et les spécifications de variance ne sont pas encore authentifiés dans les documents consultés. Par conséquent :
- ne pas inférer les strates de `region × milieu`, de `vague` ou d'une variable du fichier de prix ;
- ne pas lancer la validation confirmatoire par grappes tant que PSU, strates, poids et unité de chaque fichier ne sont pas réconciliés ;
- une validation groupée non stratifiée peut être utilisée uniquement comme diagnostic exploratoire clairement étiqueté, si le nombre de grappes et les déséquilibres le permettent ;
- les intervalles de différences appariées doivent utiliser un rééchantillonnage de PSU respectant les strates et le plan réellement documentés. Si ce plan ne peut être reproduit, rapporter la limite et ne pas présenter les intervalles naïfs comme design-based.

Toutes les opérations de sélection de variables, imputation, encodage, normalisation, transformation, réduction de dimension et réglage sont apprises à l'intérieur des plis d'entraînement. Les modèles concurrents partagent exactement les mêmes ménages de test et le même traitement des données manquantes.

### 10.5. Portée prédictive et terminologie

Même si le test réussit, il s'agit d'une **généralisation prédictive transversale entre ménages d'une même enquête**, pas d'une prévision temporelle. Les expressions « prévoir à 1–3 ans », « anticiper l'évolution future » ou « prédire la trajectoire d'un ménage » sont interdites pour ce test. Il ne mesure pas non plus un effet causal de la perception sur la consommation.

Les conclusions doivent préciser la population, le millésime, la cible, les items, le schéma de validation, les pondérations, les limites de mesure et l'incertitude. Un résultat nul ou négatif est un résultat scientifique à conserver.

### 10.6. Critères de gel du pré-enregistrement

Le protocole ne peut être gelé qu'après :
1. accès autorisé aux fichiers et documentation technique complète ;
2. confirmation de la formule, de l'unité et de l'échelle de `pcexp` ;
3. confirmation de l'unité et de la clé de `s20q00` ;
4. audit de jointure et du répondant sélectionné ;
5. authentification des PSU, strates, poids et règles de variance ;
6. définition des variables B1, des règles de données manquantes et de la métrique primaire ;
7. définition d'un seuil d'importance pratique fondé sur une justification externe ou une analyse de décision, et non choisi après observation des gains.

**Décision actuelle :** PBM-TOGO-001 demeure un protocole de faisabilité. Aucun résultat empirique, aucune preuve de gain prédictif et aucune validation de Psychobusiness ne sont revendiqués.


## 11. Vérification complémentaire des métadonnées officielles — 17 décembre 2026

Une inspection directe de la Version 02 du DDI Banque mondiale a confirmé les points suivants :

- Le fichier `s20a_me_tgo2021` comporte 6 462 lignes et 17 variables ; ses identifiants de ménage sont `grappe`, `menage` et `vague`.
- `s20q00` est documenté comme la réponse à « Qui est le répondant de cette section choisi(e) de façon aléatoire ? ». Le DDI expose une variable numérique continue avec un minimum de 1 et un maximum de 16, mais ne publie pas les libellés de correspondance. Il est donc plausible qu'il s'agisse d'un numéro de personne dans le roster, mais cela n'est pas encore confirmé. Il faut comparer le questionnaire, les modalités et les identifiants du fichier individuel ; aucune jointure par `s20q00` ne sera codée avant cette vérification.
- Le plan de sondage publié décrit deux degrés : 540 zones de dénombrement sélectionnées, puis 12 ménages par zone. Les 6 462 ménages ont été répartis en deux groupes saisonniers : 3 236 en vague 1 et 3 226 en vague 2. La documentation consultée ne suffit pas à identifier le champ exact des strates analytiques ni les détails de variance ; le statut des strates reste donc bloquant pour l'inférence design-based.
- Le fichier welfare `ehcvm_welfare_tgo2021` contient 6 462 lignes, `hhweight` (pondération ménage), `grappe`, `menage`, `vague`, `month`, `zae`, `region`, `milieu`, `pcexp`, les agrégats de consommation et plusieurs déflateurs. La correspondance des clés doit être vérifiée sur les données autorisées, pas seulement déduite du nombre identique de lignes.

### 11.1. Formule historique et précaution de millésime

Le rapport technique INSEED de 2018/19 décrit l'indicateur de bien-être comme :

\[
pcexp_k = \frac{dtot_k}{hhsize_k \times def\_temp_i \times def\_spa_j}
\]

où `dtot` est la consommation annuelle totale du ménage, `hhsize` la taille du ménage, et les déflateurs temporel et spatial sont indexés par période d'enquête et zone agroécologique × milieu. Cette formule est une référence méthodologique historique pour comprendre la construction de l'indicateur. Elle ne doit pas être attribuée automatiquement au fichier 2021/22 : le DDI Version 02 expose plusieurs variantes de déflateurs, notamment `def_temp_prix2021m10`, `def_temp_cpi` et `def_temp_adj`. La formule effectivement appliquée à `pcexp` en 2021/22 doit être reproduite ou confirmée par la documentation technique de cette édition.

### 11.2. Sources officielles examinées

- DDI Version 02, module de pauvreté subjective : https://microdata.worldbank.org/catalog/6279/data-dictionary/F38
- DDI Version 02, fichier de couverture et identifiants : https://microdata.worldbank.org/catalog/6279/data-dictionary/F1
- DDI Version 02, fichier welfare : https://microdata.worldbank.org/catalog/6279/data-dictionary/F57
- Description de l'étude et du plan de sondage : https://microdata.worldbank.org/catalog/6279/study-description
- Rapport technique INSEED 2018/19, construction de l'indicateur de bien-être : https://phmecv.uemoa.int/index.php/publications?download=9%3Arapports-techniques-du-togo#page=9

**Conséquence :** les métadonnées réduisent l'incertitude sur la structure des fichiers et le plan en grappes, mais elles ne lèvent ni le verrou d'accès aux microdonnées, ni l'incertitude sur le codage du répondant, les strates de variance et la formule exacte de `pcexp` en 2021/22.
