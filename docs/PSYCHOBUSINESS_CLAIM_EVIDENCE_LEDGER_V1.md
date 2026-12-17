# Registre des affirmations et preuves — Psychobusiness

**Version :** 1.0 — 16 décembre 2026  
**Statut général :** programme de recherche en construction ; aucune validation empirique confirmatoire ou causale établie.

Ce registre empêche de transformer des hypothèses, simulations, tests logiciels ou associations descriptives en preuves empiriques.

## 1. Échelle de preuve

| Niveau | Signification | Ce que le niveau ne démontre pas |
|---|---|---|
| T0 — Théorique | définition, mécanisme proposé, revue de littérature | existence empirique du mécanisme |
| T1 — Mathématique | proposition formalisée et démontrée sous hypothèses explicites | validité des hypothèses dans le monde réel |
| T2 — Logiciel | tests unitaires, contrats de données, reproductibilité technique | validité du construit ou du modèle |
| T3 — Simulation | comportement connu sous DGP synthétique | performance dans une population réelle |
| T4 — Descriptif exploratoire | distributions, associations ou indicateurs sur données observées | prédiction hors échantillon ou causalité |
| T5 — Empirique prédictif | amélioration reproductible hors échantillon, comparaison à des baselines | causalité ou généralisation universelle |
| T6 — Réplication indépendante | résultat reproduit sur autre période, population ou source, protocole préspécifié | causalité sans identification dédiée |
| T7 — Confirmatoire/externe | réplication indépendante, revue externe, protocole gelé et robustesse | preuve définitive ou loi universelle |

Les niveaux ne sont pas automatiquement cumulatifs : un modèle peut avoir de bons tests logiciels et échouer empiriquement.

## 2. Registre des affirmations centrales

| ID | Affirmation testable | Mesure/test de falsification | Source candidate | État actuel |
|---|---|---|---|---|
| PB-01 | Les perceptions économiques subjectives ajoutent une information prédictive sur le bien-être matériel au-delà des variables socio-économiques. | Comparer M1 socio-économique à M2 + perceptions sur test hors grappe ; ΔRMSE/ΔMAE et calibration. | EHCVM1/2 | T0/T2 ; aucune validation empirique |
| PB-02 | Les mesures subjectives communes sont suffisamment comparables entre EHCVM1 et EHCVM2. | Audit de formulation, modalités, non-réponse, répondant, invariance et distributions. | EHCVM1/2 | T2 ; crosswalk logiciel seulement |
| PB-03 | Les perceptions subjectives conservent un apport prédictif lors du transfert temporel. | Entraîner EHCVM1, tester EHCVM2 ; distinguer transfert global et grappes tenues à l'écart. | EHCVM1/2 | Protocole pré-enregistré ; non testé |
| PB-04 | La privation vécue est associée aux perceptions économiques et comportements déclarés. | Régressions/analyses descriptives pondérées, puis prédiction hors échantillon si PSU/strates accessibles. | Afrobarometer R10 | T4 descriptif LPI reproduit ; pas de test prédictif |
| PB-05 | Les préoccupations financières et la résilience subjective ajoutent une information sur l'inclusion financière. | M1 socio-économique vs M2 + fin45/fin24a/fin24b ; Brier/log-loss/calibration. | Global Findex Togo 2024 | T0/T2 ; contrat et protocole seulement |
| PB-06 | Le group lasso multi-sorties identifie de façon stable des groupes pertinents entre outcomes distincts. | Stress-test DGP, KKT, comparateur indépendant, fréquence de sélection, Jaccard, stabilité sous bruit/colinéarité. | Simulations PPM V2 | T2/T3 ; aucun résultat populationnel |
| PB-07 | Les relations observées reflètent des mécanismes causaux psychologiques. | Essai randomisé, quasi-expérience crédible ou stratégie d'identification causale préspécifiée. | Aucune source actuelle suffisante | Non démontré ; aucune revendication autorisée |
| PB-08 | Il existe un construit latent général « Psychobusiness » mesurable de façon invariance entre domaines. | Théorie de mesure, CFA/IRT, validité convergente/discriminante, invariance inter-enquêtes et inter-pays. | EHCVM, Afrobarometer, Findex | Non défini/validé ; ne pas créer d'index global |
| PB-09 | Les distributions agrégées BCS des réponses Q2/Q9 ajoutent une information prédictive sur le volume des ventes au détail au-delà des fondamentaux et des soldes moyens. | Comparaison M0 macroéconomique, M1 + soldes Q2/Q9, M2 + entropies ; validation temporelle hors échantillon, après résolution des ruptures de mesure. | BCS EU/EA + Eurostat EU27_2020 | Bloqué : extraction réussie, mais plusieurs ruptures non corrigées au niveau des parts détaillées ; aucun modèle estimé. |

## 3. Résultats négatifs qui réfuteraient les hypothèses

- PB-01 est non soutenue si l'ajout des perceptions ne réduit pas l'erreur prédictive sur le test indépendant ou dégrade la calibration.
- PB-02 est non soutenue si les formulations, modalités, répondants ou non-réponses empêchent une correspondance défendable.
- PB-03 est non soutenue si l'amélioration disparaît ou s'inverse sur l'édition suivante ou les grappes tenues à l'écart.
- PB-04 est non soutenue si les associations ne sont pas robustes aux poids, aux non-réponses et aux spécifications pré-enregistrées.
- PB-05 est non soutenue si les mesures de préoccupation/résilience n'améliorent pas la prédiction de l'inclusion financière.
- PB-06 est non soutenue si les sélections sont instables, si le KKT échoue, ou si un comparateur indépendant montre une performance inférieure.
- PB-07 reste non démontrée en l'absence d'un plan d'identification causale.
- PB-08 est non soutenue si la structure factorielle ou l'invariance échoue.
- PB-09 reste non testée tant que les ruptures documentées des parts Q2/Q9 ne sont pas résolues ; après correction, elle sera non soutenue si M2 n'améliore pas les prévisions hors échantillon par rapport à M1.

Les résultats nuls, négatifs et contradictoires doivent être publiés et conservés dans les artefacts de recherche.

## 4. État des preuves disponibles au 16 décembre 2026

### Fondements et formalisation
- Revue de positionnement : programme interdisciplinaire en construction, pas discipline autonome validée.
- Hypothèses PB-01 à PB-08 opérationnalisées.
- Audits mathématiques du ridge multi-sorties, group lasso, poids, validation groupée et fuite de lags documentés.
- Solver group lasso : convergence explicite, résidu KKT et référence analytique un groupe ajoutés.
- Stabilité de sélection : DGP synthétiques et grille 4 scénarios × 3 pénalités testés.

### Logiciel
- Tests unitaires et CI PPM M0–M3 réussis sur les branches de recherche.
- Contrats EHCVM1/EHCVM2 et Global Findex testés sur fixtures synthétiques.
- Aucun test logiciel ne constitue une preuve empirique.



### Monte-Carlo M0–M3
- 100 graines × 2 tailles (n=200, 350) × 6 DGP ; expanding-window one-step forecast.
- M2 (ajout dispersion/asymétrie) améliore nettement M1 dans les DGP dispersion et drift, n'apporte pas de gain sous null/weak_mean et dégrade sous noisy_measure.
- M3 (ajout dynamique/non-linéaire) apporte son principal gain dans le DGP nonlinear.
- Le rapport complet est `docs/PPM_M0_M3_MONTE_CARLO_RESULTS_2026-12-16.md`. Les gains et fréquences sont descriptifs des DGP, pas des p-values ni une preuve empirique.

### Simulation de sélection
- Le petit stress-test (n=90, 3 graines, 12 cellules) a trouvé un taux de faux positifs psychologiques sous DGP nul de 1,00, 0,889 et 0,111 pour les pénalités 0,03, 0,10 et 0,30.
- Le lasso indépendant donne des résultats proches ; le group lasso n'a pas montré de supériorité et a un rappel plus faible dans le DGP suppressor à pénalité forte.
- Le benchmark étendu PR #26 (n=250, 30 graines, 12 cellules) converge à 100 % ; résidus KKT moyens group lasso de l'ordre de 10⁻⁷. Sous DGP nul, FPR psychologique group lasso = 0,956 / 0,789 / 0,067 aux pénalités 0,03 / 0,10 / 0,30 ; le lasso indépendant donne 0,956 / 0,789 / 0,144.
- Le group lasso n'est pas dominant : le lasso indépendant a un Jaccard supérieur dans le DGP latent partagé aux pénalités 0,10 et 0,30, et un rappel supérieur dans le DGP suppressor à pénalité 0,30 (1,00 vs 0,967). Comparaison à interpréter avec prudence : le ratio nominal de pénalité est identique, mais les lambda_max sont calculés différemment (joint multi-sorties vs par cible), donc les intensités de régularisation ne sont pas appariées ; une comparaison équitable exige une validation imbriquée commune ou une sparsité comparable.
- Monte-Carlo prédictif (100 graines, n=200/350) : l'apport M2 vs M1 est négatif en RMSE sous DGP nul, moyenne faible et mesure bruitée, mais positif sous dispersion et dérive. L'amélioration dépend du DGP ; aucun avantage universel n'est démontré.
- Rapport complet : `docs/PPM_V2_SELECTION_STABILITY_RESULTS_2026-12-16.md`, artefact CI #49919809250. Ces résultats restent T3, simulations synthétiques, et ne valident aucune population. Une grille de sensibilité à deux graines (n=90) trouve encore un FPR group lasso de 0,833 sous DGP nul aux quatre combinaisons de chargement latent/bruit testées ; le lasso indépendant est parfois inférieur (0,667). Sous effets directs, le rappel reste 1,00 pour les deux méthodes, mais le Jaccard group lasso varie de 0,70 à 0,90 et est parfois plus faible que le lasso indépendant.

### Données
- Afrobarometer R10 : LPI reproduit selon le codebook sur 1 192 répondants complets ; résultats descriptifs seulement. Le plan est partiellement documenté, mais PSU/strates opérationnels manquent dans les exports.
- EHCVM1/2 : dictionnaires et questionnaires examinés ; microdonnées non traitées dans ce lot ; strates annoncées mais champ opérationnel et variance à confirmer.
- Global Findex : catalogue/dictionnaire examinés ; microdonnées non téléchargées ; poids final documenté, PSU/strates absents du dictionnaire public.
- Aucun résultat prédictif T5, aucune réplication indépendante T6, aucune validation confirmatoire T7 à ce stade.

## 5. Règles de communication

- Dire « hypothèse », « candidate », « simulation », « descriptif », « exploratoire », « prédictif » ou « causal » avec le niveau de preuve exact.
- Ne jamais dire « Psychobusiness fonctionne » sur la seule base d'une simulation, d'un ajustement in-sample, d'un LPI descriptif ou d'une CI verte.
- Ne jamais confondre association, prédiction, transportabilité et causalité.
- Ne jamais fusionner les scores EHCVM, LPI et Global Findex dans un index psychobusiness unique sans modèle de mesure et invariance.
- Les PR de recherche restent ouvertes en brouillon et non fusionnées jusqu'à revue scientifique et vérification des dépendances.

## 6. Conditions minimales avant une affirmation de validité

1. Définition du construit et de l'estimand gelée.
2. Questionnaire, dictionnaire, unité d'analyse, poids, PSU, strates et variance vérifiés.
3. Baseline pertinente et comparaison préspécifiée.
4. Validation hors échantillon sans fuite et, si possible, tenue à l'écart de PSU.
5. Mesures d'erreur, calibration et incertitude appropriées.
6. Réplication indépendante sur une autre période ou source.
7. Analyse des résultats négatifs et sensibilités.
8. Revue externe indépendante.

**Conclusion :** Psychobusiness est actuellement un programme de recherche structuré, doté d'hypothèses testables, de formalisation et d'outils en développement. Son efficacité prédictive réelle, sa validité de mesure, sa transportabilité et toute prétention causale restent à démontrer.
