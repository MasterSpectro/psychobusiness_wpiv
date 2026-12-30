# PSYCHOBUSINESS — Catalogue initial des indicateurs v0.1

**Date :** 30 décembre 2026  
**Statut :** spécification de recherche candidate ; aucun indice composite ni pouvoir prédictif n'est présumé validé.  
**Branche de travail :** `research/psychobusiness-indicators-catalogue-2026-12-30`  
**Périmètre :** modèle collectif, démonstrateur CES, extension comparative Eurostat/BCS puis Afrique de l'Ouest.  
**Protection :** aucun changement aux analyses confirmatoires WPIV/CES ; aucune microdonnée ni donnée individuelle dans le dépôt.

## 1. Principe de construction

Psychobusiness ne doit pas commencer par fabriquer un score psychologique général. Il faut d'abord construire des mesures simples, traçables et réfutables à partir de variables observées. Chaque indicateur doit préciser : construit visé, variable source, unité, population, période, formule, traitement des non-réponses, pondération, disponibilité temporelle, limites et test de validité.

Trois niveaux sont séparés :

1. **Mesures directement observées** : réponses d'enquête et séries statistiques.
2. **Statistiques collectives dérivées** : moyennes, médianes, quantiles, parts et dispersions.
3. **Construits composites ou latents** : indices nécessitant une validation de mesure, d'invariance et de stabilité avant tout usage.

Aucune somme pondérée de variables hétérogènes ne sera appelée « indice Psychobusiness » sans justification théorique, validation externe et analyse de sensibilité.

## 2. Premier terrain : CES de la Banque centrale européenne

Le contrat de cible collective CES existant définit le premier démonstrateur comme une prévision, à une vague d'avance, de statistiques de la distribution des anticipations de dépenses des ménages. La cible candidate est C6120, réponse numérique en pourcentage concernant la variation attendue des dépenses du ménage au cours des douze mois suivants. C6110 fournit une réponse qualitative sur la direction attendue. Les codes de non-réponse et les filtres doivent suivre le guide de la version effectivement téléchargée.

### Indicateurs prioritaires du noyau CES

| ID | Indicateur | Définition / formule candidate | Source / statut |
|---|---|---|---|
| CES-01 | Niveau moyen d'anticipation des dépenses | Moyenne pondérée de C6120 valide : μ_ct = Σw_i y_i / Σw_i. | C6120 + poids officiels ; directement calculable après audit par vague. |
| CES-02 | Anticipation médiane | Quantile pondéré q50 de C6120. | C6120 + poids ; directement calculable après audit. |
| CES-03 | Dispersion des anticipations | Écart interquantile q90 − q10 ; écart-type pondéré en diagnostic secondaire. | C6120 + poids ; ne pas confondre dispersion collective et incertitude individuelle. |
| CES-04 | Solde qualitatif des anticipations | Part pondérée « hausse » moins part pondérée « baisse », selon les modalités officielles C6110. | C6110 + poids ; modalités et filtres à vérifier par version. |
| CES-05 | Part d'anticipations inchangées | Part pondérée de la modalité « inchangé » de C6110. | C6110 + poids ; contrôler le codage automatique éventuel de C6120 à zéro. |
| CES-06 | Taux de réponse « ne sait pas » / invalides | Nombre et part pondérés des réponses non exploitables, rapportés séparément par variable. | Codes officiels et dénominateur documenté ; diagnostic de mesure, pas comportement économique. |
| CES-07 | Effectif efficace | n_eff = (Σw_i)^2 / Σw_i², calculé pour chaque pays-vague et sous-groupe. | Poids officiels ; diagnostic de concentration des poids, pas variance design-based. |
| CES-08 | Hétérogénéité entre groupes | Écarts de médianes ou de quantiles entre groupes définis avant analyse (p. ex. quintile de revenu), avec effectifs efficaces. | Variables de groupe + poids ; interprétation descriptive, plan de sondage requis pour l'inférence. |
| CES-09 | Incertitude subjective individuelle | Entropie normalisée d'une distribution probabiliste individuelle uniquement si l'instrument, les bornes, les catégories et la grille de réponse sont comparables. | Module probabiliste CES ; **bloqué** jusqu'à résolution de l'harmonisation C1150/C1152 et validation du support commun. |
| CES-10 | Instabilité / rupture de la distribution collective | Changement des statistiques de distribution ou des erreurs de prévision, détecté uniquement avec information disponible à la date considérée. | Séries CES ; diagnostic temporel exploratoire, sensible aux changements de questionnaire et de composition. |

**Règle essentielle :** C6120 est une anticipation déclarée, pas une dépense réalisée. Prévoir C6120 à la vague suivante ne démontre pas la réalisation de la dépense douze mois plus tard. Cette dernière question exige une cible de dépense réalisée indépendante.

### Estimand collectif de référence

Pour le pays c et la vague t, avec réponse valide y_ict et poids officiel w_ict :

F_ct(y) = Σ_i w_ict 1(y_ict ≤ y) / Σ_i w_ict.

Le noyau descriptif comprend μ_ct, q10_ct, q50_ct, q90_ct, q90_ct − q10_ct, les parts qualitatives C6110, le taux de non-réponse et n_eff. Les quantiles et parts sont conservés comme cibles distinctes ; ne pas réduire toute la distribution à sa moyenne.

### Porte de validation CES

Avant toute estimation :
- vérifier les fichiers, le pays, la vague, les dates de terrain, les versions de guide et la disponibilité réelle des colonnes ;
- vérifier les valeurs, filtres, codes manquants et modalités par vague ;
- vérifier le poids approprié et la possibilité d'estimer l'incertitude conformément au plan ;
- confirmer que les prédicteurs étaient publiquement ou analytiquement disponibles à l'origine de prévision ;
- figer les origines, horizons, cibles et blocs de test chronologiques ;
- comparer B0 persistance, B1 référence temporelle, B2 macroéconomie et P2 modèle augmenté ;
- rapporter MAE/RMSE, gains absolus et relatifs, intervalles d'incertitude, calibration et couverture ;
- conserver les résultats négatifs et les origines non estimables.

Les microdonnées CES sont destinées à la recherche scientifique et leur utilisation commerciale est restreinte par les conditions du fournisseur. Ne pas intégrer de microdonnées, d'identifiants ou de résultats individuels à un produit commercial. Les conditions de la version téléchargée doivent être vérifiées avant toute diffusion d'artefacts.

## 3. Extensions complémentaires — hors noyau CES

| ID | Indicateur | Source potentielle | Limite / condition d'admission |
|---|---|---|---|
| EXT-01 | Confiance des consommateurs | Eurostat / enquêtes Business and Consumer Surveys | Séries d'opinions agrégées ; vérifier question, solde, fréquence, pays et changements méthodologiques. |
| EXT-02 | Anticipations d'inflation | CES et enquêtes européennes comparables | Ne pas mélanger attentes ponctuelles, probabilités et taux réalisés ; documenter l'instrument et la disponibilité à l'origine. |
| EXT-03 | Pression socioéconomique des ménages | EHCVM / LSMS et modules subjectifs disponibles | Construire des composantes séparées (ressources, dépenses essentielles, chocs, difficultés déclarées) ; aucun score global avant validation. |
| EXT-04 | Résilience financière | Global Findex | Mesure utile pour les différences entre populations et pays ; fréquence pluriannuelle, pas une série mensuelle de prévision. |
| EXT-05 | Confiance institutionnelle | Afrobarometer | Mesure sociopolitique contextuelle ; vagues espacées et plan d'enquête à respecter. |
| EXT-06 | Adaptation après choc | EHCVM, Afrobarometer et données macroéconomiques | Nécessite une chronologie des chocs et des mesures répétées comparables ; association ne signifie pas mécanisme causal. |
| EXT-07 | Réflexivité face aux prévisions | Expérience randomisée, exposition documentée ou dispositif longitudinal | Non identifiable à partir d'une simple série agrégée ; distinguer publication, exposition, compréhension et réaction. |

Ces sources ne sont pas fusionnées automatiquement. Chaque enquête conserve son unité, son calendrier, son plan de sondage, son instrument et ses restrictions. Une comparaison inter-pays ou inter-vagues exige une étude d'équivalence de mesure et de couverture.

## 4. Définitions à ne pas confondre

- **Dispersion** : différence entre les réponses des personnes d'une population.
- **Incertitude individuelle** : incertitude déclarée par une personne sur les résultats possibles, mesurée par un instrument probabiliste approprié.
- **Confiance** : jugement ou évaluation subjective mesuré par une question ou une échelle dédiée.
- **Pression socioéconomique** : exposition à des contraintes matérielles et perception de ces contraintes ; ce n'est pas automatiquement une émotion.
- **Hétérogénéité** : variation des niveaux ou relations entre sous-populations.
- **Instabilité** : changement temporel d'une distribution, d'une relation ou d'une performance prédictive.
- **Réflexivité** : modification du comportement due à la connaissance ou à l'exposition à une prévision.

Ces notions ne sont ni interchangeables ni réductibles à une seule dimension latente par défaut.

## 5. Hiérarchie de maturité

| Niveau | Statut | Usage autorisé |
|---|---|---|
| M0 | Variable source documentée | Audit et descriptif. |
| M1 | Statistique collective reproductible | Comparaison descriptive avec incertitude correctement qualifiée. |
| M2 | Indicateur avec validité de construit examinée | Recherche explicative prudente. |
| M3 | Indicateur stable et comparable dans le temps / entre groupes | Analyse longitudinale ou comparative, sous conditions. |
| M4 | Gain prédictif incrémental répliqué hors échantillon | Aide à la décision limitée au domaine validé. |

Un indicateur ne monte pas de niveau parce qu'il est calculé par le logiciel. Les décisions de maturité doivent être documentées dans un registre de preuve.

## 6. Contrats minimaux à implémenter dans le logiciel

Chaque indicateur devra exposer :
- identifiant stable, nom, version et définition ;
- source, variable(s), unité, domaine de valeurs et codes manquants ;
- population, géographie, fréquence, période et date de disponibilité ;
- formule, pondération, traitement des valeurs manquantes et règles de suppression ;
- effectif brut, effectif efficace et diagnostics de couverture ;
- avertissements sur plan de sondage, comparabilité, biais et interprétation ;
- statut M0–M4, tests effectués, date de validation et références.

Le logiciel doit bloquer le calcul lorsque des champs indispensables sont absents ou que la source est incompatible. Il doit afficher les limites au lieu de produire silencieusement un score.

## 7. Plan d'implémentation ordonné

1. **Lot A — Audit de données :** inventaire réel des fichiers et variables CES ; contrôle des vagues, dates, poids, modalités et manquants.
2. **Lot B — Calculateur CES :** statistiques de distribution CES-01 à CES-08, avec tests unitaires sur jeux synthétiques.
3. **Lot C — Validation temporelle :** origines glissantes, holdout final, références B0/B1/B2 et modèle P2, sans fuite temporelle.
4. **Lot D — Extension :** Eurostat/BCS d'abord ; EHCVM, Afrobarometer et Findex après leurs contrats d'admissibilité.
5. **Lot E — Produit :** séparation entre environnement de recherche à accès restreint et logiciel générique ; aucune microdonnée CES ni fonction commerciale reposant sur ces microdonnées.

## 8. Critère d'acceptation

La version 0.1 du catalogue est une spécification, pas un résultat empirique. Elle est acceptée comme base de développement si :
- chaque indicateur a un estimand ou une définition opérationnelle explicite ;
- les indicateurs non admissibles sont bloqués plutôt que calculés ;
- les statistiques collectives ne sont pas confondues avec les construits individuels ;
- les sources, unités et restrictions sont conservées ;
- les sorties sont reproductibles et ne contiennent aucune donnée individuelle ;
- aucune performance prédictive n'est revendiquée avant validation hors échantillon sur données réelles.

**Décision :** démarrer le calculateur avec CES-01 à CES-08. CES-09 reste bloqué jusqu'à l'harmonisation de l'instrument probabiliste. Les extensions africaines restent des modules distincts, non des substituts automatiques au CES.
