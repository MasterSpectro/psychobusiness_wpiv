# PPM — registre d'implémentation et de validation

**Version :** 1.0 — 15 décembre 2026  
**Branche :** `research/ppm-survey-weights-prototype`  
**Portée :** suivi du prototype PPM uniquement. Les analyses confirmatoires WPIV/CES ne sont pas modifiées.

| Fonctionnalité | État | Précision / preuve |
|---|---|---|
| Régression OLS M0–M3 | Prototype réalisé | Moteur OLS synthétique ; pas encore une implémentation empirique validée. |
| Validation temporelle à un pas | Prototype réalisé | Fenêtre croissante ; origines et horizon documentés. |
| Benchmark naïf | Réalisé | Persistance de la cible comme référence simple. |
| Tests synthétiques | CI initiale run 49595433908 réussie ; suite V1.1 en cours | Contrôles logiciels uniquement ; la nouvelle grille effet/bruit et le holdout final doivent terminer leur CI avant d'être marqués validés. |
| Pondérations d'enquêtes | Prototype ponctuel V1 | WLS non régularisée par défaut ; ridge seulement sur demande explicite ; taille effective de Kish descriptive. Aucune variance design-based, strates, grappes, poids répliqués ni correction de non-réponse. |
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


## V1.1 — effet, bruit et holdout final

- Le moteur accepte désormais un multiplicateur d'effet structurel et un niveau de bruit de mesure séparé, tout en conservant les valeurs par défaut du benchmark V1.
- `sensitivity_benchmark.py` couvre les scénarios nul, effet moyen, dispersion, non-linéarité, dérive et mesure bruitée ; 50 graines par cellule, tailles 200/350, grille d'effets 0/0,5/1/1,5 et de bruit 0/0,5/1/1,5.
- Les origines temporelles sont densifiées (pas 10 au lieu de 40).
- Un holdout chronologique final de 20 % est réservé ; les modèles sont ajustés une fois sur le premier bloc et ne sont pas réestimés sur le test.
- Le WLS d'enquête est désormais non régularisé par défaut. Une pénalité ridge ne peut être appliquée que si elle est explicitement fournie ; cela évite de présenter silencieusement une estimation ridge comme OLS.
- Le workflow `.github/workflows/ppm-sensitivity-benchmark.yml` est déclenché sur la branche PPM. CI run `49743890354` et contract CI run `49743897390` étaient en cours lors de cette mise à jour.

## Limites toujours bloquantes

- Le WLS actuel ne fournit toujours pas d'erreurs-types ou d'intervalles valides pour un plan d'enquête complexe.
- La propagation de l'incertitude psychométrique, les intervalles prédictifs et la calibration restent à développer.
- Aucun benchmark sur données réelles n'a encore été exécuté.
- Les DGP synthétiques ne démontrent ni un mécanisme réel, ni une performance empirique, ni la validité générale de Psychobusiness.
