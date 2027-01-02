# PPM V2 — spécification opérationnelle MASE et WIS V1

Statut : prototype logiciel de métriques ; aucune prévision empirique n'a été exécutée.

## MASE

Pour chaque origine o, le dénominateur est calculé exclusivement à partir de l'historique de la fenêtre d'entraînement de cette origine :

s_o(m) = moyenne des |y_t - y_(t-m)| dans l'historique d'entraînement.

MASE_o = |y_(o+h) - prévision_(o+h|o)| / s_o(m).

m=1 définit la référence naïve non saisonnière ; m=12 peut être pré-déclaré pour une série mensuelle saisonnière. Le choix du lag doit être fixé avant le holdout et ne doit pas être choisi selon les performances finales. L'échelle est recalculée à chaque origine.

Si l'échelle naïve est nulle, MASE est indéfini : le calcul échoue explicitement pour cette origine. Aucun epsilon arbitraire n'est ajouté. Le rapport final doit dénombrer ces cas et les raisons d'exclusion. MAE et RMSE restent rapportés en complément.

## WIS

Chaque origine doit fournir une médiane prédictive explicite et des intervalles prédictifs centraux déclarés (par exemple 50 %, 80 %, 95 %). Le point forecast générique n'est pas automatiquement assimilé à la médiane.

Pour un intervalle de niveau 1-alpha, IS_alpha = (u-l) + (2/alpha)(l-y) si y<l, + (2/alpha)(y-u) si y>u, sinon u-l.

WIS = [0.5*|y-médiane| + somme_k (alpha_k/2)*IS_alpha_k] / (K+0.5).

Un WIS plus faible est meilleur. Il doit être interprété conjointement avec la couverture empirique et la largeur moyenne par niveau. Une bonne couverture obtenue avec des intervalles excessivement larges n'est pas une prévision informative. Les intervalles doivent être centraux et emboîtés ; les niveaux nominaux doivent être identiques entre modèles.

## Calibration et dépendance temporelle

La couverture empirique est descriptive, pas une preuve automatique de calibration. Les intervalles doivent être calibrés sur des données antérieures à l'origine, distinctes du test. Les horizons chevauchants créent une dépendance ; les différences de WIS peuvent être accompagnées d'intervalles bootstrap en blocs, avec longueur de bloc justifiée avant le holdout.

## Comparabilité et garde-fous

- Même cible, horizon, origines et réalisations pour tous les modèles.
- MASE : historique propre à chaque origine, strictement antérieur à celle-ci, et même lag naïf pré-déclaré.
- WIS : mêmes niveaux nominaux d'intervalles pour tous les modèles.
- Échecs d'ajustement, d'intervalle ou d'échelle consignés, jamais silencieusement imputés.
- Les fonctions scorent les prévisions fournies ; elles n'authentifient ni les vintages ni les dates de disponibilité.

API : score_mase(actual_by_origin, forecasts_by_model, training_history_by_origin, seasonal_period=...) et score_wis(actual_by_origin, forecasts_by_model, block_length=...).

La réussite des tests synthétiques validera uniquement le comportement logiciel. Elle ne certifiera ni les microdonnées CES, ni les vintages HICP, ni les origines, ni une supériorité prédictive de Psychobusiness.


## Intégration au rapport comparatif

Le module d'évaluation intégré accepte désormais les historiques par origine et les prévisions probabilistes en arguments optionnels :

- `training_history_by_origin` + `mase_seasonal_period` déclenchent MASE ;
- `probabilistic_forecasts_by_model` déclenche WIS ;
- les deux résultats doivent couvrir exactement les mêmes origines communes que les scores ponctuels ; toute divergence déclenche une erreur plutôt qu'une comparaison sur des sous-échantillons différents.

Les arguments MASE/WIS sont facultatifs pour préserver la compatibilité des appels antérieurs. Lorsqu'ils ne sont pas fournis, le rapport indique explicitement que la métrique correspondante n'a pas été calculée. La couverture reste un diagnostic descriptif et le rapport conserve le garde-fou d'absence d'autorisation empirique.
