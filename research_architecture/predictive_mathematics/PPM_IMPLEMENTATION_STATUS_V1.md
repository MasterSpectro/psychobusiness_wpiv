# PPM — registre d'implémentation et de validation

**Version :** 1.0 — 15 décembre 2026  
**Branche :** `research/ppm-survey-weights-prototype`  
**Portée :** suivi du prototype PPM uniquement. Les analyses confirmatoires WPIV/CES ne sont pas modifiées.

| Fonctionnalité | État | Précision / preuve |
|---|---|---|
| Régression OLS M0–M3 | Prototype réalisé | Moteur OLS synthétique ; pas encore une implémentation empirique validée. |
| Validation temporelle à un pas | Prototype réalisé | Fenêtre croissante ; origines et horizon documentés. |
| Benchmark naïf | Réalisé | Persistance de la cible comme référence simple. |
| Tests synthétiques | 8 réussis localement (état rapporté) | Tests logiciels, non preuve scientifique ; ajouter CI et tests de régression sur la branche de travail. |
| Pondérations d'enquêtes | Prototype initial ajouté | WLS par poids de cas + taille effective de Kish ; pas de variance design-based, strates, grappes, poids répliqués ni correction de non-réponse. |
| Propagation de l'incertitude psychométrique | À développer | Bootstrap respectant le plan d'enquête, réplications de poids ou imputations multiples ; invariance de mesure à examiner. |
| Intervalles prédictifs et calibration | À développer | Couverture, largeur, scores propres et diagnostics de calibration sur validation chronologique. |
| ARIMA, ETS et modèles avancés | À développer | Baselines à ajouter après validation des séries, fréquences, saisonnalités et disponibilité temporelle. |
| Validation géographique | À développer | Validation leave-one-country/region-out ou blocs géographiques, selon la structure des données. |
| Comparaisons sur données réelles | À entreprendre | Sources, licences, dates de disponibilité, population cible et qualité de mesure à auditer avant analyse. |

## Correctif de convention des gains

Les clés JSON du benchmark sont maintenant nommées selon la convention `modèle_augmenté_vs_modèle_base`. Par exemple, `M1_vs_M0` contient l'erreur de M0 moins l'erreur de M1 ; un gain positif signifie que M1 réduit l'erreur. Cette convention évite l'ambiguïté précédente où le nom de la clé inversait le sens de la soustraction.

## Pondérations : ce qui est implémenté

`survey_weighted_ols.py` fournit une estimation ponctuelle par moindres carrés pondérés, accepte les poids de cas positifs ou nuls, contrôle les valeurs invalides et rapporte la taille effective de Kish :

`n_eff = (sum(w))^2 / sum(w^2)`.

La normalisation des poids à moyenne un ne change pas les coefficients. La taille effective de Kish est un indicateur descriptif de concentration des poids, pas une correction universelle de variance ni le nombre exact d'observations indépendantes.

**Important :** un poids d'enquête ne suffit pas à représenter un plan complexe. Pour l'inférence, il faudra aussi fournir les strates, unités primaires d'échantillonnage, éventuels poids répliqués, correction de population finie et règles de non-réponse/calibrage. Le prototype ne doit donc pas encore être utilisé pour produire des erreurs-types, p-values ou intervalles de confiance sur enquête réelle.

## Prochaines étapes techniques

1. Exécuter la suite de tests sur cette branche et faire vérifier la CI.
2. Étendre l'interface de données pour accepter un objet de plan d'enquête explicite (poids, strate, PSU, réplications), sans présumer que toutes les enquêtes partagent la même structure.
3. Définir une procédure de propagation de l'incertitude psychométrique compatible avec le plan et la structure temporelle.
4. Ajouter intervalles prédictifs et calibration, puis des modèles ETS/ARIMA comme baselines lorsque les données sont adaptées.
5. Ajouter un protocole de validation géographique et enfin un benchmark sur données réelles auditées.

## Règles de gouvernance

- Aucun résultat synthétique ne doit être présenté comme validation empirique.
- Aucun changement aux analyses confirmatoires WPIV/CES.
- Aucun ajout automatique de données personnelles ou microdonnées au dépôt.
- Les extensions sont proposées via branche et pull request ; fusion après revue humaine.
