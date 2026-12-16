# Psychobusiness Predictive Mathematics (PPM) — protocole méthodologique V1

**Version :** 1.0 — 14 décembre 2026  
**Statut :** cadre méthodologique proposé ; non validé empiriquement.  
**Périmètre :** programme transversal de méthodes prévisionnelles au service des questions de Psychobusiness.

## 1. Mission et question centrale

Le PPM organise la construction, la comparaison et l'audit de modèles qui évaluent si les mesures psychologiques individuelles et collectives apportent une information prévisionnelle supplémentaire sur des phénomènes économiques. Il ne présume aucun gain.

P(Y[t+h] | X[t], M[t], Psi[t]) désigne la distribution prédictive de la cible future conditionnelle aux variables économiques, démographiques et institutionnelles X, aux mesures psychologiques individuelles agrégées M, et aux caractéristiques distributionnelles/dynamiques collectives Psi disponibles à l'origine de prévision.

## 2. Modèles emboîtés

- M0 : covariables économiques, démographiques et institutionnelles.
- M1 : M0 + mesures psychologiques individuelles agrégées, sous réserve de validité de mesure.
- M2 : M1 + mesures distributionnelles préspécifiées (dispersion, quantiles, asymétrie, polarisation ou entropie si leur définition est justifiée).
- M3 : M2 + retards, changements, interactions ou trajectoires, si la fréquence et la taille d'échantillon le permettent.

Les modèles doivent partager la même cible, unité, horizon et origine de prévision. Variance n'est pas synonyme de polarisation ; entropie, dispersion, polarisation et concentration sont des objets distincts.

## 3. Préspécification obligatoire

Avant estimation, enregistrer : unité et population ; cible, source et transformation ; horizon et calendrier des origines ; date réelle de disponibilité des prédicteurs ; pondérations et plan d'enquête ; construction des mesures psychologiques ; baselines ; fenêtres d'entraînement/validation/test ; métriques principales ; traitement des données manquantes ; analyses de sensibilité et critères d'abandon.

Aucune information publiée après l'origine de prévision ne peut être utilisée. Imputation, normalisation, sélection de variables et réduction dimensionnelle doivent être ajustées uniquement dans les données d'entraînement de chaque pli.

## 4. Validation et familles de modèles

Privilégier la validation temporelle à origine glissante (rolling-origin) et conserver un test chronologique final intact si les données le permettent. Ajouter une validation géographique ou par pays lorsque la transportabilité est visée.

Comparer au minimum une prévision naïve/saisonnière pertinente et M0. Tester M1-M3 seulement si les données le permettent. Familles candidates : ETS/Holt-Winters ou ARIMA pour séries adaptées ; VAR uniquement avec longueur temporelle suffisante ; régression linéaire/pénalisée, forêts et gradient boosting pour données tabulaires ; modèles probabilistes calibrés pour cibles probabilistes. Les modèles complexes doivent battre les références simples hors échantillon.

## 5. Métriques et incertitude

Cibles continues : MAE/RMSE. Cibles binaires/probabilistes : log-loss, Brier et calibration. Distributions prédictives : couverture, largeur d'intervalles et scores propres adaptés. Rapporter différences de performance, incertitude et stabilité par période et sous-population. Les tests de comparaison de prévisions doivent tenir compte des horizons chevauchants et de la dépendance temporelle.

Les mesures M[t] et Psi[t] issues d'enquêtes sont estimées avec erreur. Propager cette incertitude par réplications de poids, bootstrap adapté au plan, imputations répétées ou méthode équivalente. Documenter comparabilité des items, échelles, populations, questionnaires et compositions d'échantillon.

## 6. Dérive et scénarios

Examiner dérive des prédicteurs et de la cible, ruptures structurelles, changements de questionnaire et dégradation de calibration. Les scénarios Monte Carlo sont conditionnels aux hypothèses ; ils ne constituent ni certitudes ni preuves causales.

## 7. Niveaux de preuve

Descriptif, prédictif, associatif et causal doivent rester distincts. Un gain hors échantillon de M2/M3 sur M0/M1 soutient une valeur prévisionnelle incrémentale dans le contexte testé ; il ne démontre pas automatiquement un mécanisme causal ni une loi universelle.

## 8. Simulations synthétiques

La batterie logicielle doit couvrir : DGP sans effet psychologique ; effet faible ; effet non linéaire/contextuel ; dérive/rupture ; mesure psychologique bruitée. Elle teste les fuites temporelles, le comportement des métriques et la robustesse du pipeline. Elle ne valide pas la théorie sur données réelles et doit pouvoir conclure à l'absence de gain.

## 9. Gouvernance et statut

L'agent spécialisé prépare protocoles, baselines, validation et diagnostics. L'agent critique cherche les fuites et scénarios d'échec ; l'audit est indépendant ; l'acceptation demeure soumise à approbation humaine.

Livrables : fiche de préspécification, manifeste des données et dates de disponibilité, code reproductible, rapport hors échantillon, diagnostics d'incertitude/calibration, rapport de dérive et limites.

**Limite :** ce document est un protocole proposé. Il ne rapporte aucun gain empirique PPM et ne transforme pas les résultats WPIV/CES existants en validation prévisionnelle.

## 10. Prototype logiciel initial (limites explicites)

Le dépôt contient un premier moteur pédagogique `forecast_engine.py` : régression OLS avec régularisation numérique minime, prévisions à un pas, fenêtre d'entraînement croissante, benchmark naïf de persistance et comparaison M0-M3. Les variables synthétiques distinguent moyenne psychologique, dispersion, asymétrie et quelques termes dynamiques/non linéaires. Le moteur n'implémente pas encore les poids d'enquête, l'incertitude d'estimation des distributions, les intervalles probabilistes, les comparaisons Diebold-Mariano, les modèles ETS/ARIMA/VAR ni la validation géographique. Il s'agit d'un prototype logiciel, pas d'un estimateur prêt pour publication.

Les tests unitaires vérifient la séparation temporelle, la cohérence des échantillons de prévision, la possibilité d'un scénario nul sans gain psychologique et la détection de signaux injectés dans les scénarios synthétiques. Ces tests utilisent un DGP construit par le développeur : ils vérifient que le pipeline retrouve les relations programmées et ne constituent pas une validation indépendante de la théorie.

## 11. Batterie Monte-Carlo multi-graines — statut pilote logiciel

Le script `monte_carlo_benchmark.py` répète les comparaisons incrémentales M0→M1, M1→M2, M2→M3 et M0→M3 sur plusieurs graines et tailles de panel. Il rapporte les gains appariés de MAE/RMSE, moyenne, médiane, écart-type, quantiles inter-graines 5/95 et fréquences descriptives d'amélioration, de dégradation et de gain nul.

Le protocole de référence exécuté le 14 décembre 2026 comprend 100 graines (20261214–20261313), n = 200/350, six DGP (nul, effet moyen faible, dispersion, non-linéarité, dérive, mesure bruitée), une validation expanding-window à un pas, des origines espacées de 40 observations et un minimum d'entraînement de 32 %. Les résultats sont documentés dans `MONTE_CARLO_BENCHMARK_V1.md`. Le workflow CI exécute également ce protocole et conserve le JSON agrégé comme artefact.

Ce banc est un stress-test logiciel conditionnel aux DGP définis par le développeur, pas une étude de puissance ni une validation empirique. Les fréquences inter-graines ne sont ni des p-values, ni des taux de rejet, ni des probabilités de validité théorique. Les origines restent clairsemées (4 ou 6 selon la taille du panel), les tailles d'effet et erreurs de mesure ne sont pas balayées systématiquement, et aucun holdout chronologique final indépendant, poids d'enquête, bootstrap de plan, propagation de l'erreur de mesure ou validation géographique n'est implémenté. Les dégradations sous nullité et bruit de mesure sont explicitement rapportées. Les étapes suivantes restent la densification des origines, la grille de tailles d'effet/bruit et l'ajout d'un holdout final intact avant toute interprétation des propriétés opératoires.


## 10. Sensibilité des effets, erreur de mesure et test chronologique final

La batterie PPM V1.1 complète le benchmark multi-graines par une grille contrôlée. Elle fait varier séparément :

- l'intensité du signal injecté dans les DGP à effet moyen, de dispersion, non linéaire et de dérive : 0 ; 0,5 ; 1 ; 1,5 ;
- le bruit de mesure appliqué aux indicateurs psychologiques observés : 0 ; 0,5 ; 1 ; 1,5 ;
- la taille du panel : 200 et 350 ;
- 50 graines indépendantes par cellule.

Les scénarios nul et mesure bruitée ne reçoivent aucun effet structurel ; ils servent à vérifier qu'un modèle enrichi n'est pas artificiellement favorisé. Les gains sont calculés dans le sens « erreur du modèle de base moins erreur du modèle augmenté ». Les comparaisons incluent la persistance naïve contre M0, M0→M1, M1→M2, M2→M3 et M0→M3.

La grille utilise un pas de 10 observations pour les origines temporelles, contre 40 dans le pilote initial, avec une fenêtre d'entraînement minimale de 32 % et un horizon d'un pas. Tous les modèles d'une réplication partagent exactement les mêmes origines et observations de test.

Un second test chronologique final réserve les 20 % dernières observations de chaque panel. Les coefficients sont estimés une seule fois sur le premier bloc, puis évalués sur la partie finale intacte. Aucun choix de modèle ou réglage n'est effectué à partir de cette partie finale.

Ces deux exercices demeurent des tests synthétiques du comportement logiciel sous les DGP déclarés. Les fréquences de gains positifs/négatifs ne sont ni des p-values, ni une puissance statistique, ni des preuves empiriques sur une population réelle. Une validation sur données réelles auditées et un plan d'enquête explicite restent indispensables.
