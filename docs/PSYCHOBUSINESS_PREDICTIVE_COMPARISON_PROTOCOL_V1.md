# Psychobusiness — protocole de validation prédictive comparative V1

Date : 2 janvier 2027  
Statut : protocole pré-enregistré en construction ; exécution empirique bloquée.

## 1. Question scientifique

Le PPM V2 apporte-t-il une amélioration prédictive hors échantillon, reproductible et utile, par rapport à des références naïves, statistiques et économétriques, sur exactement les mêmes origines de prévision ?

Ce protocole teste un apport prédictif incrémental. Il ne démontre ni causalité psychologique, ni validité universelle de Psychobusiness.

## 2. Deux cibles indépendantes

- **Inflation HICP France à t+12 mois** : cible macroéconomique candidate principale. Il faut reconstruire les valeurs disponibles en temps réel, les dates de première publication et les révisions.
- **Attentes de dépenses CES à la vague suivante (C6120)** : cible comportementale secondaire, sous réserve de la vérification de sa formulation, de son codage et de sa comparabilité temporelle. Ce n'est pas une dépense effectivement observée.

Les deux cibles ne sont ni fusionnées ni présentées comme des mesures interchangeables. Leurs horizons, unités, origines et métriques sont rapportés séparément.

## 3. Modèles concurrents

Le PPM V2 est confronté à :
1. naïf dernière valeur ;
2. naïf saisonnier, uniquement si une saisonnalité et l'historique nécessaire sont justifiés ;
3. marche aléatoire avec dérive ;
4. ARIMA/SARIMA, réglé uniquement dans les fenêtres d'entraînement ;
5. ETS (lissage exponentiel) ;
6. régression dynamique / ARIMAX avec prédicteurs disponibles à l'origine de prévision.

La spécification PPM V2 doit être identifiée par un document figé avant tout accès au holdout final. Toute modification ultérieure crée une nouvelle version et exige un nouveau test final indépendant.

## 4. Validation temporelle sans fuite

- Origines de prévision ordonnées strictement dans le temps.
- Fenêtres d'entraînement croissantes et validation à origine glissante.
- Développement chronologique pour sélectionner les modèles et régler les hyperparamètres.
- Holdout final : dernière tranche contiguë de 20 % des origines éligibles, jamais utilisée pour le réglage.
- Aucune division aléatoire pour la conclusion temporelle principale.
- Toute variable doit être disponible à la date d'origine, et non simplement présente dans la base actuelle.
- Les transformations, imputations, normalisations et sélections sont ajustées dans chaque fenêtre d'entraînement seulement.
- Aucune interpolation ne doit franchir une vague ou un mois cible manquant.

La taille minimale de fenêtre d'entraînement reste volontairement « pending inventory » : elle sera déterminée à partir de la couverture authentifiée, puis gelée avant l'ouverture du holdout.

## 5. Mesures de performance

**Prévisions ponctuelles :** MAE (critère principal), RMSE, MASE et erreur moyenne signée.

**Prévisions probabilistes :** Weighted Interval Score (WIS), couverture des intervalles à 80 % et 95 %, largeur moyenne des intervalles. La couverture et la largeur doivent être interprétées ensemble.

Toutes les méthodes sont comparées sur les mêmes origines. Les pertes appariées sont accompagnées d'intervalles de confiance à 95 % par bootstrap en blocs des origines de prévision. Un test de type Diebold-Mariano avec correction HAC/petit échantillon peut être secondaire si le nombre d'origines et la dépendance temporelle le permettent.

## 6. Règle de conclusion

Le meilleur benchmark est sélectionné sur le jeu de développement, jamais sur le holdout final. L'apport prédictif incrémental de PPM V2 n'est revendiqué que si :
- le gain de perte appariée contre ce benchmark a une borne inférieure d'IC à 95 % strictement positive ;
- un seuil de gain pratique, fixé avant ouverture du holdout, est atteint ;
- la RMSE ne montre pas de dégradation substantielle ;
- les intervalles sont correctement calibrés et non dégénérés ;
- le gain n'est pas attribuable à une seule période isolée.

Si ces conditions échouent, la conclusion est « apport prédictif incrémental non démontré ». Cela ne prouve pas l'équivalence des modèles.

## 7. Conditions préalables bloquantes

L'exécution reste interdite jusqu'à preuve indépendante de :
1. l'authenticité des vintages historiques CES ;
2. l'authenticité des vintages HICP et de leur historique de première publication/révision ;
3. la définition et l'alignement exacts de chaque cible ;
4. la disponibilité réelle de chaque prédicteur à chaque origine ;
5. l'approbation de la stabilité des construits et indicateurs ;
6. l'approbation de la comparabilité temporelle ;
7. la signature et le gel du pré-enregistrement.

Le validateur automatise ces règles de protocole ; il ne valide pas les données et ne lance aucun modèle. Les cases de gate du registre restent toutes à `false`.

## 8. Livrables attendus après autorisation

- manifeste des vintages et dates de disponibilité ;
- registre des origines éligibles et des cibles observées ;
- prévisions hors échantillon par modèle et origine, sans données individuelles dans les artefacts publics ;
- rapport de métriques ponctuelles et probabilistes ;
- différences de pertes appariées avec IC ;
- diagnostics de calibration, stabilité et sensibilité ;
- journal des échecs de convergence, exclusions et données manquantes ;
- conclusion limitée aux cibles, périodes, populations et horizons effectivement testés.

## 9. Validation logicielle

```bash
python -m unittest discover -s tests -p "test_predictive_benchmark_protocol.py" -v
python scripts/validate_predictive_benchmark_protocol.py --file config/predictive_benchmark_protocol.json
```

Un résultat valide confirme uniquement la cohérence interne du protocole. Il ne signifie pas que Psychobusiness a réussi une prévision empirique.


## 10. Crosswalk with existing PPM work

This protocol is an integration contract for several distinct prior workstreams, not a claim that all components have already been merged into this CES branch.

| Existing component | Existing scope | Role in this protocol | Remaining limitation |
|---|---|---|---|
| `PPM_NAIVE_BASELINES_AUDIT_V1.md` on `research/ppm-naive-baselines-v1-2027-01-01` | Persistence, expanding mean and linear drift | Reuse as core naïve baselines | One-step synthetic/software evaluation; not a real-data HICP/ARIMA/ETS comparison |
| `forecast_comparison.py` on `research/paired-forecast-comparison-v1-2027-01-01` | Exact matching of target, horizon, origins and actuals; MAE/RMSE | Common-origin forecast scoring | Does not fit models, prove out-of-sample status or calculate uncertainty intervals |
| `diebold_mariano.py` on `research/diebold-mariano-validation-v1-2027-01-02` | Paired loss differentials, Newey-West HAC, optional HLN and Holm | Secondary inferential comparison | Requires valid paired forecasts and justified HAC/multiplicity choices |
| `temporal_nested_cv.py` and `nested_temporal_comparison.py` on `research/ppm-v2-temporal-nested-folds-v1` | Expanding-window nested temporal folds; G/R/N estimator comparison | Candidate fold generator and model-selection pattern | Prototype compares synthetic estimator rows; it does not reconstruct historical release-time information |
| `PPM_V2_FAIR_ESTIMATOR_COMPARISON_PREREGISTRATION.md` on `research/ppm-v2-fair-comparison-protocol-v1` | Fair comparison of group lasso, independent lasso, ridge and null | Keep estimator-selection question separate from target forecasting question | Synthetic DGP benchmark; not the same estimand as HICP forecast superiority |
| `PSYCHOBUSINESS_FORECASTING_FRAMEWORK.md` on `research/forecast-horizon-framework-v1` | General forecast framework and anti-leakage principles | Conceptual framework for target-specific studies | Requires target-specific preregistration and release-vintage reconstruction |

The distinction is important: estimator-level superiority under a declared synthetic DGP is not the same question as whether a complete PPM V2 forecast system improves HICP or CES forecasts in real time.

### Implementation status of comparator families

- Persistence, expanding mean and drift have prior software implementations, but those implementations are not integrated into this CES branch.
- Seasonal naïve is conditional on a defensible seasonal structure and sufficient training history.
- ARIMA and ETS are planned comparators, not yet implemented in the inspected baseline module.
- Econometric ARIMAX remains planned until the target-specific exogenous-variable availability and revision contract is built.
- PPM V2 has a nested temporal estimator prototype on a separate branch, but the exact target-specific forecasting specification must be frozen and referenced before any empirical comparison.

The machine-readable model registry now distinguishes `prototype_exists_not_locked_for_target`, `implemented_in_prior_branch_not_integrated`, `planned_not_implemented` and `locked_and_integrated`. No placeholder is accepted as a locked implementation reference.


## 11. Taille d'échantillon et dépendance des prévisions

Pour une prévision à horizon 12 mois avec origines mensuelles, les erreurs successives peuvent se chevaucher et être fortement dépendantes. Le test de Diebold–Mariano ne sera donc pas appliqué mécaniquement : le nombre minimal d'origines appariées, les retards HAC (au moins h−1 pour des prévisions chevauchantes), la correction HLN et le nombre de blocs bootstrap doivent être justifiés avant le holdout final. Si le nombre effectif de blocs est insuffisant, les résultats restent descriptifs et aucune supériorité statistique n'est revendiquée. Le seuil n'est pas fixé arbitrairement avant l'inventaire authentifié des origines.
