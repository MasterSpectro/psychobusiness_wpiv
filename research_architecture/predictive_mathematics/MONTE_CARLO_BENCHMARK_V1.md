# PPM — benchmark synthétique multi-graines V1

**Date :** 14 décembre 2026  
**Statut :** pilote logiciel exploratoire ; résultats synthétiques uniquement.

## Protocole exécuté

- 30 graines consécutives à partir de 20261214 ; deux tailles de panel (n = 200 et 350).
- Six DGP : nul, effet moyen faible, effet de dispersion, effet non linéaire, dérive temporelle et mesure bruitée.
- Validation temporelle expanding-window à un pas ; origines espacées de 20 observations ; minimum d’entraînement = 32 % de n.
- Comparaisons de MAE/RMSE sur des origines communes. Le gain est défini comme erreur du modèle de base moins erreur du modèle augmenté : positif = amélioration du modèle augmenté.
- Quantiles 5/50/95 et fréquence des graines où le modèle augmenté améliore la MAE.

Ce pilote est limité : 30 graines et un espacement d’origine grossier. Il repère des comportements du moteur, mais n’estime précisément ni puissance ni taux de faux positifs. Les fréquences positives sont descriptives : elles ne sont ni des p-values, ni des tailles de test, ni des probabilités de validité de la théorie.

## Résultats MAE

Dans chaque cellule : gain médian (fréquence de gain positif).

| n | DGP | M1 vs M0 | M2 vs M1 | M3 vs M2 | M3 vs M0 |
|---:|---|---:|---:|---:|---:|
| 200 | null | 0.0031 (53%) | -0.0021 (43%) | 0.0024 (50%) | -0.0072 (43%) |
| 200 | weak_mean | 0.0507 (70%) | 0.0013 (53%) | 0.0042 (53%) | 0.0403 (57%) |
| 200 | dispersion | -0.0019 (47%) | 0.1482 (87%) | -0.0042 (43%) | 0.1520 (90%) |
| 200 | nonlinear | 0.0019 (50%) | -0.0008 (50%) | 0.0583 (70%) | 0.0562 (73%) |
| 200 | drift | 0.0033 (63%) | 0.0263 (77%) | 0.0032 (57%) | 0.0365 (80%) |
| 200 | noisy_measure | -0.0035 (37%) | 0.0034 (60%) | 0.0004 (50%) | -0.0049 (47%) |
| 350 | null | -0.0016 (33%) | -0.0041 (40%) | -0.0017 (43%) | -0.0034 (50%) |
| 350 | weak_mean | 0.0506 (80%) | -0.0032 (40%) | 0.0156 (57%) | 0.0425 (83%) |
| 350 | dispersion | 0.0016 (53%) | 0.1801 (87%) | 0.0040 (50%) | 0.1755 (93%) |
| 350 | nonlinear | 0.0008 (57%) | 0.0071 (67%) | 0.0563 (83%) | 0.0427 (83%) |
| 350 | drift | -0.0019 (33%) | 0.0347 (80%) | 0.0069 (67%) | 0.0425 (87%) |
| 350 | noisy_measure | -0.0016 (47%) | 0.0014 (60%) | -0.0074 (30%) | -0.0111 (30%) |

## Lecture prudente

1. **Scénario nul :** M3 ne bat pas M0 de façon systématique (43 % à n=200 ; 50 % à n=350). Compatible avec l’absence de signal stable dans ce pilote, mais 30 graines ne caractérisent pas un taux de faux positifs.
2. **Effet moyen faible :** M1 améliore M0 dans 70 % et 80 % des graines. Le gain médian M1–M0 est d’environ 0,051 en MAE aux deux tailles.
3. **Effet de dispersion :** M2 améliore M1 dans 87 % des graines aux deux tailles ; gain médian 0,148–0,180. Le DGP injecte explicitement cet effet : ce résultat vérifie la récupération d’un signal construit.
4. **Effet non linéaire :** M3 améliore M2 dans 70 % puis 83 % des graines, conformément au terme quadratique disponible dans M3.
5. **Dérive :** les gains varient selon les graines et la taille. Le score agrégé ne remplace pas une analyse par période ni un holdout final intact.
6. **Mesure bruitée :** M3 ne bat M0 que dans 47 % et 30 % des graines ; les ajouts psychologiques ne sont donc pas automatiquement bénéfiques lorsque les mesures sont bruitées.

## Limites et corrections requises

- Les DGP sont construits par le développeur et ne reproduisent pas toute la complexité d’une enquête ou d’une économie réelle.
- Les tailles d’effet et le niveau de bruit ne sont pas encore balayés systématiquement.
- Le pas de 20 réduit fortement le nombre d’origines évaluées ; répéter avec des origines plus denses et un test chronologique final intact.
- Le moteur OLS, les caractéristiques synthétiques et la construction du signal peuvent favoriser certaines spécifications.
- Les quantiles décrivent la distribution inter-graines ; ils ne remplacent pas une incertitude d’estimation sur données réelles.
- Aucun poids d’enquête, bootstrap de plan, erreur de mesure estimée, validation géographique ou test formel de comparaison prédictive n’est intégré.
- Les tests à graine unique doivent être complétés par des tests de propriétés et de non-régression multi-graines.

## Reproductibilité

```bash
python research_architecture/predictive_mathematics/monte_carlo_benchmark.py --seeds 30 --sizes 200,350 --step 20 --output monte_carlo_results_v1.json
```

Le script peut produire les résumés quantiles et fréquences par DGP et taille. Ces résultats ne constituent pas une validation empirique de Psychobusiness.
