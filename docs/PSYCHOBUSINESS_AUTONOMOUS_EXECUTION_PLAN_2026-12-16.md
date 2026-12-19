# Plan d'exécution autonome — Psychobusiness
**Date de cadrage :** 16 décembre 2026  
**Dépôt de référence :** `MasterSpectro/psychobusiness_wpiv`  
**Statut :** plan opérationnel versionné ; ce document ne certifie aucun résultat scientifique.

## Décision directrice
La progression théorique, mathématique, logicielle et expérimentale de Psychobusiness ne dépend pas de la disponibilité complète des identifiants du plan de sondage Afrobarometer. Le Round 10 Togo reste un pilote transversal exploratoire. Toute inférence tenant compte du plan complexe attend la confirmation des PSU, strates, poids et informations de variance.

## Invariants de gouvernance
1. Ne jamais pousser directement sur `main` depuis ce chantier.
2. Ne jamais fusionner automatiquement une pull request.
3. Ne pas modifier les analyses confirmatoires WPIV/CES ni leur gel scientifique.
4. Ne jamais reconstruire un identifiant PSU ou une strate à partir de RESPNo, d'un lieu approximatif ou d'une variable proxy.
5. Ne jamais publier de microdonnées, d'identifiants individuels ou de secrets dans Git.
6. Étiqueter chaque résultat : théorique, démonstration mathématique, simulation, exploratoire, empirique, confirmatoire ou non validé.
7. Les simulations démontrent le comportement du logiciel sous des mécanismes déclarés ; elles ne démontrent pas la validité empirique de Psychobusiness.
8. Les résultats négatifs, échecs, limites et changements de spécification doivent être conservés.

## Flux de travail indépendants d'Afrobarometer
### A. Fondements et littérature
- Maintenir un registre des concepts, définitions opérationnelles, hypothèses et prédictions réfutables.
- Comparer explicitement Psychobusiness aux disciplines voisines : économie comportementale, psychologie économique, économie subjective, économétrie, psychométrie, sociologie économique et science des données.
- Vérifier les références, DOI, versions et portée réelle des articles ; distinguer métadonnées vérifiées et texte intégral examiné.
- Ne revendiquer une originalité qu'après comparaison systématique avec les travaux antérieurs.

### B. Formalisation mathématique
- Définir unités d'analyse, variables, estimands, horizons, information disponible et hypothèses.
- Documenter les conditions d'identifiabilité, les hypothèses d'existence/unicité et les cas de non-identification.
- Distinguer prédiction, association, mesure, mécanisme et causalité.
- Fournir contre-exemples et conditions d'échec pour chaque proposition mathématique.
- Ne pas transformer une définition ou une notation en théorème sans démonstration.

### C. Méthodes et modèles
- Comparer systématiquement les références naïves, M0 et les blocs incrémentaux M1–M3.
- Ajouter les familles de modèles uniquement avec justification, comparateur crédible et protocole préspécifié.
- Imbrication de la sélection, de l'imputation, de la standardisation et du réglage dans les plis d'entraînement.
- Conserver les mêmes observations, origines et horizons entre modèles comparés.
- Rapporter scores par cible, calibration, incertitude, stabilité, dégradation et ablations.
- Ne pas supposer qu'un modèle complexe, latent, multi-tâches ou combiné est supérieur.

### D. Simulation et falsification
- Définir explicitement les mécanismes générateurs, tailles d'effet, bruit, dépendances, valeurs manquantes et ruptures.
- Exécuter des expériences multi-seeds reproductibles avec graines, versions et empreintes consignées.
- Mesurer récupération du mécanisme, faux positifs, faux négatifs, biais, couverture, calibration et robustesse.
- Inclure des scénarios nuls, adversariaux et de transfert négatif.
- Réserver un holdout final et ne pas l'utiliser pour choisir les modèles.
- Ne pas interpréter la réussite d'un test unitaire comme une preuve scientifique.

### E. Données empiriques indépendantes
- Prioriser les sources documentées et légalement accessibles : séries macroéconomiques officielles, enquêtes ménages et données internationales.
- Créer un registre par source : propriétaire, licence, unité, période, fréquence, géographie, variables, poids, plan, qualité et restrictions.
- Distinguer coupes transversales, répétitions transversales et véritables panels.
- Pour chaque étude, préenregistrer question, cible, prédicteurs, estimand, comparateurs, validation et critères d'arrêt.
- N'effectuer aucune affirmation temporelle si la structure des données ne fournit pas une observation future admissible.

## Voie Afrobarometer — pilote exploratoire
- Exploiter le questionnaire, le codebook et les métadonnées vérifiées pour affiner le dictionnaire de variables.
- Auditer les modalités textuelles et les non-réponses selon les règles officielles ; ne pas convertir les libellés arbitrairement.
- Ne pas calculer l'indice de pauvreté vécue sans reproduire sa définition officielle.
- Ne pas effectuer de split PSU sans identifiant de grappe authentifié.
- Ne pas assimiler RESPNo ou LOCATION.LEVEL.1 à une PSU.
- Demander à Afrobarometer/CROP : identifiant PSU pseudonymisé, strates exactes, informations de variance, correspondance CSV/SAV des poids et poids recommandé selon l'estimand.
- À réception, vérifier provenance, version, empreinte, dictionnaire, valeurs manquantes et cohérence CSV/SAV avant analyse.
- Tant que les informations manquent, poursuivre uniquement les analyses descriptives et exploratoires explicitement limitées ; aucune inférence design-based.

## Automatisation et contrôles qualité
Chaque modification scientifique doit déclencher, lorsque le code concerné est touché :
1. compilation syntaxique ;
2. tests unitaires déterministes ;
3. tests des contrats de données et de provenance ;
4. tests des cas limites et scénarios adversariaux ;
5. benchmarks synthétiques reproductibles ;
6. audit des fuites temporelles et géographiques ;
7. génération d'artefacts agrégés sans données individuelles ;
8. rapport de validation et empreinte SHA-256 ;
9. revue humaine avant toute fusion ou revendication confirmatoire.

Les workflows GitHub sont des outils de contrôle logiciel. Ils ne constituent pas des agents persistants et ne doivent pas être décrits comme tels. Toute automatisation externe doit respecter permissions minimales, journaux, limites de coût, reprises contrôlées et points d'approbation humaine.

## Portes de validation
| Porte | Critère de sortie | Statut au cadrage |
|---|---|---|
| G0 — Gouvernance | branches séparées, provenance et limites documentées | En place, à auditer continuellement |
| G1 — Fondements | concepts et hypothèses réfutables, revue critique | En cours |
| G2 — Mathématiques | définitions, preuves et contre-exemples vérifiés | En cours |
| G3 — Logiciel | tests, contrats, reproductibilité et audit | En cours |
| G4 — Simulations | DGP adversariaux, multi-seeds, holdout et rapports | En cours |
| G5 — Empirique indépendant | au moins une réplication sur données réelles admissibles | À réaliser |
| G6 — Afrobarometer design-based | PSU/strates/poids et variance officiellement documentés | Bloqué par métadonnées externes |
| G7 — Synthèse scientifique | réplications, limites, revue externe et reproductibilité | À réaliser |

## Définition de « terminé »
Le programme ne sera pas déclaré terminé par la seule réussite des workflows ou par la rédaction du livre. La clôture exige :
- théorie clairement délimitée et comparée aux disciplines voisines ;
- propositions mathématiques démontrées ou explicitement présentées comme hypothèses ;
- logiciels et données de test reproductibles ;
- validations indépendantes et hors échantillon sur données réelles ;
- résultats négatifs et limites publiés ;
- distinction stricte entre prédiction, explication et causalité ;
- réplication indépendante et revue scientifique externe ;
- manuscrit final cohérent avec les preuves effectivement obtenues.

**Décision :** poursuivre immédiatement les chantiers G1 à G5 sans attendre G6. La porte G6 reste séparée et se rouvrira lorsque les métadonnées officielles manquantes seront obtenues.

## Priorité empirique actualisée — 17 décembre 2026

La priorité d'exécution est désormais la preuve empirique : qualité des mesures, validité des construits, comparaison aux modèles économiques de référence, puis réplication indépendante. Le protocole opérationnel détaillé est versionné dans [PSYCHOBUSINESS_EMPIRICAL_VALIDATION_PROTOCOL_2026-12-17.md](PSYCHOBUSINESS_EMPIRICAL_VALIDATION_PROTOCOL_2026-12-17.md).

Cette priorité ne rouvre pas le WPIV/CES confirmatoire gelé. Elle organise des travaux distincts : audit des mesures CES, réplication hors échantillon des deux ponts CCA comme associations provisoires, pilote transversal Afrobarometer Togo sous les limites de plan documentées, et comparaison prédictive seulement lorsque des données temporelles admissibles existent. Les simulations restent des validations de mécanismes logiciels, jamais des preuves empiriques.

## Afrobarometer Togo R10 — audit documentaire accompli (17 décembre 2026)

Le questionnaire français et le codebook Togo R10 ont été inspectés. Le crosswalk questionnaire-codebook et les limites du plan de sondage sont consignés dans `data/afrobarometer_togo_r10_measurement_crosswalk_2026-12-17.md`; le registre machine-readable est `data/registry/afrobarometer_togo_r10_2026-12-17.yml`.

La page officielle Afrobarometer confirme la disponibilité du fichier pays en SAV et CSV : https://www.afrobarometer.org/survey-resource/togo-round-10-data-2024/. Les liens directs ont été enregistrés dans le registre. Le téléchargement n'a pas abouti dans l'environnement d'exécution (limitation réseau) ; aucun fichier microdonnées brut n'est donc disponible localement. Le prochain calcul empirique sur Togo reste bloqué jusqu'à l'obtention de ce fichier et de ses métadonnées exactes.

Le questionnaire/codebook permettent déjà de définir Q6 comme anticipation subjective ordinale à 12 mois, Q4A/Q5A comme items d'évaluation macroéconomique distincts, et Q7A–Q7E/LPI comme mesures d'expériences matérielles. Le pilote reste transversal : pas de prédiction temporelle, pas de causalité. L'identifiant PSU doit être authentifié ; il ne sera pas reconstruit depuis les variables administratives.

## Togo R10 — crosswalk B1 et audit logiciel (17 décembre 2026)

Le crosswalk est étendu aux contrôles de référence documentés : âge Q1, sexe Q101, instruction Q96, statut d'emploi Q94A, occupation Q94B, région REGION et milieu URBRUR. Le modèle de référence B1 doit conserver les variables dans leur nature et leur granularité natives ; aucune variable de revenu monétaire direct n'est encore confirmée dans le noyau de contrôle.

Le script `scripts/afrobarometer_togo_r10_audit.py` et ses tests dédiés sont enregistrés. Ils séparent les domaines de réponse et les codes spéciaux par variable, notamment le fait que les codes 8/9 sont des non-réponses pour certains items mais des réponses substantielles pour Q96 et Q94B. Le script interdit de considérer la seule présence de champs PSU/strates/poids comme une validation du plan.

Le workflow GitHub Actions `.github/workflows/afrobarometer-togo-r10-audit.yml` a été créé pour récupérer temporairement le CSV officiel et publier un rapport agrégé sans microdonnées. Aucun run CI concluant n'a été observé dans les vérifications disponibles ; l'exécution réelle du téléchargement et des tests reste donc non vérifiée.

Le plan d'analyse du pilote transversal est préspécifié dans `docs/PBM_TOGO_R10_PREANALYSIS_PLAN_2026-12-17.md`. Il fixe Q6 comme cible subjective, H1–H3 comme hypothèses principales, les modèles B0/B1/P1/P2/P3, les contrôles socio-économiques, le traitement des non-réponses et l'interdiction de revendiquer une prévision temporelle à partir de cette coupe transversale. Le script d'audit couvre aussi désormais les variables LivedPoverty et LivedPoverty_CAT.

Le crosswalk Togo inclut également les items Q47A–Q47E de perception de la performance gouvernementale sur l'économie, l'emploi, les prix, la pauvreté et les inégalités, ainsi que Q37A–Q37F de confiance institutionnelle. Ces blocs sont exploratoires et les items restent séparés. Le plan d'analyse v0.2 fixe P4/P5 comme comparaisons secondaires distinctes, sans score latent ou composite présumé valide.

**CI non concluante :** les exécutions 9, 10 et 15 du workflow Togo R10 ont échoué. Les journaux et artifacts n'ont pas été récupérables via l'API GitHub disponible ; la cause n'est donc pas attribuée. Le workflow a été renforcé pour enregistrer les diagnostics dès le début du job, mais aucune exécution réussie n'est confirmée. Aucun résultat de microdonnées n'est revendiqué.


## Fondements scientifiques et exigences logicielles — 17 décembre 2026

Le cadre scientifique général est désormais formalisé dans `docs/PSYCHOBUSINESS_SCIENTIFIC_FOUNDATIONS_AND_FALSIFIABILITY_2026-12-17.md`. Il définit le programme comme une recherche interdisciplinaire en construction, précise l'objet d'étude, les niveaux d'analyse, les distinctions de mesure et les critères de réfutation. Il interdit de confondre association, causalité et prévision, et fixe une échelle de preuve allant de la qualité des mesures à la réplication et à l'utilité décisionnelle.

Les exigences du logiciel sont spécifiées dans `docs/PSYCHOBUSINESS_SOFTWARE_SCIENTIFIC_REQUIREMENTS_2026-12-17.md`. Le produit cible doit relier données, dictionnaire, construits, hypothèses, scripts, benchmarks et rapports par une traçabilité versionnée. Les statuts de preuve doivent être attachés à un contexte, un échantillon et une version ; aucun « score universel » ni label « validé » automatique n'est autorisé.

**CI Togo R10 — run 18 :** le push du 17 décembre 2026 a déclenché le workflow (run ID `50060628384`), mais le job s'est terminé en échec. L'API n'a retourné aucun artifact et les journaux du job sont indisponibles (BlobNotFound). La cause exacte reste inconnue. Il ne s'agit ni d'un test réussi ni d'une validation des microdonnées. Une correction doit s'appuyer sur des journaux accessibles ou une reproduction locale, pas sur une supposition.


## Formalisation et manuscrit scientifique — 17 décembre 2026

Deux livrables complémentaires sont ajoutés : `docs/PSYCHOBUSINESS_FORMALISATION_MINIMALE_ET_ESTIMANDS_2026-12-17.md` définit les niveaux d'analyse, les distinctions entre association, valeur explicative incrémentale et prédiction prospective, les formes de modèles selon le type de résultat et les conditions de réfutation. Il traduit le pilote Togo R10 en un test d'attentes subjectives ordinales, sans assimiler Q6 à une performance économique future réalisée.

`docs/PSYCHOBUSINESS_BOOK_SCIENTIFIC_MANUSCRIPT_ARCHITECTURE_2026-12-17.md` établit une architecture de livre alignée sur les preuves : état de l'art, cadre proposé, mesure, méthodes, études empiriques, logiciel et applications. Les chapitres de résultats ne seront renseignés qu'après exécution vérifiée des analyses. Le manuscrit doit préserver les résultats nuls et distinguer les connaissances établies des propositions PBM.

Les commits correspondants sont `59883dd` (formalisation) et `edef62b` (architecture éditoriale). La recherche de runs Actions associés à ces commits n'a retourné aucune exécution ; aucune réussite CI n'est revendiquée.


## Registre des construits et validation externe — 17 décembre 2026

Le registre initial des construits et mécanismes concurrents est disponible dans `docs/PSYCHOBUSINESS_CONSTRUCT_REGISTRY_AND_COMPETING_MECHANISMS_2026-12-17.md`. Il interdit de rebaptiser des concepts établis comme s'ils étaient nouveaux, de fusionner des items hétérogènes sans modèle de mesure et de confondre attentes subjectives, ressources objectives, intentions, comportements et résultats.

Le protocole de validation externe et de réplication est disponible dans `docs/PSYCHOBUSINESS_EXTERNAL_VALIDATION_AND_REPLICATION_PROTOCOL_2026-12-17.md`. Il sépare reproductibilité informatique, validation temporelle, validation géographique/populationnelle, réplication conceptuelle et validation prospective. Il exige une fiche de comparabilité et une justification de l'estimand avant toute harmonisation de sources (Afrobarometer, INSEED/EHCVM, Global Findex, BCEAO, Banque mondiale ou données nationales).

**Nouvelle règle de décision :** ne pas rechercher une base « plus grande » avant d'avoir défini la question, le résultat, le construit et l'horizon. La sélection des données est pilotée par l'estimand, non par la disponibilité apparente d'un fichier. Une réplication qui échoue reste un résultat à publier et peut conduire à réduire le domaine de validité du programme.

Commits : `4cfe49a` (registre des construits) et `10b43d1` (protocole de réplication). Aucun résultat empirique ou statut de validation n'est revendiqué par ces documents.


## Registre formel des hypothèses — 17 décembre 2026

Le registre versionné `data/registry/psychobusiness_hypotheses_v0_1.yml` et sa gouvernance `docs/PSYCHOBUSINESS_HYPOTHESIS_REGISTRY_GOVERNANCE_2026-12-17.md` traduisent le programme en cinq propositions réfutables. H01–H04 concernent des associations transversales Togo R10 (attentes nationales et évaluations actuelles ; pauvreté vécue ; évaluation personnelle ; confiance et performance perçue). H05 est explicitement prospective et ne peut être testée avec la coupe transversale R10.

Toutes les hypothèses restent au statut `proposed`. Le registre précise populations, unités, temporalités, mesures, modèles de référence et augmentés, estimands, explications concurrentes, hypothèses d'identification, critères de réfutation et données requises. Les scores composites ne sont pas présumés valides ; les items Q37 et Q47 restent distincts. Q6 est une attente subjective et non une mesure de performance économique future réalisée.

La gouvernance établit une hiérarchie entre mesure, association, contribution explicative, prédiction prospective, causalité et utilité décisionnelle. Les modèles comparés devront employer les mêmes échantillons et ensembles d'information. Les résultats négatifs et les versions antérieures seront conservés.

Commits : `64aa46c` (registre YAML) et `8a6e631` (gouvernance). Ces livrables formalisent le programme de test ; ils ne constituent pas des résultats empiriques. Le blocage microdonnées Togo R10 demeure.


## Protocole de comparaison équitable des modèles — 17 décembre 2026

Le protocole détaillé est consigné dans `docs/PSYCHOBUSINESS_FAIR_MODEL_COMPARISON_PROTOCOL_2026-12-17.md`, avec sa version machine-readable `data/registry/psychobusiness_model_comparison_protocol_v0_1.yml`.

Il fixe une architecture B0 (référence nulle), B1 (benchmark économique et matériel crédible), B2 (B1 augmenté d'un bloc psychologique/social préspécifié), B3 (interactions théoriquement justifiées) et B4 (benchmark externe comparable). Les comparaisons doivent porter sur la même cible, le même échantillon, la même information, les mêmes poids et le même protocole de validation.

Pour Togo R10, les comparaisons TG-A à TG-E déclinent les hypothèses enregistrées autour de Q4A, Q6, Q4B, LPI, Q37 et Q47. Les items de confiance et de performance restent distincts ; l'algorithme LPI doit être reproduit. Le plan de sondage n'étant pas encore authentifié, aucune inférence représentative design-based n'est autorisée.

Le protocole sépare explicitement contribution explicative transversale et prédiction prospective. Cette dernière exige une cible ultérieure observable, une séparation temporelle, un jeu de test non consulté, la prévention des fuites et une réplication indépendante. Aucun seuil universel de taille d'échantillon ou d'amélioration n'est imposé sans justification liée à l'usage.

Commits : `daf1468` (protocole méthodologique) et `f057f9d` (registre machine-readable). Ces spécifications ne sont pas des résultats empiriques.


## Comparaison équitable et contrat logiciel — 17 décembre 2026

Le protocole `docs/PSYCHOBUSINESS_FAIR_BENCHMARK_COMPARISON_PROTOCOL_2026-12-17.md` et son registre machine-readable `data/registry/psychobusiness_benchmark_comparisons_v0_1.yml` définissent la comparaison entre B0, B1 et les blocs augmentés P1/P2/P3. Ils séparent association transversale, contribution explicative incrémentale et prédiction prospective. Le protocole impose un échantillon commun pour les comparaisons d'ajustement, une information identique au moment de prédiction, des traitements confinés aux plis d'entraînement et une interprétation calibrée au niveau de preuve.

Le contrat logiciel `docs/PSYCHOBUSINESS_SOFTWARE_COMPARISON_ENGINE_CONTRACT_2026-12-17.md` définit les entrées, contrôles bloquants, sorties JSON agrégées, interface CLI cible et tests d'acceptation du futur moteur de comparaison. Il s'agit d'une spécification, non d'une fonctionnalité déclarée implémentée. La prochaine étape de développement est l'inventaire du code réellement présent, puis l'implémentation du contrat de comparabilité et des tests synthétiques, sans dupliquer le script d'audit Togo existant.

Commits : `d74c400` (protocole), `d5b27dc` (registre des comparaisons), `ebacbc7` (contrat logiciel). Aucun résultat empirique ni succès CI n'est revendiqué.


## Audit de faisabilité H05 et sélection du CES — 18 décembre 2026

L'audit documentaire est versionné dans `docs/PSYCHOBUSINESS_H05_DATASET_FEASIBILITY_AUDIT_2026-12-18.md`. Il identifie le Consumer Expectations Survey de la BCE comme meilleur candidat actuel à la première phase de faisabilité prospective : les microdonnées sont organisées en modules de fond, mensuel et trimestriel ; l'identifiant individuel A0010 et l'identifiant de vague A0030 permettent le chaînage ; les variables de fond B4020 (horizon de planification), B4050 (attitudes face au risque) et B4100 (confiance généralisée) sont documentées ; Q4011 mesure les demandes de crédit déclarées sur les trois mois précédents dans le module trimestriel.

Cette conclusion est une faisabilité documentaire, non une validation empirique. Le protocole candidat consiste à tester si les items psychosociaux de fond améliorent la prédiction d'une demande de crédit ultérieure au-delà d'un benchmark économique comprenant ressources, emploi, dette/liquidité, comportement antérieur et contexte. Les items restent séparés ; aucun score latent n'est présumé valide. La demande de crédit est un comportement autodéclaré, pas une preuve d'obtention de prêt ou de bien-être.

La BCE interdit l'utilisation commerciale des microdonnées CES et toute tentative de désanonymisation. Toute diffusion commerciale de résultats dérivés dans un logiciel ou livre payant nécessite une clarification/autorisation écrite préalable ; aucune microdonnée ne doit être ajoutée au dépôt.

EHCVM Togo 2018/19 et 2021/22 restent des sources potentielles de réplication, mais la présence de deux vagues saisonnières et de grappes communes ne démontre pas le suivi des mêmes ménages entre éditions. L'identifiant de panel et les transitions doivent être authentifiés dans les fichiers et documents techniques. Afrobarometer R10 reste transversal et exploratoire, donc inadéquat pour tester H05 prospectivement.

**Décision :** passer à l'audit des microdonnées CES uniquement après obtention licite des fichiers et vérification des restrictions d'usage. Vérifier identifiants, continuité des répondants, attrition, effectifs de transition, périodes de référence, poids longitudinaux éventuels et fréquence de la cible. Si ces conditions échouent, déclarer la cible non testable dans ce jeu de données. Aucun résultat prédictif n'est revendiqué.


## Clôture de la vérification documentaire des hypothèses — 18 décembre 2026

La phase de vérification conceptuelle et bibliographique des hypothèses actuellement recensées est clôturée par la synthèse `docs/PSYCHOBUSINESS_HYPOTHESIS_VERIFICATION_CLOSURE_2026-12-18.md`.

Décisions :
- H01, H02 et H04 restent des analyses transversales exploratoires, sans prétention causale ou d'originalité.
- H03 est fusionnée à H02 comme test d'information incrémentale.
- H05 reste la question centrale de valeur prédictive ajoutée, mais n'est ni testée ni validée.
- Aucune des propositions PH-09 à PH-96 ne justifie actuellement le statut d'hypothèse originale autonome ; les dix pistes provisoires ont été réaffectées à des modules conditionnels, variables candidates, benchmarks ou règles de méthode.
- Cette élimination est documentaire/conceptuelle et ne doit jamais être présentée comme réfutation empirique des propositions non testées.
- Aucun nouvel élargissement du registre n'est autorisé sans construit distinct, indicateur valide, prédiction discriminante, données adaptées et protocole réfutable.

**Ordre de travail :** ne pas engager l'audit technique CES avant la clôture documentaire des hypothèses (désormais accomplie). La prochaine étape est un protocole empirique H05, précédé de la vérification licite de l'accès aux données ; aucune simulation ne pourra remplacer la preuve empirique.


## Intégration de la dimension historique, socio-économique et culturelle — 19 décembre 2026

Le cadre dédié est versionné dans `docs/PSYCHOBUSINESS_HISTORICAL_SOCIOECONOMIC_CULTURAL_DYNAMICS_2026-12-19.md`. Il organise les trajectoires historiques, les structures socio-économiques, les normes et pratiques culturelles, les mécanismes psychologiques, les comportements observés et les transformations collectives. Il distingue transmission, persistance, adaptation, rétroaction institutionnelle, chocs, ruptures et hétérogénéité.

Cette extension est un cadre de recherche et de mesure, non une nouvelle hypothèse fondamentale ni une preuve d'originalité. Les littératures de l'histoire économique, de la transmission culturelle et du changement institutionnel montrent que ces mécanismes sont déjà étudiés. Les comparaisons doivent tenir compte de la comparabilité temporelle, de l'invariance des mesures, des niveaux d'observation, de l'endogénéité et du problème âge-période-cohorte.

Le PPM devra comparer les blocs historiques/culturels à un benchmark économique et démographique sur une information disponible à la date de prédiction, avec validation temporelle, évaluation par sous-groupe et réplication indépendante. Les données transversales répétées ne seront pas qualifiées de panel individuel. Le CES peut éclairer des séquences prospectives limitées mais ne suffit pas à mesurer une évolution culturelle intergénérationnelle de longue durée. Afrobarometer R10 demeure transversal/exploratoire ; le suivi interédition EHCVM reste à authentifier.

Aucun code PPM ni aucune analyse confirmatoire WPIV/CES n'a été modifié dans ce lot. Aucune microdonnée n'a été consultée ou téléversée. Aucun test logiciel n'est revendiqué pour ce changement documentaire. La prochaine étape est l'inventaire des documents et registres existants pour éviter les doublons, puis une matrice bibliographique et un dictionnaire de mesures avec provenance, temporalité et niveau d'observation.


## Élimination des chevauchements théoriques — 19 décembre 2026

La cartographie critique des disciplines voisines et les prétentions éliminées sont consignées dans `docs/PSYCHOBUSINESS_THEORY_OVERLAP_ELIMINATION_2026-12-19.md`. Elle s'appuie sur les travaux déjà versionnés dans PR #60 et #61 : elle ne rouvre pas les hypothèses H01–H05, ne crée pas de nouvelle hypothèse fondamentale et ne duplique pas le cadre historique/culturel.

Décision : économie comportementale, psychologie économique, apprentissage social, transmission culturelle, histoire économique, sociologie économique, économétrie, psychométrie et systèmes complexes sont traités comme des littératures et méthodes établies à emprunter. Sont éliminées les prétentions selon lesquelles leur simple assemblage créerait une discipline nouvelle, le PPM serait déterministement prédictif, les variables psychosociales amélioreraient nécessairement les modèles, une prédiction établirait la causalité ou une simulation validerait une théorie.

Le positionnement prudent reste celui d'un programme de recherche interdisciplinaire en construction. L'éventuelle contribution originale devra être définie après un test comparatif prospectif H05, une validation hors échantillon et une réplication indépendante. Cette revue est ciblée, non systématique ; les références dont seul le résumé/métadonnée a été examiné ne sont pas présentées comme lecture intégrale.

Aucun code, aucune microdonnée et aucune analyse confirmatoire WPIV/CES n'ont été modifiés. Aucun test logiciel n'est revendiqué pour ce lot documentaire. La revue scientifique externe demeure requise.


## Audit d'originalité du PPM V2 — 19 décembre 2026

Rapport : `docs/PSYCHOBUSINESS_PPM_ORIGINALITY_AUDIT_2026-12-19.md`. L'inspection croisée des PR #54–#58, du code `multivariate_engine.py` et du comparateur temporel établit une conclusion négative importante : aucune nouveauté algorithmique propre au PPM V2 n'est démontrée. Ridge, group lasso multi-sorties, sélection de variables, validation temporelle imbriquée et propagation Monte-Carlo conditionnelle sont des méthodes/outils existants. Les propriétés mathématiques de #55 établissent la cohérence de l'estimateur sous hypothèses, non une nouvelle méthode.

Limite d'architecture : `PanelRow` et le comparateur imposent une séquence de temps strictement croissants et uniques ; le moteur inspecté n'est donc pas un panel multi-unités ni un modèle multiniveau. Le group lasso partage le support des prédicteurs mais ne modélise pas la covariance résiduelle et n'identifie pas de facteur latent commun. Les noms de variables psychologiques dans les DGP ne constituent pas une validation de construits réels.

Vérification CI des commits existants : PR #55 (run 50047853528) succès ; PR #56 (runs 50048435245 et 50048435270) succès ; PR #58 (runs 50053494161 et 50053494194) succès. Ces workflows couvrent tests logiciels et simulations synthétiques, pas validation empirique. PR #54 et #57 n'ont pas retourné de workflow associé à leur tête lors de cette vérification. Aucun nouveau test logiciel n'a été exécuté par ce lot documentaire.

Décision de suite : fixer d'abord l'unité et l'estimand (série agrégée, panel ménage/individu, panel entreprise ou multi-niveau), puis choisir des benchmarks pertinents, vérifier les construits et tester H05 sur données autorisées. L'audit CES reste documentaire et la restriction non commerciale nécessite clarification écrite avant usage des résultats dérivés dans un produit payant. Aucune microdonnée, aucune analyse confirmatoire WPIV/CES et aucun code PPM n'ont été modifiés.


## Contrat G0 — unité d'analyse et estimand H05 — 19 décembre 2026

Spécification : `docs/PSYCHOBUSINESS_H05_UNIT_AND_ESTIMAND_CONTRACT_2026-12-19.md`. Décision méthodologique : séparer le prototype de prévision d'une séquence agrégée du moteur nécessaire à une prévision d'événement individuel/ménage. L'estimand H05 candidat est une probabilité de demande de crédit autodéclarée à la vague trimestrielle suivante, conditionnelle aux informations disponibles à l'origine, uniquement si l'identifiant CES suit réellement la même unité et si les fenêtres de référence ne se chevauchent pas.

Le document traite explicitement l'ambiguïté entre identifiant de répondant et résultat déclaré au niveau du ménage, les dates de référence, l'attrition, les poids, les restrictions BCE, les benchmarks binaires, la calibration et les portes G0.1–G0.7. Le moteur PPM V2 actuel n'est pas réutilisé tel quel : il ne prend pas en charge un panel multi-unités ni une cible binaire. Un module séparé ne sera développé qu'après admissibilité des données et clarification écrite des usages permis.

Aucune microdonnée n'a été accédée ni téléversée ; aucun code, aucun test logiciel ni aucune analyse confirmatoire WPIV/CES n'a été modifié. Ce lot est une spécification, non une validation empirique.


## Standard de reporting — tailles d'effet et IC — 19 décembre 2026

Document : `docs/PSYCHOBUSINESS_EFFECT_SIZE_AND_CI_REPORTING_STANDARD_2026-12-19.md`. Décision méthodologique proposée : placer les tailles d'effet et leurs intervalles de confiance (généralement 95 %) au premier plan, plutôt que d'utiliser la valeur p comme filtre de vérité ou critère principal. Les valeurs p peuvent rester complémentaires ; elles ne quantifient ni l'ampleur ni l'importance pratique d'un résultat.

Le standard exige de rapporter l'estimand, l'unité, l'effet dans une échelle interprétable, l'IC et sa méthode, l'effectif analysé, les données manquantes, les ajustements/pondérations, les diagnostics et la pertinence substantielle. Il distingue les IC de paramètres, les IC de performance moyenne et les intervalles de prédiction. Il prévoit des tailles d'effet adaptées aux variables continues, binaires, ordinales et aux interactions ; pour les comparaisons prédictives, il privilégie les différences appariées de scores hors échantillon (Brier/log loss, notamment) avec une incertitude calculée en respectant dépendance temporelle, grappes et plan d'enquête.

La règle interdit d'interpréter mécaniquement l'exclusion ou l'inclusion de zéro, demande de préspécifier les seuils d'intérêt et les analyses principales, et de traiter la multiplicité. Elle ne transforme pas des IC étroits en preuve de validité de mesure ou de causalité. H05 reste soumis aux portes G0.1–G0.7 ; aucune microdonnée, analyse empirique ou analyse confirmatoire WPIV/CES n'a été touchée par ce lot documentaire.


## Cadre pluraliste d'inférence statistique — 19 décembre 2026

Le cadre méthodologique est consigné dans `docs/PSYCHOBUSINESS_PLURAL_INFERENCE_FRAMEWORK_2026-12-19.md`. Il distingue explicitement inférence descriptive/paramétrique, inférence causale et inférence prédictive, qui ne sont pas interchangeables. Il compare estimation fréquentiste avec IC, inférence bayésienne, bootstrap adapté à la dépendance, tests de permutation, inférence par randomisation, analyses robustes/de sensibilité, méthodes causales et méthodes prédictives/conformes.

La règle de sélection est liée à la question, à l'unité, au plan de données, à la temporalité et aux hypothèses d'identification. Aucune méthode ne doit être choisie opportunément en fonction du résultat. Les IC, intervalles crédibles et intervalles prédictifs sont distingués ; les schémas de rééchantillonnage doivent respecter les grappes, blocs temporels, paires ou plans de sondage. La prédiction ne démontre pas la causalité et les méthodes conformes ne valident pas les construits.

Pour H05, l'inférence principale reste prédictive : comparer sur les mêmes observations et origines temporelles le benchmark économique/démographique et le modèle augmenté, avec différences appariées de log loss/Brier, calibration et incertitude, sous validation temporelle/groupée sans fuite. Les méthodes bayésiennes, bootstrap et de sensibilité sont candidates en analyses complémentaires, après franchissement des portes G0.1–G0.7 et vérification des droits d'accès. Les méthodes causales ne sont pas substituées à cette question prédictive.

Ce lot est documentaire : aucune microdonnée, aucun code PPM, aucune analyse empirique ou analyse confirmatoire WPIV/CES n'a été modifié. Aucun résultat de validation ni aucune nouveauté statistique n'est revendiqué.


## Protocole — dynamiques collectives, événements rares, ruptures et prévisions réflexives — 19 décembre 2026

Le protocole dédié est consigné dans `docs/PSYCHOBUSINESS_COLLECTIVE_DYNAMICS_RARE_EVENTS_REFLEXIVE_FORECASTS_2026-12-19.md`. Il distingue quatre modules qui ne doivent pas être fusionnés prématurément : (A) interactions sociales/réseaux/diffusion ; (B) événements rares, atypie et queues de distribution ; (C) ruptures et changements de régime ; (D) prévisions réflexives et rétroaction de la diffusion sur les comportements.

Le cadrage élimine plusieurs confusions : similarité entre pairs ≠ influence ; atypie ≠ pouvoir d'influence ; détection statistique d'une rupture ≠ explication historique ; prévision connue par la population ≠ déviation automatique du modèle. Il formalise les données minimales, les problèmes d'identification (notamment réflexion de Manski et endogénéité des réseaux), les méthodes candidates, les métriques et les critères de réduction/abandon des modules.

Pour les prévisions réflexives, il propose un double registre : prévision scellée et horodatée avant diffusion, puis version diffusée, exposition/réception, décisions et résultat observé. La prévision scellée permet d'évaluer ce qui était annoncé avant exposition, mais ne fournit pas le contrefactuel sans diffusion ; celui-ci nécessite un groupe de comparaison ou un dessin causal crédible.

Conséquences : H05/CES ne valide pas les réseaux ni la réflexivité en l'absence de mesures correspondantes ; Afrobarometer R10 reste transversal/exploratoire ; EHCVM exige l'authentification du panel ; le PPM V2 inspecté n'est pas un moteur multi-unités ou réseau. Aucun module n'est ajouté au code à ce stade.

Ce lot est documentaire et ciblé. Aucune microdonnée, aucun code PPM, aucune analyse empirique ni analyse confirmatoire WPIV/CES n'a été modifié. Les références citées identifient des travaux antérieurs et ne fondent aucune revendication d'originalité.
