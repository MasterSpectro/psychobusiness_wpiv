# Résultats préliminaires — stabilité de sélection PPM V2

**Date :** 16 décembre 2026  
**Source :** run CI 49918874487, test factoriel de la suite PPM V2.  
**Statut :** diagnostic synthétique exploratoire ; pas de validation empirique.

## 1. Configuration

- (n=90) observations synthétiques par graine ;
- 3 graines par cellule ;
- 4 DGP : nul, signal latent partagé, dimensions indépendantes, suppressor ;
- 3 rapports de pénalisation : 0,03 ; 0,10 ; 0,30 ;
- 12 cellules au total ;
- 10 groupes de variables, dont 3 dimensions psychologiques ;
- group lasso multi-tâches comparé à un lasso indépendant par cible ;
- convergence de tous les ajustements dans les 12 cellules.

Les graines ne sont pas des observations indépendantes pour une inférence. Les fréquences et Jaccard sont descriptifs des DGP synthétiques uniquement.

## 2. Résumé du group lasso

| DGP | Ratio pénalité | Jaccard moyen | Groupes sélectionnés | Faux positifs psychologiques | Rappel support direct |
|---|---:|---:|---:|---:|---:|
| Nul | 0,03 | 1,000 | 10,00 | 1,000 | — |
| Nul | 0,10 | 0,933 | 9,67 | 0,889 | — |
| Nul | 0,30 | 0,440 | 5,00 | 0,111 | — |
| Signal latent partagé | 0,03 | 1,000 | 10,00 | non défini | non défini |
| Signal latent partagé | 0,10 | 0,800 | 9,00 | non défini | non défini |
| Signal latent partagé | 0,30 | 0,500 | 6,00 | non défini | non défini |
| Dimensions indépendantes | 0,03 | 1,000 | 10,00 | — | 1,000 |
| Dimensions indépendantes | 0,10 | 0,867 | 9,33 | — | 1,000 |
| Dimensions indépendantes | 0,30 | 0,833 | 6,67 | — | 1,000 |
| Suppressor | 0,03 | 1,000 | 10,00 | — | 1,000 |
| Suppressor | 0,10 | 0,933 | 9,67 | — | 1,000 |
| Suppressor | 0,30 | 0,476 | 5,67 | — | 0,889 |

Le scénario « signal latent partagé » est un ensemble de proxys d'un facteur latent ; il n'a pas de support direct observé. Il est donc incorrect d'y calculer un rappel de support direct ou un taux de faux positifs.

## 3. Comparaison au lasso indépendant

Le lasso indépendant présente des résultats très proches :
- sous DGP nul, son taux de faux positifs psychologiques est identique : 1,000 ; 0,889 ; 0,111 pour les trois pénalités ;
- dans le scénario à dimensions indépendantes, le rappel est de 1,000 aux trois pénalités ;
- dans le scénario suppressor, le rappel reste de 1,000 à la pénalité 0,30, contre 0,889 pour le group lasso ;
- le Jaccard du lasso indépendant est supérieur à celui du group lasso à pénalité forte dans le DGP nul (0,565 contre 0,440) et le DGP suppressor (0,709 contre 0,476).

Ce petit plan ne met donc pas en évidence une supériorité du group lasso. Le partage de sélection entre cibles ne garantit pas une meilleure stabilité.

## 3.1. Sensibilité au chargement latent et au bruit psychologique

Un second stress-test de sensibilité, dans le même run CI, utilise n=90 et deux graines par cellule, avec ratio de pénalité 0,10, quatre combinaisons de chargement latent (0,5 ou 1,5) et de bruit psychologique (0,5 ou 1,5), sous DGP nul et dimensions indépendantes.

| DGP | Chargement latent | Bruit psychologique | FPR group lasso | FPR lasso indépendant | Jaccard group / lasso | Rappel direct |
|---|---:|---:|---:|---:|---:|---:|
| Nul | 0,5 | 0,5 | 0,833 | 0,833 | 0,90 / 0,90 | — |
| Nul | 0,5 | 1,5 | 0,833 | 0,833 | 0,90 / 0,90 | — |
| Nul | 1,5 | 0,5 | 0,833 | 0,667 | 0,90 / 1,00 | — |
| Nul | 1,5 | 1,5 | 0,833 | 0,833 | 0,90 / 0,90 | — |
| Dimensions indépendantes | 0,5 | 0,5 | — | — | 0,90 / 0,90 | 1,00 / 1,00 |
| Dimensions indépendantes | 0,5 | 1,5 | — | — | 0,70 / 0,90 | 1,00 / 1,00 |
| Dimensions indépendantes | 1,5 | 0,5 | — | — | 0,80 / 0,80 | 1,00 / 1,00 |
| Dimensions indépendantes | 1,5 | 1,5 | — | — | 0,70 / 0,80 | 1,00 / 1,00 |

Ces cellules ne comportent que deux graines : elles servent à repérer des sensibilités, pas à estimer un taux de population. Sous DGP nul, la sélection psychologique reste très élevée ; le lasso indépendant fait même mieux dans une cellule. Sous dimensions actives, les deux méthodes récupèrent le support, mais le Jaccard du group lasso est parfois plus faible.

## 4. Interprétation

### Résultat négatif principal

À pénalité faible, le group lasso sélectionne pratiquement toutes les variables, y compris les trois dimensions psychologiques dans le DGP nul. Le Jaccard de 1,00 dans cette cellule signifie que les mêmes variables non pertinentes sont sélectionnées de façon répétée ; ce n'est pas une preuve de validité.

À pénalité forte, le taux de faux positifs diminue dans le DGP nul, mais la stabilité Jaccard se dégrade et le rappel du scénario suppressor baisse. Le choix de pénalité crée donc un compromis entre sélection trop large et omission de dimensions actives.

### Ce qui n'est pas démontré

- aucune importance réelle des dimensions psychologiques ;
- aucune validité d'un construit Psychobusiness ;
- aucune supériorité du group lasso sur le lasso indépendant ;
- aucune performance prédictive hors échantillon ;
- aucune généralisation à une population réelle ;
- aucune causalité.

## 5. Suite préspécifiée

1. Augmenter à au moins 30–50 graines par cellule et à des tailles d'échantillon plus grandes.
2. Faire varier séparément le bruit psychologique, le bruit d'outcome et la force du signal latent.
3. Introduire des niveaux de colinéarité contrôlés et des variables redondantes.
4. Mesurer le taux de faux positifs global, le rappel par dimension, le Jaccard et la convergence KKT.
5. Comparer à ridge, lasso indépendant et, si possible, une référence block-coordinate indépendante.
6. Choisir la pénalité uniquement dans un schéma de validation interne préspécifié, jamais après observation du test.
7. Conserver les cas où le group lasso est moins performant.

**Conclusion :** le moteur converge et se comporte de manière déterministe dans ce petit stress-test, mais la sélection est sensible à la pénalité et ne démontre aucune supériorité du group lasso. Un benchmark plus large est nécessaire avant toute affirmation sur la stabilité.


## 6. Benchmark étendu — 30 graines, n=250

**Run CI :** 49919809250  
**Artefact :** 17055227956 (`ppm-simulation-results`)  
**SHA-256 de configuration :** `48c0b6a3e070b5a03bfabd67e91a01c01d343a83aace99555c7c69ac3d464e91`

Le benchmark comprend 4 DGP × 3 pénalités × 30 graines = 12 cellules et 360 configurations graine-DGP. Le group lasso et le lasso indépendant sont évalués sur les mêmes configurations. Tous les ajustements convergent ; le plus grand résidu KKT moyen de cellule du group lasso est (1,88\times10^{-7}), inférieur au seuil (10^{-6}). Le plus grand nombre moyen d'itérations est 287,4. Le lasso indépendant converge également dans toutes les cellules, avec un résidu KKT moyen maximal de (1,51\times10^{-10}).

| DGP | Pénalité | FPR group | FPR lasso indépendant | Rappel group | Rappel lasso | Jaccard group | Jaccard lasso |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nul | 0,03 | 0,956 | 0,956 | — | — | 0,967 | 0,967 |
| Nul | 0,10 | 0,789 | 0,789 | — | — | 0,864 | 0,870 |
| Nul | 0,30 | 0,067 | 0,144 | — | — | 0,720 | 0,706 |
| Signal latent partagé | 0,03 | non défini | non défini | non défini | non défini | 1,000 | 1,000 |
| Signal latent partagé | 0,10 | non défini | non défini | non défini | non défini | 0,917 | 0,974 |
| Signal latent partagé | 0,30 | non défini | non défini | non défini | non défini | 0,635 | 0,683 |
| Dimensions indépendantes | 0,03 | — | — | 1,000 | 1,000 | 1,000 | 0,993 |
| Dimensions indépendantes | 0,10 | — | — | 1,000 | 1,000 | 0,950 | 0,963 |
| Dimensions indépendantes | 0,30 | — | — | 1,000 | 1,000 | 0,815 | 0,804 |
| Suppressor | 0,03 | — | — | 1,000 | 1,000 | 1,000 | 1,000 |
| Suppressor | 0,10 | — | — | 1,000 | 1,000 | 0,864 | 0,907 |
| Suppressor | 0,30 | — | — | 0,967 | 1,000 | 0,849 | 0,844 |

### Lecture

- Sous DGP nul, les pénalités faibles et moyennes sélectionnent encore trop souvent les variables psychologiques : FPR de 0,956 et 0,789. Le compromis ne devient satisfaisant qu'à la pénalité forte dans cette configuration (FPR 0,067 pour le group lasso).
- À pénalité forte, le group lasso réduit davantage les faux positifs que le lasso indépendant (0,067 contre 0,144), mais perd un peu de rappel dans le DGP suppressor (0,967 contre 1,000).
- Dans le DGP à dimensions indépendantes, les deux méthodes retrouvent le support direct dans les 30 graines ; le Jaccard reste inférieur à 1 lorsque la pénalité augmente.
- Dans le DGP à signal latent partagé, les variables sont des proxys et non des effets directs ; aucun rappel de support direct n'est défini. La sélection des proxys ne doit pas être interprétée causalement.
- Le group lasso n'est donc pas uniformément supérieur. Son avantage apparent à forte pénalité sous DGP nul s'accompagne d'un compromis de rappel sous DGP suppressor et d'une stabilité plus faible dans le scénario latent partagé.


### Limite de comparabilité des pénalités entre estimateurs

Le benchmark fixe le même **rapport nominal** de pénalité (0,03 / 0,10 / 0,30), mais les `lambda_max` ne sont pas définis de la même manière : le group lasso utilise un maximum joint de norme de lignes multi-sorties, tandis que le lasso indépendant calcule un maximum L1 propre à chaque cible. Les pénalités effectives ne sont donc pas strictement appariées en intensité de régularisation. Les écarts group lasso / lasso du tableau sont descriptifs et ne constituent pas un benchmark de supériorité équitable. Une comparaison plus forte devra régler chaque méthode dans la même validation imbriquée, avec le même critère prédictif et le même découpage, et ajouter une analyse à sparsité comparable. Cette réserve renforce la conclusion prudente : aucune supériorité du group lasso n'est établie.

### Conclusion mise à jour

Le benchmark plus large confirme le diagnostic initial : la sélection est fortement dépendante de la pénalité. Il apporte un signal intéressant en faveur du group lasso pour réduire les faux positifs sous DGP nul à pénalité forte, mais ne montre pas de dominance générale sur le lasso indépendant. Les résultats restent entièrement synthétiques et ne valident pas les variables psychologiques dans des données réelles.

