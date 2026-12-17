# Psychobusiness au Togo : perceptions subjectives, bien-être des ménages et transitions économiques — protocole empirique EHCVM

**Tété Etonam Kondo**  
Independent Researcher, Togo  
**Manuscrit de travail — V1, 17 décembre 2026**  
**Statut :** protocole et cadre d'analyse ; pas de résultats empiriques EHCVM. Les microdonnées n'ont pas été téléchargées ou analysées dans ce lot.

## Résumé

Ce manuscrit propose une première mise à l'épreuve empirique du cadre Psychobusiness à partir des éditions togolaises 2018/19 et 2021/22 de l'Enquête harmonisée sur les conditions de vie des ménages (EHCVM). Il examine si les perceptions subjectives de pauvreté et de niveau de vie apportent une information statistique additionnelle sur les différences de bien-être des ménages, au-delà des caractéristiques démographiques et des conditions économiques observables. Il distingue trois objets qui ne doivent pas être confondus : l'association explicative conditionnelle, la contribution prédictive hors échantillon et l'identification d'un mécanisme psychologique ou causal. L'étude transversale 2021/22 constitue le premier test réalisable ; une analyse de transition 2018/19–2021/22 est conditionnelle à l'audit des identifiants, du suivi, de l'attrition et des poids longitudinaux. Aucune performance ni aucun mécanisme n'est revendiqué avant accès et analyse des microdonnées.

**Mots-clés :** Psychobusiness ; EHCVM ; Togo ; pauvreté subjective ; bien-être ; perception économique ; enquête ménage ; attrition ; prédiction hors échantillon.

## 1. Introduction

Les comportements économiques des ménages sont façonnés par leurs ressources et contraintes observables, mais aussi par la manière dont les individus perçoivent leur situation, évaluent leur position relative et interprètent leur environnement économique. Le cadre Psychobusiness propose d'étudier ces dimensions conjointement sans postuler qu'elles forment une échelle psychologique universelle ou une cause unique des résultats économiques.

L'EHCVM offre un contexte empirique pertinent : les modules de pauvreté subjective documentent les évaluations du pays, du niveau de vie compte tenu du revenu, les comparaisons avec les voisins et les habitants de la capitale, le rang de bien-être autoévalué et le montant mensuel jugé nécessaire pour vivre décemment. Ces réponses peuvent être confrontées à des mesures de consommation, d'emploi, d'actifs, de chocs et de conditions de vie.

La question n'est pas de démontrer d'avance que la psychologie « explique » la pauvreté. Elle consiste à déterminer si les informations subjectives apportent une contribution mesurable, stable et utile au-delà des fondamentaux économiques, puis à examiner séparément les mécanismes compatibles avec les données.

## 2. Trois questions scientifiques distinctes

### 2.1. Association explicative

On estime une relation conditionnelle entre un résultat économique (Y_i), les fondamentaux observés (X_i) et les réponses subjectives (S_i) :

[
Y_i = f(X_i,S_i,C_i)+arepsilon_i
]

où (C_i) représente les caractéristiques de contexte et de plan d'enquête. Cette relation décrit une association conditionnelle dans la population étudiée. Elle ne démontre pas que (S_i) cause (Y_i), notamment en raison de la causalité inverse, de la mesure simultanée et des facteurs non observés.

Les effets marginaux, coefficients, tailles d'effet, intervalles et stabilité entre spécifications constituent des éléments d'explication statistique, pas une preuve psychologique autonome.

### 2.2. Contribution prédictive

La question prédictive est distincte : l'ajout de (S_i) améliore-t-il la prédiction de (Y_i) pour des unités tenues à l'écart de l'ajustement ? La comparaison porte sur les mêmes observations, mêmes partitions, mêmes poids d'évaluation et mêmes cibles.

Le modèle de référence (B1) contient les fondamentaux économiques admissibles. Les modèles augmentés ajoutent progressivement les items subjectifs. Les partitions doivent tenir compte des grappes/PSU et de la structure d'enquête. Les métriques et seuils d'importance pratique sont préspécifiés.

Un gain hors échantillon peut être réel sans que les variables subjectives constituent un mécanisme causal. Inversement, une association statistique peut exister sans améliorer la prévision.

### 2.3. Explication psychologique et causalité

L'expression « explication psychologique » exige une théorie du mécanisme, une mesure valide du construit, une temporalité et des prédictions discriminantes. Les items de pauvreté subjective ne sont pas automatiquement une échelle latente : ils couvrent perception macroéconomique, évaluation de son niveau de vie, comparaison sociale et minimum monétaire jugé nécessaire.

Une interprétation causale demanderait un dessin d'identification défendable, des hypothèses explicites et des analyses de sensibilité. Les données transversales simultanées ne suffisent pas à établir que la perception précède le résultat.

## 3. Données et unités

### 3.1. Édition 2021/22

Les dictionnaires publics décrivent 6 462 observations dans le fichier de couverture et dans le module subjectif `s20a_me_tgo2021). Le fichier subjectif comprend les variables `s20aq01` à `s20aq06` et `s20q00`, qui identifie le répondant sélectionné pour la section. Ce répondant ne doit pas être assimilé au chef de ménage ou à un individu identifié par `numind` sans vérification.

La cible candidate `pcexp) est répertoriée comme indicateur de bien-être dans le fichier `ehcvm_welfare_tgo2021`. La formule exacte, les unités, déflateurs et échelles d'équivalence doivent être confirmés dans la documentation technique avant le gel de la cible.

### 3.2. Édition 2018/19

Le fichier `s20_me_tgo2018) documente les items `s20q01` à `s20q06`. Les variables sont conceptuellement proches des items 2021/22, mais les codes et préfixes diffèrent. Leur comparabilité doit être établie item par item, à partir des questionnaires et codebooks complets.

### 3.3. Identifiants et plan de sondage

Les dictionnaires documentent les identifiants `grappe`, `menage), `vague), `hhid) et `numind) selon les fichiers. La chaîne de contrôle proposée est `(grappe, menage, vague) → hhid → (hhid, numind)`. Elle devra être vérifiée dans chaque table, sans supposer qu'une clé unique s'applique à tous les fichiers.

La documentation décrit un sondage à deux degrés et les grappes `grappe) comme unités primaires candidates. Les poids disponibles diffèrent entre fichiers et éditions : le fichier de pondérations 2021/22 contient `poids), tandis que les fichiers individuels exposent `hhweight). En 2018/19, le fichier de pondérations répertorié au niveau grappe et les poids ménage/individu ne doivent pas être confondus. Les strates exactes et les éléments de variance ne sont pas encore authentifiés ; aucune variance design-based ne sera revendiquée avant leur obtention.

## 4. Stratégie de modèles

- **B0 — sociodémographie et contexte :** âge, sexe, éducation, composition du ménage, région, milieu, saison, sous réserve de la définition exacte et de la disponibilité.
- **B1 — fondamentaux économiques :** B0 augmenté des variables d'emploi, revenus, actifs, logement et chocs admissibles. Les composantes directes de construction de `pcexp) sont exclues pour éviter une fuite mécanique.
- **P1 — perception :** B1 augmenté des items subjectifs `s20aq01), `s20aq02) après vérification des modalités.
- **P2 — comparaison et évaluation relative :** P1 augmenté de `s20aq03) à `s20aq06), avec traitement séparé du montant minimum mensuel.
- **P3 — extensions :** interactions/non-linéarités préspécifiées et évaluées avec réglage imbriqué.

L'analyse ne construit pas un score global avant l'examen de la structure dimensionnelle. Les items ordinaux, catégoriels et continus sont traités avec des méthodes adaptées à leurs échelles.

## 5. Validation et inférence

La validation prédictive utilise des plis par PSU/grappe ou des blocs géographiques adaptés, avec même échantillon d'évaluation entre modèles. Toutes les transformations, imputations, sélections et optimisations sont ajustées dans les données d'entraînement.

Les métriques candidates sont MAE/RMSE et calibration sur l'échelle originale et, si justifiée, sur une transformation de la cible. Les différences de performance sont appariées et leur incertitude tient compte du regroupement par grappe. Les scores en échantillon et les benchmarks simulés ne sont pas des preuves prédictives empiriques.

Les analyses explicatives rapportent associations conditionnelles, tailles d'effet, intervalles et robustesse. La prédiction et l'explication sont présentées dans des sections et tableaux séparés afin d'éviter qu'un gain de score soit interprété comme un mécanisme psychologique.

## 6. Extension longitudinale

Le fichier de couverture 2021/22 documente une classification `PanelHH) et les champs de rappel de 2018/19 `s00q07d/e/f1/f2). Le nombre classé panel et les nombres de réponses valides des champs de rappel diffèrent dans les métadonnées publiques. Le statut panel est donc une classification administrative documentée ; le chaînage exact n'est pas encore validé.

Une étude longitudinale exige la validation des clés, la définition du dénominateur de suivi, la mesure de l'attrition, l'analyse des ménages scindés/recomposés, la correction de sélection sous hypothèses explicites et des poids longitudinaux appropriés. Deux éditions ne constituent pas une série temporelle annuelle.

## 7. Hypothèses réfutables et règles de décision

- **H1 (association) :** les items subjectifs sont associés au bien-être conditionnellement aux fondamentaux observés.
- **H2 (prédiction) :** P1/P2 améliorent les scores hors échantillon par rapport à B1 d'une quantité dépassant le seuil pratique préspécifié.
- **H3 (stabilité) :** l'apport éventuel persiste à travers les partitions, pondérations et spécifications de sensibilité admissibles.
- **H4 (mécanisme) :** une interprétation psychologique précise ne sera retenue que si les mesures, temporalité et tests discriminants soutiennent les prédictions du mécanisme.

Chaque hypothèse peut être soutenue, non soutenue ou indéterminée. L'absence de gain prédictif ne réfute pas toute psychologie économique ; elle réfute seulement le test précis réalisé.

## 8. Limites et transparence

À ce stade, il s'agit d'un protocole fondé sur les dictionnaires publics. Aucune microdonnée EHCVM n'a été analysée dans ce lot. Aucun coefficient, score, effet ou taux d'attrition n'est rapporté. Les résultats futurs devront indiquer la version des fichiers, la provenance, les exclusions, les poids, le plan de sondage, les données manquantes, les tests négatifs et les écarts au protocole.

## Références de données

- World Bank Microdata Library, EHCVM Togo 2018/19, catalogue 4298.
- World Bank Microdata Library, EHCVM Togo 2021/22, catalogue 6279.
- INSEED, questionnaires et documents techniques des deux éditions.

