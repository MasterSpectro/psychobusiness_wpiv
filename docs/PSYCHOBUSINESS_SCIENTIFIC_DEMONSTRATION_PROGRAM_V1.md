# Psychobusiness — programme prioritaire de démonstration scientifique V1

**Date :** 17 décembre 2026  
**Statut :** protocole directeur de recherche ; ce document ne constitue pas une validation empirique.  
**Branche :** `research/eu-bcs-longitudinal-psychology-v1`  
**Objet :** organiser les travaux autour de preuves scientifiques réfutables, reproductibles et indépendantes.

## 1. Décision scientifique et principe directeur

La priorité du programme Psychobusiness est d'établir si son objet et ses propositions apportent une contribution scientifique identifiable. Le développement logiciel, les inventaires de données, les simulations et les tableaux de bord sont des moyens. Ils ne constituent pas, en eux-mêmes, des preuves de validité scientifique.

La proposition générale à examiner est la suivante :

> À information économique, institutionnelle et sociodémographique comparable, certaines propriétés mesurées des états psychologiques et cognitifs — notamment leur niveau, leur hétérogénéité, leur distribution et leur évolution — peuvent-elles apporter une information explicative ou prédictive incrémentale sur des comportements ou résultats économiques définis ?

Cette proposition ne doit pas être présumée vraie. Elle peut être confirmée pour certains construits, populations, résultats et horizons, réfutée pour d'autres, ou demeurer indéterminée faute de précision statistique ou de données adaptées.

Psychobusiness est traité ici comme un **programme de recherche interdisciplinaire en cours de construction**, en dialogue avec l'économie comportementale, la psychologie économique, la psychométrie, la sociologie économique et l'économétrie. Son statut de discipline autonome et sa nouveauté ne sont pas considérés comme acquis. Ils devront être argumentés par une démarcation conceptuelle précise et une contribution empirique reproductible.

## 2. Les quatre objets de preuve à ne pas confondre

| Objet | Question à établir | Preuve appropriée | Ce qui ne suffit pas |
|---|---|---|---|
| Validité de mesure | Les variables représentent-elles correctement les construits annoncés ? | Dictionnaire, validité de contenu, structure, fidélité pertinente, invariance, validation externe | Un nom de variable, une corrélation ou une ACP isolée |
| Association explicative | Les construits sont-ils associés aux comportements/résultats après contrôles pertinents ? | Modèle adapté au plan, temporalité, diagnostics, analyses de sensibilité et explications concurrentes | Une corrélation transversale seule |
| Valeur prédictive incrémentale | Les mesures améliorent-elles les prévisions sur des données futures non utilisées ? | Comparaison appariée hors échantillon, références fortes, calibration, incertitude et réplication | Ajustement dans l'échantillon, simulation seule ou p-value isolée |
| Mécanisme causal | Une variation du construit provoque-t-elle une variation du résultat ? | Design d'identification crédible, hypothèses explicites, diagnostics et analyses de sensibilité | Antériorité temporelle, panel ou performance prédictive seuls |

Une preuve dans une ligne ne valide pas automatiquement les trois autres. Une variable peut être bien mesurée sans prédire ; prédire sans être causale ; être associée sans apporter de gain prédictif.

## 3. Registre initial des preuves et limites connues au 17 décembre 2026

Ce registre est une photographie documentaire des travaux identifiés dans le dépôt. Il ne remplace pas la reproduction indépendante des résultats ni la revue des données et scripts sources.

| Axe / étude | État documenté | Interprétation autorisée | Interprétation interdite |
|---|---|---|---|
| WPIV — CES France, incertitude individuelle et désaccord | Analyse panel explorée sur 140 352 observations répondant-vague ; estimations principales pondérées non significatives pour H1/H2 ; test conjoint non significatif ; holdout temporel de 12 vagues sans amélioration prédictive matérielle rapportée | Dans la spécification française de référence, les deux hypothèses ne reçoivent pas de soutien robuste ; les estimations sont imprécises et spécifiques au résultat étudié | « Psychobusiness est validé » ou « les effets sont exactement nuls » |
| Sensibilité WPIV non pondérée | Une association H1 apparaît dans une sensibilité non pondérée, alors que l'estimation pondérée principale ne l'établit pas | Sensibilité aux choix de pondération à examiner ; la spécification principale reste la référence déclarée | Sélectionner le résultat significatif au détriment du protocole principal |
| PPM — simulations Monte Carlo | Les moteurs retrouvent certains effets injectés et n'améliorent pas systématiquement les modèles sous DGP nul ou mesures bruitées | Tests de comportement du moteur et de ses garde-fous dans des scénarios définis | Preuve d'un mécanisme psychologique réel ou d'une performance sur données observées |
| Analyses multivariées CES | Programme exploratoire, audit des instruments et de la couverture en cours | Générer des hypothèses et évaluer la structure des mesures après audit | Typologie, facteur général ou indice universel déjà validé |
| ECB CES macro / BCS européen | Sources et designs documentés ; audits de couverture et de ruptures réalisés ; aucun modèle confirmatoire BCS estimé dans le volet actuel | Base de données potentielle pour une analyse agrégée et une validation temporelle | Preuve d'un gain prédictif BCS déjà obtenu ou mécanisme individuel tiré des agrégats |
| EHCVM Togo | Pilote transversal et audit documentaire ; éléments de plan/identifiants incomplets ; continuité longitudinale non établie | Faisabilité et associations transversales limitées si les métadonnées sont suffisantes | Prévision temporelle togolaise, panel ménage confirmé ou causalité |
| Validation externe ESS / NY Fed SCE | Protocoles et sources identifiés ; accès/exécution dépendants des données authentiques et contrôles préalables | Projets de validation partielle ou de transport de mesures | Réplication externe déjà obtenue |

### Conséquence

Les résultats WPIV actuellement documentés sont un élément important de la démonstration : ils montrent qu'une proposition centrale peut ne pas recevoir de soutien dans une spécification réelle. Ils doivent être conservés, expliqués et utilisés pour améliorer les questions de recherche, et non contournés par une multiplication opportuniste de spécifications.

Les simulations établissent des propriétés de l'implémentation sous des données générées par le programmeur. Elles ne constituent pas une validation empirique de Psychobusiness.

## 4. Architecture des modèles de référence

Chaque étude prédictive doit comparer les modèles sur les mêmes observations, aux mêmes origines de prévision, avec les mêmes horizons et la même information disponible à la date de prévision.

- **B0 — référence naïve :** persistance de la cible ou prévision saisonnière naïve lorsque pertinente.
- **B1 — référence économique :** retards de la cible, variables macroéconomiques, institutionnelles et sociodémographiques justifiées.
- **B2 — référence économique + moyenne psychologique :** B1 augmenté du niveau moyen ou de la balance psychologique pertinente.
- **P1 — extension distributionnelle :** B2 augmenté d'une mesure préspécifiée de dispersion, d'asymétrie, de concentration ou d'incertitude, si elle est valide pour l'échelle.
- **P2 — extension dynamique/contextuelle :** retards psychologiques, non-linéarités ou interactions définies à l'avance, uniquement si la taille et la structure des données les permettent.

Les modèles plus complexes ne sont pas automatiquement préférables. Les mesures distributionnelles doivent être comparées à la moyenne afin de déterminer si elles apportent une information distincte. Les variables qui construisent directement l'outcome ne peuvent pas être réintroduites comme prédicteurs.

Les modèles économétriques d'association et les modèles de prévision doivent être spécifiés séparément : l'objectif d'inférence conditionnelle n'est pas identique à l'objectif de minimisation de l'erreur prédictive.

## 5. Protocole minimal de démonstration prédictive

### 5.1 Gel avant estimation

Avant d'ouvrir les résultats de validation, chaque étude consigne :
- question, hypothèse primaire et hypothèses secondaires ;
- population, unité d'analyse, période et fréquence ;
- résultat principal, horizon et date de disponibilité ;
- variables candidates, codage et règles de transformation ;
- modèle de référence et extension Psychobusiness ;
- exclusions, données manquantes, pondérations et univers d'éligibilité ;
- origines de prévision, stratégie de validation et métriques ;
- contrôles négatifs, analyses de sensibilité et règles de multiplicité ;
- version des données, empreintes cryptographiques, scripts et environnement.

Les analyses déjà conduites sur les vagues CES jusqu'à la vague 81 sont rétrospectives/exploratoires. Elles ne doivent pas être rebaptisées confirmatoires. Le protocole macroéconomique du dépôt prévoit un test confirmatoire sur des vagues ultérieures non inspectées ou sur une collecte indépendante ; ce principe de séparation doit être maintenu.

### 5.2 Validation temporelle

- Respecter l'ordre chronologique ; aucune observation future ne peut contribuer à une transformation ou à un ajustement antérieur.
- Employer des origines glissantes ou croissantes, documentées.
- Réserver un holdout final intact, non utilisé pour choisir les variables, hyperparamètres, seuils ou transformations.
- Pour les panels, traiter les dépendances intra-individuelles et les chocs communs ; ne pas considérer les observations répondant-vague comme indépendantes.
- Pour les panels pays, ne pas confondre les pays avec des réplications indépendantes en présence de chocs communs.
- Pour les enquêtes, appliquer les poids selon l'estimand et utiliser une inférence compatible avec le plan réel ; des poids de cas seuls ne justifient pas des erreurs-types design-based.

### 5.3 Métriques et incertitude

La métrique primaire est déterminée selon la nature de l'outcome : MAE/RMSE pour une cible ponctuelle, CRPS ou score propre adapté pour une distribution prédictive, score de Brier/log-score pour des probabilités, avec diagnostics de calibration lorsque pertinents.

Les différences de performance sont appariées sur les mêmes origines et évaluées avec une méthode d'incertitude qui respecte la dépendance temporelle et/ou individuelle. Les résultats doivent inclure :
- gain moyen et médian ;
- distribution des gains et intervalles d'incertitude ;
- performance par horizon et sous-période préspécifiés ;
- calibration, couverture et largeur des intervalles si prévisions probabilistes ;
- comparaison à la persistance et au meilleur benchmark économique ;
- fréquence et conditions de repli d'un modèle complexe vers une référence.

Une valeur p inférieure à un seuil conventionnel ne suffit pas. Un gain doit être statistiquement crédible, suffisamment important pour l'usage visé, stable et reproduit. Le seuil de pertinence pratique doit être fixé avant l'analyse, en unités de l'outcome et selon l'usage, pas choisi après observation des résultats.

### 5.4 Tests de falsification

Chaque étude doit prévoir au moins :
- un DGP nul ou contrôle négatif lorsque la méthode le permet ;
- des retards ou variables placebo qui ne devraient pas prédire l'outcome ;
- une comparaison avec des mesures simples et disponibles ;
- une sensibilité aux ruptures, pondérations, valeurs extrêmes et fenêtres ;
- une analyse de fuite temporelle et de disponibilité réelle des données ;
- une vérification que le gain ne vient pas seulement d'une modification de l'échantillon.

Un résultat nul, instable ou négatif reste dans le registre de preuves et dans le manuscrit.

## 6. Programme empirique prioritaire

### Priorité 1 — Consolider le résultat réel WPIV/CES

Objectif : disposer d'un résultat de référence irréprochable, même s'il est négatif ou limité.

Travaux :
1. vérifier la cohérence entre le manuscrit, les scripts, les fichiers de résultats agrégés et les workflows ;
2. reproduire les estimations principales pondérées et non pondérées sur les données authentiques, avec versions et empreintes consignées ;
3. auditer l'attrition, les poids, les changements de questionnaire et la sélection complete-case ;
4. réexaminer le holdout de 12 vagues, ses métriques, son incertitude et sa puissance informative ;
5. distinguer explicitement outcome d'anticipation de dépenses et dépense réalisée ;
6. préparer un rapport de réplication qui conserve les résultats nuls et les sensibilités.

**Porte de sortie :** estimations et tableaux reproductibles, provenance vérifiée, limites et incertitude explicites. Cette étape ne transforme pas les vagues déjà explorées en test confirmatoire.

### Priorité 2 — Valider séparément les mesures et les construits

Objectif : déterminer si les indicateurs Psychobusiness sont valides avant de multiplier les modèles.

Travaux :
1. finaliser les dictionnaires CES et les ruptures de codage ;
2. distinguer incertitude subjective individuelle, désaccord entre répondants, moyenne, dispersion et polarisation ;
3. tester la sensibilité de l'entropie aux catégories, aux réponses manquantes et aux instruments successifs ;
4. étudier la comparabilité entre pays et vagues avant tout score commun ;
5. utiliser ESS et NY Fed SCE pour des validations externes partielles, sans prétendre à une équivalence parfaite des questionnaires.

**Porte de sortie :** mesures dont la définition, la validité d'usage et les limites sont documentées. Une mesure non comparable ne doit pas être forcée dans un indice universel.

### Priorité 3 — Test confirmatoire indépendant de valeur ajoutée

Objectif : tester une proposition étroite et préspécifiée sur des données non utilisées dans la conception.

Voie principale déjà documentée : agrégation pays-mois CES et outcome externe de volume des ventes au détail Eurostat, sous réserve de l'audit préalable des séries, de la disponibilité à chaque origine et de la cohérence temporelle. Le test primaire et l'horizon secondaire doivent être gelés avant estimation. Les vagues CES déjà inspectées restent exclues du test confirmatoire.

Voies complémentaires :
- ECB CES au niveau individuel pour les comportements et anticipations ultérieurs, sans confondre les expectations avec des réalisations ;
- NY Fed SCE pour les distributions probabilistes, dans un contexte américain distinct ;
- ESS pour la validation partielle des mesures de confiance, pas pour répliquer les modules CES absents.

**Porte de sortie :** résultat hors échantillon, métriques appariées, incertitude, calibration, contrôles négatifs et réplication. Si le gain n'est pas établi, le rapport doit le dire.

### Priorité 4 — BCS européen, distributions agrégées et dynamique macroéconomique

Objectif : tester si les propriétés de la distribution des réponses des consommateurs ajoutent une information explicative ou prédictive au-delà des soldes moyens et des références macroéconomiques.

**Distinction de données essentielle :**
- Les soldes BCS et plusieurs indicateurs composites existent au niveau des pays et des agrégats, sous réserve de leur couverture et de leur comparabilité.
- Les parts de réponses détaillées du classeur officiel pour les questions consommateurs Q2 (situation financière attendue) et Q9 (intentions d'achats importants) sont disponibles pour les agrégats UE et zone euro, mais pas au niveau des pays. Elles ne peuvent donc pas être transformées en panel psychologique pays-mois.
- Les séries de parts de réponses sont non désaisonnalisées et agrégées ; elles ne sont pas des microdonnées individuelles et ne permettent pas d'étudier des transitions de répondants.
- L'indicateur officiel d'incertitude des consommateurs (`CONS_UNC`) est un solde direct distinct du CCI et de l'entropie des distributions. Il est disponible sur une période plus courte, à partir de la phase de test d'avril 2019 ; la question est devenue obligatoire en mai 2021.

**Test ciblé en préparation :**
- géographie primaire : UE, alignée sur Eurostat `EU27_2020` ; zone euro en sensibilité, non comme réplication indépendante ;
- mesures primaires : entropie de Shannon des six catégories Q2 et Q9, avec soldes Q2/Q9 contrôlés ;
- résultat économique : croissance mensuelle du volume des ventes au détail, NACE G47 ;
- références : retards du résultat, inflation HICP, chômage et soldes moyens ;
- comparaison principale : M0 fondamentaux économiques, M1 + soldes Q2/Q9, M2 + entropies Q2/Q9 ;
- validation : origines temporelles expansives, test hors échantillon, sensibilité aux ruptures et analyse distincte post-2019/post-2021.

L'audit de couverture Eurostat donne pour EU27_2020 une fenêtre commune initiale de 311 mois (2000-12 à 2026-10) pour le volume de détail, HICP, chômage et CCI. Les parts BCS Q2/Q9 couvrent 1985-01 à 2026-11, mais la composition et les pondérations des agrégats ont évolué. Le CCI a été redessiné en janvier 2019. Les données actuelles sont des dernières valeurs révisées, pas des millésimes historiques ; sans reconstruction des dates de publication et des vintages, la validation sera qualifiée de pseudo-réaliste.

**État actuel : extraction réussie, mais porte de comparabilité non franchie.** Les INFO notes officielles signalent que les parts détaillées n'ont pas été restaurées de façon cohérente après les changements Allemagne/Finlande (mai 2019), Suède (novembre 2020), Roumanie (avril 2024), Espagne (mai 2025) et Estonie (mai 2026), ainsi qu'une rupture potentielle des parts polonaises en janvier 2018. Les changements de mode liés au COVID-19 et les révisions de pondérations ajoutent des risques. Le registre détaillé est dans `docs/BCS_EU_Q2_Q9_BREAK_REGISTER_2026-12-17.md`.

**Décision :** aucun modèle prédictif confirmatoire M0–M2 ne doit être estimé sur la série complète tant que les données originales pré-restauration, les périodes de chevauchement ou une correction validée ne sont pas obtenues. La Commission indique que certaines données sont disponibles sur demande à ECFIN-BCS-MAIL@ec.europa.eu ; aucune demande n'a été envoyée. Les analyses descriptives avec marqueurs de rupture restent possibles. Aucune inférence individuelle ou causale n'est autorisée.

### Priorité 5 — Transfert au Togo

Le Togo est un terrain prioritaire de transfert et de validation prospective. Les limitations d'accès aux microdonnées et aux métadonnées du plan d'enquête expliquent le retard du volet empirique ; elles ne constituent pas un motif pour fabriquer des observations ou extrapoler des coefficients européens.

Après démonstration dans les terrains de référence :
1. identifier les construits réellement mesurés par EHCVM, Afrobarometer, Global Findex et les sources macro nationales ;
2. vérifier les droits d'accès, le plan de sondage, les identifiants, les modalités et les liaisons ;
3. tester la comparabilité conceptuelle et linguistique ;
4. recalibrer les modèles sur les données togolaises ;
5. comparer à des références locales ;
6. conserver une période temporelle finale non utilisée pour la validation prospective.

Aucun coefficient européen ne doit être transféré mécaniquement. Un échec de transportabilité est un résultat scientifique à publier.

## 7. Règles de décision et langage de conclusion

Les conclusions doivent être formulées au niveau exact de la preuve :

- **Mesure validée pour un usage donné :** uniquement après les contrôles de validité et de comparabilité adaptés.
- **Association observée :** relation conditionnelle dans la population, période et spécification étudiées ; pas de causalité implicite.
- **Valeur prédictive incrémentale observée :** amélioration hors échantillon par rapport aux références déclarées, avec incertitude et limites.
- **Résultat répliqué :** résultat reproduit dans une source ou période réellement indépendante, avec correspondance conceptuelle explicitée.
- **Mécanisme causal soutenu :** seulement avec une stratégie d'identification adaptée et des hypothèses défendables.
- **Psychobusiness comme programme scientifique :** cohérence conceptuelle, mesures valides, hypothèses réfutables, résultats reproductibles et contribution distincte démontrée.
- **Discipline autonome :** revendication différée ; elle exige une contribution théorique et empirique durable, une démarcation claire de la littérature et une reconnaissance critique au-delà du seul dépôt logiciel.

Éviter les formulations « preuve définitive », « loi psychologique universelle » ou « modèle supérieur en général ». Préférer une conclusion circonscrite à l'outcome, à la population, à la période, à l'horizon et au design effectivement testés.

## 8. Ordre de travail immédiat

1. Auditer la traçabilité du résultat WPIV/CES et produire un tableau unique des estimations primaires, sensibilités et validations temporelles.
2. Contrôler que les scripts et artefacts cités correspondent aux versions réellement exécutées.
3. Finaliser le dictionnaire analytique et les règles de mesure des variables psychologiques retenues.
4. Geler une proposition confirmatoire unique et sa stratégie de validation indépendante.
5. Lancer l'estimation confirmatoire uniquement lorsque l'accès, la qualité et la disponibilité temporelle des données sont établis.
6. Mettre à jour ce registre après chaque lot, y compris lorsque les résultats sont négatifs.

## 9. Sources internes de traçabilité

- `research_architecture/FOUNDATION_V1.md` — définition, niveaux d'analyse, réfutabilité.
- `research_architecture/CRITICAL_REVIEW_BIBLIOGRAPHY_V1.md` — revue critique et démarcation disciplinaire.
- `manuscript/WPIV_manuscript_working_draft.md` — résultat CES France et limites.
- `docs/wpiv_french_m3_descriptives.md` — descriptifs du panel d'estimation.
- `docs/PPM_REVALIDATION_2026-12-16.md` — simulations et limites du moteur PPM.
- `docs/PPM_ALTERNATIVE_HYPOTHESES_V1.md` — hypothèses concurrentes et contrôles nuls synthétiques.
- `docs/PSYCHOBUSINESS_MACRO_PREREGISTRATION_v0_1.md` — projet de préenregistrement macro, encore non enregistré.
- `docs/PSYCHOBUSINESS_MULTIVARIATE_VALIDATION.md` — protocole multivarié exploratoire.
- `docs/PSYCHOBUSINESS_MULTI_DATASET_VALIDATION_MATRIX.md` — portefeuille de validations externes.
- `docs/EU_BCS_PSYCHOBUSINESS_LONGITUDINAL_RESEARCH_DESIGN_V1.md` — BCS et limites des données agrégées.
- `docs/PBM-TOGO-001_EHCVM_CROSS_SECTIONAL_TEST_V1.md` — pilote transversal et stratégie Togo.
