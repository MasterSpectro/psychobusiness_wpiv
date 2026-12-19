# Psychobusiness — audit d'originalité du PPM V2 et comparaison aux méthodes existantes

**Date :** 19 décembre 2026  
**Statut :** audit documentaire et inspection ciblée du code versionné ; aucune validation empirique réelle, aucune revendication d'originalité.  
**Base :** branche `research/theory-overlap-elimination-2026-12-19`, commit `c2eaa8df3665159216c7961051cc8a6e2bd8d245`.  
**Dépendances :** PR #54 (correspondance affirmations/théories), #55 (propriétés mathématiques group lasso), #56 (garde-fous), #57 (comparabilité), #58 (comparaison imbriquée et incertitude), #60 (hypothèses) et #62 (élimination des chevauchements).

## 1. Question et règle de décision

Question : le PPM V2 contient-il actuellement un algorithme, une classe de modèle, un construit ou un protocole de validation qui soit démontré comme original par rapport aux méthodes déjà publiées ?

Règle : distinguer (a) nouveauté mathématique/algorithmique, (b) combinaison ou adaptation de méthodes connues, (c) contribution de mesure/construit, (d) contribution empirique spécifique à une cible et une population, et (e) valeur logicielle d'intégration/reproductibilité. Une contribution dans une catégorie ne prouve pas les autres.

**Conclusion provisoire : aucune nouveauté mathématique ou algorithmique propre au PPM V2 n'est établie par les éléments inspectés.** Le moteur utilise notamment Ridge indépendant et group lasso multi-sorties, deux familles connues. Son éventuel apport doit être évalué au niveau de la question empirique, des mesures admissibles, de la spécification préenregistrée, de l'intégration logicielle et de résultats répliqués — pas du seul nom PPM.

## 2. Antériorités déterminantes

### 2.1 Group lasso et apprentissage multi-tâches

Le group lasso est une régularisation établie. La pénalité `sum_j ||B[j,:]||_2` encourage la sélection ou l'élimination commune des lignes de coefficients. L'apprentissage multi-tâches et la sélection de caractéristiques partagées ont été publiés avant le PPM, notamment Argyriou, Evgeniou et Pontil (2006), *Multi-Task Feature Learning*, NeurIPS 19, ainsi que les travaux ultérieurs sur l'apprentissage multi-tâches convexe.

La note mathématique PPM (#55) établit des propriétés correctes sous ses hypothèses (convexité, seuil de solution nulle, opérateur proximal, borne Lipschitz, conditions KKT). Ce sont des propriétés de l'estimateur standard implémenté, non une nouvelle méthode. La note le reconnaît elle-même : le group lasso PPM V2 est un estimateur standard de sélection groupée appliqué à une architecture multi-sorties.

**Élimination :** ne pas présenter la pénalité group lasso, le seuillage proximal par groupe, la convexité ou la sélection commune de prédicteurs comme découvertes de Psychobusiness.

### 2.2 Prévision à partir des attentes et enquêtes subjectives

L'utilisation des attentes déclarées dans les modèles économiques et les prévisions est une littérature établie :
- Pesaran & Weale (2006), *Survey Expectations*, Handbook of Economic Forecasting : formation des attentes, hétérogénéité et usages prévisionnels des enquêtes.
- Manski (2004), *Measuring Expectations*, Econometrica : problèmes conceptuels et de mesure des attentes subjectives.
- Manski (2018), *Survey Measurement of Probabilistic Macroeconomic Expectations: Progress and Promise* : mesure probabiliste et limites de déclaration.
- Claveria (2021), *Forecasting with Business and Consumer Survey Data* : contenu prédictif des enquêtes de conjoncture et comparaison de techniques.
- Koşar & O'Dea (2022), *Expectations Data in Structural Microeconomic Models* : usage des attentes dans les modèles microéconomiques structurels.

**Élimination :** l'idée générale que croyances, perceptions ou attentes peuvent informer des décisions économiques ou améliorer une prévision n'est pas originale en soi.

### 2.3 Validation temporelle et comparaison prédictive

La validation par origine glissante, la validation temporelle et la comparaison hors échantillon sont des méthodes établies. Les travaux de Tashman (2000) et les références contemporaines sur l'évaluation des prévisions définissent déjà ces pratiques. La littérature sur la prédiction en sciences sociales insiste aussi sur l'évaluation hors échantillon et la validation externe.

**Élimination :** ne pas présenter les plis temporels imbriqués, le prétraitement train-only, la comparaison aux baselines ou la prévention des fuites comme des nouveautés méthodologiques du PPM. Leur implémentation fiable constitue une qualité d'ingénierie et de reproductibilité.

## 3. Inspection du code PPM V2 : ce qui est réellement implémenté

Le code inspecté est `research_architecture/predictive_mathematics/multivariate_engine.py` et le comparateur `research_architecture/predictive_mathematics/nested_temporal_comparison.py`, branche `research/ppm-comparison-overlap-budget-guards-v1`.

### 3.1 Familles de modèles observées

- Ridge standardisé, ajusté indépendamment par cible.
- Group lasso multi-sorties avec sélection commune de prédicteurs sur plusieurs cibles.
- Référence moyenne d'entraînement dans le comparateur imbriqué.
- Blocs de variables M0 à M3 : variables macro/structurelles, vecteur psychologique, variables de distribution, transformations et interactions, puis retards.

Les blocs M0–M3 constituent une architecture de caractéristiques candidate. Ils ne démontrent pas une théorie psychologique nouvelle. La valeur de chaque bloc dépend de la validité de ses mesures, de sa disponibilité à l'origine de prévision et de son gain incrémental répliqué.

### 3.2 Limite importante d'unité d'analyse

Le type `PanelRow` expose un champ `time` et un seul vecteur de variables par temps. Le comparateur exige des temps strictement croissants et uniques. Dans cette implémentation, deux unités (personnes ou ménages) observées à la même période ne peuvent donc pas être représentées comme deux lignes d'un panel multi-unités sans modifier l'architecture.

**Conséquence :** le moteur temporel actuellement inspecté est un prototype de prévision d'une séquence ordonnée, possiblement agrégée/synthétique. Il ne constitue pas un moteur de panel individuel ou ménage, ni un estimateur multiniveau. Il ne peut pas, à lui seul, tester les différences interindividuelles, les trajectoires individuelles, la transmission entre agents ou les effets de réseau.

Avant toute extension, il faut définir l'estimand et l'unité : série agrégée, panel individu/ménage, panel d'entreprises, ou observations groupées. Un panel exige des identifiants d'unités authentifiés, des temps répétés, une gestion des unités incomplètes, des splits groupés/temporels adaptés et des poids/strates/PSU si le plan d'enquête l'exige.

### 3.3 Limite de la structure multi-sorties

Le code indique explicitement que le group lasso partage la sélection des prédicteurs mais **ne modélise pas la covariance résiduelle**. La perte de Frobenius utilisée est séparable sur les cellules de la matrice de résultats. Le partage de support ne signifie donc ni facteur latent commun, ni mécanisme psychologique partagé, ni corrélation résiduelle modélisée.

### 3.4 Variables synthétiques et construits réels

Les champs tels que `belief_confidence`, `belief_uncertainty`, `belief_expectation`, `belief_dispersion`, `belief_skewness` et `belief_polarization` sont présents dans l'architecture et les DGP. Leur présence dans une structure de données synthétique ne prouve pas qu'ils correspondent à des construits mesurables et valides dans CES, EHCVM, Afrobarometer ou une autre enquête.

Aucune correspondance ne doit être déclarée sans dictionnaire source : libellé, répondant, modalité, période de référence, niveau individuel/agrégé, transformation, disponibilité temporelle, validité, fiabilité et invariance.

## 4. Matrice d'originalité et verdict

| Élément revendicable | Antériorité / état constaté | Verdict actuel |
|---|---|---|
| Group lasso multi-sorties | Méthode établie de sélection partagée/multi-tâches | **Non original** |
| Ridge par cible | Estimateur standard | **Non original** |
| Régression multi-sorties et blocs de variables | Familles établies ; spécification PPM candidate | **Adaptation d'application, originalité non démontrée** |
| Variables psychologiques/attentes en prévision économique | Littérature déjà développée | **Non original au niveau général** |
| Variables de dispersion/skewness/polarisation | Statistiques de distribution établies ; opérationnalisation PB à justifier | **Candidat de mesure, pas nouveauté établie** |
| M0–M3 et interactions | Feature engineering/spécification de modèles | **Spécification candidate, non théorie nouvelle** |
| Validation rolling-origin/nested temporal CV | Méthodes établies | **Implémentation logicielle** |
| Propagation Monte-Carlo de covariance de mesure fournie | Méthode de simulation conditionnelle connue ; hypothèses documentées dans #58 | **Outil de sensibilité, pas validation psychométrique** |
| Comparaison G/R/N avec garde-fous | Protocole logiciel amélioré, limites de budget et d'espace de recherche restantes | **Contribution d'ingénierie possible, pas méthode statistique nouvelle** |
| Test H05 sur demandes de crédit CES | Question empirique spécifique candidate ; aucune estimation microdonnées ni validation | **Contribution empirique potentielle, non réalisée** |
| Intégration traçable des mesures, modèles, hypothèses et rapports | Spécification logicielle documentée, niveau d'implémentation à auditer | **Contribution d'outil potentielle, non démontrée comme science nouvelle** |

## 5. Ce que les tests réussis établissent — et n'établissent pas

Les exécutions GitHub Actions vérifiées sur les commits des PR existantes donnent les résultats suivants :

- PR #55 : workflow « Psychobusiness contract tests », run `50047853528`, succès.
- PR #56 : workflow « PPM V2 multivariate falsification », run `50048435245`, succès ; workflow « Psychobusiness contract tests », run `50048435270`, succès.
- PR #58 : workflow « PPM V2 multivariate falsification », run `50053494161`, succès ; workflow « Psychobusiness contract tests », run `50053494194`, succès.

Pour PR #58, les étapes réussies comprennent les tests du moteur multivarié, les tests de holdout transversal pondéré, l'audit de données d'enquête, la comparaison temporelle imbriquée, l'incertitude de mesure, la suite de falsification DGP, les contrats de schéma, les tests multi-horizon, la sensibilité à l'origine, les tests de sélection et les benchmarks Monte-Carlo.

Ces statuts prouvent que les workflows et tests logiciels concernés ont réussi sur ces commits. Ils ne prouvent pas que :
- les DGP synthétiques représentent correctement le comportement économique réel ;
- les construits psychologiques sont valides ;
- le modèle surpasse les méthodes existantes sur des données indépendantes ;
- les effets sont causaux ;
- le PPM est généralisable à d'autres populations ou périodes ;
- Psychobusiness constitue une discipline scientifique autonome.

Les PR #54, #57 n'ont pas retourné de workflow associé à leur tête lors de la vérification. Aucun statut CI ne leur est attribué ici.

## 6. Gaps scientifiques prioritaires — par ordre d'importance

### G0 — Fixer l'unité et l'estimand du PPM

Décider si le noyau revendiqué est :
1. une prévision de série agrégée ;
2. une prévision de comportement individuel/ménage ;
3. une prévision d'agrégats issus de populations hétérogènes ;
4. une architecture multi-niveaux reliant micro et macro.

Ne pas mélanger ces quatre problèmes. Le code actuel ne suffit pas pour les options 2–4.

### G1 — Références statistiques minimales manquantes ou à confirmer

Pour une cible et un horizon définis, comparer sur mêmes origines, mêmes informations et même protocole :
- moyenne historique, persistance et/ou naïf saisonnier si pertinents ;
- AR/ARIMA ou ETS selon fréquence et propriété de la série ;
- régression linéaire/Elastic Net et Ridge ;
- modèles séparés par cible (Ridge/Lasso) ;
- group lasso multi-sorties ;
- modèles à facteurs ou benchmarks structurels si justifiés par la cible ;
- modèle à effets mixtes/multiniveau seulement si l'unité et les répétitions le permettent ;
- modèle à agents seulement si les interactions micro explicites sont nécessaires et calibrables.

Ne pas implémenter toutes ces méthodes par défaut. Sélectionner les comparateurs à partir de la cible, de l'information disponible et de l'estimand, puis préspécifier la comparaison.

### G2 — Établir la validité des mesures

Aucun item ne doit être nommé « trait », « dimension psychologique » ou « construit latent validé » sans théorie de mesure et preuves adaptées. Distinguer item observé, indice formatif, construit latent, statistique agrégée et variable contextuelle.

### G3 — Tester la valeur ajoutée incrémentale

Pour H05, conserver le candidat CES uniquement si les fichiers sont légalement accessibles et si le chaînage, les vagues, la cible, l'attrition et les informations disponibles à la date de prévision sont vérifiés. L'audit documentaire actuel propose une demande de crédit autodéclarée future ; elle ne doit pas être interprétée comme obtention d'un crédit ou amélioration du bien-être.

**Restriction bloquante :** la documentation du CES indique un usage scientifique/non commercial. Avant toute analyse destinée à alimenter un livre, logiciel ou produit payant, obtenir une clarification écrite de la BCE sur l'usage des résultats dérivés. Aucune microdonnée ne doit être téléversée dans GitHub.

### G4 — Démontrer la transportabilité et la réplication

Une validation temporelle dans le même contexte ne suffit pas à démontrer la transportabilité géographique ou institutionnelle. La réplication doit conserver le même estimand ou expliquer explicitement le changement. Les résultats nuls, les pertes de calibration et le transfert négatif doivent être publiés.

## 7. Positionnement scientifique après élimination

Formulation recommandée :

**Psychobusiness est un programme de recherche interdisciplinaire en construction. Il étudie, pour des comportements économiques précisément définis, si des mesures psychologiques et sociales valides, contextualisées dans le temps et l'environnement institutionnel, apportent une contribution explicative ou prédictive supplémentaire aux modèles économiques de référence. Le PPM est un ensemble d'outils statistiques et logiciels candidats soumis à comparaison, et non une nouvelle classe de modèles dont la supériorité serait acquise.**

Cette formulation ne prétend pas que la discipline est déjà fondée, que le PPM est original, ni qu'une contribution empirique a été obtenue.

## 8. Décisions à appliquer aux prochaines branches

1. Pas de nouvelle famille de variables sans fiche mécanisme–mesure–niveau–temps–prédiction discriminante–réfutation.
2. Pas de nouvel estimateur sans antériorité bibliographique, raison d'être par rapport aux références existantes et protocole de comparaison équitable.
3. Pas d'extension panel sans unité, identifiants licites, calendrier et plan d'échantillonnage documentés.
4. Pas de revendication d'originalité basée sur des simulations ou sur une preuve de convergence mathématique d'un algorithme standard.
5. Pas de résultat confirmatoire tiré des analyses WPIV/CES gelées ; toute étude H05 reste indépendante et soumise aux autorisations d'usage.
6. Les résultats négatifs, les méthodes non retenues et les limites d'implémentation restent dans le registre.

## 9. Références sélectionnées

- Argyriou, A., Evgeniou, T. & Pontil, M. (2006). *Multi-Task Feature Learning*. Advances in Neural Information Processing Systems 19. https://proceedings.neurips.cc/paper/2006/hash/0afa92fc0f8a9cf051bf2961b06ac56b-Abstract.html
- Pesaran, M. H. & Weale, M. (2006). *Survey Expectations*. Handbook of Economic Forecasting, 1, 715–776. https://doi.org/10.1016/S1574-0706(05)01014-1
- Manski, C. F. (2004). *Measuring Expectations*. Econometrica, 72(5), 1329–1376. https://doi.org/10.1111/j.1468-0262.2004.00537.x
- Manski, C. F. (2018). *Survey Measurement of Probabilistic Macroeconomic Expectations: Progress and Promise*. NBER Macroeconomics Annual, 32. https://doi.org/10.1086/696061
- Claveria, O. (2021). *Forecasting with Business and Consumer Survey Data*. Forecasting, 3(1), 113–134. https://doi.org/10.3390/forecast3010008
- Koşar, G. & O'Dea, C. (2022). *Expectations Data in Structural Microeconomic Models*. Federal Reserve Bank of New York Staff Report 1018.
- Chattoe-Brown, E. (2022). *Is agent-based modelling the future of prediction?* International Journal of Social Research Methodology. https://doi.org/10.1080/13645579.2022.2137923
- Tashman, L. J. (2000). *Out-of-sample tests of forecasting accuracy: an analysis and review*. International Journal of Forecasting, 16(4), 437–450. https://doi.org/10.1016/S0169-2070(00)00065-0
- A Pragmatist's Guide to Using Prediction in the Social Sciences (2022). Socius. https://doi.org/10.1177/23780231221081702

## 10. Conclusion

**Décision :** aucune originalité algorithmique du PPM V2 n'est actuellement établie. Les résultats mathématiques et tests réussis sont conservés comme preuves de cohérence et de qualité logicielle dans leur domaine exact. Le noyau scientifique à défendre devient la question empirique H05 et la capacité à mesurer correctement des informations psychosociales qui améliorent, ou non, des prévisions économiques définies.

La prochaine phase doit commencer par G0 (unité/estimand), puis G1–G3, et non par une nouvelle extension théorique. La revue reste ciblée et ne remplace pas une revue systématique ni une évaluation scientifique externe.

Aucune donnée individuelle, microdonnée, secret ou identifiant individuel n'est inclus. Aucun code du moteur ni aucune analyse confirmatoire WPIV/CES n'a été modifié dans ce lot.
