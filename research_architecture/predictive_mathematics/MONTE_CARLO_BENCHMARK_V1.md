# PPM — benchmark synthétique multi-graines V1

**Date :** 14 décembre 2026  
**Statut :** banc logiciel exploratoire ; résultats synthétiques uniquement.

## Protocole exécuté

- 100 graines consécutives à partir de 20261214 (graines 20261214 à 20261313).
- Deux tailles de panel : n = 200 et n = 350.
- Six DGP : nul, effet moyen faible, effet de dispersion, effet non linéaire, dérive temporelle et mesure bruitée.
- Validation temporelle expanding-window à un pas ; origines espacées de 40 observations ; minimum d'entraînement = 32 % de n (64 observations pour n=200 ; 112 pour n=350).
- Les modèles sont comparés sur les mêmes origines temporelles dans chaque réplication.
- Gain MAE = MAE du modèle de base − MAE du modèle augmenté ; gain positif = amélioration, gain négatif = dégradation.
- Résumés inter-graines : moyenne, médiane, écart-type, quantiles 5/95 et fréquences de gains positifs, négatifs et nuls.
- Comparaisons incrémentales : M0→M1, M1→M2, M2→M3, et comparaison globale M0→M3.

Les estimations ci-dessous ont été exécutées localement avec le moteur et le script du dépôt. Le workflow CI est désormais configuré pour répéter ce protocole et conserver le JSON agrégé comme artefact. Les fréquences sont descriptives : elles ne sont ni des p-values, ni des taux de rejet, ni une puissance statistique.

## Résultats MAE — médiane du gain (fréquence d'amélioration)

| n | DGP | M1 vs M0 | M2 vs M1 | M3 vs M2 | M3 vs M0 |
|---:|---|---:|---:|---:|---:|
| 200 | Nul | −0,0044 (39 %) | −0,0016 (48 %) | −0,0049 (47 %) | −0,0014 (49 %) |
| 200 | Moyenne faible | +0,0340 (64 %) | −0,0028 (44 %) | +0,0099 (56 %) | +0,0367 (64 %) |
| 200 | Dispersion | −0,0024 (47 %) | +0,1686 (79 %) | +0,0263 (62 %) | +0,2022 (79 %) |
| 200 | Non linéaire | −0,0032 (46 %) | +0,0013 (50 %) | +0,0438 (67 %) | +0,0521 (65 %) |
| 200 | Dérive | −0,0020 (45 %) | +0,0389 (75 %) | +0,0024 (53 %) | +0,0424 (75 %) |
| 200 | Mesure bruitée | −0,0009 (46 %) | −0,0110 (37 %) | +0,0009 (50 %) | −0,0119 (43 %) |
| 350 | Nul | −0,0027 (40 %) | −0,0022 (44 %) | +0,0016 (52 %) | +0,0001 (50 %) |
| 350 | Moyenne faible | +0,0385 (66 %) | −0,0025 (47 %) | +0,0192 (60 %) | +0,0671 (65 %) |
| 350 | Dispersion | +0,0004 (52 %) | +0,1194 (79 %) | +0,0283 (61 %) | +0,1454 (81 %) |
| 350 | Non linéaire | −0,0006 (46 %) | +0,0046 (56 %) | +0,0640 (74 %) | +0,0570 (71 %) |
| 350 | Dérive | −0,0006 (45 %) | +0,0304 (72 %) | +0,0096 (60 %) | +0,0497 (76 %) |
| 350 | Mesure bruitée | +0,0003 (52 %) | −0,0012 (45 %) | −0,0063 (40 %) | −0,0078 (45 %) |

Le pourcentage entre parenthèses est la fréquence de graines où le modèle augmenté améliore la MAE. La fréquence de dégradation est son complément, sauf gains exactement nuls.

## Dégradations possibles — comparaison globale M3 vs M0

| n | DGP | Gain médian | Quantile 5 % | Quantile 95 % | Amélioration | Dégradation |
|---:|---|---:|---:|---:|---:|---:|
| 200 | Nul | −0,0014 | −0,1155 | +0,0897 | 49 % | 51 % |
| 200 | Mesure bruitée | −0,0119 | −0,1101 | +0,0687 | 43 % | 57 % |
| 350 | Nul | +0,0001 | −0,0598 | +0,0558 | 50 % | 50 % |
| 350 | Mesure bruitée | −0,0078 | −0,0702 | +0,0585 | 45 % | 55 % |

Les quantiles inter-graines couvrent zéro dans ces quatre cellules : aucun gain global robuste de M3 sur M0 n'apparaît sous nullité ou mesure bruitée. Les fréquences de dégradation montrent qu'un enrichissement du modèle peut détériorer la prévision, et pas seulement ne rien apporter.

## Lecture méthodologique

1. **Scénario nul :** M3 ne bat M0 que dans 49 % des graines à n=200 et 50 % à n=350. La médiane est proche de zéro. Ce résultat est cohérent avec l'absence de signal psychologique injecté ; il ne permet pas d'estimer un taux de faux positifs au sens d'un test statistique.
2. **Effet moyen faible :** M1 améliore M0 dans 64 % et 66 % des graines ; les gains médians sont +0,0340 et +0,0385. Le signal injecté est récupéré de façon imparfaite et variable.
3. **Effet de dispersion :** M2 améliore M1 dans 79 % des graines aux deux tailles ; les gains médians sont +0,1686 et +0,1194. Ce résultat vérifie surtout la capacité du modèle à exploiter une relation construite dans le DGP.
4. **Effet non linéaire :** M3 améliore M2 dans 67 % et 74 % des graines ; le terme quadratique inclus dans M3 contribue au signal programmé.
5. **Dérive :** M2 améliore M1 dans 75 % et 72 % des graines, mais le score agrégé ne démontre pas que le moteur détecte correctement la date ou la forme d'une rupture. Il faudra un diagnostic séparé par régime et un test final intact.
6. **Mesure bruitée :** M3 dégrade M0 dans 57 % et 55 % des graines. M2 dégrade M1 dans 63 % et 55 % des graines. L'ajout de variables psychologiques bruitées n'est donc pas automatiquement bénéfique.

## Limites et prochaines validations

- Les DGP, tailles d'effet et mécanismes de bruit sont définis par le développeur ; ils ne reproduisent pas toute la complexité d'une enquête ou d'une économie réelle.
- L'espacement de 40 observations donne seulement 4 origines évaluées pour n=200 et 6 pour n=350. Les résultats sont donc un stress-test multi-graines, pas une évaluation fine de stabilité temporelle.
- Les tailles d'effet et niveaux d'erreur de mesure ne sont pas encore balayés sur une grille de paramètres.
- Aucun holdout chronologique final indépendant, poids d'enquête, bootstrap de plan, propagation de l'erreur d'estimation des mesures psychologiques, validation géographique ou test formel de comparaison prédictive n'est implémenté.
- Les modèles M0–M3 sont des OLS synthétiques avec stabilisation numérique minime ; aucune conclusion ne se transpose directement à une performance empirique.
- Les quantiles décrivent la variation entre panneaux simulés et ne remplacent pas des intervalles d'incertitude calculés sur des données réelles.
- Le test unitaire à graine unique reste un test de non-régression logicielle ; la batterie multi-graines le complète, sans le transformer en validation théorique.

## Reproductibilité

```bash
python research_architecture/predictive_mathematics/monte_carlo_benchmark.py \
  --seeds 100 --sizes 200,350 --step 40 \
  --base-seed 20261214 --min-train-fraction 0.32 \
  --output monte_carlo_results_v2.json
```

Le workflow `.github/workflows/psychobusiness-contract-tests.yml` exécute désormais cette commande et téléverse le JSON agrégé comme artefact `ppm-monte-carlo-results`. Aucun microdata ni résidu individuel n'est exporté.

**Conclusion limitée :** le moteur retrouve certains signaux lorsqu'ils sont explicitement injectés, mais ses gains sont hétérogènes et des dégradations apparaissent sous nullité et bruit de mesure. Ce résultat justifie de poursuivre les tests de robustesse ; il ne valide pas empiriquement la Psychobusiness.
