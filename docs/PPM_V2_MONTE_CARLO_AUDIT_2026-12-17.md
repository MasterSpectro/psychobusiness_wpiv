# PPM V2 — audit du benchmark Monte-Carlo et de stabilité

**Date :** 17 décembre 2026  
**Run GitHub Actions :** [49941042049](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49941042049)  
**Artefact :** `ppm-simulation-results` (ID `17064994841`, ZIP 40 292 octets)  
**SHA-256 ZIP :** `5435393497de4290d3f37eb2ea91d169e947a2ec4256fcb96a3556749b790bfc`  
**SHA-256 sélection :** `205151a39c53d824638b058a506f9ea13fbdcc933038e8de6742e07c5b2c0a70`  
**SHA-256 Monte-Carlo :** `bea6aeed53322835eee7e8ee26da2fb45839cea8282182011557515c05e378ed`

## 1. Portée et statut

Le run a terminé avec succès les tests de contrat, les fixtures EHCVM et Global Findex, les smoke tests, le moteur prédictif M0–M3, le benchmark de sélection group-lasso et le benchmark Monte-Carlo. Le succès CI établit la reproductibilité technique de ces expériences dans l'environnement du workflow.

**Il s'agit exclusivement de données synthétiques.** Les graines ne sont pas des observations indépendantes d'une population. Les fréquences d'amélioration ne sont ni des p-values, ni des taux de rejet statistique, ni des estimations de puissance, ni une preuve de performance sur des ménages togolais.

## 2. Sélection group-lasso sous DGP nul

30 graines par cellule, n = 250. Le taux de sélection psychologique sous le DGP nul et le Jaccard moyen entre graines sont :

| Rapport de pénalité | Sélection psychologique sous le nul | Jaccard moyen | Convergence | Résidu KKT moyen |
|---:|---:|---:|---:|---:|
| 0,03 | 0,956 | 0,967 | 30/30 | 8,0 × 10⁻⁸ |
| 0,10 | 0,789 | 0,864 | 30/30 | 8,4 × 10⁻⁸ |
| 0,30 | 0,067 | 0,720 | 30/30 | 8,9 × 10⁻⁸ |

**Lecture :** les faibles pénalités sélectionnent fréquemment des groupes psychologiques pourtant nuls. La pénalité forte réduit fortement cette sélection indue, mais réduit aussi la stabilité globale de sélection (Jaccard). Le choix de pénalité expose donc un compromis faux positifs/stabilité ; il ne doit pas être optimisé sur le holdout final.

## 3. Récupération des groupes sous scénarios alternatifs

| DGP | Pénalité | Rappel des groupes psychologiques actifs | Jaccard moyen | Convergence |
|---|---:|---:|---:|---:|
| Signal partagé | 0,03 | non défini dans ce DGP | 1,000 | 30/30 |
| Signal partagé | 0,10 | non défini dans ce DGP | 0,917 | 30/30 |
| Signal partagé | 0,30 | non défini dans ce DGP | 0,635 | 30/30 |
| Dimensions indépendantes | 0,03 | 1,000 | 1,000 | 30/30 |
| Dimensions indépendantes | 0,10 | 1,000 | 0,950 | 30/30 |
| Dimensions indépendantes | 0,30 | 1,000 | 0,815 | 30/30 |
| Suppresseur | 0,03 | 1,000 | 1,000 | 30/30 |
| Suppresseur | 0,10 | 1,000 | 0,864 | 30/30 |
| Suppresseur | 0,30 | 0,967 | 0,849 | 30/30 |

Le scénario « signal partagé » n'a pas de rappel de groupes psychologiques défini dans la sortie, ce qui est rapporté comme tel plutôt que remplacé par une valeur inventée. Les scénarios alternatifs montrent une bonne récupération dans les conditions synthétiques spécifiées, mais ne permettent pas de conclure à la récupération de construits réels.

## 4. Monte-Carlo M0–M3 — résultats agrégés

100 graines pour chaque combinaison scénario × taille (n = 200 ou 350). Le gain est défini comme l'amélioration de l'erreur par rapport au modèle de référence ; un gain moyen négatif indique une dégradation moyenne. La fréquence de gain positif est descriptive.

### 4.1 M2 contre M1 — ajout du bloc psychologique intermédiaire

| Scénario | n | Gain MAE moyen | Fréquence gain MAE positif | Gain RMSE moyen | Fréquence gain RMSE positif |
|---|---:|---:|---:|---:|---:|
| Nul | 200 | −0,003 | 0,48 | −0,006 | 0,47 |
| Nul | 350 | −0,002 | 0,44 | −0,004 | 0,39 |
| Moyenne faible | 200 | −0,004 | 0,44 | −0,006 | 0,46 |
| Moyenne faible | 350 | −0,002 | 0,47 | −0,004 | 0,39 |
| Dispersion | 200 | +0,161 | 0,79 | +0,177 | 0,81 |
| Dispersion | 350 | +0,130 | 0,79 | +0,157 | 0,77 |
| Non-linéaire | 200 | +0,002 | 0,50 | −0,000 | 0,53 |
| Non-linéaire | 350 | +0,001 | 0,56 | +0,004 | 0,55 |
| Dérive | 200 | +0,041 | 0,75 | +0,045 | 0,71 |
| Dérive | 350 | +0,039 | 0,72 | +0,048 | 0,83 |
| Mesure bruitée | 200 | −0,009 | 0,37 | −0,008 | 0,43 |
| Mesure bruitée | 350 | −0,003 | 0,45 | −0,002 | 0,46 |

### 4.2 M3 contre M0 — ajout complet des blocs jusqu'à M3

| Scénario | n | Gain MAE moyen | Fréquence gain MAE positif | Gain RMSE moyen | Fréquence gain RMSE positif |
|---|---:|---:|---:|---:|---:|
| Nul | 200 | −0,009 | 0,49 | −0,015 | 0,43 |
| Nul | 350 | −0,002 | 0,50 | −0,004 | 0,46 |
| Moyenne faible | 200 | +0,057 | 0,64 | +0,064 | 0,61 |
| Moyenne faible | 350 | +0,063 | 0,65 | +0,071 | 0,71 |
| Dispersion | 200 | +0,184 | 0,79 | +0,198 | 0,82 |
| Dispersion | 350 | +0,155 | 0,81 | +0,185 | 0,84 |
| Non-linéaire | 200 | +0,056 | 0,65 | +0,060 | 0,65 |
| Non-linéaire | 350 | +0,062 | 0,71 | +0,078 | 0,70 |
| Dérive | 200 | +0,046 | 0,75 | +0,047 | 0,73 |
| Dérive | 350 | +0,051 | 0,76 | +0,060 | 0,83 |
| Mesure bruitée | 200 | −0,013 | 0,43 | −0,014 | 0,40 |
| Mesure bruitée | 350 | −0,006 | 0,45 | −0,007 | 0,42 |

## 5. Conclusion de falsification

1. **Le comportement sous le nul est satisfaisant au sens d'un test de non-gain moyen :** M2 et M3 n'améliorent pas systématiquement les erreurs et présentent des gains moyens négatifs dans les cellules nulles.
2. **L'ajout de variables psychologiques est utile dans certains DGP où les mécanismes générateurs contiennent effectivement une structure de dispersion ou de dérive.** Les gains sont plus modestes ou moins fréquents dans les scénarios de moyenne faible et non-linéaire.
3. **La mesure bruitée est un scénario de transfert négatif :** M2 et M3 dégradent en moyenne MAE et RMSE, ce qui rappelle que des prédicteurs psychologiques mal mesurés peuvent nuire.
4. **La sélection group-lasso est sensible à la pénalité :** le taux de sélection indue sous DGP nul passe de 95,6 % à 6,7 % entre 0,03 et 0,30, tandis que le Jaccard moyen baisse de 0,967 à 0,720.
5. Ces résultats justifient de conserver des références simples, des contrôles nuls, des analyses de sensibilité et des pénalités préspécifiées. Ils ne justifient pas de déclarer le group-lasso supérieur ni Psychobusiness empiriquement validé.

## 6. Limites et décisions

- Les DGP sont conçus par les auteurs du projet ; leur plausibilité externe doit être discutée et challengée indépendamment.
- Les fréquences sur 100 graines ne sont pas des intervalles de confiance et ne doivent pas être présentées comme des probabilités de succès dans la réalité.
- Les variables générées sont des abstractions nommées ; elles ne correspondent pas automatiquement aux mesures EHCVM, Afrobarometer, CES ou Global Findex.
- Le benchmark ne traite pas à lui seul l'endogénéité, la sélection d'échantillon, la mesure psychométrique, l'attrition de panel ou les plans de sondage complexes.
- Aucun résultat de ce rapport ne doit être transféré aux données togolaises sans estimation sur les microdonnées autorisées et validation indépendante.

**Décision :** G4 est avancée sur le plan logiciel et synthétique, mais demeure ouverte jusqu'à la revue de la plausibilité des DGP, l'ajout de scénarios adversariaux indépendamment spécifiés et une validation empirique réelle.
