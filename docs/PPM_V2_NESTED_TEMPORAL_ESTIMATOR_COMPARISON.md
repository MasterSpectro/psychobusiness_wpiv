# PPM V2 — comparaison imbriquée sur origines temporelles communes

**Statut :** prototype logiciel et tests synthétiques ; aucun résultat empirique.

## Estimateurs réellement comparés dans cette version

- **G — Group lasso multi-sorties**, pénalité de groupe sur les lignes des coefficients.
- **R — Ridge indépendant**, un modèle standardisé par cible.
- **N — Modèle nul**, moyenne de chaque cible calculée dans le seul entraînement.

Le **lasso indépendant L n'est pas inclus** : il n'existe pas encore d'estimateur lasso indépendant audité dans ce module. Le protocole complet G/L/R/N demeure donc partiellement implémenté.

## Procédure

Pour chaque pli externe chronologique :
1. construire les plis internes exclusivement à partir du préfixe d'entraînement externe ;
2. évaluer G et R sur les mêmes plis internes, mêmes lignes et mêmes cibles ;
3. sélectionner séparément leur hyperparamètre en minimisant la moyenne des MSE par cible, normalisées par l'écart-type de cette cible dans le train interne ; pour ridge, la grille est exprimée en lambda normalisé et convertie en alpha = lambda × n_train, car le solveur minimise une somme de carrés non divisée par n ;
4. réajuster chaque estimateur sur tout le préfixe externe ;
5. produire les prédictions sur le même bloc externe que N ;
6. agréger MAE/RMSE par cible et RMSE conjoint normalisé.

En cas d'égalité exacte, le paramètre le plus fortement régularisé est choisi. Les transformations et standardisations sont ajustées dans chaque sous-échantillon d'entraînement.

## Ce que les tests établissent

Les tests vérifient l'exécution du pipeline, le partage exact des observations externes entre G/R/N, l'ordre temporel, la sélection interne et les contrôles de valeurs finies. Ils n'établissent pas que G, R ou N est supérieur en population, ni que les variables synthétiques correspondent à des construits psychologiques valides.

## Limites non résolues

- Lasso indépendant absent ; aucune conclusion G contre L n'est possible.
- Pas de reconstruction de l'information réellement disponible à chaque date ni des millésimes historiques.
- Les blocs externes chevauchants peuvent réévaluer une observation ; l'inférence doit alors tenir compte de cette dépendance. Préférer un pas égal à la taille du bloc pour des blocs non chevauchants.
- Pas d'inférence design-based pour enquêtes complexes.
- Les données synthétiques sont des scénarios de falsification conditionnels aux DGP codés, pas des répondants ni des preuves empiriques.

## Exécution

Le test dédié est intégré au workflow de contrats PPM. Les résultats ne doivent être présentés que comme contrôle logiciel tant qu'un protocole empirique indépendant, des données auditées et une validation temporelle réellement admissible ne sont pas disponibles.
