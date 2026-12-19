# Audit transversal des volets WPI–WPV — 19 décembre 2026

**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Statut :** audit documentaire provisoire, fondé sur les artefacts versionnés et les PR consultées.  
**Objet :** reconstituer les missions démontrables, distinguer les périmètres et éviter de confondre les volets WPI–WPV avec les six parties du manuscrit.

## 1. Conclusion exécutive

L'audit confirme l'existence d'un programme scientifique substantiel : cadrage théorique, mesures, méthodes, analyses CES/WPIV, modèles PPM, hypothèses prédictives, tests synthétiques, programme de validation et applications. En revanche, les sources consultées ne fournissent pas encore cinq chartes historiques complètes et autonomes intitulées WPI, WPII, WPIII, WPIV et WPV.

Il serait donc incorrect de présenter comme faits établis les missions exactes de WPI, WPIII ou WPV. Pour WPII, des éléments de travail antérieurs identifient une hypothèse primaire relative à la valeur prédictive incrémentale de la dispersion (IQR pondéré), mais la charte complète du volet n'a pas été retrouvée dans les fichiers inspectés. Pour WPIV, le périmètre empirique CES est documenté plus clairement.

**Conclusion provisoire :** les cinq volets doivent être réconciliés à partir de leurs chartes originales avant toute réorganisation. Le présent document constitue un inventaire des preuves disponibles, non une réécriture autoritaire des objectifs historiques.

## 2. Ce qui est effectivement documenté

### 2.1 Le manuscrit est organisé en six parties, pas en cinq WPs

La PR #4 documente un manuscrit en six parties et trente chapitres. Les fichiers correspondants sont :

1. `LOT_01_FONDEMENTS.md` — fondements et statut scientifique ;
2. `LOT_02_MESURE_CONCEPTS.md` — concepts et mesures ;
3. `LOT_03_METHODES_INFRASTRUCTURE.md` — méthodes et infrastructure empirique ;
4. `LOT_04_PROGRAMME_EMPIRIQUE_CES.md` — programme empirique CES ;
5. `LOT_05_VALIDATION_PREDICTION_CAUSALITE.md` — démonstration et validation ;
6. `LOT_06_APPLICATIONS_AFRIQUE_ETHIQUE.md` — applications, Afrique de l'Ouest et éthique.

Ces six lots sont des parties éditoriales du livre. Rien dans les artefacts examinés ne permet de les assimiler automatiquement aux cinq WPs. Une correspondance éventuelle doit être documentée explicitement.

### 2.2 Principaux jalons retrouvés dans le dépôt

| Trace | Contenu vérifié | Ce qu'elle établit | Ce qu'elle n'établit pas |
|---|---|---|---|
| PR #1 | Prototype de pondération d'enquête et harmonisation du benchmark PPM | Développement initial d'outils statistiques | Validation empirique de Psychobusiness |
| PR #4 | Manuscrit scientifique en six lots | Architecture du livre, concepts, méthodes, CES, validation et applications | Charte des cinq WPs |
| PR #5 | PPM V1.5, hypothèses alternatives et protocole de réfutation | Hypothèses nulles, linéaires, seuils, interactions, ruptures et retards comme candidats comparatifs | Preuve de validité sur population réelle |
| PR #6 | PPM V2 multivarié, moteur transversal, pilote Afrobarometer et audits | Développement d'un moteur de prédiction et de falsification | Originalité algorithmique ou supériorité empirique démontrée |
| PR #7 | Positionnement scientifique et noyau testable | Définition opérationnelle, frontières disciplinaires, hypothèses réfutables | Autonomie disciplinaire validée |
| PR #8 | Audit transversal des preuves | État de maturité et niveaux de preuve | Revue scientifique indépendante |
| PR #48 | Travaux empiriques CES/BCS/SCE et gouvernance | Résultats internes hétérogènes et blocages de données documentés | Validation externe complète |
| PR #60 | Élagage d'hypothèses | H05 conservée comme question prédictive centrale ; plusieurs hypothèses rétrogradées ou fusionnées | Confirmation empirique de H05 |
| PR #61–#67 | Histoire/culture, originalité, estimand H05, inférence, réflexivité | Renforcement des garde-fous et des mécanismes à examiner | Validation empirique des nouveaux modules |

## 3. État par volet WPI–WPV

### WPI

**Charte historique exacte : non retrouvée dans les sources consultées.**

Éléments apparentés documentés : fondements conceptuels, définition opérationnelle, positionnement face à l'économie comportementale, à la psychologie économique, à l'économétrie, à la psychométrie et à la sociologie économique (notamment PR #7 et Partie I du manuscrit).

**Lecture prudente :** les fondements théoriques sont une composante majeure du programme, mais il reste à vérifier si cela correspond exactement au mandat initial de WPI.

### WPII

**Charte complète : non retrouvée ; noyau d'hypothèse partiellement documenté.**

Les éléments antérieurs identifient :
- H2 comme hypothèse principale : la dispersion interquartile pondérée des anticipations apporte-t-elle une information prédictive hors échantillon au-delà des fondamentaux économiques, du sentiment conventionnel et de la moyenne psychologique ?
- H1 comme hypothèse secondaire ;
- les effets de régime comme piste exploratoire ;
- les affirmations causales comme différées.

Le test doit utiliser des comparateurs solides, des origines temporelles communes, des validations hors échantillon et une incertitude adaptée. Les gains synthétiques ne constituent pas une confirmation.

**Lecture prudente :** WPII semble comporter un noyau de test sur l'information incrémentale de la dispersion, mais son mandat historique, ses données exactes et son statut de protocole doivent encore être rapprochés de la charte originale.

### WPIII

**Charte et mandat exacts : non retrouvés.**

Le dépôt contient des travaux de méthode, de mesure, d'infrastructure, de PPM et de validation. Aucun élément consulté ne permet de déterminer de façon fiable lesquels constituent WPIII, ni de lui attribuer une hypothèse principale.

**Décision d'audit :** ne pas lui attribuer une mission par déduction. Retrouver le document initial ou une trace datée de décision avant de le positionner.

### WPIV

**Périmètre empirique CES documenté.**

Les traces identifient un pipeline WPIV/CES, des analyses confirmatoires et des analyses empiriques distinctes. Les travaux concernent notamment les anticipations, les distributions de réponses, les dimensions de connaissances/confiance et leurs associations avec des résultats économiques.

Les constats consignés dans les audits antérieurs sont hétérogènes : certaines hypothèses confirmatoires françaises ne sont pas soutenues ; certaines structures multivariées internes à la CES sont reproductibles entre vagues ou pays ; les gains prédictifs ne sont pas uniformes ; la validation externe complète n'est pas acquise.

**Règle de séparation :** les analyses confirmatoires WPIV/CES restent gelées et indépendantes. Elles ne doivent pas être modifiées pour s'aligner sur H05, le PPM V2 ou une nouvelle architecture. H05 doit être testée comme un protocole distinct et ne peut pas être déclarée confirmée par simple réinterprétation des résultats WPIV.

### WPV

**Charte et mandat exacts : non retrouvés.**

La Partie V du manuscrit porte sur la validation, la prédiction et la causalité ; les PR récentes ajoutent des exigences de réplication, de comparateurs, d'inférence et de limites. Toutefois, la similitude de thème ne prouve pas que cette partie éditoriale corresponde à WPV.

**Décision d'audit :** ne pas assimiler WPV à la Partie V du livre sans document de correspondance.

## 4. Évaluation scientifique transversale

| Dimension | État observé | Diagnostic |
|---|---|---|
| Fondements et frontières disciplinaires | Définition opérationnelle et comparaison avec des disciplines établies | Avancé sur le plan documentaire ; originalité autonome non démontrée |
| Concepts et mesures | Distinction entre perceptions, croyances, anticipations, distributions et construits | Nécessite validation par instrument, population et contexte |
| Méthodes | Modèles de référence, validation temporelle, pondération, inférence et incertitude | Architecture en progrès ; méthodes classiques majoritaires |
| Logiciel PPM | Moteurs et tests synthétiques, contrats et comparateurs | Maturité technique partielle ; pas de preuve empirique par CI |
| Empirie CES/WPIV | Analyses internes et résultats hétérogènes | Résultats utiles mais spécifiques aux données et protocoles étudiés |
| Prédiction incrémentale H05 | Estimand et portes de faisabilité spécifiés ; test empirique non établi | Question centrale encore ouverte |
| Histoire et culture | Cadre documentaire introduit dans PR #61 | Module de recherche distinct, pas encore validé par données |
| Réseaux, événements rares et ruptures | Modules distingués dans PR #67 | Besoins de données et d'identification non satisfaits par H05/CES seul |
| Réflexivité des prévisions | Registre de prévision scellée/diffusée proposé | Hypothèse de mécanisme à tester, pas effet établi |
| Réplication externe | Validation partielle par d'autres sources, mais pas de réplication complète de l'architecture | Insuffisante pour conclure à une science autonome |

## 5. Risques de confusion et corrections nécessaires

1. **Confondre WPs et parties du livre.** Les six LOTs éditoriaux ne sont pas les cinq WPs sans table de correspondance officielle.
2. **Confondre WPIV et validation générale.** Des résultats CES internes, même robustes, ne valident pas l'ensemble du programme.
3. **Confondre PPM et Psychobusiness.** Le PPM est un outil candidat de modélisation/prévision ; il n'est ni la théorie entière ni une preuve d'originalité.
4. **Confondre stabilité et pouvoir prédictif.** Une structure descriptive reproductible n'implique pas une amélioration de prévision.
5. **Confondre prédiction et causalité.** Un gain hors échantillon ne prouve pas un mécanisme causal.
6. **Fusionner trop tôt les mécanismes.** Histoire/culture, réseaux, événements rares, ruptures et réflexivité exigent des données et des stratégies d'identification propres.
7. **Oublier les résultats défavorables.** Les résultats nuls, instables ou négatifs restent dans le registre des preuves.

## 6. Architecture de convergence proposée — non historique

En attendant les chartes originales, la structure scientifique peut être organisée fonctionnellement comme suit, sans prétendre que cette architecture reproduit les mandats historiques :

- **Fondations et délimitation :** définir l'objet, les unités, les concepts, les mécanismes concurrents et les critères de réfutation.
- **Mesure :** établir la qualité et la comparabilité des variables observées ; ne créer un construit que si les données le justifient.
- **Méthodes et outils :** comparer les méthodes existantes, développer le logiciel nécessaire et vérifier les contrats numériques.
- **Empirie indépendante :** conduire les tests préspécifiés sur des données admissibles, sans contaminer les analyses confirmatoires gelées.
- **Validation et réplication :** mesurer la valeur ajoutée hors échantillon, l'incertitude, la stabilité, la transportabilité et la réplication externe.
- **Extensions :** traiter séparément les mécanismes historiques, culturels, collectifs, rares et réflexifs selon leurs données propres.

Cette architecture est une proposition de cohérence scientifique, pas une attribution rétroactive à WPI–WPV.

## 7. Décisions de travail

1. Conserver les mandats historiques des WPs comme **non vérifiés** tant que leurs chartes originales ne sont pas retrouvées.
2. Préserver WPIV/CES et ses résultats sans modification.
3. Maintenir H05 comme question prospective centrale, sous réserve des portes d'admissibilité des données et de l'unité.
4. Garder PPM V2 comme moteur candidat à comparer, sans revendiquer de nouveauté algorithmique.
5. Traiter les modules historique/culturel, réseaux, événements rares, ruptures et réflexivité comme extensions séparées.
6. Ne revendiquer aucune discipline autonome avant une contribution originale clairement délimitée, des résultats empiriques robustes et une réplication indépendante.
7. Réconcilier le manuscrit, le registre des preuves, le logiciel et les cinq chartes dans un tableau maître versionné.

## 8. Limites de cet audit et prochaine preuve nécessaire

Cet audit est documentaire. Il s'appuie sur les PR et documents versionnés consultés ; il ne constitue pas une revue exhaustive de tout l'historique de conversation, des anciens dépôts, des fichiers locaux ou des chartes non versées dans le dépôt. L'absence d'un document dans les sources examinées ne prouve pas qu'il n'a jamais existé.

La prochaine pièce déterminante est un inventaire des chartes originales WPI, WPII, WPIII, WPIV et WPV : objectif, question, hypothèses, unité, données, méthodes, résultats, limites et statut. Toute divergence entre les chartes et les travaux actuels devra être documentée comme évolution du programme, sans réécriture rétroactive.

## 9. Garde-fous

- Aucun code PPM modifié.
- Aucune microdonnée, aucun identifiant individuel et aucun secret ajouté.
- Aucune analyse confirmatoire WPIV/CES modifiée.
- Aucun résultat synthétique présenté comme validation empirique.
- Aucune PR existante fusionnée.
- Ce document est une note d'audit provisoire soumise à revue, pas une décision finale sur les cinq mandats.
