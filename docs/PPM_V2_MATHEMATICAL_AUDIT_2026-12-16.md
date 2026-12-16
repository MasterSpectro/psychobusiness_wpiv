# Audit mathématique ciblé du PPM V2 — spécification, preuves et conditions de validité

**Date :** 16 décembre 2026  
**Branche de référence auditée :** `research/ppm-v2-multivariate-core`  
**Statut :** audit analytique de la spécification documentaire ; non-exécution du code source, non-validation empirique.  
**Règle :** aucune modification des analyses confirmatoires WPIV/CES.

## 1. Objet et verdict

Cet audit examine les équations publiées dans `docs/PPM_V2_MULTIVARIATE_PROGRAMME.md`, en particulier la ridge multi-sorties, le group lasso multi-sorties, la ridge transversale pondérée, le score conjoint et les comparaisons de pertes.

**Verdict :** les formulations sont globalement cohérentes comme architecture de modèles, mais certaines propriétés doivent être énoncées plus précisément. En particulier :
1. une ridge multi-sorties à perte de Frobenius et pénalité de Frobenius ne partage pas l'information entre cibles dans l'estimation conditionnelle au paramètre de régularisation ;
2. le group lasso par lignes partage une règle de sélection des variables, pas la covariance des innovations ni nécessairement les coefficients ;
3. la normalisation des poids et la convention de pénalisation sont nécessaires pour rendre λ interprétable et comparable ;
4. les scores agrégés multi-cibles dépendent d'un choix normatif de normalisation et de pondération ;
5. les splits par grappes sont des procédures de validation prédictive, pas des estimateurs automatiques de variance de sondage.

Aucune de ces observations ne démontre un défaut dans le code exécuté : le présent audit porte sur les équations et les exigences de spécification visibles dans le document. Le code source et ses tests doivent être vérifiés séparément avant toute déclaration de conformité d'implémentation.

## 2. Ridge multi-sorties : preuve de séparabilité

Considérons (Y\in\mathbb R^{n\times q}), (X\in\mathbb R^{n\times p}), une matrice de coefficients (B\in\mathbb R^{p\times q}) et des intercepts par cible. Pour une valeur fixée de λ, l'objectif décrit est :

\[
J(B,\alpha)=\|Y-\mathbf 1\alpha^\top-XB\|_F^2+\lambda\|B\|_F^2.
\]

Par définition de la norme de Frobenius,

\[
J(B,\alpha)=\sum_{k=1}^{q}
\left(\|y_k-\alpha_k\mathbf 1-Xb_k\|_2^2
+\lambda\|b_k\|_2^2\right).
\]

Chaque terme ne dépend que de la colonne (b_k) et de l'intercept α_k correspondants. L'optimisation se décompose donc en (q) problèmes ridge indépendants. La présence d'une matrice de sortie (Y) ne suffit pas à créer un partage statistique entre cibles.

**Nuance importante :** si un seul λ est choisi en minimisant une perte agrégée sur les (q) cibles, le choix du paramètre peut être commun aux cibles. Cela crée un couplage dans la procédure de sélection d'hyperparamètre, mais pas dans les équations de coefficients conditionnellement à λ. Il faut donc distinguer « paramètre de régularisation commun » et « apprentissage multi-tâches ».

### Propriété à tester

À données, prétraitement et λ identiques, la sortie du solveur multi-sorties ridge doit coïncider, à la tolérance numérique près, avec l'empilement des (q) régressions ridge univariées indépendantes.

Un test de régression automatisé doit vérifier :
- coefficients par cible ;
- intercepts ;
- prédictions ;
- pertes par cible ;
- comportement pour (q=1), (p>n), colonnes colinéaires et cible constante.

Si le moteur produit des résultats différents sans raison explicitée (poids, standardisation ou sélection de λ différents), la différence doit être expliquée ou corrigée.

## 3. Group lasso multi-sorties : propriété exacte

L'objectif annoncé est :

\[
J(B,\alpha)=\frac{1}{2n}
\|Y-\mathbf 1\alpha^\top-XB\|_F^2
+\lambda\sum_{j=1}^{p}\|B_{j,\cdot}\|_2.
\]

La pénalité est une somme de normes euclidiennes des lignes de (B). Elle favorise des lignes entièrement nulles et donc une sélection commune des prédicteurs à travers les sorties.

Elle ne contraint pas les coefficients non nuls d'une même ligne à être égaux, de même signe ou proportionnels. Elle ne modélise pas non plus explicitement la covariance des erreurs entre cibles. Les résidus des cibles ne sont pas corrélés dans le terme de perte simplement parce que la matrice (Y) est traitée ensemble : la norme de Frobenius est la somme des carrés élément par élément.

**Interprétation admissible :** sélection/rétrécissement groupé des prédicteurs entre cibles.

**Interprétations non admissibles sans extension :**
- « le modèle apprend la covariance des chocs » ;
- « les cibles partagent une représentation latente » ;
- « la psychologie est un facteur commun » ;
- « le partage améliore nécessairement la prévision ».

### Conditions et tests complémentaires

- Comparer au moins trois références : ridge par cible avec λ distinct, ridge multi-sorties à λ commun, group lasso multi-sorties.
- Comparer aussi une pénalité sparse-group si l'hypothèse porte sur une sélection partiellement commune et partiellement spécifique.
- Vérifier le comportement sous DGP de partage total, partage partiel, aucune variable partagée, et transfert négatif.
- Rapporter sélection de chaque groupe, stabilité de sélection par rééchantillonnage temporel/géographique, et score par cible.
- Ne pas choisir le seuil de sélection après inspection du holdout final.

## 4. Ridge pondérée : normalisation et intercept

La spécification transversale est présentée sous la forme :

\[
\sum_{i\in\mathrm{train}}w_i
(y_i-\alpha-x_i^\top\beta)^2+\lambda\|\beta\|_2^2.
\]

Cette forme est valide comme objectif, mais la valeur numérique de λ dépend de l'échelle absolue des poids. Si tous les poids sont multipliés par une constante (c>0), la partie perte est multipliée par (c), mais la pénalité ne l'est pas. Le même modèle correspond alors à un autre rapport effectif de régularisation.

Deux conventions usuelles peuvent être rendues explicites :
- perte pondérée moyenne : (\sum_i w_i e_i^2/\sum_i w_i + \lambda\|\beta\|_2^2) ;
- perte pondérée normalisée à (n_{train}) : (n_{train}^{-1}\sum_i \tilde w_i e_i^2 + \lambda\|\beta\|_2^2), avec (\sum_i\tilde w_i=n_{train}).

Ces conventions ne sont pas identiques numériquement, mais rendent l'échelle de λ stable vis-à-vis d'une multiplication uniforme des poids, à condition d'appliquer la même convention partout.

### Intercept et standardisation

Le protocole doit préciser si :
- l'intercept est non pénalisé ;
- les moyennes et écarts-types sont calculés avec poids ou sans poids ;
- les poids sont renormalisés dans chaque pli ;
- les variables sont standardisées seulement à partir de l'entraînement ;
- les cibles sont ou non standardisées pour sélectionner λ.

La procédure de centrage pondéré doit utiliser les poids d'entraînement seulement. Aucun paramètre calculé avec les observations de test ne peut intervenir dans le prétraitement.

### Tests d'invariance à ajouter

Pour une constante (c>0), remplacer (w_i) par (cw_i) doit laisser inchangés les coefficients et prédictions si la normalisation prévue l'exige. Le test doit être exécuté pour plusieurs facteurs (par exemple 0,1 ; 1 ; 10 ; 100), avec tolérance numérique documentée.

Ce test ne signifie pas que des poids différents ou des poids répliqués sont interchangeables ; il teste seulement l'invariance à une multiplication uniforme de tous les poids.

## 5. Cibles multiples : définition du score agrégé

Le score décrit comme moyenne des RMSE normalisées par l'écart-type de chaque cible est :

\[
S=\frac{1}{q}\sum_{k=1}^{q}
\frac{\mathrm{RMSE}_k}{s_{k,train}}.
\]

Il est interprétable comme un score moyen à pondération égale des cibles, sous réserve que :
- (s_{k,train}) soit calculé sur la fenêtre d'entraînement initiale seulement ;
- les mêmes observations et origines soient utilisées pour chaque modèle ;
- les cibles et règles de gestion des valeurs manquantes soient fixées avant le test ;
- la pondération égale des cibles soit explicitement assumée.

Cette agrégation peut masquer un fort gain sur une cible et une dégradation sur une autre. Il faut toujours publier (\mathrm{MAE}_k), (\mathrm{RMSE}_k), les gains appariés et les résultats de calibration pour chaque cible. Le score agrégé ne doit pas devenir le seul critère de décision.

Une cible de variance nulle dans l'entraînement rend la normalisation par écart-type indéfinie ou instable. Le protocole doit définir une règle d'arrêt ou une normalisation alternative préspécifiée, plutôt que d'ajouter silencieusement un epsilon arbitraire.

## 6. Comparaison de pertes : dépendance temporelle et incertitude

Pour des prévisions appariées, poser (d_t=L_{A,t}-L_{B,t}) est correct ; une moyenne positive favorise B. Cependant, les (d_t) ne sont pas nécessairement indépendants.

- Les horizons qui se chevauchent induisent une dépendance mécanique.
- Les erreurs peuvent rester autocorrélées même sans chevauchement.
- Une fenêtre glissante, un régime macro ou des chocs communs peuvent prolonger la dépendance.

Le choix d'une variance HAC doit donc documenter le noyau, la bande passante et la raison du choix ; la règle mécanique (h-1) ne couvre pas nécessairement toute dépendance. Un bootstrap par blocs doit justifier la longueur des blocs et vérifier la stabilité des conclusions. Les comparaisons multiples de nombreux modèles doivent aussi tenir compte de la sélection et de la multiplicité.

Le protocole doit distinguer :
1. l'estimation du gain moyen ;
2. l'incertitude de ce gain ;
3. la pertinence opérationnelle δ_min ;
4. la stabilité entre origines et sous-populations.

Ne pas conclure à l'équivalence des modèles à partir d'un test non significatif. Une affirmation d'équivalence exige une marge d'équivalence définie à l'avance et un test adapté.

## 7. Validation groupée et plan de sondage : deux objets différents

L'exigence d'absence de PSU partagée entre entraînement et test est adaptée à une question de généralisation vers des grappes non vues, à condition que les PSU soient authentifiées et que l'affectation respecte les strates.

Elle ne produit pas automatiquement :
- une estimation de variance design-based ;
- une couverture correcte des intervalles de confiance de population ;
- une validation temporelle ;
- une validation vers de nouvelles zones si les strates ou grappes ne couvrent pas le domaine cible.

Le rapport doit préciser l'estimand de validation : performance sur des grappes tenues à l'écart, sur la population pondérée de l'enquête, ou transport vers des grappes/populations nouvelles. Ces objectifs ne sont pas interchangeables.

La répétition de splits par PSU crée des évaluations corrélées. Les scores de répétitions ne doivent pas être traités comme des observations indépendantes pour fabriquer des erreurs-types. Les méthodes de variance doivent suivre le plan de sondage et le protocole de validation, avec une justification distincte.

## 8. Conditions d'identifiabilité et limites des revendications

- Lorsque (X) est de rang déficient, les coefficients OLS ne sont pas identifiés de manière unique ; ridge fournit une solution pénalisée unique pour λ>0 dans les directions pénalisées, mais cette unicité ne transforme pas les coefficients en effets causaux.
- Les prédicteurs fortement corrélés peuvent rendre les sélections group lasso instables même si la prédiction globale reste stable.
- Si (p\ge n), les performances dépendent fortement de la régularisation et du protocole de sélection.
- Une dimension latente extraite par PCA/PLS/CCA est une représentation statistique, pas automatiquement un construit psychologique.
- Les poids d'enquête ne corrigent ni la confusion, ni les erreurs de mesure, ni les fuites temporelles.
- Les scores prédictifs hors échantillon ne démontrent pas un mécanisme causal.
- Une amélioration dans un échantillon CES ou un pont NY Fed ne démontre pas la transportabilité universelle du programme.

## 9. Matrice des tests mathématiques et logiciels requis

| ID | Propriété | Test minimal | Critère de réussite |
|---|---|---|---|
| MATH-01 | Ridge multi-sorties séparable | Comparer solveur multi-sorties et (q) solveurs univariés à λ fixé | Égalité numérique aux tolérances déclarées |
| MATH-02 | Group lasso sélectionne par ligne | DGP de partage total, partiel et nul | Comportement conforme aux pénalités, sans prétendre apprendre la covariance |
| MATH-03 | Invariance d'échelle des poids | Multiplier tous les poids par (c>0) | Prédictions invariantes sous convention normalisée |
| MATH-04 | Prétraitement sans fuite | Injecter une valeur extrême dans le test | Paramètres de prétraitement inchangés |
| MATH-05 | Score multi-cibles | Dégradation forte d'une seule cible | Dégradation visible dans les tableaux par cible et dans le score |
| MATH-06 | Comparaison appariée | Origines/horizons identiques, pertes corrélées | Incertitude adaptée à la dépendance |
| MATH-07 | Split PSU | PSU authentifiées et stratification respectée | Aucune grappe partagée ; estimand explicite |
| MATH-08 | Non-identifiabilité OLS | Colonnes colinéaires et (p\ge n) | Avertissement/solution régularisée reproductible |
| MATH-09 | Transfert négatif | DGP où une tâche nuit à une autre | Le moteur peut préférer des modèles par cible |
| MATH-10 | Nul global | DGP sans signal Psychobusiness | Pas de gain systématique ; incertitude rapportée |

## 10. Décision de l'audit

La spécification PPM V2 doit être clarifiée sur les points suivants avant de qualifier le moteur de « multi-tâches » au sens fort :
1. préciser que la ridge multi-sorties actuelle est séparable ;
2. réserver le terme partage multi-tâches au group lasso de sélection par lignes, ou à une extension démontrant un partage réel ;
3. définir la normalisation des poids et la convention de λ ;
4. préspécifier la normalisation et les pondérations du score multi-cibles ;
5. distinguer validation groupée, inférence de sondage et transportabilité.

**Conclusion :** les mathématiques documentées sont utilisables comme base de spécification, sous ces précisions. Les tests MATH-01 à MATH-10 constituent un plan de vérification ; ils ne sont pas réputés exécutés par le présent audit. Aucun résultat empirique, causal ou confirmatoire nouveau n'est revendiqué.


## 11. Addendum après inspection du code source — 16 décembre 2026

L'inspection a ensuite été étendue aux fichiers `multivariate_engine.py`, `cross_sectional_engine.py` et à leurs tests unitaires sur le commit de base PPM V2. Les constats suivants sont désormais vérifiés dans le code, mais les nouveaux tests ajoutés dans cette PR n'ont pas encore été exécutés par une CI.

### 11.1 Propriétés confirmées par inspection

- Les modèles ridge ordinaires sont ajustés séparément par cible dans la boucle de `evaluate_multivariate`. Leurs coefficients ne sont donc pas mutualisés entre sorties.
- Le modèle nommé `M1_MULTI_TASK_GROUP_LASSO` appelle un solveur distinct avec pénalité de norme L2 par ligne ; le code précise explicitement que la covariance résiduelle n'est pas modélisée.
- Le solveur ridge transversal normalise les poids d'entraînement à une moyenne égale à un avant le calcul des produits croisés. Cette convention rend l'ajustement invariant à une multiplication uniforme des poids, sous réserve des tolérances numériques.
- Les métriques transversales pondérées utilisent les poids de test non normalisés, mais les ratios MAE/RMSE restent invariants à une multiplication uniforme de ces poids.
- Le split transversal conserve les grappes entières à l'intérieur des strates. Les strates avec une seule grappe restent intégralement dans l'entraînement et sont signalées dans `singleton_strata_train_only`.
- Le score conjoint temporel est calculé avec les écarts-types des cibles dans le bloc initial d'entraînement ; le score conjoint transversal utilise les écarts-types pondérés du bloc d'entraînement de chaque split.

### 11.2 Tests ajoutés dans cette branche

Deux tests ciblés ont été ajoutés aux suites existantes :

- `test_ridge_target_models_are_separable_when_scored_jointly` : compare les métriques de chaque modèle ridge par cible entre une évaluation mono-cible et une évaluation bi-cible sur les mêmes données, mêmes origines et mêmes réglages.
- `test_uniform_weight_rescaling_preserves_weighted_ridge_results` : multiplie uniformément tous les poids par dix et compare les groupes de test, RMSE pondérées et pénalités sélectionnées.

**Statut : ajoutés, non encore exécutés dans cette PR.** Leur présence dans le dépôt ne doit pas être présentée comme une réussite de test.

### 11.3 Point de vigilance supplémentaire — provenance des retards

Le validateur temporel contrôle l'ordre strict et l'unicité des timestamps ainsi que la finitude des champs, mais il ne vérifie pas que `lag_confidence`, `lag_uncertainty` et `lag_expectation` correspondent effectivement aux observations antérieures admissibles. Le DGP synthétique construit correctement ces retards, mais un panel fourni par un utilisateur pourrait contenir des retards mal alignés ou une fuite d'information sans être détecté par le contrôle actuel.

**Action réalisée dans cette branche :** le moteur requiert désormais `lag_source_time` pour chaque ligne après la première et vérifie que les trois variables retardées correspondent exactement, à tolérance numérique près, aux valeurs de la ligne source immédiatement précédente. La première ligne sans source de retard est exclue de l'entraînement M3. Cette règle est conservatrice : les panels irréguliers doivent définir explicitement ce qu'est l'observation précédente admissible ; le moteur vérifie ensuite cette correspondance.

### 11.4 État révisé des tests

| Test | État dans cette PR |
|---|---|
| Séparabilité de l'ajustement ridge par cible | Test ajouté ; exécution CI en attente |
| Invariance à l'échelle uniforme des poids | Test ajouté ; exécution CI en attente |
| Cohérence des retards et absence de fuite temporelle | Contrôle de provenance implémenté ; exécution CI en attente |
| Convergence et optimalité numérique du group lasso | Tests de qualité/convergence supplémentaires à développer |
| Incertitude des performances entre splits groupés | Non estimée par les répétitions de seeds actuelles ; méthode à spécifier |

**Conclusion révisée :** la normalisation des poids est déjà présente dans le code ; la faiblesse n'est pas son absence, mais l'absence d'un test de non-régression dédié avant cette PR. Le risque de provenance des variables retardées est plus important pour la validité empirique et reste non résolu. Le code et les tests ajoutés doivent encore passer les workflows concernés avant d'être considérés comme vérifiés.


## 12. Vérification CI après ajout des tests — terminée

Le commit d'audit `5c733b72c87079fc250ebb62ad3ed26c3333d7c0` a déclenché le workflow **Psychobusiness contract tests**, run GitHub Actions `49817251045`. Le job `contract-tests` est terminé avec succès. Les étapes suivantes sont toutes en succès :

- validation des schémas et gates de workflow, incluant la découverte des tests unitaires ;
- smoke tests des scénarios synthétiques ;
- exécution du moteur de prévision PPM M0–M3 ;
- benchmark Monte-Carlo multi-seeds (100 graines, tailles 200 et 350) ;
- téléversement de l'artefact agrégé Monte-Carlo.

Les deux tests ajoutés dans cette branche font partie du périmètre `research_architecture/predictive_mathematics/**` découvert par la suite de tests du workflow. La CI verte confirme que le workflow de contrats et ses étapes listées ont réussi sur ce commit. Elle ne constitue pas une preuve de validité empirique, ne remplace pas l'inspection des sorties scientifiques et ne résout pas le problème de provenance des variables retardées.

**Statut mis à jour :** les tests de séparabilité ridge et d'invariance uniforme des poids ont été ajoutés et leur suite de tests a été exécutée avec succès dans le workflow ci-dessus. Le contrôle de provenance des retards est maintenant implémenté ; sa suite CI est en cours.


## 13. Contrôle de provenance des retards M3 — implémenté

Après inspection, un risque concret a été corrigé dans `multivariate_engine.py` : auparavant, les champs retardés de M3 étaient vérifiés comme finis, mais leur source n'était pas authentifiée. Le moteur exige maintenant un `lag_source_time` pour chaque ligne après la première, vérifie que la source est la ligne observée immédiatement précédente et compare les trois champs retardés aux valeurs psychologiques de cette source. La première ligne, dont le retard n'est pas observable dans le panel fourni, est exclue de l'entraînement M3.

Un test négatif vérifie le rejet d'une source manquante, d'une mauvaise date source et d'une valeur retardée altérée. Ce changement est conçu pour prévenir une classe de fuite/mauvais alignement ; il ne prouve pas que les données réelles ont elles-mêmes une provenance correcte. Les producteurs de panels doivent fournir les timestamps source exacts et une convention explicite pour les intervalles irréguliers.

**Statut au moment de rédaction :** code et test ajoutés ; run CI déclenché sur le commit `f32d63170411d83c08ab34ad9ee7eb514331874d`, résultat vérifié : run 49817965256 terminé avec succès, y compris la suite unitaire et les étapes de benchmark du workflow.


## 14. CI du contrôle de provenance M3 — succès

Le commit `f32d63170411d83c08ab34ad9ee7eb514331874d` a déclenché le run GitHub Actions `49817965256` (**Psychobusiness contract tests**). Le job `contract-tests` est terminé avec succès. La découverte/exécution des tests unitaires, les smoke tests, le moteur M0–M3, le benchmark Monte-Carlo multi-seeds et le téléversement de l'artefact ont tous réussi.

Le nouveau test `test_rejects_unverifiable_or_misaligned_lag_provenance` est inclus dans la suite unitaire et le workflow est vert. La conclusion autorisée est que le contrôle de provenance implémenté passe les scénarios de test définis ; elle ne garantit pas que les métadonnées source d'un panel réel sont exactes ou complètes. Les producteurs de données doivent encore fournir des dates sources vérifiables.


## 15. Audit numérique du group lasso — convergence explicite

L'inspection du solveur proximal a révélé deux limites de contrôle numérique : (i) la constante de Lipschitz était estimée par une itération de puissance finie, susceptible de sous-estimer la valeur propre maximale ; (ii) après 300 itérations, le solveur retournait les coefficients sans indiquer si le critère d'arrêt avait été atteint. Un résultat retourné n'était donc pas nécessairement un résultat convergé.

**Correction proposée dans la branche `research/ppm-v2-grouplasso-convergence-v1` :**
- remplacer l'estimation spectrale finie par une borne supérieure conservatrice fondée sur la norme de Frobenius de X, qui majore la constante de Lipschitz de X'X/n ;
- augmenter le plafond à 2 000 itérations et rendre le statut de convergence explicite dans le résultat du solveur ;
- exclure les ajustements non convergés de la sélection interne de pénalité ;
- faire échouer explicitement l'évaluation si l'ajustement final group lasso n'atteint pas le critère d'arrêt ;
- ajouter des tests synthétiques pour le cas de signal nul à pénalité maximale, et pour les prédicteurs colinéaires avec p supérieur au nombre d'observations.

Le critère implémenté est un changement relatif des coefficients inférieur à 10⁻⁸. Il s'agit d'un critère d'arrêt numérique, pas encore d'une preuve générale d'optimalité ni d'une borne certifiée sur l'écart à l'objectif optimal. L'audit doit encore ajouter un contrôle KKT / gradient proximal indépendant et comparer les solutions à un solveur de référence sur des cas de petite dimension.

## 16. Incertitude des splits groupés — interprétation et limite

Le moteur transversal répète des partitions par graines, mais ces partitions se recouvrent et les scores sont dépendants. La médiane, le minimum et le maximum entre graines sont des résumés descriptifs de sensibilité au partitionnement ; ils ne sont ni des erreurs-types, ni des intervalles de confiance, ni des estimations de variance de sondage.

En conséquence :
- les graines ne doivent pas être traitées comme des unités indépendantes ;
- le nombre de répétitions ne doit pas être utilisé comme taille d'échantillon pour un test t ou une erreur-type naïve ;
- la performance doit être décrite comme une distribution de scores conditionnelle au protocole de partitionnement choisi ;
- une incertitude de population exige des poids de réplication ou une méthode de variance documentée respectant le plan de sondage, en plus de la validation groupée ;
- une incertitude de généralisation vers de nouvelles grappes peut nécessiter une procédure externe de rééchantillonnage des grappes, préspécifiée et séparée de la sélection des hyperparamètres.

Aucune procédure d'intervalle de confiance n'est ajoutée à ce stade : sans authentification des identifiants PSU/strates et sans estimand d'incertitude préspécifié, produire un intervalle serait prématuré.


## 17. Contrôle KKT indépendant du critère de déplacement

Le critère de déplacement relatif des coefficients ne suffisait pas à établir la convergence vers une solution satisfaisant les conditions d'optimalité. Le solveur calcule maintenant, après stabilisation des coefficients, un résidu KKT normalisé pour le problème
\[
\frac{1}{2n}\lVert Y-XB\rVert_F^2+\lambda\sum_j\lVert B_{j,:}\rVert_2.
\]
Pour chaque groupe actif, il vérifie la stationnarité du gradient augmenté du sous-gradient de la pénalité ; pour chaque groupe nul, il vérifie que la norme du gradient ne dépasse pas lambda. Le statut convergé exige à la fois un déplacement relatif inférieur à 10⁻⁸ et un résidu KKT normalisé inférieur ou égal à 10⁻⁶. Le résidu est renvoyé avec les coefficients afin de rendre le diagnostic auditable.

Un test analytique de petite dimension construit une solution satisfaisant exactement les conditions KKT pour un groupe actif et un groupe nul, puis vérifie qu'une solution nulle inadéquate est rejetée par le diagnostic. Ces tests doivent encore passer la CI sur la tête de branche courante. Le résidu KKT constitue un diagnostic numérique utile, non une preuve formelle d'exactitude en arithmétique flottante ni une validation empirique.


## 18. Référence analytique indépendante — cas à un groupe

Pour un seul groupe de prédicteurs standardisé avec \(X^\top X/n=1\), le problème multi-sortie se réduit à
\[
\min_{b\in\mathbb R^q}\frac{1}{2n}\lVert Y-Xb\rVert_2^2+\lambda\lVert b\rVert_2.
\]
En posant \(c=X^\top Y/n\), la solution fermée est
\[
b^*=\left(1-\frac{\lambda}{\lVert c\rVert_2}\right)_+c.
\]
Un test compare désormais le coefficient calculé par le solveur proximal à cette solution fermée sur des données synthétiques standardisées, pour deux sorties. Il contrôle aussi la pénalité sélectionnée, le statut de convergence et le résidu KKT. C'est une référence analytique exacte pour ce cas restreint ; elle ne remplace pas une comparaison à un solveur de référence sur des problèmes multi-groupes généraux.


## 19. Correction du contrôle KKT aux échelles de signal très faibles

Une revue adversariale du cas limite a montré que deux seuils absolus pouvaient masquer une violation relative : la normalisation du résidu KKT utilisait un plancher égal à 1, et le solveur renvoyait directement la solution nulle lorsque la corrélation maximale était inférieure à 10⁻¹². Dans ce dernier cas, pour un ratio de pénalité inférieur à 1, le gradient à zéro peut dépasser lambda ; déclarer automatiquement le modèle convergé n'était donc pas justifié.

La correction dans `research/ppm-v2-kkt-small-signal-fix` :
- normalise désormais le résidu par le maximum de 10⁻³⁰⁰, lambda et les normes de gradients, afin que les violations relatives ne soient pas masquées par une échelle absolue égale à 1 ;
- ne traite comme cas exactement nul que `lambda_max == 0.0` ; tout signal non nul passe par le solveur et ses contrôles KKT ;
- ajoute des tests adversariaux sur des gradients de l'ordre de 10⁻¹⁰ et 10⁻²⁰ ; le plancher numérique de normalisation est abaissé à 10⁻³⁰⁰ pour ne pas masquer les violations à très petite échelle.

Cette modification renforce le diagnostic numérique ; elle ne transforme pas le résidu flottant en preuve formelle. La CI doit encore confirmer l'absence de régression sur l'ensemble des scénarios.


### 19.1 Classification des groupes actifs de très faible norme

Un second cas limite concernait le seuil absolu de 10⁻¹² utilisé pour distinguer les groupes actifs des groupes nuls dans le contrôle KKT. Un coefficient non nul mais très petit pouvait être classé comme nul ; le test de sous-gradient d'un groupe nul ne vérifie alors plus la direction du sous-gradient exigée pour un groupe actif. La correction classe comme actif tout groupe dont la norme calculée est strictement positive (les groupes exactement nuls issus du seuillage proximal restent nuls). Un test construit un groupe actif de norme 10⁻¹⁴ dont la direction viole la stationnarité et vérifie que le résidu la détecte.


## 20. Référence numérique indépendante pour plusieurs groupes

Le cas analytique à un groupe ne permettait pas de vérifier les interactions entre plusieurs blocs de coefficients. Un test supplémentaire implémente, uniquement dans la suite de tests, une descente cyclique par blocs indépendante du solveur proximal de production. À chaque bloc, la minimisation conditionnelle possède une mise à jour fermée par seuillage groupé ; les résidus sont actualisés incrémentalement.

Sur un panel synthétique déclaré, quatre prédicteurs et deux cibles, le test :
- reconstruit les matrices standardisées à partir des paramètres d'entraînement du solveur ;
- calcule une solution de référence par descente cyclique par blocs, avec un plafond d'itérations et un critère d'arrêt explicites ;
- compare les valeurs de l'objectif convexe pénalisé du solveur proximal et de la référence ;
- vérifie séparément les conditions KKT de la solution de référence, sans appeler le diagnostic KKT de production.

Cette comparaison constitue un contrôle numérique indépendant sur un problème multi-groupes de petite dimension. Elle ne prouve pas l'unicité générale, ne remplace pas une validation sur données réelles et ne démontre aucune supériorité prédictive ou causale.


## 21. Couverture effective des tests du solveur dans la CI

L'audit du workflow a révélé que la commande de découverte initiale ciblait uniquement `research_architecture/tests`, alors que les tests du moteur multivarié résident dans `research_architecture/predictive_mathematics/tests`. Leur présence dans le dépôt ne garantissait donc pas leur exécution par le workflow contractuel.

La branche `research/ppm-v2-independent-multigroup-reference` ajoute une étape CI explicite :
`python -m unittest discover -s research_architecture/predictive_mathematics/tests -v`.

Les anciens runs verts attestent de la réussite des étapes qu'ils exécutaient, mais ne doivent pas être cités comme preuve que la suite spécifique du solveur group lasso a été exécutée. La validation du solveur ne sera revendiquée qu'après réussite du nouveau run couvrant explicitement ce dossier.


### 19.2 Résultat négatif conservé : limite de précision sur un signal quasi orthogonal

Le test de bout en bout construit un signal non nul dont la corrélation standardisée maximale est inférieure à l'ancien seuil de 10⁻¹². Le solveur exécute effectivement les itérations (il ne prend pas la branche de solution exactement nulle), mais ne satisfait pas le résidu KKT relatif de 10⁻⁶. Le test exige donc un statut explicite de non-convergence et un résidu supérieur au seuil.

Ce résultat négatif est conservé : le correctif ne prétend pas rendre tous les signaux arbitrairement faibles identifiables en arithmétique flottante. Il empêche surtout le système de déclarer convergente une solution qui ne passe pas le diagnostic KKT. Une stratégie de mise à l'échelle ou une précision numérique différente pourrait être étudiée séparément, avec analyse des effets sur l'objectif et les tolérances ; aucune tolérance n'est relâchée pour faire passer artificiellement le test.
