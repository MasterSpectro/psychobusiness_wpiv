# PBM-TOGO-001 — Test transversal EHCVM de l'apport des perceptions subjectives au-delà des fondamentaux économiques

**Version :** 0.1 — pré-enregistrement de faisabilité  
**Date :** 17 décembre 2026  
**Statut :** protocole candidat fondé sur les dictionnaires publics ; aucune microdonnée téléchargée ou analysée dans cette étape.  
**Source :** EHCVM Togo 2021/22, catalogue public TGO_2021_EHCVM-2_v02_M.

## 1. Question scientifique

Les évaluations subjectives du niveau de vie, de la pauvreté et de la position relative du ménage contiennent-elles une information prédictive supplémentaire sur le niveau de bien-être économique mesuré par l'indicateur EHCVM, au-delà des caractéristiques démographiques, professionnelles, patrimoniales et contextuelles observables ?

Ce test constitue une première mise à l'épreuve limitée de Psychobusiness. Il n'évalue ni une causalité psychologique ni une prévision future. Il examine si des mesures subjectives ajoutent une information hors échantillon dans une coupe transversale nationale.

## 1A. Place de ce test dans la stratégie générale de Psychobusiness

Le volet togolais n'a pas été écarté : son avancement empirique est temporairement limité par l'accès incomplet aux microdonnées autorisées et à certains éléments techniques indispensables (plan de sondage, modalités exactes, clés de liaison et documentation de construction des variables). Le présent protocole conserve donc le Togo comme terrain prioritaire, sans prétendre que les informations actuellement accessibles suffisent déjà à une estimation valide.

Cette étude EHCVM est un **pilote transversal de faisabilité et de valeur informationnelle**, non une prévision temporelle. Les deux passages saisonniers de l'EHCVM 2021/22 couvrent des sous-échantillons distincts ; ils ne constituent pas un panel des mêmes ménages. Une éventuelle amélioration de prédiction hors échantillon au sein de cette coupe ne permettrait donc pas, à elle seule, de prévoir l'évolution future du Togo.

Dans la trajectoire globale, les données européennes BCS et ECB CES offrent des terrains de référence pour établir et éprouver les composantes agrégées et individuelles de Psychobusiness. Lorsque les conditions d'accès et de documentation togolaises seront réunies, les construits et méthodes retenus seront transférés et adaptés localement, puis évalués sur des données togolaises appropriées. Les coefficients européens ne seront pas appliqués directement au Togo sans test de comparabilité, recalibration et validation temporelle locale.

**Rôle de PBM-TOGO-001 :** préserver une première hypothèse empirique togolaise testable et préparer les exigences de données pour la future phase de transfert. Ce protocole ne constitue ni une validation nationale de Psychobusiness, ni une prévision du Togo, ni une preuve de causalité.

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


---

## 10. Amendement V0.2 — séparation stricte des estimands

**Date :** 17 décembre 2026  
**Nature :** amendement méthodologique ; ne constitue pas une analyse de données.

La version initiale employait parfois l'expression « apport explicatif » pour désigner un gain de prédiction. Cette formulation est désormais corrigée. PBM-TOGO-001 comporte trois axes de résultats qui seront rapportés séparément.

### 10.1. Axe A — explication statistique conditionnelle

Objet : décrire les associations entre items subjectifs et bien-être conditionnellement aux fondamentaux observés. Les estimands comprennent les coefficients/contrastes ou effets marginaux, leurs intervalles, la forme fonctionnelle et la stabilité aux spécifications admissibles.

Cet axe ne permet pas à lui seul de conclure qu'une perception produit un changement de consommation ou de pauvreté. Les variables sont observées dans une coupe transversale ; la simultanéité, la causalité inverse et les facteurs non observés restent des explications concurrentes.

### 10.2. Axe B — contribution prédictive hors échantillon

Objet : mesurer la différence de performance entre B1 et les modèles augmentés P1/P2 sur les mêmes unités tenues à l'écart.

Le résultat primaire est la différence appariée de MAE (et RMSE secondaire) pondérée par le poids ménage validé. La partition principale est groupée par PSU authentifiée. L'intervalle de la différence doit respecter la dépendance intra-grappe. La calibration et la stabilité par domaines sont rapportées.

Un résultat positif soutient uniquement l'utilité prédictive incrémentale dans la population, la cible, l'horizon et le protocole testés. Il ne prouve ni une explication psychologique ni une causalité.

### 10.3. Axe C — interprétation psychologique / mécanismes

Objet : examiner si les items représentent des dimensions psychologiques distinctes et si les relations observées sont compatibles avec des mécanismes théoriques réfutables. Il faut une validité de contenu, des modalités vérifiées, une structure de mesure défendable, des prédictions discriminantes et, pour une interprétation causale, une stratégie d'identification appropriée.

Les items de pauvreté subjective ne sont pas présumés former un facteur réflexif unique. L'item de montant minimum mensuel (`s20aq06`) est analysé séparément comme seuil monétaire subjectif, et non comme une réponse ordinale équivalente aux autres items.

### 10.4. Matrice de décision

| Résultat empirique | Conclusion autorisée | Conclusion interdite |
|---|---|---|
| Association conditionnelle stable, sans gain prédictif | relation statistique documentée | utilité prédictive démontrée |
| Gain prédictif hors échantillon, sans identification | apport prédictif incrémental | mécanisme psychologique causal |
| Structure de mesure reproductible et relations discriminantes | preuve de validité de construit limitée à l'usage/population | psychologie universelle |
| Association et gain prédictif simultanés | convergence de deux preuves distinctes | causalité automatique |
| Résultats instables ou incertains | preuve insuffisante / résultat indéterminé | sélection du meilleur sous-groupe après coup |

## 11. Amendement V0.2 — poids, PSU, strates et modalités

L'audit documentaire séparé du 17 décembre 2026 a confirmé les éléments suivants :

- Le fichier de pondérations 2021/22 `ehcvm_ponderations_tgo2021` documente `poids` (libellé « PS poids de sondage lissé pop_2022 »), `grappe`, `menage`, `panel`, région, préfecture et milieu.
- Les fichiers individuels des deux éditions exposent `hhid`, `vague`, `grappe`, `menage`, `numind` et `hhweight`.
- Le fichier de pondérations 2018/19 répertorié comporte 540 observations et les champs `grappe`, `hhweight`. Il ne doit pas être confondu avec les poids portés par les fichiers ménage/individu.
- Les pages de dictionnaire consultées ne permettent pas encore d'attester le champ de strate officiel du plan ménage, ni les informations de variance/FPC. Les régions, milieux, vagues et le champ `s00q06` du fichier de prix de marché ne seront pas utilisés comme strates par inférence.
- La clé de contrôle doit préserver `(grappe, menage, vague)`, puis vérifier `hhid), puis `(hhid, numind)). Les fichiers de pondération qui n'exposent pas `vague` exigent une règle de jointure propre, validée sur l'unicité réelle.
- Les ensembles de codes actuellement inscrits dans certains validateurs sont des contrôles logiciels provisoires, pas des modalités validées. Aucun code ne sera interprété avant confrontation avec le DDI complet, les labels du fichier et le questionnaire de l'édition concernée.

En conséquence, la pondération descriptive peut être préparée sous réserve de validation du champ exact et de son rôle ; les erreurs-types design-based et les affirmations de représentativité à précision connue restent bloquées tant que strates, PSU et méthode de variance ne sont pas tous authentifiés.

Voir :
- `EHCVM_TOGO_DESIGN_WEIGHT_STRATA_PSU_AUDIT_2026-12-17.md`
- `EHCVM_TOGO_IDENTIFIERS_MODALITIES_DICTIONARY_AUDIT_2026-12-17.md`
- `EHCVM_LONGITUDINAL_ATTRITION_WEIGHTING_PROTOCOL_V1.md`
- `manuscript/PBM_TOGO_EHCVM_RESEARCH_NOTE_V1.md`

## 12. Statut et portes de validation

**Statut PBM-TOGO-001 :** `DOCUMENTARY_PROTOCOL_READY — MICRODATA_VALIDATION_PENDING`.

Avant toute estimation, il faut :
1. obtenir les fichiers microdonnées autorisés et conserver leurs empreintes/version ;
2. confirmer le fichier de pondérations approprié et la relation entre `poids` et `hhweight` ;
3. obtenir la documentation officielle des strates et de la variance ;
4. vérifier les clés et modalités sur les fichiers réels ;
5. reproduire la cible `pcexp` ou obtenir sa formule technique ;
6. arrêter les variables B1 pour exclure toute fuite de construction ;
7. préspécifier les estimands A/B/C, la validation, les métriques et seuils ;
8. exécuter les tests sur microdonnées en environnement local et ne publier que des agrégats contrôlés.

Les tests synthétiques du dépôt, les classifications documentaires et les simulations informatiques restent des preuves de catégories différentes. Aucun d'eux ne remplace les microdonnées réelles.
