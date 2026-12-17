# PPM V2 — compte rendu des simulations synthétiques et interprétation

**Date d'exécution :** 2026-12-17  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Commit évalué :** `422ef97eef272c31f8da306609a0848c59a7ca34`  
**Workflow :** `50046174339` — job `154280674925` — conclusion `success`  
**Nature des données :** données entièrement synthétiques. Aucun résultat ci-dessous n'est une estimation sur des ménages, entreprises ou personnes réelles.

## 1. Objectif

Documenter ce que les simulations permettent — et ne permettent pas — de conclure sur la stabilité du gain prédictif du modèle étendu M3 par rapport au modèle de référence M0. Cette étape sert à éprouver le comportement du protocole et du moteur avant toute analyse empirique. Elle ne démontre ni l'existence d'un mécanisme psychobusiness dans la population, ni la validité empirique du PPM.

## 2. Exécution vérifiée

Le workflow automatisé a terminé avec succès. Les étapes suivantes ont toutes réussi : validation des schémas et des gates, fixtures EHCVM et Global Findex Togo, tests mathématiques PPM, scoring multi-horizons, sensibilité à la dépendance d'origine, découpages temporels nested-CV, comparaison d'estimateurs, scénarios synthétiques, moteur M0–M3, stabilité de sélection et benchmark Monte-Carlo.

Commandes du benchmark exécutées :

```bash
python research_architecture/predictive_mathematics/selection_stability.py \
  --n 250 --seeds 30 --base-seed 20261216 \
  --output ppm_v2_selection_stability.json

python research_architecture/predictive_mathematics/monte_carlo_benchmark.py \
  --seeds 100 --sizes 200,350 --step 40 \
  --output monte_carlo_results_v2.json
```

Le benchmark Monte-Carlo comporte 100 graines, deux tailles d'échantillon (200 et 350) et six scénarios, soit 12 cellules scénario-taille. Les deux fichiers agrégés ont été téléversés dans l'artefact GitHub Actions `ppm-simulation-results` (artefact ID `17112600259`, rétention annoncée de 14 jours).

## 3. Résultats Monte-Carlo rapportés par le workflow

Le gain de MAE est défini ici comme `MAE(M0) - MAE(M3)` : une valeur positive favorise M3. Les quantiles Q05 et Q95 décrivent la dispersion des gains entre graines. « Amélioration » et « dégradation » sont les proportions de graines où le gain est respectivement positif ou négatif.

| n | Scénario synthétique | Gain médian MAE | Q05 | Q95 | Graines améliorées | Graines dégradées |
|---:|---|---:|---:|---:|---:|---:|
| 200 | nul | -0.0014 | -0.1155 | 0.0897 | 49 % | 51 % |
| 200 | moyenne faible | 0.0367 | -0.1621 | 0.3145 | 64 % | 36 % |
| 200 | dispersion | 0.2022 | -0.1342 | 0.5281 | 79 % | 21 % |
| 200 | non linéaire | 0.0521 | -0.1784 | 0.2948 | 65 % | 35 % |
| 200 | dérive | 0.0424 | -0.0982 | 0.1769 | 75 % | 25 % |
| 200 | mesure bruitée | -0.0119 | -0.1101 | 0.0687 | 43 % | 57 % |
| 350 | nul | 0.0001 | -0.0598 | 0.0558 | 50 % | 50 % |
| 350 | moyenne faible | 0.0671 | -0.1156 | 0.2425 | 65 % | 35 % |
| 350 | dispersion | 0.1454 | -0.0746 | 0.4494 | 81 % | 19 % |
| 350 | non linéaire | 0.0570 | -0.1041 | 0.2206 | 71 % | 29 % |
| 350 | dérive | 0.0497 | -0.0397 | 0.1649 | 76 % | 24 % |
| 350 | mesure bruitée | -0.0078 | -0.0702 | 0.0585 | 45 % | 55 % |

Les valeurs ci-dessus sont retranscrites des logs du job CI ; les fichiers JSON agrégés téléversés constituent les sorties machine à conserver avec le workflow.

## 4. Interprétation prudente

### 4.1 Le scénario nul est un contrôle essentiel

Dans le scénario nul, le gain médian est pratiquement nul aux deux tailles d'échantillon et les proportions d'amélioration/dégradation sont proches de 50/50. C'est un comportement attendu et rassurant : le protocole ne doit pas présenter l'ajout de variables comme systématiquement bénéfique lorsqu'elles ne portent pas de signal exploitable.

### 4.2 Un signal synthétique peut aider, sans garantir un gain pour chaque échantillon

Les scénarios « moyenne faible », « dispersion », « non linéaire » et « dérive » présentent des gains médians positifs. Toutefois, les quantiles Q05 restent négatifs dans toutes ces cellules. Même dans ces mondes simulés, M3 peut donc dégrader la MAE selon la graine. Le gain médian ne suffit pas à conclure à une supériorité robuste ou généralisable.

### 4.3 Le bruit de mesure peut annuler l'intérêt de l'extension

Dans le scénario « mesure bruitée », le gain médian est négatif et les dégradations sont plus fréquentes que les améliorations aux deux tailles. Cela renforce la nécessité de traiter la qualité de mesure, la fiabilité des items et les données manquantes comme des questions centrales, et non comme de simples détails de prétraitement.

### 4.4 La taille d'échantillon ne résout pas automatiquement l'incertitude

Passer de n=200 à n=350 réduit ici l'amplitude des quantiles dans le scénario nul, mais ne fait pas disparaître les gains négatifs dans les scénarios informatifs. Les résultats dépendent du mécanisme simulé, du bruit, de la dérive et de la taille d'échantillon.

## 5. Ce qui n'est pas démontré

Ces simulations ne prouvent pas :
- que les variables psychologiques ou sociales améliorent la prévision des dépenses, revenus, ventes ou performances dans une population réelle ;
- que les scénarios synthétiques représentent fidèlement le Togo, la France ou un secteur économique ;
- que les gains sont économiquement utiles, statistiquement significatifs ou causalement interprétables ;
- que le modèle M3 est préférable en général à M0 ;
- que le PPM ou Psychobusiness constitue déjà une théorie scientifique validée.

Les scénarios synthétiques sont des tests de comportement du code et de sensibilité à des mécanismes spécifiés par le chercheur. Ils ne remplacent pas une confrontation à des données observées ni une réplication indépendante.

## 6. Conséquences pour le programme empirique

Avant de revendiquer une valeur ajoutée empirique, les travaux doivent :
1. préserver M0 comme référence économique explicite et comparer les modèles sur exactement les mêmes observations hors échantillon ;
2. fixer à l'avance la définition des blocs de variables, la métrique principale, les groupes de validation et les analyses de sensibilité ;
3. vérifier la validité de mesure et la fiabilité des variables subjectives, avec un traitement transparent des non-réponses ;
4. rapporter la distribution des différences de performance, pas seulement une moyenne ou une médiane ;
5. évaluer l'hétérogénéité par domaines et les risques de dérive temporelle ;
6. distinguer strictement association explicative, performance prédictive et identification causale.

Pour PBM-TOGO-001, la prochaine barrière demeure l'accès légal aux microdonnées EHCVM, puis l'audit effectif des identifiants, jointures, pondérations, PSU/strates et de la construction de `pcexp`. Tant que ces conditions ne sont pas satisfaites, aucune estimation confirmatoire ne doit être produite.

## 7. Statut

**PPM : moteur synthétique techniquement exécuté avec succès ; robustesse empirique non établie.**  
**Psychobusiness : hypothèse et programme de recherche en cours de mise à l'épreuve ; statut scientifique non validé.**  
**Prochaine étape :** consolider l'audit de mesure et la traçabilité des scénarios synthétiques, puis revenir à la validation des données réelles EHCVM dès que les conditions d'accès et de documentation sont réunies.
