# Psychobusiness — Diebold-Mariano forecast comparison V1

**Statut :** implémentation méthodologique initiale ; validation logicielle par tests synthétiques uniquement.  
**Dépendance :** contrat de comparaison strictement appariée (même cible, horizon, origine et valeur observée).

## Question traitée

Le test de Diebold-Mariano compare la précision prédictive de deux modèles sur des prévisions appariées. Il teste si la différence moyenne de perte est nulle. Il ne prouve pas qu'un modèle est explicativement vrai ni qu'il identifie un mécanisme psychologique.

## Convention de signe

Pour chaque origine t, le différentiel de perte est :

d_t = L(erreur_baseline,t) - L(erreur_candidat,t)

Un différentiel moyen positif favorise le candidat. Deux fonctions de perte sont disponibles : erreur absolue et erreur quadratique. Les résultats restent séparés par cible et horizon.

## Dépendance temporelle et variance HAC

La variance de long terme est estimée par Newey-West avec pondérations de Bartlett. Par défaut, le nombre de retards HAC est h-1, où h est l'horizon de prévision. Pour des prévisions chevauchantes à plusieurs pas, l'utilisateur peut spécifier davantage de retards, mais pas moins que h-1. La série est ordonnée par valid_time, puis par origin. Les dates doivent donc être fournies dans un format chronologiquement triable, de préférence ISO-8601.

Le facteur de correction de petit échantillon de Harvey-Leybourne-Newbold peut être activé. Lorsqu'il est activé, la statistique corrigée est comparée à une loi de Student à n-1 degrés de liberté ; sans cette correction, la p-value repose sur l'approximation normale asymptotique. Cette référence de Student reste une approximation de petit échantillon et ne dispense pas de vérifier les hypothèses, le nombre d'observations et la dépendance temporelle.

## Sorties et interprétation

Le moteur renvoie, pour chaque candidat, le différentiel moyen de perte, son intervalle normal fondé sur l'erreur-type HAC, la statistique DM corrigée ou non, et une p-value bilatérale : loi de Student à n-1 degrés de liberté après correction HLN, ou approximation normale asymptotique sans correction. Une variance HAC nulle est signalée comme cas dégénéré : la p-value et la décision de rejet sont laissées indéfinies au lieu de produire une conclusion artificielle. Le seuil de test (alpha) est paramétrable séparément du niveau de confiance de l'intervalle. Une correction de Holm-Bonferroni peut être activée pour l'ensemble des comparaisons candidates retournées par un même appel ; la famille doit être définie à l'avance et ne doit pas mélanger des tests sans rapport.

Une p-value faible indique une incompatibilité avec l'égalité des précisions prédictives sous les hypothèses du test et l'estimateur de variance choisi. Elle ne mesure ni l'importance pratique de l'amélioration, ni la probabilité que Psychobusiness soit vrai.

## Limites et conditions d'utilisation

- L'appariement exact est obligatoire ; les comparaisons non appariées sont rejetées.
- La dépendance temporelle, le choix des retards HAC et la structure de chevauchement doivent être justifiés.
- La correction HLN ne supprime pas toutes les limites de petit échantillon.
- Les p-values reposent sur une référence de Student après correction HLN ou sur l'approximation normale asymptotique sans correction. La correction Holm est optionnelle et ne remplace pas la définition préalable de la famille de tests.
- La provenance empirique, la disponibilité réelle des prédicteurs, les révisions de données, les pondérations et le statut hors échantillon doivent être audités en amont.
- Une différence statistiquement détectable ne suffit pas à établir une importance économique ou une explication psychologique.

## Protocole avant analyse empirique

1. Définir à l'avance les cibles, horizons, modèles, baselines et fonctions de perte.
2. Figer les origines de prévision et les règles de disponibilité des variables.
3. Définir la stratégie HAC et les analyses de sensibilité.
4. Limiter les comparaisons primaires et prévoir une gestion de la multiplicité.
5. Compléter le test par les gains MAE/RMSE, intervalles bootstrap, stabilité temporelle et benchmarks.
6. Répliquer sur des périodes ou pays tenus à l'écart et publier les résultats défavorables.

## Position dans Psychobusiness

Ce module ajoute un test comparatif de précision prédictive. Il ne valide pas, à lui seul, les hypothèses H1–H6, la validité des construits psychologiques, ni le cadre théorique global. Ces validations exigent des mesures indépendantes, des comparateurs adéquats et des données empiriques adaptées.
