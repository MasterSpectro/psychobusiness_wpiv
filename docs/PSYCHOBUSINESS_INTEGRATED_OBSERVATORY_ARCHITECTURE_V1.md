# Psychobusiness — architecture intégrée d'observation, de modélisation et de scénarios

**Version :** 1.0 — 1 janvier 2027  
**Statut :** proposition d'architecture scientifique et logicielle ; non validée empiriquement.

## 1. Principe directeur

Psychobusiness adopte une architecture en quatre fonctions : **observer**, **modéliser**, **explorer des scénarios**, puis **anticiper et éclairer la décision**. Elle s'inspire de la logique méthodologique des systèmes climatiques et agroclimatiques, sans assimiler les comportements humains aux systèmes physiques. Les institutions, les cultures, les anticipations et les réactions à la diffusion des prévisions introduisent des mécanismes spécifiques.

Une projection conditionnelle n'est jamais présentée comme une certitude. Un indicateur calculé n'est pas nécessairement un construit valide ; un modèle exécuté n'est pas nécessairement prédictif ; une simulation n'est pas une validation empirique.

## 2. Architecture fonctionnelle

| Couche | Fonction | Sorties | Conditions de qualité |
|---|---|---|---|
| Observation | Décrire populations et contextes à partir d'enquêtes, séries économiques, données institutionnelles et historiques | Variables, distributions, métadonnées | Provenance, définitions, couverture, dates et licences documentées |
| Mesure | Construire et contrôler les indicateurs | Construits et mesures | Validité, fiabilité, comparabilité temporelle et géographique évaluées |
| Modélisation | Comparer modèles explicatifs et prédictifs | Modèles, diagnostics, prévisions | Baselines, validation hors échantillon et contrôle des fuites |
| Scénarios | Explorer des futurs conditionnels | Trajectoires alternatives, sensibilités | Hypothèses explicites et traçables |
| Anticipation | Éclairer la décision | Estimations, intervalles, alertes et cartes si admissibles | Calibration, limites visibles et gouvernance |

## 3. Catalogue initial des indicateurs candidats

Les dimensions suivantes sont des **candidates de recherche**, pas des indicateurs validés ni un indice composite prêt à l'emploi.

| Dimension | Définition à opérationnaliser | Risque principal |
|---|---|---|
| Confiance économique | Évaluation subjective de la situation et de son évolution | Confondre confiance personnelle, nationale et institutionnelle |
| Optimisme / pessimisme | Attente sur une cible et un horizon définis | Ignorer la cible ou l'horizon |
| Propension à consommer | Intention ou comportement de dépense | Assimiler intention et dépense réalisée |
| Orientation vers l'épargne | Intention ou pratique d'épargne | Confondre capacité et préférence |
| Tolérance au risque | Disposition déclarée ou révélée face à l'incertitude | Dépendance au domaine et au contexte |
| Incertitude perçue | Incertitude subjective concernant une cible | Confondre incertitude et pessimisme |
| Sensibilité aux signaux sociaux | Variation associée à une information sociale | Inférer l'imitation d'une corrélation |
| Imitation / diffusion | Transmission documentée de comportements ou d'informations | Déduire la diffusion de données agrégées seules |
| Hétérogénéité | Dispersion dans une population définie | Comparer des mesures non équivalentes |
| Inertie | Persistance conditionnelle des comportements | Confondre inertie, tendance et rupture |
| Sensibilité aux chocs | Réponse à un événement documenté | Confondre choc et facteurs concomitants |
| Réflexivité | Modification après exposition à une prévision | Supposer un effet sans mesurer l'exposition |

Chaque indicateur doit posséder un contrat : identifiant, construit, définition, unité, variables sources, population, période, codage, pondération, données manquantes, fréquence, couverture, comparabilité, incertitude de mesure, provenance, licence et tests de validité. Les statuts sont : candidat, documenté, audité, validité évaluée, comparabilité évaluée, validé pour un usage défini. L'invariance entre pays, langues, groupes et périodes n'est jamais présumée.

## 4. Registre des modèles et comparaison multi-modèles

Familles candidates :

- persistance, moyenne historique et tendance linéaire comme références simples ;
- AR, ARIMA et ETS pour les dynamiques temporelles univariées ;
- régression régularisée pour les relations multivariées parcimonieuses ;
- modèles à facteurs ou espace d'état pour les états latents et dynamiques ;
- modèles hiérarchiques et panel pour l'hétérogénéité entre groupes ou pays ;
- PPM V2 comme cadre multivarié propre au programme ;
- apprentissage automatique uniquement si volume, qualité et validation le justifient.

Règles impératives :

1. Même cible, même horizon, mêmes origines et même échantillon d'évaluation.
2. Transformations, sélection de variables et hyperparamètres ajustés uniquement dans les données d'entraînement.
3. Baselines naïves obligatoires ; toute complexité doit démontrer un gain hors échantillon utile et reproductible.
4. Aucun poids d'ensemble arbitraire : estimation sur des données autorisées puis évaluation sur un holdout intact.
5. Examiner la dépendance entre modèles : données, variables, hypothèses et erreurs communes réduisent l'indépendance de l'ensemble.
6. Mesurer si l'ensemble surpasse réellement ses composants ; ce n'est pas garanti.
7. Un modèle non admissible temporellement ne participe pas à une prévision opérationnelle.

Chaque modèle est versionné et documente cible, prédicteurs, population, horizon, transformations, hyperparamètres, protocole, dates d'information, métriques, intervalles, diagnostics, statut, commit et empreinte des données.

## 5. Scénarios conditionnels

Un scénario répond à « que pourrait-on observer si ces hypothèses se réalisaient ? », non à « que va-t-il se passer ? ».

Il sépare :
- les variables exogènes définies comme hypothèses d'entrée (inflation, emploi, prix, politiques publiques, accès au crédit) ;
- les variables endogènes que le modèle cherche à expliquer ou projeter ;
- les mécanismes supposés entre contexte, information, attentes et comportements ;
- les chocs et ruptures ;
- les réactions des ménages, entreprises, institutions et marchés ;
- la réflexivité, c'est-à-dire les effets éventuels de la diffusion des prévisions sur les comportements.

Familles à étudier : continuité relative ; accélération de l'inflation ; amélioration de l'emploi ou des revenus ; crise de confiance ; innovation et transformation des canaux d'information ; choc rare ou rupture de régime.

Chaque scénario déclare les valeurs ou plages d'entrée, leurs sources, l'horizon, les mécanismes activés, les hypothèses constantes, les sensibilités et les événements qui le rendraient obsolète. Les horizons lointains, y compris 2050, restent des explorations conditionnelles tant qu'une prévision quantitative n'est pas défendable.

## 6. Décomposition de l'incertitude

Le moteur distingue : incertitude de mesure ; d'échantillonnage et de plan de sondage ; de paramètres ; de structure des modèles ; de scénario ; temporelle (retards, révisions, millésimes, disponibilité) ; de transportabilité (pays, population, période, instrument) ; et de rupture.

La dispersion entre modèles n'est qu'une composante. Elle ne couvre pas nécessairement les erreurs communes, les événements absents des scénarios ni les défauts de mesure.

Les sorties présentent une estimation centrale et un intervalle ou une distribution calibrée lorsque cela est justifié. Elles indiquent couverture empirique, calibration, erreurs par horizon et sous-groupe, désaccord entre modèles et limites non quantifiées. Un intervalle non calibré est signalé comme tel.

## 7. Horizons et validation progressive

Les horizons de travail initiaux sont 1, 3, 6 et 12 périodes, sous réserve de la fréquence des données et de la disponibilité réelle des variables. Chaque étude remplace « période » par une unité explicite : mois, trimestre ou vague d'enquête. Une enquête annuelle ne permet pas une prévision mensuelle sans hypothèses supplémentaires.

La validation géographique n'est engagée que si instruments, populations, définitions et calendriers sont comparables. Une carte n'est autorisée que si couverture spatiale et représentativité soutiennent l'interprétation ; une visualisation ne crée pas de données locales absentes.

## 8. Articulation avec H1–H6

| Hypothèse | Fonction | Tests prioritaires |
|---|---|---|
| H1 — régularités collectives | Observation et agrégation | Stabilité des agrégats, variabilité individuelle, dépendance et plan d'échantillonnage |
| H2 — hétérogénéité | Mesure et modèles hiérarchiques | Dispersion, quantiles, sous-groupes et stabilité |
| H3 — dépendance historique et culturelle | Modèles dynamiques et validation externe | Dépendance temporelle, contexte et transportabilité |
| H4 — adaptation aux transformations | Scénarios et modèles variables | Changements de régime, stabilité et dérive |
| H5 — événements rares et individus influents | Scénarios de rupture | Influence, événements extrêmes et robustesse |
| H6 — réflexivité | Anticipation et gouvernance | Exposition aux prévisions et contrefactuel crédible |

Ces hypothèses restent à opérationnaliser. Leur présence dans l'architecture ne signifie pas qu'elles sont démontrées. Des mécanismes sociaux peuvent être contextuels et non identifiables avec des données agrégées seules.

## 9. Contrat de sortie du Psychobusiness Engine

Toute sortie indique : identifiant d'étude, données, cible et modèle ; versions et provenance ; origine de prévision et dates de disponibilité ; population, périmètre et horizon ; estimation et intervalle si disponibles ; baselines et scores comparatifs ; calibration et diagnostics ; statut de préparation à la prévision (unverified, passed ou failed) et règle appliquée ; hypothèses de scénario ; incertitudes non quantifiées ; limites et niveau de preuve.

Le statut passed signifie uniquement que les règles logicielles ont été satisfaites avec les métadonnées fournies. Il ne certifie ni l'authenticité des sources, ni la validité des construits, ni la performance empirique.

## 10. Gouvernance et feuille de route

Distinguer prototype logiciel, simulation synthétique, analyse exploratoire, validation temporelle hors échantillon, réplication externe et usage décisionnel délimité. Aucun score synthétique, démonstrateur interactif, nombre de modèles ou volume de simulations ne remplace une validation sur données réelles. Les résultats négatifs et échecs de réplication sont conservés.

Phases :
- **A — Fondations :** relier CES-01 à CES-08 au registre des indicateurs ; établir les registres des modèles et dates d'information ; documenter sources, fréquences, versions et licences.
- **B — Comparaison :** conserver les références naïves ; ajouter ARIMA / ETS après spécification ; comparer sur les mêmes origines ; rapporter erreurs, intervalles et calibration.
- **C — Mesure :** qualifier les construits ; étudier fiabilité, validité convergente et discriminante, comparabilité ; éviter les scores composites non justifiés.
- **D — Scénarios et observatoire :** scénarios conditionnels versionnés ; hypothèses et sensibilités visibles ; cartes uniquement avec données admissibles ; surveillance des dérives.
- **E — Extension :** étendre les horizons seulement après démonstration d'une performance stable et utile aux horizons précédents.

Les analyses confirmatoires WPIV/CES gelées ne sont pas modifiées. Toute nouvelle analyse dispose de son protocole et de sa traçabilité propres. Les microdonnées sous licence et données individuelles restent hors des sorties publiques.

## 11. Critères d'acceptation

L'architecture guidera l'implémentation lorsque chaque indicateur aura un contrat et un statut ; chaque modèle un registre ; les comparaisons utiliseront les mêmes origines ; les dates de disponibilité seront contrôlées ; les scénarios sépareront hypothèses exogènes, mécanismes endogènes et chocs ; les incertitudes seront visibles ; les sorties distingueront estimation, prévision opérationnelle et scénario ; aucune carte ou projection longue ne dépassera les preuves disponibles ; les analyses gelées resteront protégées ; et les résultats négatifs, versions et artefacts seront conservés.

**Conclusion :** Psychobusiness peut devenir un système intégré d'observation, de comparaison de modèles et d'exploration de scénarios. Sa crédibilité dépendra de la qualité des mesures, de la traçabilité temporelle, de la comparaison équitable, de la calibration et de la réplication indépendante — non du seul nombre de modèles ou de modules.
