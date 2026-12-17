# WPIV — diagnostics d'identification économique sur l'échantillon commun M0–M3

**Date de vérification :** 17 décembre 2026  
**Exécution :** [WPIV pipeline 49729106214](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49729106214)  
**Artefact :** `wpiv-audit-reports` (ID 16970198853), fichier `economic_identification_diagnostics.json`  
**Statut :** diagnostics exploratoires exécutés avec succès ; spécification confirmatoire inchangée.

## 1. Échantillon et objectif

Les modèles M0, M1, M2 et M3 ont été réestimés sur le même échantillon complet français : **140 352 observations, 13 475 répondants, 77 vagues** (vagues 4–80). Cette comparaison corrige une limite du tableau historique où M2 et M3 pouvaient être rapportés sur des échantillons différents.

Les diagnostics examinent la variation intra-individuelle, la séparabilité empirique de l'entropie et de l'espérance ponctuelle, l'apport incrémental des blocs, la variation résiduelle du désaccord et une covariance à deux dimensions. Ils restent exploratoires et n'altèrent pas le protocole principal.

## 2. Modèles emboîtés sur échantillon commun

| Modèle | Variables ajoutées | R² within | Gain de R² within |
|---|---|---:|---:|
| M0 | Contrôles + effets fixes répondant et vague | 0,024719 | — |
| M1 | + C1120 (espérance ponctuelle) | 0,025095 | +0,000376 |
| M2 | + U_it (entropie individuelle) | 0,025154 | +0,0000588 |
| M3 | + moyenne et écart-type leave-one-out du groupe | 0,025162 | +0,00000752 |

Tests de Wald incrémentaux, avec covariance clusterisée par répondant :

| Ajout testé | χ² | ddl | p |
|---|---:|---:|---:|
| C1120 conditionnellement à M0 | 1,766 | 1 | 0,184 |
| U_it conditionnellement à M1 | 2,036 | 1 | 0,154 |
| Moyenne + désaccord conditionnellement à M2 | 0,081 | 2 | 0,960 |

Les gains de R² within sont très faibles et les blocs ajoutés ne sont pas significatifs aux seuils conventionnels. Le modèle ne met donc pas en évidence d'apport explicatif incrémental net des variables psychologiques/distributionnelles dans cette spécification française.

## 3. Estimations M2/M3

| Variable | M2 β | SE répondant | p | M3 β | SE répondant | p |
|---|---:|---:|---:|---:|---:|---:|
| U_it | −0,25491 | 0,17864 | 0,1536 | −0,25479 | 0,17845 | 0,1533 |
| μ_loo | — | — | — | −0,00205 | 0,11105 | 0,9853 |
| D_loo | — | — | — | +0,00750 | 0,02988 | 0,8019 |

La covariance à deux dimensions (répondant et cellule quintile de revenu × vague) donne :

| Variable | SE deux dimensions | p |
|---|---:|---:|
| U_it | 0,18182 | 0,1611 |
| μ_loo | 0,10039 | 0,9837 |
| D_loo | 0,02754 | 0,7855 |

Le changement de covariance ne modifie pas la conclusion.

## 4. Séparabilité et variation des construits

- Corrélation pondérée intra-échantillon brute entre U_it et C1120 : **−0,181**.
- Corrélation partielle pondérée après contrôles et effets fixes répondant/vague : **−0,132**.
- Écart-type résiduel de U_it après C1120, contrôles et effets fixes : **0,1458**.
- 11 111 répondants ont au moins deux observations ; **86,3 %** d'entre eux présentent une variation intra-individuelle de U_it.
- La matrice des 11 régresseurs résidualisés et standardisés est de rang complet (11/11) ; son nombre de condition est **3,55**.

Ces éléments indiquent que U_it n'est ni une copie exacte de C1120 ni une variable sans variation intra-individuelle. Ils établissent une séparabilité statistique partielle, pas une validité de construit psychométrique ou une identification causale.

## 5. Variation du désaccord et niveau de regroupement

- 385 cellules quintile × vague sont observées.
- Les 385 cellules présentent une variation de D_loo.
- Médiane des effectifs par cellule dans l'échantillon analytique : 364 ; minimum : 156.
- Médiane de l'effectif efficace dans l'échantillon analytique : 242,79 ; minimum : 88,85.
- Écart-type pondéré de D_loo après effets fixes répondant et vague : 0,9915.

**Précision sur le seuil d'effectif efficace :** le seuil de 100 est appliqué lors de la construction des statistiques de groupe sur les cellules C1120 valides avant la restriction complete-case de l'issue et des contrôles. Après cette restriction, l'effectif efficace minimal descend à 88,85. Ce point doit être signalé dans toute interprétation et toute réestimation future ; il ne faut pas prétendre que les 385 cellules analytiques ont toutes un N effectif supérieur à 100.

## 6. Conclusion autorisée

Le diagnostic améliore la transparence du modèle :

1. M0–M3 sont désormais comparés sur un échantillon strictement identique.
2. U_it présente une variation intra-individuelle et une corrélation partielle limitée avec C1120 ; sa séparabilité statistique est plausible.
3. L'ajout de U_it n'améliore presque pas le R² within et son test incrémental n'est pas significatif.
4. Les variables de groupe ajoutent encore moins d'information ; leur test joint donne p = 0,960.
5. Le regroupement des erreurs-types au niveau répondant × cellule ne change pas les conclusions.

**Décision :** les données françaises de cette spécification ne démontrent pas un apport explicatif incrémental de U_it ou D_loo pour l'espérance de dépense au mois suivant. Cela ne prouve pas un effet nul dans tous les contextes, ni ne réfute les autres dimensions de Psychobusiness. Le résultat est spécifique à ce construit, cette issue, cette enquête, cette population et cette fenêtre temporelle.

Ces estimations sont des associations conditionnelles. Elles ne résolvent pas l'endogénéité, les chocs individuels variables dans le temps, l'attrition, l'erreur de mesure ni l'identification causale. Les résultats internationaux et les analyses CCA ne doivent pas être fusionnés avec ce test WPIV en une conclusion générale.

## 7. Reproductibilité et confidentialité

L'artefact du workflow contient des statistiques agrégées uniquement. Aucun identifiant de répondant ni résidu individuel n'est publié. Le pipeline confirmatoire et ses formules restent inchangés. Le champ `pooled_within_person_sd_unweighted` a ensuite été renommé dans le script pour rendre explicite le caractère non pondéré de cette statistique descriptive ; ce renommage ne modifie pas les estimations du présent artefact.
