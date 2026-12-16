# Protocole préspécifié — comparaison équitable des sélecteurs PPM V2

**Version :** 1.0  
**Date :** 16 décembre 2026  
**Statut :** protocole méthodologique à implémenter et auditer ; aucun nouveau résultat de benchmark n'est produit par ce document.  
**Branche de travail :** `research/ppm-v2-fair-comparison-protocol-v1`  
**Dépendance :** benchmark de sélection PPM V2 décrit dans `docs/PPM_V2_SELECTION_STABILITY_RESULTS_2026-12-16.md`.

## 1. Motif de cette extension

Le benchmark existant compare le group lasso multi-sorties et un lasso indépendant par cible avec le même rapport nominal de pénalité. Cette égalité nominale ne garantit pas une intensité de régularisation comparable : le group lasso et chaque lasso ont des `lambda_max` construits à partir de gradients différents. Les tableaux actuels sont donc descriptifs, pas une comparaison équitable de supériorité.

Ce protocole sépare deux questions qui ne doivent pas être confondues :

1. **Performance prédictive :** quel estimateur minimise le mieux une perte hors échantillon sur des données générées selon un DGP déclaré ?
2. **Récupération du support :** quel estimateur identifie les variables directement actives avec le meilleur compromis faux positifs/faux négatifs ?

Une méthode peut mieux prédire sans récupérer le support vrai ; une sélection correcte ne garantit pas une meilleure prédiction.

## 2. Estimateurs à comparer

Sur exactement les mêmes matrices, cibles, graines et partitions :

- **G — Group lasso multi-sorties :** pénalité de groupe L2 sur les lignes des coefficients.
- **L — Lasso indépendant :** un lasso par cible, sans partage de sélection entre cibles.
- **R — Ridge indépendant :** un ridge par cible, référence prédictive dense ; ne pas lui attribuer un support parcimonieux artificiel.
- **N — Référence nulle :** prédiction de la moyenne d'entraînement de chaque cible.

Les intercepts ne sont pas pénalisés. Les transformations, standardisations et imputations éventuelles sont ajustées exclusivement sur le pli d'entraînement puis appliquées au pli de validation/test. Les cibles sont mises à l'échelle selon une règle commune estimée dans le pli d'entraînement afin qu'une cible à forte variance ne domine pas artificiellement la perte multi-sorties. Les métriques sont aussi rapportées par cible.

## 3. Comparaison prédictive : validation imbriquée commune

### 3.1 Plis externes

- Utiliser les mêmes plis externes pour G, L, R et N.
- Préserver les mêmes observations d'entraînement et de test pour tous les estimateurs.
- Pré-générer et enregistrer les indices de plis à partir de graines dédiées, indépendantes des graines génératrices des DGP.
- Ne jamais choisir un hyperparamètre à partir du pli externe.
- Toute observation synthétique d'un pli externe reste absente de la sélection et du réglage.

Configuration de départ recommandée : validation externe à 5 plis, répétée 3 fois, si la taille et la structure du DGP le permettent. Si une dépendance par unité ou par temps est introduite dans un futur DGP, remplacer le découpage aléatoire par un découpage groupé ou temporel conforme au mécanisme. Le choix du découpage doit être fixé par DGP avant exécution.

### 3.2 Réglage interne

Dans chaque pli externe, régler séparément les hyperparamètres de chaque estimateur sur les mêmes plis internes et avec la même métrique primaire : perte quadratique moyenne multi-cible après mise à l'échelle des cibles sur le train. Les modèles mono-cible sont agrégés avec une moyenne non pondérée des pertes par cible ; une analyse secondaire peut utiliser une pondération de cible explicitement préspécifiée.

- G : grille logarithmique de `lambda / lambda_max_joint`.
- L : grille logarithmique de `lambda_j / lambda_max_j` par cible ; chaque cible est réglée dans les mêmes plis internes, puis les prédictions sont assemblées.
- R : grille logarithmique de `alpha / alpha_max`, où `alpha_max` est défini et documenté pour la paramétrisation ridge retenue.
- Inclure une grille suffisamment dense, par exemple 40 valeurs logarithmiques entre 1 et 10^-4 du maximum propre à l'estimateur ; enregistrer les bornes, la grille et les règles d'arrêt.

Les rapports normalisés restent utiles pour explorer chaque chemin de régularisation, mais **le réglage prédictif commun**, et non l'égalité des rapports, constitue la comparaison primaire. Les règles de sélection en cas d'égalité doivent être déterministes et fixées à l'avance (choisir la régularisation la plus forte parmi les scores à une tolérance numérique définie).

### 3.3 Résultats prédictifs

Rapporter par DGP, taille et estimateur :

- RMSE et MAE hors échantillon, globales et par cible ;
- différence appariée de perte entre estimateurs sur les mêmes plis ;
- variabilité entre répétitions externes et entre réplications Monte-Carlo ;
- taux de convergence, itérations, résidu KKT et échecs ;
- calibration/résidus si la nature de la cible le permet.

Le modèle nul doit rester dans les tableaux. Ne pas déclarer une amélioration si elle dépend d'une seule graine ou d'un seul pli. Les réplications Monte-Carlo indépendantes servent à caractériser la variabilité sous le DGP codé ; elles ne sont pas des observations d'une population humaine et ne produisent pas de preuve empirique sur Psychobusiness.

## 4. Comparaison de support : sparsité comparable

Le réglage prédictif optimal ne garantit pas une sparsité comparable. Une analyse distincte doit donc comparer les méthodes à budgets de sélection appariés.

Pour chaque réplication et estimateur parcimonieux :

1. calculer le nombre de groupes sélectionnés selon une règle numérique fixée avant exécution ;
2. tracer les courbes de faux positifs, faux négatifs/rappel et précision selon le nombre de groupes sélectionnés ;
3. comparer G et L aux mêmes budgets de groupes sélectionnés, ou interpoler uniquement entre points adjacents selon une règle publiée ;
4. rapporter séparément les supports directs, le DGP nul et les proxys latents ;
5. ne pas calculer de rappel de support direct dans le DGP latent partagé, où les variables observées sont des proxys et non le support causal/direct.

Ridge est exclu de cette comparaison de support, sauf si une règle de seuilage est étudiée comme méthode distincte, avec seuil réglé exclusivement dans les données internes et explicitement nommée « ridge-seuilé ».

## 5. DGP et facteurs de stress

Conserver les quatre scénarios existants : nul, signal latent partagé, dimensions indépendantes et suppressor. Ajouter progressivement, dans des lots séparés et versionnés :

- colinéarité contrôlée entre prédicteurs macro et psychologiques ;
- corrélation entre dimensions psychologiques ;
- signal faible, modéré et fort ;
- bruit des prédicteurs et bruit des outcomes variés séparément ;
- déséquilibre de force entre les cibles ;
- variables redondantes et prédicteurs non pertinents ;
- tailles d'échantillon petites, moyennes et grandes ;
- distributions à queues lourdes et valeurs extrêmes ;
- changements de régime ou dérive uniquement si le DGP le spécifie explicitement.

Pour chaque cellule, archiver la vérité génératrice, les coefficients directs, les relations latentes, les niveaux de bruit, la graine et le hash de configuration. Les paramètres de DGP ne doivent pas être modifiés après lecture des résultats pour favoriser un estimateur.

## 6. Plan Monte-Carlo et incertitude

Cible recommandée pour le benchmark de comparaison : au moins 100 réplications indépendantes par cellule DGP × taille. Augmenter à 200 si la variabilité Monte-Carlo des différences appariées reste élevée. Les graines sont des réplications génératrices, non des répondants.

Rapporter moyenne, médiane, écart-type et quantiles empiriques des métriques. Pour les différences appariées, conserver la paire de résultats issue du même jeu synthétique et des mêmes plis. Si des intervalles Monte-Carlo sont ajoutés, les nommer explicitement comme incertitude de simulation conditionnelle au DGP et à la procédure ; ne jamais les appeler intervalles de confiance populationnels.

Définir un budget maximal de calcul, un arrêt sur convergence et une politique de reprise. Toute cellule incomplète doit apparaître comme telle ; aucune moyenne ne doit silencieusement omettre les échecs.

## 7. Contrôles logiciels et audit

Tests requis avant d'accepter le lot :

- tests unitaires de chaque estimateur contre des solutions analytiques simples ;
- tests KKT et convergence sur cas bien conditionnés et mal conditionnés ;
- tests de standardisation et d'absence de fuite entre plis ;
- preuve par test que les mêmes indices externes/internes sont utilisés pour chaque méthode ;
- vérification que le réglage interne ne lit jamais les plis externes ;
- vérification des budgets de sparsité et des règles de support ;
- tests de déterminisme à configuration identique ;
- tests des cas nuls, signaux faibles, colinéarité et échec de convergence ;
- génération d'un artefact JSON agrégé, d'un rapport Markdown et des empreintes SHA-256.

L'artefact ne doit contenir aucune donnée individuelle sensible. Le code doit échouer explicitement si une méthode ne converge pas selon les critères annoncés ; ne pas remplacer un échec par une valeur valide.

## 8. Règles d'interprétation préspécifiées

- **Pas de dominance universelle par défaut :** conclure estimateur par estimateur et DGP par DGP.
- Une amélioration prédictive de G sur L ne prouve ni un support correct ni une causalité.
- Une meilleure récupération de support dans un DGP synthétique ne prouve pas que les variables psychologiques réelles sont valides.
- Une performance inférieure à la référence nulle ou ridge doit être publiée comme résultat négatif.
- Si les classements changent fortement selon le DGP, la conclusion est une dépendance au mécanisme, pas une supériorité globale.
- Aucun résultat de ce protocole ne suffit à franchir G5 (validation empirique indépendante) ou G7 (synthèse et réplication externe).

## 9. Ordre d'implémentation

1. Extraire une interface commune `fit/predict` sans modifier le solveur group lasso déjà audité.
2. Ajouter ridge indépendant avec tests analytiques.
3. Construire les plis externes et internes une seule fois par réplication.
4. Ajouter le réglage imbriqué propre à chaque estimateur et une trace complète des hyperparamètres.
5. Ajouter les comparaisons à sparsité appariée pour G et L.
6. Ajouter les facteurs de stress dans des PR séparées.
7. Exécuter un pilote réduit, auditer manuellement les sorties, puis lancer le benchmark complet.
8. Mettre à jour le registre des affirmations et les rapports avec résultats positifs, nuls et négatifs.

**Décision actuelle :** le benchmark existant reste valide comme stress-test descriptif de stabilité et de convergence. Ses comparaisons G/L ne doivent pas être utilisées pour classer la supériorité des estimateurs tant que ce protocole de réglage commun et de sparsité comparable n'a pas été implémenté et audité.
