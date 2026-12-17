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


## Journal d'exécution — 16 décembre 2026, lot PPM V2 group lasso

**État vérifié sur la branche** `research/ppm-v2-grouplasso-convergence-v1` :

- PR #10 maintenue ouverte, en brouillon et non fusionnée ; aucune écriture sur `main`.
- Solveur group lasso : borne supérieure de Lipschitz par norme de Frobenius, convergence explicite, contrôle KKT normalisé et rejet des ajustements non convergés.
- Correction d'intégration : les contrôles de sélection et d'évaluation utilisent le booléen `converged`, sans confondre ce champ avec le résidu KKT.
- Références numériques : solution fermée du cas à un groupe et descente cyclique par blocs indépendante sur un cas multi-groupes synthétique.
- Tests de limites : solution nulle, colinéarité, dimension prédictive supérieure à n, conditions KKT et provenance des retards.
- La suite multivariée a été intégrée au workflow contractuel global.

**Validation CI :** run GitHub Actions `49907545647`, terminé avec succès. Les journaux confirment 52 tests exécutés, dont la comparaison multi-groupes indépendante ; les smoke tests, le moteur PPM M0–M3, le benchmark Monte-Carlo multi-seeds et le téléversement d'artefact ont également réussi.

**Portée exacte :** preuve de fonctionnement des contrôles et scénarios synthétiques définis. Aucune validation empirique externe, généralisation à la population, identification causale ou revue indépendante n'en découle.

**Suite prioritaire :** mesurer la stabilité de sélection des groupes selon les graines, niveaux de colinéarité, rapports signal/bruit et pénalités ; documenter les taux de faux positifs/négatifs et les échecs. Ensuite, préparer les réplications sur données réelles admissibles avec protocole hors échantillon préspécifié.


## Journal d'exécution — 16 décembre 2026, lot stabilité de sélection

**Branche :** `research/ppm-v2-selection-stability-v1` ; **PR #15** ouverte en brouillon, non fusionnée, empilée sur la PR #10.

- Ajout de `selection_stability.py` : quatre DGP (nul, proxys latents, dimensions indépendantes, suppressor), grille fixe de trois pénalités, graines déterministes, normes de groupes, fréquence de sélection, Jaccard, rappel uniquement pour les supports directs connus et faux positifs dans le DGP nul.
- Ajout de l'empreinte SHA-256 de la configuration et de sorties agrégées sans microdonnées.
- Clarification méthodologique : les proxys du DGP à facteur latent ne sont pas traités comme des effets directs ni évalués par un rappel de support causal.
- Test factoriel automatisé : 12 cellules (4 scénarios × 3 pénalités), 3 graines par cellule.
- Run CI `49908889489` : succès ; 56 tests réussis, benchmark Monte-Carlo et artefact du workflow global réussis.

**Portée :** la suite vérifie la stabilité descriptive du sélecteur dans les DGP synthétiques et les contrôles du logiciel. Elle ne prouve pas la stabilité dans une population réelle, la validité de mesure, la prédiction hors échantillon ou la causalité.

**Suite :** examiner les distributions de sélection et leurs échecs par cellule, augmenter la gamme de colinéarité et de signal/bruit, comparer à ridge et lasso par cible, puis passer à une réplication indépendante sur données réelles admissibles.


## Journal d'exécution — 16 décembre 2026, comparaison des sélecteurs PPM V2

**Branche :** `research/ppm-v2-lasso-baseline-comparison-v1` ; **PR #16** ouverte en brouillon, non fusionnée, empilée sur la PR #15.

- Ajout d'un lasso indépendant par résultat, par descente coordonnée et mises à jour de matrice de Gram.
- Conditions KKT propres au lasso et test de référence analytique à un prédicteur.
- Comparaison group lasso / lasso indépendant sur 4 DGP × 3 ratios de pénalité × 3 graines.
- Empreinte de configuration enrichie des estimateurs, règles de pénalisation et tolérances KKT.
- Run CI `49912902337` : succès ; 58 tests, smoke tests, moteur M0–M3, benchmark Monte-Carlo et téléversement d'artefact réussis.
- Sous DGP nul, les deux méthodes retiennent trop fréquemment les variables psychologiques aux ratios 0,03 et 0,10 (FPR descriptif respectivement 1,00 et 0,889). Au ratio 0,30, FPR 0,111 pour les deux, avec Jaccard 0,440 (group lasso) et 0,565 (lasso indépendant).
- Dans le DGP suppressor au ratio 0,30, rappel descriptif 0,889 pour group lasso et 1,00 pour lasso indépendant ; Jaccard 0,476 et 0,709.

**Interprétation :** aucune supériorité générale n'est établie. Les deux méthodes partagent le même défaut de sélection excessive aux pénalités faibles. Les résultats sont synthétiques, sur trois graines et ne valent pas validation populationnelle.

**Suite :** étendre les stress-tests aux niveaux de bruit, de colinéarité et de taille d'échantillon ; mesurer la sensibilité à la distribution des graines ; comparer la prédiction hors échantillon aux modèles ridge (sans lui attribuer artificiellement un support parcimonieux) ; rechercher une réplication indépendante sur données réelles admissibles.


## Journal d'exécution — 16 décembre 2026, sensibilité DGP au bruit et à la colinéarité

**Branche :** `research/ppm-v2-dgp-sensitivity-v1` ; **PR #17** ouverte en brouillon, non fusionnée, empilée sur la PR #16.

- Paramétrisation des chargements latents, du bruit psychologique et du bruit des résultats.
- Inclusion des paramètres dans les configurations hachées et dans le CLI.
- Grille CI de huit cellules : deux DGP (nul et support direct), quatre couples chargement/bruit (0,5 ou 1,5), deux graines par cellule.
- Run CI `49913515530` : succès ; 59 tests, smoke tests, moteur M0–M3, benchmark Monte-Carlo et téléversement d'artefact réussis.
- Dans le DGP nul, FPR psychologique descriptif du group lasso : 0,833 dans les quatre cellules ; lasso indépendant : 0,833, 0,833, 0,667 et 0,833.
- Dans le DGP à support direct, rappel descriptif 1,0 pour les deux sélecteurs dans les quatre cellules.

**Interprétation :** deux graines par cellule ne permettent qu'un diagnostic de code très exploratoire. Le FPR élevé persiste ; aucun gradient robuste de bruit/colinéarité n'est établi. Les valeurs ne sont pas des estimations populationnelles.

**Suite :** accroître le nombre de graines et tailles d'échantillon ; ajouter une grille de bruit des résultats ; tester la stabilité sous distributions alternatives et mécanismes de confusion ; commencer la recherche de jeux de données indépendants admissibles pour validation hors échantillon.


## Journal d'exécution — 16 décembre 2026, admissibilité d'une source externe indépendante

**Branche :** `research/ehcvm-togo-data-admissibility-v1` ; **PR #18** ouverte en brouillon, non fusionnée, empilée sur la PR #17.

- Qualification de l'EHCVM Togo 2021–2022 (INSEED/UEMOA/Banque mondiale), référence `TGO_2021_EHCVM-2_v02_M), comme candidat de validation empirique ciblée.
- Variables subjectives documentées : pauvreté perçue du pays, niveau de vie compte tenu du revenu, comparaison aux voisins et à la capitale, rang subjectif riche/moyen/pauvre/très pauvre, montant minimal mensuel pour une vie décente.
- Outcomes matériels documentés : consommation par personne `pcexp`, consommation totale `dtot`, seuil national `zref`, déflateurs et pondérations.
- Métadonnées de sondage : 540 grappes, 12 ménages par grappe, deux vagues ; identifiant `grappe` et poids `poids` documentés.
- **Strates du plan ménage non confirmées** par les documents consultés : aucune variable strate reconstruite à partir de région × milieu.
- Accord de confidentialité non accepté ; aucun microfichier téléchargé ou analysé.
- Le protocole proposé compare une référence socio-économique à un modèle augmenté par perceptions, avec séparation par grappes et validation hors échantillon.

**Interprétation :** cette source peut tester un sous-domaine — pauvreté subjective et bien-être matériel — mais pas une théorie générale de traits psychologiques. Aucun résultat empirique ou design-based n'est encore calculé.

**Suite :** obtenir la documentation officielle complète du plan de sondage ménage et clarifier les strates ; préparer le dictionnaire analytique et le protocole de validation sans microdonnées ; attendre l'accès autorisé avant toute exécution sur fichiers.


## Journal d'exécution — 16 décembre 2026, contrat d'admissibilité EHCVM

**Branche :** `research/ehcvm-togo-schema-contract-v1` ; **PR #19** ouverte en brouillon, non fusionnée, empilée sur la PR #18.

- Ajout d'un validateur sans lecture/écriture de fichiers microdonnées : schéma, clés `(grappe, menage)`, doublons, jointures, catégories subjectives, montants, outcomes et poids.
- Le contrat accepte `poids` ou `hhweight`, selon le nom réellement présent, et rapporte le champ retenu.
- Toute jointure incomplète, clé dupliquée, poids invalide/manquant ou colonne requise absente bloque l'analyse.
- Le design-based reste bloqué sans champ de strate ménage vérifié et sources documentaires de variance ; région × milieu n'est jamais reconstruit automatiquement.
- Les rapports ne contiennent que des diagnostics agrégés, aucun identifiant ménage.
- Fixtures synthétiques seulement ; aucun microfichier réel téléchargé ou analysé.
- Run CI `49914996752` : succès ; **68 tests** exécutés, smoke tests, moteur M0–M3, benchmark Monte-Carlo et artefact téléversé avec succès.

**Suite :** authentifier le document officiel de plan de sondage et rapprocher les noms de poids de la version téléchargée ; préparer le crosswalk EHCVM1/EHCVM2 et les tests de données avant tout accès microdonnées.


## Journal d'exécution — 16 décembre 2026, contrat EHCVM1 et poids multi-niveaux

**Branche :** `research/ehcvm-crosswave-contract-v1` ; **PR #20** ouverte en brouillon, non fusionnée, empilée sur la PR #19.

- Ajout d'un contrat EHCVM1 2018–2019 sur la clé ménage-vague `(grappe, menage, vague)`.
- Distinction explicite entre `welfare.hhweight` (poids ménage, 6 171 lignes) et `ehcvm_ponderations.hhweight` (fichier documenté au niveau grappe, 540 lignes).
- Aucune propagation automatique du poids grappe aux ménages.
- Contrôle des doublons exacts, ménage répété à travers les vagues, couverture des grappes, valeurs des questions `s20q01–s20q06`, outcomes et non-appariements.
- Les ménages non appariés sont signalés et comptés, non supprimés silencieusement.
- Inférence design-based bloquée sans champ de strate officiel et documentation de variance.
- CI run `49916013491` : succès ; 77 tests globaux et 10 tests EHCVM dédiés réussis ; smoke tests, moteur M0–M3, benchmark Monte-Carlo et artefact réussis.

**Portée :** contrat logiciel et fixtures synthétiques uniquement ; aucune microdonnée réelle téléchargée ou analysée. La validation empirique temporelle reste conditionnée à l'accès autorisé, à l'harmonisation des définitions et à la vérification du panel.


### Précisions documentaires EHCVM1/EHCVM2

Le catalogue central UEMOA confirme 11 strates et 6 171 ménages pour l'EHCVM1 2018 et 11 strates et 6 462 ménages pour l'EHCVM2 2021/22. Le champ opérationnel de strate ménage n'est toujours pas identifié dans les dictionnaires publics des fichiers de pondérations. Les poids EHCVM1 sont distincts par niveau : le fichier `ehcvm_ponderations_tgo2018` comporte 540 lignes au niveau grappe, tandis que `ehcvm_welfare_tgo2018` contient `hhweight` au niveau ménage. Le contrat EHCVM1 respecte cette distinction et refuse toute propagation du poids grappe.

Le modèle de demande de documentation officielle est disponible dans la branche PR #18 ; il n'a pas été envoyé. Il demande les définitions de strates, poids, variance, panel et harmonisation des vagues, sans solliciter de données nominatives.


## Journal d'exécution — 16 décembre 2026, harmonisation EHCVM1/EHCVM2

**Branche :** `research/ehcvm-subjective-harmonization-v1` ; **PR #21** ouverte en brouillon, non fusionnée, empilée sur la PR #20.

- Crosswalk des six questions subjectives communes : `s20q01–s20q06` → `s20aq01–s20aq06`.
- Les modalités « Ne sait pas » et « Non-concerné » restent des catégories explicites, non des rangs numériques.
- Les cinq items catégoriels sont harmonisés sous des libellés canoniques ; les codes non documentés sont rejetés.
- Le montant minimal décent est conservé brut, sans prétendre à sa comparabilité temporelle en l'absence d'audit des unités, prix, déflateurs et valeurs extrêmes.
- Les identifiants ménage/grappe/vague et les items non communs ne sont pas copiés dans la sortie harmonisée.
- Run CI `49916599926` : succès ; **84 tests globaux** et **10 tests EHCVM dédiés** réussis ; smoke tests, moteur M0–M3, benchmark Monte-Carlo et artefact réussis.

**Portée :** harmonisation logicielle des modalités documentées ; aucune microdonnée réelle n'a été traitée et aucune équivalence empirique entre les éditions n'est encore démontrée.


### Pré-enregistrement de réplication EHCVM1 → EHCVM2

Un brouillon de protocole est disponible dans `docs/EHCVM_CROSSWAVE_ANALYSIS_PREREGISTRATION_DRAFT.md`. Il préspécifie l'apport prédictif incrémental des perceptions, un résultat primaire de bien-être matériel, les modèles socio-économiques de référence, les validations par grappe, le transfert temporel, les métriques et les règles de conclusion. Il distingue le transfert temporel global du transfert sur grappes tenues à l'écart. Le group lasso n'est pas imposé à une question à outcome unique. Le protocole demeure conditionné à l'accès autorisé et à la vérification des poids, strates, déflateurs et identifiants panel.


## Journal d'exécution — 16 décembre 2026, mise à jour du plan Afrobarometer Togo R10

**Branche :** `research/afrobarometer-togo-r10-design-audit-v1` ; **PR #22** ouverte en brouillon, non fusionnée, empilée sur la PR #21.

- Lecture du codebook technique officiel Togo R10 (préparé juillet 2025) : stratification région × milieu urbain/rural ; PSU sélectionnées PPPS ; huit ménages par PSU ; terrain 14–30 novembre 2024 ; n=1 200 ; cadre RGPH5 novembre 2022.
- Taux de réponse officiel 56,34 %, substitution EA 0,6 %.
- Définitions de poids précisées : withinwt_ea corrige la population de l'EA ; withinwt_hh corrige population EA et taille du ménage.
- Syntaxe LPI officielle confirmée ; la reconstruction locale du LPI sur le CSV fourni (1 192 cas complets) est maintenant documentée comme reproduisant la formule du codebook.
- Les exports CSV/SAV fournis ne contiennent toujours pas d'identifiant PSU/EA ni de champ de strate opérationnel ; le codebook ne donne pas de méthode de variance détaillée ou de poids répliqués.
- Les dimensions REGION et URBRUR ne sont pas transformées en identifiant de strate sans confirmation du nombre et de la définition des strates.
- Registre de données, audit, protocole pilote et pré-enregistrement actualisés.
- Modèle de demande technique à Afrobarometer/CROP préparé ; aucun courriel envoyé.

**Décision :** l'audit du plan d'échantillonnage est désormais plus complet, mais la validation groupée par PSU et l'inférence design-based restent bloquées. Les résultats LPI demeurent descriptifs ; aucune revendication prédictive n'est ajoutée.


## Journal d'exécution — 16 décembre 2026, admissibilité Global Findex Togo 2024

**Branche :** `research/global-findex-togo-2024-admissibility-v1` ; **PR #23** ouverte en brouillon, non fusionnée, empilée sur la PR #22.

- Qualification de Global Findex Togo 2024 (World Bank, `TGO_2024_FINDEX_v02_M`, DOI 10.48529/qqrt-tv52) comme source indépendante pour le domaine résilience financière.
- 1 000 répondants, 199 variables, terrain face-à-face du 21 septembre au 15 octobre 2024, Ewe/français.
- Poids final `wgt`, poids de base + post-stratification ; effet de plan 2,10 ; marge d'erreur publiée 4,5 points.
- Exclusion des PSU de moins de 100 habitants, environ 7 % de la population.
- Mesures subjectives `fin45`, `fin24a`, `fin24b) ; comportements dérivés `saved`, `borrowed`, `account), `dig_account`.
- Le dictionnaire public ne contient ni identifiant PSU/EA ni champ de strate ; pas de split groupé PSU ni d'inférence design-based. Les mesures subjectives ne sont pas présentées comme des traits psychométriques validés.
- Aucun microfichier téléchargé ou analysé ; fiche d'admissibilité et registre de données mis à jour.

**Portée :** candidat de réplication exploratoire sur la résilience financière et les comportements d'inclusion, distinct de la pauvreté subjective EHCVM et du LPI Afrobarometer. Pas de conclusion prédictive ou causale avant analyse autorisée et validation adéquate.


### Matrice de validation multi-sources

Le document `docs/PSYCHOBUSINESS_MULTI_DATASET_VALIDATION_MATRIX.md` distingue trois sous-domaines empiriques : pauvreté subjective et consommation (EHCVM), privation vécue/perceptions publiques (Afrobarometer), préoccupations et résilience financières (Global Findex). Il interdit de fusionner ces mesures dans un score unique sans théorie de mesure et invariance, distingue les statuts d'accès et les limites de sondage, et ordonne les demandes de métadonnées avant toute validation confirmatoire.


## Journal d'exécution — 16 décembre 2026, contrat Global Findex Togo 2024

**Branche :** `research/global-findex-togo-contract-validation-v2` ; **PR #25** ouverte en brouillon, non fusionnée, empilée sur la PR #24.

- Validateur de schéma Global Findex : poids final `wgt`, mesures `fin24a`, `fin24b`, `fin45`, indicateurs `saved`, `borrowed`, `account`, `dig_account` et covariables sociodémographiques.
- Codes démographiques corrigés après consultation des dictionnaires : female, emp_in et urbanicity utilisent 1/2, pas 0/1.
- Codes « Ne sait pas » et « Refus » séparés des réponses ordinales ; les indicateurs dérivés 0 = No/DK/Ref sont explicitement interprétés comme absence de réponse affirmative.
- Le poids `wgt` est validé comme strictement positif sans hypothèse de moyenne 1 ; un test couvre les bornes documentées du fichier.
- `wpid_random` est interdit comme substitut de PSU ; le design-based reste bloqué sans PSU, strate et source de variance.
- Pré-enregistrement de travail pour la prédiction de l'inclusion financière ajouté ; aucune causalité revendiquée.
- Run CI `49918874487` : succès ; **94 tests globaux**, 10 tests EHCVM dédiés et 10 tests Global Findex dédiés réussis ; smoke tests, moteur M0–M3, benchmark Monte-Carlo et artefact réussis.

**Portée :** fixtures synthétiques uniquement. Aucun microfichier Global Findex téléchargé ou analysé.


### Registre des affirmations et niveaux de preuve

Le registre `docs/PSYCHOBUSINESS_CLAIM_EVIDENCE_LEDGER_V1.md` classe les affirmations PB-01 à PB-08 selon des niveaux T0–T7 (théorie, mathématiques, logiciel, simulation, descriptif, prédictif, réplication, confirmatoire). Il précise les résultats qui réfuteraient chaque hypothèse et interdit de présenter les tests synthétiques ou la CI comme preuve de validité empirique. Au 16 décembre 2026, aucun niveau T5–T7 n'est encore établi.


### Résultats préliminaires de stabilité de sélection

Le run CI `49918874487` a produit 12 cellules synthétiques (4 DGP × 3 pénalités, 3 graines, n=90). Le rapport `docs/PPM_V2_SELECTION_STABILITY_RESULTS_2026-12-16.md` conserve les résultats négatifs : sous DGP nul, le taux de faux positifs psychologiques est 1,00 à pénalité 0,03, 0,889 à 0,10 et 0,111 à 0,30. Le lasso indépendant donne des résultats proches ; le group lasso n'a pas démontré de supériorité. Ce test de trois graines est trop petit pour une conclusion robuste ; un benchmark plus large est requis.


## Journal d'exécution — 16 décembre 2026, benchmark PPM V2 élargi

**Branche :** `research/ppm-v2-selection-stability-benchmark-v1` ; **PR #26** ouverte en brouillon, non fusionnée.

- CI run `49919809250` : succès complet.
- 94 tests globaux, 10 tests EHCVM et 10 tests Global Findex dédiés, smoke tests et moteur PPM M0–M3 réussis.
- Stress-test group lasso : 4 DGP × 3 pénalités × 30 graines, n=250, 360 configurations ; convergence 100 %, résidu KKT moyen maximal par cellule 1,88×10⁻⁷.
- Sous DGP nul, FPR group lasso 0,956 / 0,789 / 0,067 pour pénalités 0,03 / 0,10 / 0,30 ; le lasso indépendant atteint 0,956 / 0,789 / 0,144. Sous DGP suppressor à pénalité 0,30, le rappel group lasso est 0,967 contre 1,00 pour le lasso indépendant. Aucune dominance universelle.
- Benchmark M0–M3 : 100 graines, n=200 et 350, six DGP, prévision expanding-window à un pas. M2 améliore nettement M1 dans les DGP dispersion/drift, mais pas sous null/weak_mean et dégrade sous noisy_measure ; M3 apporte surtout un gain sous DGP nonlinear.
- Artefact GitHub Actions `ppm-simulation-results`, ID `17055227956`, contenant `ppm_v2_selection_stability.json` et `monte_carlo_results_v2.json`.

**Portée :** les résultats valident le comportement logiciel sur des DGP synthétiques connus ; ils ne valident ni le construit Psychobusiness, ni la prédiction sur données réelles, ni la causalité.


### Benchmark étendu terminé — 16 décembre 2026

Le workflow `49919809250` a réussi sur le commit de la PR #26. L'artefact `ppm-simulation-results` (ID `17055227956`) a été téléchargé et analysé. Le benchmark group lasso comprend 4 DGP × 3 pénalités × 30 graines (n=250), avec 100 % de convergence dans les 12 cellules et résidus KKT moyens de l'ordre de 10⁻⁷. Le Monte-Carlo M0–M3 comprend 100 graines, n=200/350 et six DGP.

Résultat négatif/nuancé : dans le DGP nul, FPR psychologique group lasso = 0,956 / 0,789 / 0,067 aux pénalités 0,03 / 0,10 / 0,30. Le lasso indépendant obtient 0,956 / 0,789 / 0,144. Le group lasso n'est toutefois pas uniformément supérieur : le lasso est plus stable dans le DGP latent partagé à certaines pénalités et conserve un meilleur rappel dans le DGP suppressor à pénalité forte. Dans le Monte-Carlo prédictif, M2 vs M1 dégrade le RMSE moyen sous DGP nul, moyenne faible et mesure bruitée, mais l'améliore sous dispersion et dérive. L'apport prédictif dépend du DGP.

Rapport détaillé : `docs/PPM_V2_SELECTION_STABILITY_RESULTS_2026-12-16.md`. Registre mis à jour : `docs/PSYCHOBUSINESS_CLAIM_EVIDENCE_LEDGER_V1.md`. Ces résultats restent synthétiques (T3), sans validation empirique de Psychobusiness.


## Journal d'exécution — 16 décembre 2026, protocole de comparaison équitable PPM V2

**Branche :** `research/ppm-v2-fair-comparison-protocol-v1` ; **PR #27** ouverte en brouillon, empilée sur la PR #26, non fusionnée.

- Pré-enregistrement de `docs/PPM_V2_FAIR_ESTIMATOR_COMPARISON_PREREGISTRATION.md`.
- Formalisation de deux estimands distincts : performance prédictive hors échantillon et récupération du support synthétique.
- Comparaison prédictive proposée : validation imbriquée, plis externes et internes communs, réglage propre à chaque estimateur sur une même perte, références modèle nul et ridge.
- Comparaison de sélection proposée séparément à sparsité comparable ; aucun rappel direct n'est calculé pour les proxys latents.
- Ajout de contrôles contre la fuite de prétraitement/réglage, d'un plan de stress-tests et d'une politique de publication des échecs.
- La PR est documentaire : aucun code de benchmark n'a encore été modifié et aucun résultat supplémentaire n'est revendiqué. Aucun workflow CI n'a été déclenché pour ce seul fichier Markdown.

**Suite :** implémenter l'interface commune et ridge dans une PR de code distincte, puis tester les plis imbriqués et l'absence de fuite avant le benchmark complet. Maintenir les PR en brouillon jusqu'à revue ; ne pas fusionner automatiquement.


## Journal d'exécution — 16 décembre 2026, adaptateur ridge indépendant

**Branche :** `research/ppm-v2-independent-ridge-api-v1`, empilée sur le protocole de comparaison équitable PR #27.

- Ajout de `fit_independent_ridge(rows, features, targets, penalty)` : ajuste un modèle ridge distinct par cible, en réutilisant le centrage/réduction appris exclusivement sur les lignes d'entraînement et le solveur ridge existant.
- Ajout de `predict_independent_ridge(row, features, fitted_models)` pour fournir une interface de prédiction cible-par-cible.
- Tests ajoutés : équivalence exacte avec le solveur ridge cible-par-cible existant, cohérence des prédictions et rejet d'entrées invalides.
- Commits de code/tests : `252f836c56aa68fb6b353e32ee9d90e0284c73f0` et `7110ee0aa4d66cdd4a82b7447f0e26d4fef583ee`.
- **Limite :** l'adaptateur ne réalise pas encore de réglage imbriqué, ne définit pas `alpha_max` ni une grille commune, et ne constitue pas une comparaison empirique ou un benchmark complet. Les tests doivent être exécutés par CI avant toute acceptation.

**Suite :** exécuter les tests PPM ciblés et le workflow CI ; implémenter ensuite le générateur déterministe de plis communs et les contrôles d'absence de fuite.


## Journal d'exécution — 16 décembre 2026, génération des plis imbriqués communs

**Branche :** `research/ppm-v2-nested-folds-v1`, empilée sur la PR #28.

- Le CI de la PR #28 (run `49934606532`) est terminé avec succès : tous les jobs et étapes listés, dont les tests PPM, les contrats EHCVM/Global Findex et les benchmarks synthétiques, sont au vert.
- Nouveau module `research_architecture/predictive_mathematics/nested_cv.py` : génération déterministe de plis K-fold répétés et de partitions imbriquées externes/internes. Les indices restent exprimés dans l'espace des lignes d'origine, ce qui facilite leur réutilisation identique par tous les estimateurs.
- Les plis internes sont construits exclusivement à partir des indices d'entraînement externes. La fonction ne reçoit aucun modèle et ne réalise aucun réglage : elle ne peut donc pas consulter de résultat externe pour choisir un hyperparamètre.
- Tests ajoutés : déterminisme, couverture complète et équilibrée des observations, disjonction train/test, confinement des plis internes dans le train externe et rejet de configurations invalides.
- **Limite méthodologique explicite :** le K-fold aléatoire est destiné aux lignes échangeables/i.i.d. Il ne doit pas être utilisé pour des données temporelles ou groupées ; un plan de partition temporel/groupé distinct doit être préspécifié pour ces DGP.
- Commits : module `cb45b1d8f6790ba2210b62f7e9c0c22471bb621a`, tests `7baff5c1c4b1285e62e9655928154f3dae950640`.
- Validation CI de ce lot en attente au moment de la création de la PR ; aucun résultat de benchmark ou de validation empirique n'est revendiqué.

**Suite :** vérifier le CI, puis implémenter le réglage imbriqué à perte primaire commune, avec réglage indépendant de G, L et R et prédiction de référence nulle. Ajouter les traces des hyperparamètres, les règles déterministes d'égalité et les métriques par cible.


## Journal d'exécution — 17 décembre 2026, lot EHCVM / PBM-TOGO-001

**Branche :** `research/ehcvm-survey-design-longitudinal-pbm-v1`  
**PR :** #47, brouillon, non fusionnée ; basée sur la PR #46.  
**Périmètre :** audit documentaire, protocoles et note de manuscrit ; aucun microfichier traité.

- Audit des pondérations 2018/19 et 2021/22 : champs `hhweight` et `poids` repérés dans des fichiers distincts ; `grappe` documentée comme PSU candidate ; strate ménage, FPC et méthode de variance non authentifiées.
- Audit des clés : conservation de `(grappe, menage, vague)`, contrôle de `hhid), puis `(hhid, numind)`; règles spécifiques nécessaires pour les fichiers de pondération qui n'exposent pas tous les mêmes champs.
- Audit des modalités : noms et libellés des items subjectifs documentés ; codages numériques, non-réponses et sens des catégories à vérifier sur DDI complet, labels et questionnaires des deux éditions.
- Protocole d'attrition/pondération longitudinale rédigé ; aucun poids longitudinal estimé.
- PBM-TOGO-001 amendé pour distinguer association explicative, gain prédictif hors échantillon et interprétation psychologique/mécanisme.
- Note de manuscrit EHCVM créée, explicitement limitée au protocole et sans résultats.
- Outil de chaînage durci : plus de coercition numérique des identifiants et aucun recodage sémantique de codes bruts de réponse.

**Validation :** aucun statut CI disponible pour le dernier commit de cette branche au moment du journal. Les tests synthétiques précédemment réussis sur PR #46 ne valident pas les modifications de ce lot. La suite automatisée doit être vérifiée avant de déclarer le lot logiciel validé.

**Limite scientifique :** la classification administrative `PanelHH`, les diagnostics simulés et les tests de code restent distincts d'un appariement validé et d'une estimation sur microdonnées. La validation empirique de PBM-TOGO-001 demeure en attente des microdonnées EHCVM autorisées, de la documentation du plan de sondage et de la validation technique de `pcexp`.


## Orientation stratégique — Togo comme terrain de transfert et de prévision

Le ralentissement du volet empirique togolais ne signifie pas que le Togo est secondaire ou scientifiquement inadapté. Il résulte de contraintes documentées de disponibilité et d'accès aux données : microdonnées dont l'accès autorisé reste à obtenir, documentation incomplète de certains éléments de plan de sondage, définitions et modalités à authentifier, identifiants et appariements non encore vérifiés, ainsi que manque de séries longitudinales harmonisées suffisamment continues pour certaines questions.

La stratégie de travail est donc séquencée :

1. **Consolider Psychobusiness sur des terrains mieux documentés.** BCS sert à étudier les relations agrégées de long terme et la prévision au niveau pays-mois. ECB CES sert à tester les mécanismes et dynamiques au niveau individuel. Les deux niveaux ne doivent pas être confondus.
2. **Établir la valeur scientifique par comparaison.** Toute valeur ajoutée doit être démontrée face à des références économiques et naïves, sur des données de test hors échantillon, plusieurs horizons et origines temporelles, avec calibration, incertitude, robustesse et résultats négatifs publiés.
3. **Préparer le transfert.** Stabiliser les définitions des construits, les variables requises, les règles de mesure, les paramètres transportables et ceux qui dépendent du contexte institutionnel.
4. **Reprendre le terrain togolais dès que les conditions de données le permettent.** Obtenir les microdonnées et autorisations nécessaires, compléter la documentation de sondage, vérifier les identifiants et les modalités, puis réaliser une adaptation et une calibration locales.
5. **Établir une capacité prédictive propre au Togo.** Évaluer les modèles sur un holdout temporel togolais non utilisé pendant la sélection, face à des références locales. Les prévisions opérationnelles ne seront autorisées qu'après preuve de gain prédictif local et quantification de l'incertitude.

Le transfert ne consiste jamais à appliquer mécaniquement au Togo les coefficients estimés en Europe. Les différences de populations, de mesure, d'institutions, d'informalité, de structures de revenus et d'exposition aux chocs imposent des tests de comparabilité et une recalibration. Si un construit n'est pas mesuré de manière équivalente, il faut le redéfinir ou renoncer à son transfert.

**Principe directeur :** l'Europe est un terrain de référence pour établir et éprouver scientifiquement l'architecture Psychobusiness ; le Togo est un terrain prioritaire de validation externe, d'adaptation contextuelle et de prévision prospective. Cet ordre répond à la maturité des données disponibles, non à l'importance des terrains. Un échec de transfert doit être documenté comme résultat scientifique.



## Journal d'exécution — 17 décembre 2026, intégration science–logiciel–livre

### Logiciel — premier prototype autonome

**Branche :** `software/psychobusiness-standalone-html-v1`  
**PR :** #49, brouillon, non fusionnée ; base `research/psychobusiness-science-book-v1`.

- Création de `software/psychobusiness_research_studio.html`, application autonome en français, sans dépendance distante ni serveur.
- Fonctions présentes : import CSV (virgule, point-virgule, tabulation), aperçu, choix de la variable quantitative, groupe, poids et variable catégorielle ; moyenne, variance descriptive pondérée, écart-type, coefficient de variation, asymétrie, quantiles, effectif effectif, entropie de Shannon, tableaux de groupes, histogramme, diagnostics et exports agrégés JSON/CSV.
- Les données restent dans la mémoire de la page ; aucun réseau ni stockage persistant n'est utilisé.
- Les limites sont affichées dans l'application et documentées : pas de correction de plan de sondage complexe, pas de modèle prédictif, pas de causalité, pas d'indice global, pas de mesure de polarisation.
- Ajout de tests automatisés : syntaxe, absence de réseau et de stockage persistant, propriétés numériques, jeu synthétique, import CSV avec guillemets et décimales françaises, comparaison descriptive par groupes.
- Les premiers runs CI du prototype ont réussi : `50011282847` et `50011317546`. Le run déclenché après extension du test CSV est à vérifier avant clôture du lot.

**Portée :** premier instrument descriptif local ; il ne constitue pas un moteur prédictif validé et ne prouve aucune hypothèse empirique de Psychobusiness.

### Livre — correction de structure et intégration du logiciel

**Branche :** `research/psychobusiness-science-book-v1`  
**PR :** #4, brouillon, non fusionnée.

- Correction de la section « 18.6. Sensibilité aux panels dynamiques », qui était placée après le chapitre 20 dans le lot source ; elle est désormais replacée sous le chapitre 18.
- Renforcement de l'audit éditorial : les sous-sections numérotées doivent désormais appartenir au chapitre courant et respecter leur ordre.
- Le rapport d'audit distingue explicitement réussite structurelle et validation scientifique : `passed_structural_only`; revue scientifique, lecture intégrale bibliographique et droits de publication restent en attente.
- Ajout au chapitre 30 d'une section sur le logiciel comme instrument scientifique, avec séparation entre méthodes descriptives, exploratoires et fonctions validées.
- Harmonisation du titre du manuscrit avec l'architecture éditoriale et actualisation du README.
- Le workflow d'assemblage `50011619924` a réussi. Le manuscrit assemblé compte 18 484 mots, 6 parties, 30 chapitres et 2 annexes. L'ordre des chapitres et sous-sections est contrôlé.

**Portée :** correction éditoriale et audit structurel ; cela ne vaut pas relecture scientifique indépendante, vérification de tous les chiffres, validation bibliographique intégrale ou autorisation de publication.

### Gouvernance des branches

- PR #4 : livre, brouillon, non fusionnée.
- PR #48 : qualification BCS, brouillon, non fusionnée.
- PR #49 : logiciel, brouillon, non fusionnée et empilée sur la branche du livre.
- Aucun push direct sur `main`, aucune fusion automatique, aucune modification du protocole confirmatoire WPIV/CES gelé.

### Prochaines tâches automatiques

1. Vérifier le run CI du test CSV étendu pour la PR #49 ; corriger uniquement si l'échec est reproductible.
2. Faire un audit fonctionnel et scientifique du prototype : import de fichiers irréguliers, valeurs manquantes, poids invalides, catégories rares, cohérence des quantiles et exactitude des libellés.
3. Ajouter des tests unitaires plus complets avant d'introduire de nouvelles métriques ; ne pas coder la polarisation tant que l'estimand et la mesure ne sont pas fixés.
4. Poursuivre l'audit du livre : cohérence des valeurs numériques avec les rapports sources, références, notations, droits ECB/NY Fed, et correspondance entre les six lots et le manuscrit compilé.
5. Reprendre la démonstration empirique indépendante selon les portes G1–G5, en donnant priorité aux comparaisons contre des références fortes et aux données réellement admissibles.
6. Conserver le Togo comme terrain de transfert prioritaire, sans inférence design-based avant authentification des éléments de plan de sondage et sans publication de microdonnées.

**Règle de clôture :** aucun lot n'est considéré comme terminé sur la seule base d'un commit ou d'un workflow vert. Il faut une revue du code, de la méthode, des artefacts et de la portée exacte des conclusions.


## Journal d'exécution complémentaire — 17 décembre 2026

### BCS agrégé UE — acquisition et mesure distributionnelle

**Workflow réussi :** run #50014509819 ; artefact `european-bcs-empirical-inputs-50014509819`, ID `17097137057`.

- Archivage automatisé des réponses BCS, du benchmark d'incertitude et des données Eurostat, avec structures SDMX, métadonnées et empreintes SHA-256.
- Extraction automatique de Q2 et Q9 pour les agrégats UE et zone euro : 503 mois par question et agrégat, de janvier 1985 à novembre 2026 ; 2 012 lignes de caractéristiques et 12 072 lignes de parts de réponses.
- Extraction de `CONS_UNC` : 92 mois par agrégat, avril 2019–novembre 2026.
- Contrôle des parts : aucune valeur manquante/non numérique dans les six catégories ; sommes mensuelles entre 99,4 % et 100,2 %, maximum d'écart 0,6 point avant normalisation.
- Eurostat `EU27_2020` : retail G47 322 mois (2000-01–2026-10), HICP 311 mois (2000-12–2026-10), chômage 322 mois (2000-01–2026-10), CCI 383 mois (1995-01–2026-11). Fenêtre commune initiale : 311 mois.
- Le classeur détaillé Q2/Q9 ne fournit que les agrégats UE/EA, pas les séries par pays. Le test est donc un test de série temporelle agrégée, pas un panel pays-mois.
- Création du plan d'analyse préalable `preregistration/BCS_EU_AGGREGATE_DISTRIBUTIONAL_PREANALYSIS_V0_1.md` (non enregistré, exploratoire) et du rapport `docs/BCS_EU_AGGREGATE_DISTRIBUTION_AUDIT_2026-12-17.md`.
- Mise à jour du programme scientifique pour distinguer les soldes BCS pays disponibles des parts Q2/Q9 détaillées disponibles uniquement UE/EA.

**Décision scientifique :** la porte d'acquisition, d'extraction et de couverture est franchie. Aucun modèle M0–M2 n'a été estimé. Il reste à auditer les ruptures de composition, les dates de publication et les retards admissibles avant de geler la spécification prédictive.

### Livre — intégration du prototype logiciel

- Mise à jour du lot 06 pour décrire factuellement Psychobusiness Research Studio 0.1 : import CSV, statistiques descriptives pondérées, quantiles, asymétrie, entropie, groupes, diagnostics et exports.
- Les limites sont explicites : pas d'inférence complète sur plan complexe, pas de modèle prédictif ou causal, pas d'indice global.
- Workflow d'assemblage du livre relancé ; attendre le rapport structurel avant de clore ce lot.

### Gouvernance

- PR #4 (livre), PR #48 (recherche), PR #49 (logiciel) restent des brouillons ouverts et non fusionnés.
- Aucun modèle confirmatoire WPIV/CES n'a été modifié.
- Les workflows de validation technique ne sont pas des validations scientifiques.



### Vérification finale du lot livre — 17 décembre 2026

Le workflow #50015103610 a assemblé le manuscrit après l'intégration de la description factuelle du prototype logiciel :
- 6 parties, 30 chapitres, 2 annexes ;
- 18 601 mots ;
- aucun placeholder éditorial détecté ;
- aucun ancien lien de dépôt ;
- ordre des chapitres et rattachement des sous-sections validés ;
- audit `passed_structural_only`.

La revue scientifique indépendante, la vérification de tous les chiffres, la lecture bibliographique intégrale et les droits de publication restent explicitement en attente. Le contrôle structurel ne certifie pas la validité scientifique ni l'exactitude factuelle.



### Mise à jour du livre après intégration BCS — 17 décembre 2026

Le chapitre 19 du livre distingue maintenant explicitement CES microdonnées et BCS distributions agrégées UE/EA, décrit les limites du niveau d'analyse et présente le test distributionnel comme une étude en préparation, sans résultat prédictif revendiqué. Les références méthodologiques officielles BCS ont été ajoutées.

Workflow #50015767616 : succès. Le manuscrit assemblé compte désormais 19 108 mots, 6 parties, 30 chapitres et 2 annexes. L'audit reste `passed_structural_only` ; la revue scientifique, la vérification factuelle complète, les droits et la relecture bibliographique demeurent en attente.



### Découverte critique — comparabilité des distributions BCS (17 décembre 2026)

L'examen des feuilles INFO officielles a identifié des ruptures qui touchent directement les parts détaillées Q2/Q9 : Allemagne/Finlande (mai 2019), Suède (novembre 2020), Roumanie (avril 2024), Espagne (mai 2025), Estonie (mai 2026) et rupture potentielle des parts polonaises en janvier 2018. Des changements de mode liés au COVID-19 et des révisions de pondérations s'ajoutent à ces événements. Dans plusieurs cas, les soldes agrégés ont été corrigés mais pas les parts détaillées.

- Création du registre : `docs/BCS_EU_Q2_Q9_BREAK_REGISTER_2026-12-17.md`.
- Mise à jour du rapport d'audit et du plan d'analyse BCS.
- La série de 503 mois est techniquement complète, mais sa comparabilité distributionnelle n'est pas établie.
- **Décision :** le test prédictif confirmatoire BCS M0–M2 est suspendu. Une variable muette ne suffit pas à corriger les changements de distribution.
- Les données originales pré-restauration et périodes de chevauchement sont annoncées disponibles sur demande auprès de ECFIN-BCS-MAIL@ec.europa.eu. Aucune demande n'a été envoyée ; une approbation de l'auteur est nécessaire avant toute communication en son nom.
- Cette limite concerne la source BCS et non l'ensemble de Psychobusiness. Les travaux CES, le logiciel et le livre continuent.



### Panel BCS–Eurostat aligné et verrou de rupture — 17 décembre 2026

- Le constructeur de panel EU27 a été ajouté et validé par tests automatisés.
- Workflow de données #50017427432 : succès ; artefact ID 17097184959.
- Panel aligné : 503 mois ; échantillon complet cœur : 311 mois (2000-12–2026-10) ; sous-échantillon avec CONS_UNC : 91 mois (2019-04–2026-10).
- Le panel inclut des drapeaux de rupture mensuels et un statut d'admissibilité exploratoire. Le manifeste fixe explicitement `confirmatory_distributional_model_admissible=false`.
- Aucune variable de retard n'est calculée et aucun modèle n'est estimé.
- Le registre des ruptures et le rapport d'audit ont été actualisés. Le test BCS demeure bloqué jusqu'à obtention des séries originales/pré-restauration ou d'une correction validée.

### CCA — grille ridge complète

- Workflow #50017701910 : succès ; six pénalités évaluées sur les trois partitions externes sans sélection sur le test.
- Le rapport `docs/CCA_RIDGE_GRID_OUTER_TEST_SENSITIVITY_2026-12-17.md` a été créé et le tableau correspondant ajouté au working paper v1.2.
- Les deux premières composantes restent positives et relativement stables sur la grille ; la troisième reste faible.
- Le point « scores externes absents pour les pénalités candidates » est clos ; la sensibilité aux catégories rares reste ouverte.

