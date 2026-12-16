# PPM V2 — audit de stabilité de sélection du group lasso

**Statut :** protocole de stress-test synthétique ; aucune validation empirique ou causale.

## Question

Les groupes de variables retenus par le group lasso multi-sorties restent-ils similaires lorsque changent la graine du DGP et la pénalité ? Une performance prédictive synthétique acceptable ne suffit pas à démontrer que la sélection des variables est stable.

## Protocole implémenté

Le module `research_architecture/predictive_mathematics/selection_stability.py` exécute une grille fixe de quatre DGP :

- `null` : aucun effet psychologique dans les équations de résultats ;
- `shared_signal` : trois indicateurs psychologiques sont des proxys bruités d'un facteur latent commun ;
- `independent_dimensions` : les trois dimensions interviennent dans au moins une équation de résultat ;
- `suppressor` : les trois dimensions interviennent avec des signes mixtes.

Pour chaque scénario, chaque ratio de pénalité et chaque graine, le programme :
1. génère un panel synthétique déterministe ;
2. ajuste le group lasso sur l'échantillon entier uniquement pour mesurer la stabilité des coefficients (pas pour estimer une performance hors échantillon) ;
3. vérifie le statut de convergence et le résidu KKT ;
4. définit un groupe sélectionné par une norme de ligne supérieure au seuil numérique préspécifié ;
5. calcule la fréquence de sélection par variable psychologique, la taille moyenne des ensembles et le Jaccard moyen entre paires de graines ;
6. rapporte le rappel uniquement dans les DGP où les variables psychologiques observées sont des effets directs connus ; dans le DGP nul, il rapporte le taux de faux positifs ; dans le DGP à facteur latent partagé, les variables sont traitées comme des proxys et aucune métrique de rappel de support direct n'est calculée.

La grille de pénalités est fixe et n'est pas choisie après observation des résultats. La configuration complète est sérialisée et son empreinte SHA-256 est incluse dans le rapport. Les résultats agrégés et les listes de groupes sélectionnés sont conservés ; aucune microdonnée réelle n'est utilisée.

## Interprétation correcte

- Le Jaccard mesure le recouvrement entre ensembles de variables sélectionnées dans les simulations considérées ; il ne mesure pas une incertitude de population.
- Les fréquences de sélection dépendent du DGP, du niveau de bruit, de la colinéarité, de la taille d'échantillon, de la pénalité et du seuil numérique.
- Le scénario `shared_signal` représente des proxys corrélés à un facteur latent : leurs fréquences de sélection sont décrites, mais elles ne sont pas transformées en rappel de support direct ni en preuve que les variables observées sont des causes.
- Les métriques de rappel et de faux positifs sont relatives au support explicitement codé dans le DGP ; elles ne définissent pas le support d'un phénomène social réel.
- Une sélection stable ne prouve ni la validité d'un construit psychométrique, ni la validité externe, ni la causalité.

## Limites et suites

Cette première version ne couvre pas encore une gamme continue de niveaux de colinéarité, de rapports signal/bruit, de tailles d'échantillon ou de valeurs manquantes. Elle ne calcule pas d'intervalles de confiance et ne traite pas les graines comme des unités indépendantes pour une inférence statistique. Les prochaines extensions devront préspécifier des plans factoriels, inclure des DGP de transfert négatif et comparer la stabilité à des références concurrentes (ridge, lasso par cible et group lasso).

**Statut de preuve :** expérience synthétique de stabilité de sélection, pas validation empirique du programme Psychobusiness.


## Comparateur indépendant : lasso par cible

Une version complémentaire ajuste un lasso séparé pour chaque résultat par descente coordonnée, avec centrage-réduction calculé sur l'échantillon de chaque graine. Le support rapporté est l'union des variables sélectionnées dans au moins une équation de résultat. Le lasso vérifie sa convergence au moyen de ses conditions KKT propres ; il ne réutilise pas les coefficients du group lasso.

Les deux méthodes utilisent le même ratio préspécifié de pénalité, mais **les pénalités absolues ne sont pas équivalentes** : le group lasso utilise un \\(\ell_2\\) sur les coefficients d'une ligne et une pénalité maximale calculée conjointement sur les résultats ; le lasso indépendant utilise un \\(\ell_1\\) par résultat avec un \\(\lambda_{max}\\) propre à chaque résultat. Le ratio commun permet une comparaison de protocole, pas une égalité des fonctions objectif ou une calibration optimale commune.

Les résultats doivent être comparés sur les mêmes DGP, graines, prédicteurs et seuils numériques. La sélection par union du lasso indépendant peut augmenter la taille du support lorsqu'un prédicteur n'est utile qu'à une seule cible. Le comparateur n'est pas un benchmark externe ni une validation empirique. Ridge est un modèle dense et ne possède pas de support sélectionné naturel ; il pourra être comparé sur la prédiction hors échantillon, pas sur un faux indicateur de sélection binaire.


## Résultats observés du premier comparatif (simulation uniquement)

Le run CI `49912902337` a terminé avec succès : 58 tests, tests de fumée, moteur M0–M3, benchmark Monte-Carlo et téléversement de l'artefact de benchmark. La grille de comparaison comprend 12 cellules (4 DGP × 3 ratios), trois graines par cellule. Les valeurs ci-dessous sont descriptives des graines et DGP codés ; elles ne sont ni des estimations de fréquence de faux positifs dans une population, ni des intervalles de confiance.

| DGP nul | Group lasso : Jaccard moyen | Lasso indépendant : Jaccard moyen | FPR psychologique : group / lasso |
|---|---:|---:|---:|
| Ratio 0,03 | 1,000 | 1,000 | 1,000 / 1,000 |
| Ratio 0,10 | 0,933 | 0,933 | 0,889 / 0,889 |
| Ratio 0,30 | 0,440 | 0,565 | 0,111 / 0,111 |

Dans le DGP `independent_dimensions`, le rappel descriptif du support direct est de 1,0 pour les deux méthodes aux trois ratios testés. Dans le DGP `suppressor`, à 0,30, le rappel est de 0,889 pour le group lasso et 1,0 pour le lasso indépendant, tandis que les Jaccard moyens sont respectivement 0,476 et 0,709. Ces résultats ne permettent pas de conclure à une supériorité générale : ils portent sur trois graines, une seule configuration d'échantillon et des mécanismes entièrement artificiels.

**Lecture provisoire :** les deux sélecteurs partagent une tendance forte à retenir des prédicteurs psychologiques sous DGP nul aux faibles pénalités. Une pénalité plus forte réduit cette sélection, mais le recouvrement entre graines peut se dégrader. Le lasso indépendant n'élimine pas ce problème ; dans certaines cellules il est légèrement plus stable, mais il n'est pas uniformément supérieur.

## Statut de validation logicielle

- Run CI de référence : `49912902337` — succès intégral.
- 58 tests exécutés ; test de solution fermée du lasso sur un prédicteur unique réussi.
- Smoke tests synthétiques, moteur M0–M3, benchmark Monte-Carlo et téléversement de l'artefact réussis.
- Une première exécution avait détecté un défaut de test d'échelle (coefficient standardisé comparé à l'échelle brute) ; le test a été corrigé pour comparer la solution fermée dans l'échelle standardisée. Le solveur lasso a également été optimisé par mises à jour de matrice de Gram.

Cette validation porte sur le code et les tests ; elle ne valide pas la théorie Psychobusiness, les construits psychologiques, les relations causales ni les performances en population réelle.


## Sensibilité contrôlée du DGP : colinéarité et bruit

Le générateur expose désormais trois paramètres numériques, tous enregistrés dans la configuration et son empreinte SHA-256 :

- `latent_loading_scale` multiplie les chargements des trois indicateurs psychologiques sur le facteur latent commun. Une valeur plus élevée augmente la composante commune des indicateurs ;
- `psych_noise_scale` multiplie les écarts-types des bruits propres aux indicateurs. Une valeur plus élevée réduit en général leur corrélation induite par le facteur commun ;
- `outcome_noise_scale` multiplie les innovations des résultats.

Ces paramètres ne sont pas des paramètres estimés sur des données réelles. Ils permettent de construire des stress-tests où le niveau de colinéarité et le bruit de mesure varient de façon contrôlée. Ils ne modifient pas la définition des scénarios de support direct ou nul.

La suite CI ajoute une grille exploratoire de quatre configurations (chargement latent × bruit psychologique : 0,5 ou 1,5), deux scénarios (nul et dimensions indépendantes), un ratio de pénalité (0,10) et deux graines par cellule, soit huit cellules. Les deux sélecteurs doivent converger dans chacune. La suite ne cherche pas à optimiser le modèle ni à sélectionner les paramètres qui produisent les meilleurs résultats ; elle vérifie la robustesse logicielle et documente les changements de comportement.

La taille d'échantillon reste paramétrable via `n` et le CLI, mais la première grille de sensibilité ne croise pas encore plusieurs tailles. L'effet du bruit de résultat est paramétrable mais doit encore être intégré à une grille de sensibilité dédiée.


## Résultats de la grille bruit × chargement latent

Le run CI `49913515530` a réussi : 59 tests, smoke tests, moteur M0–M3, benchmark Monte-Carlo et téléversement de l'artefact du benchmark. La grille de sensibilité comprend huit cellules, deux scénarios, quatre couples de paramètres et deux graines par cellule.

| Chargement latent | Bruit psychologique | FPR psychologique group lasso | FPR psychologique lasso indépendant | Jaccard group / lasso |
|---:|---:|---:|---:|---:|
| 0,5 | 0,5 | 0,833 | 0,833 | 0,90 / 0,90 |
| 0,5 | 1,5 | 0,833 | 0,833 | 0,90 / 0,90 |
| 1,5 | 0,5 | 0,833 | 0,667 | 0,90 / 1,00 |
| 1,5 | 1,5 | 0,833 | 0,833 | 0,90 / 0,90 |

Dans les quatre cellules du DGP `independent_dimensions`, le rappel du support direct est de 1,0 pour les deux méthodes. Les Jaccard de cette grille varient de 0,70 à 0,80 pour le group lasso et de 0,80 à 0,90 pour le lasso indépendant.

**Interprétation prudente :** avec seulement deux graines par cellule, ces chiffres sont des diagnostics exploratoires très fragiles. Le taux élevé de sélection psychologique sous DGP nul persiste dans les quatre configurations ; aucun gradient monotone robuste attribuable au chargement latent ou au bruit n'est démontré. Les Jaccard fondés sur deux graines ne sont qu'une seule comparaison par cellule. Il faut davantage de graines, d'échantillons et de niveaux de bruit/colinéarité avant toute conclusion sur la robustesse statistique.

**Statut :** les tests vérifient que le DGP paramétré, les deux sélecteurs et les contrôles de convergence fonctionnent sur la grille déclarée. Ils ne démontrent ni stabilité populationnelle, ni validité de mesure, ni prédiction réelle, ni causalité.
