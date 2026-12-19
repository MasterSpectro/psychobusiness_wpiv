# Psychobusiness — audit technique des workflows

**Date:** 15 December 2026  
**Repository:** `MasterSpectro/psychobusiness_wpiv`  
**Scope:** audit des workflows listés par le responsable scientifique.  
**Important:** les statuts « Échec » ci-dessous sont ceux rapportés dans le tableau source. Les identifiants des exécutions et leurs journaux complets n'étaient pas fournis ; ils ne sont donc pas présentés comme des échecs reproduits indépendamment.

## Résumé de contrôle

| Workflow rapporté en échec | Éléments vérifiés dans le dépôt | Diagnostic / action |
|---|---|---|
| Psychobusiness contract tests | `.github/workflows/psychobusiness-contract-tests.yml` existe sur `research/psychobusiness-foundation-v1`. La PR PPM #1 a exécuté ce workflow avec succès (run 49595433908). | Succès vérifié sur la PR PPM ; vérifier les autres runs sources séparément. |
| Psychobusiness macro measurement tests | `.github/workflows/psychobusiness-macro-measurement.yml` existait avec un déclencheur push limité à une seule branche et sans événement pull_request. | Ajout de tests unitaires macro et élargissement du déclenchement à `research/**` et `pull_request`, avec garde de découverte des tests. |
| WPIV reproducible pipeline | `.github/workflows/wpiv-pipeline.yml` existe sur la branche multivariée. Il exécute les tests, le pipeline français, les diagnostics économiques, l'audit cross-country et l'estimation après audit. | Le statut global dépend de plusieurs étapes lourdes et de la couverture CES. Les journaux d'exécution sont nécessaires pour isoler le premier échec. |
| WPIV economic identification diagnostics | `.github/workflows/wpiv-economic-identification-diagnostics.yml` et `scripts/economic_identification_diagnostics.py` existent. | Le script réutilise le pipeline WPIV et le même échantillon complet M3 ; l'échec ne peut être attribué sans journal et manifeste de données. |
| WPIV dynamic-panel bias sensitivity | `.github/workflows/wpiv-dynamic-panel-bias.yml` et `analysis/wpiv_dynamic_panel_bias.py` existent. Le script refuse NumPy 2.x ; le workflow épingle NumPy 1.26.4 et pydynpd 0.2.2. | La contrainte de version est cohérente. Les résultats GMM individuels sont capturés comme statuts failed dans le JSON ; il faut contrôler le rapport, pas seulement le code de sortie. |
| WPIV French M3 descriptive statistics | Aucun workflow ni script correspondant n'a été localisé sous les noms de fichiers attendus dans la branche examinée. | À rattacher au chemin réel ou à la branche exacte avant modification. Ne pas créer un doublon supposé. |
| Psychobusiness NY Fed SCE external bridge validation | Aucun workflow ni script correspondant n'a été localisé sous les noms de fichiers attendus dans la branche examinée. | À rattacher au chemin réel, au schéma de correspondance et à la source SCE avant modification. Ne pas simuler une validation externe. |

## Points techniques identifiés

### 1. Déclenchement CI macro trop restrictif

Le workflow macro initial se déclenchait sur push d'une seule branche et ne définissait pas d'événement pull request. Il ne garantissait pas non plus explicitement qu'au moins un fichier `tests/test_macro_*.py` était découvert.

Actions réalisées dans cette branche de travail :
- ajout de tests unitaires pour les deux instruments CES, l'harmonisation en six catégories, la validité des probabilités, l'entropie, les agrégats pondérés, l'effectif effectif de Kish et le calendrier des vagues ;
- déclenchement sur les branches de recherche et les pull requests ;
- garde explicite contre une découverte vide de tests.

Ces tests sont des tests de fonctions. Ils ne valident pas la validité externe de la mesure ni la représentativité des données CES.

### 2. Gate de comparabilité cross-country

`scripts/audit_cross_country.py` définit les vagues attendues par une plage numérique continue :
- cohorte six pays : toutes les vagues de 4 à 81 ;
- cohorte onze pays : toutes les vagues de 28 à 81.

Un seul trou de couverture pour un pays entraîne `partially_audited`, puis l'estimation cross-country est bloquée par `validate_audit_gate`.

Ce gate est strict et potentiellement trop fort si le calendrier officiel de collecte ne garantit pas la présence de chaque pays à chaque vague. Il ne faut pas l'assouplir à l'aveugle : il faut d'abord établir un manifeste de disponibilité pays-vague à partir des métadonnées officielles CES, distinguer « vague non collectée » de « fichier manquant », puis définir la cohorte admissible avant estimation.

### 3. Cohérence de l'harmonisation C1150/C1152

Les branches n'ont pas toutes le même statut de validation de la grille :
- `main` déclare l'harmonisation inter-instruments non validée et configure l'analyse post-vague 31 ;
- la branche multivariée applique une transformation en six catégories commune.

La décision d'harmonisation doit être soutenue par le protocole WP IV et une justification du support commun. Aucun changement automatique de `validated: false` vers `true` n'est acceptable.

### 4. Limites de validation des modèles

- Le benchmark synthétique et les tests unitaires valident le comportement logiciel, pas les hypothèses économiques.
- Les diagnostics d'identification économique sont exploratoires et ne remplacent pas une stratégie d'identification causale.
- Difference-GMM est une sensibilité dynamique, pas une preuve causale ; les tests AR(2), Hansen, la prolifération instrumentale et la stabilité des résultats doivent être examinés.
- Les sorties doivent rester agrégées : aucun identifiant ni micro-enregistrement CES dans les artefacts.

## État de vérification de cette intervention

- PR PPM #1 : workflow de contrats exécuté avec succès (run 49595433908).
- PR macro audit #2 : tests et déclencheurs CI ajoutés ; aucune nouvelle exécution n'a pu être confirmée à partir des données de runs disponibles.
- Les six autres échecs rapportés ne sont pas déclarés corrigés : les journaux et identifiants de runs sources manquent pour reproduire les causes exactes.

## Conditions pour clôturer l'audit

1. Récupérer, pour chaque échec source, l'URL du run ou son identifiant et le journal du premier step en échec.
2. Exécuter la suite de tests sur la branche cible et vérifier les rapports JSON produits par les jobs lourds.
3. Construire le manifeste officiel pays-vague et valider les critères d'admissibilité.
4. Valider le protocole d'harmonisation C1150/C1152 avant toute estimation multi-période.
5. Ajouter les workflows French M3 et NY Fed SCE uniquement après identification de leurs fichiers, schémas et critères de validation réels.
6. Ne fusionner qu'après CI verte, revue des sorties agrégées et approbation scientifique.

## Mise à jour après examen du run macro #4

Le run `49597419390` (commit `2586a9ce6cf5f9592c44a3cda5f35d5568b39102`) a bien été déclenché et a échoué à l'étape `Run measurement unit tests`. Le journal montre :
- 22 tests réussis et 1 échec ;
- `tests/test_macro_features.py::test_old_instrument_harmonization` reçoit `None` ;
- la fixture C1150 de ce test totalisait 105 points, au-delà de la tolérance de 1 point appliquée par `harmonize_probabilities`.

Le comportement de production est cohérent : une allocation qui totalise 105 points doit être rejetée. La fixture a été corrigée sur la branche `research/psychobusiness-audit-remediation` (commit `a7f64841a00a50410266964eb097ab5bcd5a4863`) pour totaliser 100 points ; les proportions attendues ont été ajustées en conséquence. Aucune modification de la règle de validation des probabilités n'a été faite.

**Statut CI après correction : non vérifié.** Aucun nouveau run pull_request n'est retourné pour le commit de correction. Ne pas présenter les tests comme verts avant une exécution confirmée.

**Règle de publication :** un workflow vert signifie que la procédure logicielle a abouti ; il ne signifie pas que l'hypothèse de recherche est confirmée.


## Mise à jour — validation macro et diagnostic WPIV

### Tests macro
Le run 49599018437 est terminé avec succès. Les étapes de découverte et d’exécution des tests sont vertes. La cause du run précédent 49597419390 était une fixture C1150 totalisant 105 points ; elle a été corrigée à 100 points sans modifier la règle de validation de la fonction.

Ces tests valident les contrats logiciels, pas la validité externe de la mesure ni la représentativité des données CES.

### Pipeline WPIV reproductible
Le run 49597392595 a téléchargé les fichiers CES mensuels et trimestriels, installé les dépendances déclarées et lancé les tests scientifiques. Il s’est arrêté avant les étapes d’audit et d’estimation : trois modules (test_macro_audit, test_macro_download et test_macro_features) n’ont pas pu être importés car pytest n’était pas installé. Les autres tests exécutés dans ce run ont réussi.

Le workflow .github/workflows/wpiv-pipeline.yml a été corrigé sur research/psychobusiness-multivariate-validation (commit 23add674dc3f086c21295d3c391522c721fb4f79) pour installer explicitement pytest après requirements.txt. La nouvelle exécution n’est pas encore confirmée ; les étapes de pipeline, de diagnostics et d’audit de couverture restent donc non vérifiées.

### État actualisé
- Psychobusiness contract tests : succès vérifié sur la PR PPM #1.
- Psychobusiness macro measurement tests : succès vérifié, run 49599018437.
- WPIV reproducible pipeline : correctif de dépendance enregistré, CI après correctif non vérifiée.
- WPIV economic identification diagnostics et dynamic-panel bias sensitivity : workflows/scripts localisés, mais aucun run dédié avec rapport exploitable n’a été confirmé.
- French M3 descriptive statistics et NY Fed SCE external bridge : chemins exacts toujours non localisés ; aucun workflow fictif ajouté.

### Garde scientifique
Le gate de couverture continue pays-vague ne doit pas être assoupli avant construction d’un manifeste officiel de disponibilité. La divergence de statut C1150/C1152 entre branches doit être résolue par le protocole WPIV, pas par une modification opportuniste de configuration. Les tests logiciels et les données synthétiques ne constituent pas une validation empirique.


## Mise à jour vérifiée — 16 décembre 2026

Les journaux GitHub et l'artefact du run WPIV ont maintenant été contrôlés directement.

| Exécution | Statut final | Conclusion vérifiée |
|---|---|---|
| WPIV reproducible pipeline — run 49599603940 | completed | success |
| Macro measurement tests — run 49599018437 | completed | success |
| Weekly research code integrity — run 49604680108 | completed | success |
| Weekly research integrity — run 49604330749 | completed | failure sur la première version, ensuite corrigée |

### WPIV pipeline : cause de l'échec précédent et correction

Le run 49597392595 échouait dans la découverte des tests parce que `pytest` n'était pas installé, alors que la découverte `unittest` importait des modules de tests utilisant pytest. Le workflow a été corrigé en installant explicitement pytest. Le run 49599603940, sur le commit `23add674dc3f086c21295d3c391522c721fb4f79`, a ensuite terminé toutes les étapes : tests, pipeline français, diagnostics économiques, audit de couverture/comparabilité, estimations internationales et téléversement des rapports agrégés. Les détails empiriques sont consignés dans `docs/WPIV_RUN_49599603940_RESULTS_AUDIT.md`.

### Interprétation à ne pas perdre de vue

La CI WPIV est verte, mais H1 et H2 françaises ne sont pas soutenues dans la spécification gelée ; le test prédictif ne montre pas de gain matériel de M3 ; les associations négatives de l'entropie dans les cohortes internationales sont exploratoires et demandent réplication. Le workflow hebdomadaire de code a aussi une exécution verte sur le contenu actuel de `main), mais il ne couvre que le socle qui se trouve sur cette branche. Sa planification hebdomadaire ne devient active qu'après fusion de la PR #3 dans la branche par défaut.

Les PR #1 à #4 restent ouvertes et en brouillon au dernier contrôle. Aucune n'a été fusionnée.


---

## 9. Mise à jour opérationnelle et scientifique — 16 décembre 2026

### 9.1. Pipelines et contrôles logiciels

- Macro measurement CI : run 49599018437 terminé avec succès.
- WPIV reproducible pipeline : run 49599603940 terminé avec succès après installation explicite de pytest ; audit CES, construction des variables, descriptifs, diagnostics économiques, comparabilité et estimations ont été exécutés. Rapport : `docs/WPIV_RUN_49599603940_RESULTS_AUDIT.md`.
- Le workflow WPIV a été modifié pour réduire les déclenchements trop larges et annuler les exécutions concurrentes du même ref. Un rerun 49725982356 était encore en cours à la dernière vérification.
- Weekly research code integrity : run 49604680108 terminé avec succès sur la branche automation. PR #3 reste draft ; le déclenchement hebdomadaire ne sera actif qu'après fusion dans `main`.

### 9.2. Validations empiriques terminées

| Domaine | Run | Résultat opérationnel | Interprétation |
|---|---:|---|---|
| WPIV confirmatoire français | 49599603940 | Success | H1/H2 non soutenues dans la spécification pondérée gelée |
| Sensibilité dynamique WPIV | 49724872292 | Success | Pas de renversement ; GMM majoritairement en échec AR(2)/Hansen |
| Background–Monthly temporel 73→81 | 49724879009 | Success | Gain prédictif pour plusieurs issues, hétérogène |
| Background–Monthly LOCO démographique | 49725489963 | Success | Gain sur 4 issues/6 au-delà de la démographie |
| NY Fed SCE bridge | 49724893316 | Success | Validation externe partielle connaissance–incertitude, non causale |
| CCA bootstrap 73/76/81 | 49726847573 | Success | 199 réplications par vague ; deux premières composantes avec IC WGT positifs |
| CCA LOCO 73/76/81 | 49726853035 | Success | Deux directions positives dans 11 pays sur les trois vagues |
| CCA full loadings wave81 | 49726847606 | Success | Rapport agrégé généré |
| Connaissance financière CES | 49726995545 | Success | KR-20 = 0,462 ; pas d'échelle unidimensionnelle validée |
| Bloc confiance wave80 | 49727001894 | Success | Alpha descriptif = 0,941 ; cohérence forte |
| CFA ordinale confiance | 49727008359 | Success | Diagnostics mixtes ; invariance complète non établie |

### 9.3. Sensibilité reviewer en cours

Le run 49725222077 exécute encore les deux analyses préspécifiées :
- exclusion de la France dans les cohortes internationales ;
- exclusion des valeurs extrêmes C1120 −100/+100 dans le modèle français.

Aucun résultat ne doit être anticipé avant l'artefact final et l'audit du rapport.

### 9.4. Livre scientifique

- Six lots rédigés, 30 chapitres et deux annexes.
- Bibliographie générale dédupliquée.
- Manuscrit consolidé : `book/PSYCHOBUSINESS_MANUSCRIPT_DRAFT.md`, environ 17 900 mots.
- Assemblage automatisé vérifié par le run 49728022549.
- PR #4 ouverte en draft, non fusionnée. Relecture scientifique, vérification bibliographique finale, édition et contrôle des droits de publication restent à faire.

### 9.5. État des PR et gouvernance

Les PR #1 (prototype PPM), #2 (audit/remédiation macro), #3 (workflow d'intégrité hebdomadaire) et #4 (manuscrit) restent ouvertes et non fusionnées. Aucune fusion n'a été effectuée. Les résultats synthétiques, les tests logiciels et les pipelines verts ne sont jamais présentés comme preuve de causalité ou validation universelle.

### 9.6. Conclusion d'audit

Le dépôt MasterSpectro contient désormais un registre des preuves, des rapports de validation reproductibles, des workflows de contrôle et un manuscrit consolidé. Les résultats les plus favorables concernent les relations interblocs CCA et la valeur prédictive de certaines variables Background–Monthly. Les hypothèses confirmatoires françaises WPIV restent non soutenues, la validité des construits globaux n'est pas établie et aucune causalité n'est identifiée. Psychobusiness doit être présenté comme un programme de recherche empirique interdisciplinaire en structuration.


### 9.7. Vérification hebdomadaire sur la branche de recherche

La première exécution du workflow hebdomadaire contre la branche complète (`49728891692`) a échoué dans le test `test_old_instrument_harmonization`. La fixture C1150 du test totalisait 105 points alors que la fonction de production rejette correctement les allocations qui ne totalisent pas 100 ± tolérance. Il s'agissait d'une fixture invalide, pas d'une erreur de la fonction de mesure.

La fixture a été corrigée sur la branche de recherche par le commit `c2a80c6bf5e9d298bb700811a1f9159810a901ae` : allocation valide à 100 points et proportions attendues recalculées. La macro measurement CI du nouveau commit (run 49729106203) est terminée avec succès. Le rerun WPIV pipeline (49729106214) et les deux exécutions de l'intégrité hebdomadaire (49729141523 et 49729165664) étaient encore en cours au dernier contrôle.

Cette correction renforce la séparation entre un test logiciel défectueux et la validité de la fonction de production : la fonction a correctement rejeté la fixture non valide.

Une troisième exécution de push-validation du même workflow (run 49729171924) a également terminé avec succès sur le commit courant de la branche automation.

La PR #2 a ensuite été réconciliée avec sa branche de base : le test de tolérance a été isolé dans `tests/test_macro_tolerance.py`, tandis que `tests/test_macro_measurement.py` a été aligné sur la base courante. GitHub indique maintenant la PR #2 comme mergeable ; les tests CI de cette branche sont en cours.
