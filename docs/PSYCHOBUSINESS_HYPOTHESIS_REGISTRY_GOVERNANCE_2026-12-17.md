# Psychobusiness — gouvernance du registre des hypothèses (v0.1)

Date : 17 décembre 2026  
Statut : document de méthode ; aucune hypothèse ci-dessous n'est confirmée.

## 1. Objet

Ce registre transforme le cadre conceptuel Psychobusiness en propositions empiriquement réfutables. Il ne constitue ni une preuve de validité du modèle PBM, ni une validation d'une nouvelle discipline. Chaque entrée précise une population, une unité, une temporalité, des mesures, un modèle de référence, un estimand, des explications concurrentes, des conditions de réfutation et les données requises.

Le registre machine-readable associé est `data/registry/psychobusiness_hypotheses_v0_1.yml`.

## 2. Règles de gouvernance

1. **Une hypothèse n'est pas un résultat.** Tous les éléments de la version 0.1 sont au statut `proposed`.
2. **Définir avant de tester.** Avant inspection des résultats, figer l'échantillon cible, les variables, le codage, l'estimand, les exclusions, les covariables, les diagnostics, les comparateurs et les analyses de sensibilité.
3. **Versionner sans réécrire l'histoire.** Toute modification substantielle crée une nouvelle version. Conserver les hypothèses réfutées, non soutenues ou retirées.
4. **Distinguer les niveaux de preuve.** Association conditionnelle, contribution explicative, prédiction hors échantillon, causalité et utilité décisionnelle sont des affirmations différentes.
5. **Comparer équitablement.** Le modèle de référence et le modèle augmenté doivent utiliser les mêmes individus, la même information disponible au même moment et les mêmes règles de validation.
6. **Ne pas confondre mesure et mécanisme.** Une variable observée est un indicateur potentiel, non le construit lui-même. Les indices et scores composites nécessitent une justification théorique et une validation indépendante.
7. **Documenter les résultats négatifs.** Absence d'association, mauvaise calibration, instabilité et échec de réplication sont des résultats scientifiques à conserver.
8. **Pas de causalité par le vocabulaire.** Les termes « effet », « influence » ou « déterminant » ne sont pas utilisés comme conclusions causales sans stratégie d'identification défendable.

## 3. Hiérarchie des affirmations

| Niveau | Affirmation admissible | Preuve minimale |
|---|---|---|
| H0 | Mesure disponible et documentée | Questionnaire, codebook, provenance et audit |
| H1 | Association conditionnelle | Modèle défini, diagnostics, incertitude, spécification transparente |
| H2 | Contribution explicative incrémentale | Comparaison équitable sur échantillon identique, métriques et sensibilités |
| H3 | Prédiction prospective | Outcome ultérieur, séparation temporelle, validation hors échantillon |
| H4 | Effet causal | Identification, hypothèses explicites et analyses de sensibilité |
| H5 | Utilité décisionnelle | Évaluation d'impact ou utilité nette dans un contexte d'usage réel |

Un résultat H1 ne donne pas automatiquement accès à H2 ; H2 ne démontre pas H3 ou H4. Une performance prédictive ne démontre pas qu'un mécanisme psychologique est causal.

## 4. Première famille d'hypothèses : Afrobarometer Togo R10

Les hypothèses PBM-TG-R10-H01 à H04 sont des propositions d'analyse transversale. Elles peuvent tester des associations et, sous conditions, une contribution explicative incrémentale. Elles ne testent pas la capacité à prévoir une économie nationale future.

- **H01 :** Q6 (attentes subjectives sur l'économie nationale au cours des 12 prochains mois) est associée à Q4A (évaluation subjective actuelle de l'économie nationale). Q6 n'est pas une mesure de la performance économique future effectivement réalisée.
- **H02 :** le Lived Poverty Index peut apporter une information complémentaire sur l'évaluation nationale, au-delà des covariables économiques et sociales mesurées. Le LPI ne doit pas être présenté comme revenu monétaire ou taux officiel de pauvreté monétaire.
- **H03 :** le LPI peut apporter une information distincte de Q4B, l'évaluation subjective de l'économie personnelle. Le chevauchement conceptuel entre ces mesures doit être examiné.
- **H04 :** les items de confiance institutionnelle Q37 et les items de performance gouvernementale perçue Q47 peuvent être associés. Ils doivent d'abord être étudiés au niveau des items ; aucune échelle composite n'est présumée valide.

Les hypothèses exactes, les alternatives et les critères de réfutation sont définis dans le YAML. Les familles d'items ne doivent pas être agrégées mécaniquement.

### Limite de données

Le questionnaire et le codebook permettent d'établir une correspondance initiale des variables. Le microjeu de données officiel n'est pas encore disponible dans l'environnement du projet. Les variables de plan de sondage, de pondération et de variance doivent être authentifiées à partir de la documentation et du fichier avant toute inférence. En conséquence, aucune estimation, p-value, performance de modèle ou conclusion empirique n'est rapportée.

## 5. Hypothèse prospective distincte

PBM-TG-R10-H05 formule une question de recherche future : les mesures psychologiques et sociales améliorent-elles la prédiction hors échantillon d'un comportement économique observé ultérieurement, au-delà d'un modèle économique de référence ?

Cette question exige un panel ou une cohorte prospective, un comportement primaire défini à l'avance, des mesures de base antérieures au résultat, un suivi documenté et une validation temporelle ou externe. Le Round 10 transversal ne peut pas répondre à cette question.

## 6. Critères de qualité pour chaque test

Avant de qualifier un test de recevable, vérifier et archiver :

- provenance, licence, version, date d'accès et empreinte cryptographique des données ;
- questionnaire, codebook, univers, filtres, catégories de non-réponse et règles de construction ;
- population cible, unité d'analyse, plan d'échantillonnage, pondérations et variance ;
- traitement des données manquantes et comparaison des échantillons analytiques ;
- spécification complète du benchmark et du modèle augmenté ;
- diagnostics des hypothèses statistiques et analyses de sensibilité ;
- incertitude, tailles d'effet et métriques adaptées à la question ;
- script exécutable, environnement logiciel, journaux et rapport reproductible.

Pour une analyse prédictive, ajouter : séparation temporelle, prévention des fuites, validation hors échantillon, calibration, comparaison à une référence naïve et stabilité entre sous-groupes pertinents.

## 7. Décisions de gouvernance

Une hypothèse peut être soutenue, non soutenue, réfutée ou retirée. Ces statuts doivent refléter les résultats et les limites, jamais l'intérêt commercial ou éditorial. Une hypothèse non soutenue n'est pas supprimée pour améliorer le récit du projet. Les conclusions du livre et les fonctions du logiciel doivent être synchronisées avec les niveaux de preuve réellement atteints.

## 8. Prochaine porte scientifique

La prochaine étape empirique n'est pas d'ajouter davantage d'hypothèses spéculatives. Elle consiste à obtenir le fichier officiel Togo R10, authentifier le plan de sondage et les variables, exécuter l'audit reproductible, puis figer un plan d'analyse avant d'examiner les résultats. En parallèle, concevoir le protocole prospectif nécessaire à H05 sans prétendre que les données transversales le remplacent.
