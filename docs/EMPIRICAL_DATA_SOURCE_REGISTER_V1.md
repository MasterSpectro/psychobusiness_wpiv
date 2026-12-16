# Registre des sources de données empiriques — Psychobusiness V1

**Date de vérification documentaire :** 16 décembre 2026  
**Statut :** registre documentaire préliminaire ; aucune microdonnée n'a été téléchargée, intégrée ou analysée dans cette branche.

## 1. Règle de qualification

Une source ne devient pas une validation empirique du Psychobusiness du seul fait qu'elle contient des variables économiques et des attitudes. Chaque usage doit préciser l'unité d'observation, la structure temporelle, la population, le plan d'échantillonnage, les variables effectivement disponibles, l'estimand et le niveau de généralisation admissible.

Les catégories suivantes sont obligatoires :

- **Panel individuel/ménage :** les mêmes unités sont réinterrogées ; une analyse dynamique au niveau de ces unités peut être envisagée si les identifiants et calendriers sont vérifiés.
- **Répétitions transversales :** les échantillons changent entre vagues ; on peut étudier l'évolution de distributions ou de relations agrégées, pas les trajectoires individuelles.
- **Coupe transversale :** une seule observation par unité dans une vague ; association et prédiction intra-échantillon/externe admissible selon le protocole, mais pas dynamique individuelle.
- **Agrégats pays/période :** l'unité est le pays ou le groupe ; ne pas inférer des relations individuelles (erreur écologique).

Aucune source ne doit être qualifiée de « prédictive » sans cible mesurée après les prédicteurs, protocole hors échantillon et comparateur crédible. Aucune association transversale ne doit être présentée comme causale.

## 2. Registre des sources

### D01 — Afrobarometer Round 10, Togo

- **Éditeur :** Afrobarometer / Centre de Recherche et de Sondage d'Opinions (CROP).
- **Structure :** coupe transversale nationale, 1 200 répondants adultes ; collecte documentée du 14 au 30 novembre 2024.
- **Contenu pertinent :** perceptions économiques, pauvreté vécue, confiance institutionnelle, attitudes sociales et politiques, variables contextuelles de zone de dénombrement.
- **Plan documenté :** échantillon probabiliste national, stratifié, en grappes, multi-étagé ; stratification déclarée par région et milieu urbain-rural ; PSU tirées avec probabilité proportionnelle à la taille ; huit ménages par PSU.
- **Pondération :** le codebook décrit les poids nationaux `withinwt_ea` et `withinwt_hh`, avec des définitions différentes.
- **Limite temporelle :** une seule vague Togo R10 ; ne constitue pas un panel individuel et ne permet pas à elle seule une validation de prévision individuelle dans le temps.
- **État des métadonnées de sondage :** la documentation publique décrit le plan et les strates conceptuelles. Dans le codebook publié examiné, aucune variable explicitement nommée comme identifiant PSU/EA ou code de strate n'a été repérée dans la liste des variables répondant. Cela ne prouve pas que ces champs sont absents du fichier de microdonnées ; leur présence, leur définition et leur autorisation d'usage doivent être vérifiées dans le fichier officiel ou auprès d'Afrobarometer.
- **Usage admissible à ce stade :** pilote exploratoire transversal, analyse de mesure et d'association, avec recodage conforme au codebook. Toute estimation tenant compte du plan complexe reste bloquée jusqu'à authentification des variables PSU/strates, poids utilisables et méthode de variance.
- **Interdictions :** ne pas fabriquer des PSU à partir de `RESPNo`, de préfectures, communes, villages, points de départ ou d'une géographie approximative ; ne pas traiter `LOCATION.LEVEL.1` ou `LOCATION.LEVEL.2` comme des identifiants de grappe ; ne pas reconstruire une strate sans confirmation officielle.
- **Documentation officielle :**
  - Codebook Togo R10 : https://www.afrobarometer.org/survey-resource/togo-round-10-codebook-2024/
  - Questionnaire Togo R10 : https://www.afrobarometer.org/survey-resource/togo-round-10-questionnaire-2025/
  - Ressources et fichiers de données : https://www.afrobarometer.org/surveys-and-methods/survey-resources/
  - Guide d'échantillonnage : https://www.afrobarometer.org/surveys-and-methods/sampling/

### D02 — World Values Survey (WVS), fichier temporel 1981–2022

- **Éditeur :** World Values Survey Association / JDS.
- **Structure :** séries de vagues répétées transversales ; les répondants des vagues successives ne sont pas les mêmes individus.
- **Contenu pertinent :** valeurs, confiance, perceptions sociales, bien-être subjectif et attitudes comparables entre pays et vagues selon les variables harmonisées.
- **Usage admissible :** réplication transversale multi-pays et comparaison de distributions ou relations agrégées entre vagues, sous réserve d'harmonisation des questions, populations et pondérations.
- **Limite :** ne pas utiliser le fichier temporel comme panel individuel ni prétendre suivre l'évolution psychologique des mêmes personnes.
- **Accès :** inscription gratuite et acceptation de la licence de non-redistribution indiquées par l'archive ; ne pas déposer les microdonnées dans Git.
- **Documentation officielle :**
  - Série temporelle et avertissement explicite sur l'absence de panel individuel : https://www.worldvaluessurvey.org/AJDocumentationSmpl.jsp?CndWAVE=-1&INID=&SAID=-1
  - Documentation et fichiers par vague : https://www.worldvaluessurvey.org/WVSContents.jsp?CMSID=Documentation

### D03 — LSMS-ISA, enquêtes ménages longitudinales en Afrique subsaharienne

- **Éditeur :** Banque mondiale, en partenariat avec les instituts nationaux de statistique.
- **Structure :** plusieurs vagues de panels ménages dans les pays partenaires ; les calendriers et le suivi doivent être vérifiés pays par pays et vague par vague.
- **Pays partenaires documentés :** Burkina Faso, Éthiopie, Malawi, Mali, Niger, Nigeria, Tanzanie et Ouganda.
- **Contenu pertinent :** démographie, consommation, revenus, agriculture, emploi, éducation et caractéristiques des ménages ; forte pertinence pour des résultats économiques réels.
- **Usage admissible :** validation de trajectoires ménages et de prévisions économiques uniquement après audit des identifiants de panel, attrition, dates, variables et plans d'échantillonnage.
- **Limite conceptuelle :** la présence d'un panel économique ne garantit pas la présence de mesures psychologiques, croyances ou attentes subjectives comparables. Les questionnaires doivent être audités avant toute spécification Psychobusiness.
- **Limite géographique :** le Togo ne figure pas dans la liste des huit pays partenaires LSMS-ISA présentée par la source consultée.
- **Documentation officielle :** https://www.worldbank.org/en/programs/lsms/initiatives/lsms-ISA

### D04 — Global Findex Database 2025

- **Éditeur :** Banque mondiale.
- **Structure :** indicateurs agrégés par pays, région et sous-groupes ; millésimes indiqués : 2011, 2014, 2017, 2021 et 2024.
- **Contenu pertinent :** près de 300 indicateurs relatifs à l'accès aux comptes, paiements, épargne, crédit, usage numérique et résilience financière.
- **Usage admissible :** contexte macro-comparatif, triangulation et validation externe d'indicateurs agrégés.
- **Limite :** les tableaux pays agrégés ne permettent pas d'estimer une relation individuelle entre croyances psychologiques et comportements financiers ; risque écologique élevé si l'unité d'analyse est mal spécifiée.
- **Documentation officielle :** https://www.worldbank.org/en/publication/globalfindex/download-data

### D05 — LSMS High-Frequency Phone Surveys (LSMS-HFPS)

- **Éditeur :** Banque mondiale / LSMS avec les instituts nationaux partenaires.
- **Structure :** enquêtes téléphoniques répétées de 2020 à 2024 ; 230 000 entretiens et 120 vagues de collecte annoncés sur six pays.
- **Pays cités :** Burkina Faso, Éthiopie, Malawi, Nigeria, Tanzanie et Ouganda.
- **Usage potentiel :** analyse de trajectoires ménages à haute fréquence si l'identifiant de suivi, les dates, l'attrition et les variables harmonisées sont confirmés.
- **Limite :** le fait que des ménages soient suivis ne garantit ni la mesure des croyances subjectives requises ni une couverture du Togo. Les questionnaires et plans de suivi doivent être audités avant sélection.
- **Documentation officielle :** https://www.worldbank.org/en/programs/lsms/HFPS

## 3. Hiérarchie opérationnelle

| Priorité | Source | Rôle admissible | Statut |
|---|---|---|---|
| 1 | Afrobarometer Togo R10 | Pilote transversal de mesure et d'association | Exploratoire ; plan documenté, PSU/strates codés à confirmer |
| 2 | LSMS-ISA / LSMS-HFPS | Validation économique longitudinale ménages | À sélectionner après audit des questionnaires et identifiants |
| 3 | WVS | Réplication de construits et comparaisons transversales multi-pays | Répétitions transversales, pas panel individuel |
| 4 | Global Findex | Triangulation financière agrégée | Agrégats, pas micro-validation individuelle |

Cette hiérarchie n'est pas un classement de qualité universelle ; elle correspond aux besoins de validation du programme Psychobusiness.

## 4. Porte d'entrée obligatoire avant toute analyse empirique

Pour chaque source et chaque étude, créer une fiche de qualification contenant :

1. URL officielle, date de consultation, version, licence et citation ;
2. unité d'analyse et population cible ;
3. dictionnaire des variables et libellés originaux ;
4. calendrier, fréquence et distinction panel / répétitions transversales ;
5. identifiants longitudinaux ou grappes réellement présents et autorisés ;
6. strates, PSU, poids, poids de réplication et méthode de variance ;
7. données manquantes, codes spéciaux, attrition et substitutions ;
8. prédicteurs, cible, horizon, estimand et comparateurs ;
9. protocole de validation hors échantillon et critères d'arrêt ;
10. contraintes de confidentialité et interdiction de verser les microdonnées dans Git.

**Règle d'arrêt :** si l'unité, la chronologie, les identifiants ou le plan d'échantillonnage requis ne peuvent pas être vérifiés, l'étude est reclassée en exploratoire ou suspendue. Aucun proxy géographique ou identifiant synthétique ne peut combler cette lacune.

## 5. État du registre

Ce document est un registre documentaire fondé sur les pages et documents officiels cités. Il ne signifie pas que les fichiers de microdonnées ont été téléchargés, que leurs variables ont été contrôlées ou que les analyses ont été réalisées. Les prochaines étapes sont l'audit des questionnaires LSMS retenus, l'extraction autorisée des métadonnées Afrobarometer et la préspécification d'une étude par source.
