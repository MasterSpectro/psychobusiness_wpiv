# PPM V2 — programme mathématique multivarié et falsification

**Branche :** `research/ppm-v2-multivariate-core`  
**Statut :** architecture et banc synthétique en développement ; aucune validation empirique.  
**Séparation :** aucun changement aux analyses confirmatoires WPIV/CES.

## 1. Question centrale

À information disponible à la date d'origine (t), la configuration conjointe des états psychologiques apporte-t-elle une amélioration prédictive reproductible au-delà des informations macroéconomiques et institutionnelles ?

Pour une cible (Y_{t+h}), l'objet est :
[
P(Y_{t+h}mid X_t,Psi_t,M_t,mathcal F_t),
]
où (X_t) représente les variables économiques/démographiques, (Psi_t) le vecteur psychométrique et (M_t) le contexte institutionnel ; (mathcal F_t) désigne toute l'information effectivement disponible à l'origine. Cette notation ne suppose ni causalité ni existence d'un facteur psychologique général.

## 2. Deux problèmes distincts

**A. Prédicteurs multivariés, cible unique.** Tester si le vecteur (Psi_t=(psi_{1t},ldots,psi_{pt})), conservé dans ses dimensions, améliore la prévision d'une cible donnée.

**B. Cibles multiples, prédicteurs éventuellement simples.** Tester si la prévision simultanée de plusieurs résultats apporte un bénéfice. Ce bénéfice peut venir de la corrélation des innovations ou du partage d'information, et ne doit pas être attribué automatiquement à la psychologie.

**C. Modèle conjoint.** Tester les deux dimensions simultanément après les tests A et B. Rapporter les scores propres à chaque cible avant tout score agrégé.

## 3. Familles de modèles candidates

| Famille | Forme / méthode | Hypothèse testable | Risque principal |
|---|---|---|---|
| Références | persistance, moyenne historique, macro M0 | la dynamique passée ou le macro suffit | benchmark trop faible |
| Linéaire multivarié | OLS, ridge, elastic net, group penalties | information additive et stable | colinéarité, surajustement |
| Multi-tâches | multi-output ridge, shared representations | plusieurs cibles partagent de l'information | transfert négatif entre cibles |
| Dimension latente | PCA, PLS, CCA régularisée, facteurs | structure commune de faible rang | fuite, facteur artificiel, instabilité |
| Distributionnel | moyenne, variance, asymétrie, quantiles, polarisation | moments/distribution contiennent un signal distinct | variance confondue avec bimodalité |
| Non linéaire | splines/GAM, interactions, arbres/forêts, boosting, noyaux | relation non linéaire reproductible | sélection opportuniste et extrapolation |
| Dynamique | retards, VAR, VARX, modèles d'état, switching | dépendances temporelles et régimes | séries trop courtes, ruptures rétrospectives |
| Hiérarchique | effets mixtes, pooling partiel, modèles bayésiens | hétérogénéité entre groupes/pays | hypothèses de distribution et transport |
| Probabiliste | quantile, distribution prédictive, modèles de survie/événement | risque et incertitude mieux anticipés | calibration insuffisante |
| Combinaison | moyenne simple, stacking imbriqué | diversification réduit l'erreur de sélection | poids instables, fuite de validation |

Aucune famille ne reçoit de privilège théorique. PCA/PLS/CCA sont des outils de représentation ou d'association, pas des preuves de capacité prédictive. La régression multi-sortie doit être comparée à des modèles par cible séparés.

## 4. Niveaux emboîtés préspécifiés

- **M0** : référence économique, institutionnelle et structurelle (macroéconomie, confiance/stabilité institutionnelles, éducation et ressources du ménage lorsque ces variables sont disponibles).
- **M1** : M0 + vecteur psychométrique non agrégé ; chaque dimension conserve son identité.
- **M2** : M1 + dispersion, asymétrie et indicateurs de polarisation calculés au niveau de groupe à partir des microdonnées, puis termes non linéaires et interactions psychométriques préspécifiées. La variance seule ne démontre pas une distribution bimodale.
- **M3** : M2 + retards, interactions contexte × psychologie et dynamique, seulement si leur horodatage est admissible.
- **PSYCH_ONLY** : contrôle de la capacité propre du bloc psychologique.
- **SINGLE_j** : ablation de chaque dimension pour vérifier que le gain conjoint dépasse la meilleure dimension seule.
- **NAIVE** : persistance de la cible ; ajouter moyenne historique et benchmarks sectoriels lorsque les données le permettent.

## 5. Raisonnement mathématique et critères

Pour (p) prédicteurs et (q) cibles, le modèle linéaire multi-sortie s'écrit :
[
Y = mathbf 1alpha^	op + XB + E,quad
Binmathbb R^{p	imes q}.
]
La ridge minimise :
[
widehat B_lambda=argmin_B|Y-mathbf 1alpha^	op-XB|_F^2
+lambda|B|_F^2.
]
Cette pénalisation stabilise les coefficients sous colinéarité ; elle ne crée pas de partage entre cibles si les pertes sont séparables. Le premier modèle réellement multi-tâches ajouté à PPM V2 est le group lasso multi-sortie :
\[
\widehat B_{\lambda}=\arg\min_B
\frac{1}{2n}\|Y-\mathbf 1\alpha^\top-XB\|_F^2
+\lambda\sum_{j=1}^{p}\|B_{j,\cdot}\|_2.
\]
La pénalité agit sur chaque ligne de \(B\) : une variable est sélectionnée ou rétrécie conjointement pour plusieurs cibles. Le paramètre est sélectionné dans une validation chronologique interne sur une perte conjointe normalisée. Ce modèle partage la sélection des variables, mais ne modélise pas encore la covariance des erreurs entre cibles et ne prouve pas qu'un apprentissage partagé améliore la prévision.

Le gain incrémental hors échantillon doit être calculé sur des origines identiques :
[
Delta L = L_{mathrm{M0}}-L_{mathrm{M1/M2/M3}}.
]
Valeur positive = gain du candidat. Pour plusieurs cibles d'unités différentes, publier MAE/RMSE par cible. Le score conjoint descriptif préspécifié est la moyenne des RMSE normalisées par l'écart-type de chaque cible, calculé sur le seul bloc d'entraînement initial. Aucun poids ne sera ajusté après observation du test final.

Pour les probabilités, utiliser Brier/log-loss et calibration ; pour les distributions, CRPS ou scores de quantiles ; pour les événements, discrimination et calibration. MAE/RMSE ne suffisent pas à évaluer une distribution prédictive.

## 6. Familles d'hypothèses à falsifier

1. Nul : aucune information psychologique incrémentale.
2. Facteur partagé : plusieurs indicateurs reflètent un signal latent commun.
3. Dimensions indépendantes : plusieurs dimensions apportent des informations distinctes.
4. Suppression : une dimension devient prédictive conditionnellement à une autre.
5. Interaction : le signal dépend du contexte macro/institutionnel.
6. Non-linéarité : effet quadratique, spline, seuil ou saturation.
7. Dynamique : retards/cross-lags ajoutent de l'information.
8. Hétérogénéité : coefficients différents selon groupes ou régimes.
9. Distribution : dispersion, asymétrie, queues ou polarisation ajoutent une information distincte de la moyenne.
10. Innovations corrélées : les cibles partagent des chocs, sans que cela implique un prédicteur psychologique commun.
11. Rupture/régime : relations instables dans le temps.
12. Transport : gains maintenus sur une période, zone ou population indépendante.
13. Combinaison : agrégation de modèles réduit le risque hors échantillon.
14. Robustesse à l'erreur de mesure, aux poids, aux valeurs manquantes et à la spécification.

## 7. Contrat de validation

- Définir l'unité, la cible, l'horizon, l'horodatage et l'ensemble d'information disponible avant estimation.
- Séparer strictement les périodes ; aucune random split pour les prévisions temporelles.
- Prétraitement, sélection, imputation, normalisation et choix d'hyperparamètres exclusivement dans les fenêtres d'entraînement.
- Validation imbriquée chronologique ; conserver un holdout final intact.
- Ajouter validation géographique/groupe si l'objectif est le transport vers de nouveaux territoires.
- Comparer les mêmes observations et horizons pour tous les modèles ; documenter les exclusions.
- Publier scores, intervalles d'incertitude, stabilité par origine, calibration, dégradation et échecs.
- Contrôler multiplicité et sélection parmi de nombreuses hypothèses ; préenregistrer les critères de décision.
- Une association prédictive n'identifie pas un effet causal.

## 8. Banc logiciel initial

`multivariate_engine.py` met en place ridge standardisée avec sélection du paramètre par validation chronologique interne, scores par cible, score conjoint préspécifié, références macro/institutionnelles/structurelles et persistance, ainsi que des ablations univariées. Le moteur rejette les horodatages désordonnés, les valeurs non finies et toute comparaison qui ne conserve pas exactement les mêmes origines de prévision. Le banc génère dix DGP : nul, facteur partagé, dimensions indépendantes, suppression, interaction, non-linéarité, cross-lag, hétérogénéité, innovations corrélées et proxy de polarisation.

**Limite majeure :** la première version compare des régressions ridge multi-sorties dont les pertes par cible sont séparables ; elle ne prétend pas encore démontrer un avantage d'apprentissage multi-tâches. Une extension distincte devra comparer covariance d'erreur, pénalisation de rang et partage de représentation aux modèles par cible indépendants.

## 9. Conditions pour dire « cela marche »

Un modèle n'est retenu que s'il :
1. bat les références pertinentes sur les mêmes origines ;
2. améliore la cible définie sur un holdout temporel intact ;
3. reste calibré si une sortie probabiliste est annoncée ;
4. ne dépend pas d'une seule graine, région ou spécification ;
5. résiste à l'erreur de mesure et aux tests négatifs ;
6. apporte un gain pertinent en unités métier, pas seulement statistique ;
7. se transporte vers une période/population indépendante.

Une simulation qui retrouve un mécanisme injecté ne satisfait aucun de ces critères empiriques. Les données togolaises ne seront utilisées qu'après audit du questionnaire, du dictionnaire, des dates de collecte, du plan de sondage, des poids et de l'admissibilité temporelle des variables.


## 10. Validation transversale pondérée pour enquêtes

Une enquête en coupe unique ne doit pas être injectée dans le moteur chronologique. Le module \`cross_sectional_engine.py\` évalue séparément la généralisation vers des grappes non vues :
\[
\mathcal I_{\mathrm{train}}\cap\mathcal I_{\mathrm{test}}=\varnothing
\quad\text{au niveau des PSU, avec affectation des PSU à l'intérieur des strates.}
\]
Le modèle ridge pondéré minimise :
\[
\widehat B_\lambda=\arg\min_B
\sum_{i\in\mathrm{train}}w_i(y_i-\alpha-x_i^\top B)^2
+\lambda\|B\|_2^2,
\]
avec centrage et mise à l'échelle estimés uniquement dans l'entraînement. Les scores MAE/RMSE pondérés décrivent la performance prédictive dans l'échantillon test ; ils ne sont pas des variances de sondage ni des intervalles de confiance design-based.

Le module \`survey_data_audit.py\` lit un CSV local et produit uniquement des diagnostics agrégés, le hash SHA-256 du fichier, les comptes de valeurs manquantes, les contrôles de dates, de poids, d'identifiants et de cohérence PSU-strate. Le fichier individuel n'est ni copié ni transmis. Les fichiers SAV/Stata doivent être convertis localement selon les règles d'accès de la source. Les noms de PSU, strates et poids doivent venir du dictionnaire officiel ; le pipeline refuse de les deviner.

## 11. État de maturité

- **Implémenté et testé :** ridge chronologique, group lasso multi-tâches, ridge transversale pondérée avec holdout groupé, audit CSV local, DGP synthétiques.
- **Catalogue théorique, comparateurs à implémenter :** elastic net, group penalties pondérées, modèles ordinaux, GAM/splines, forêts et boosting, PLS/CCA régularisées, régression à rang réduit, VAR/VARX, modèles d'état et switching, modèles bayésiens hiérarchiques, quantiles et distributions prédictives.
- **Bloqué par l'accès et la structure des données :** exécution empirique Togo. Aucun résultat réel n'est calculé avant audit du fichier, de son horodatage, de son plan de sondage, des cibles et des conditions d'utilisation.


## 12. Comparaison statistique des prévisions et règle de décision

Pour deux modèles A et B évalués aux mêmes origines, définir la différence de perte :
\[
d_t=L(e_{A,t})-L(e_{B,t}).
\]
Alors \(\bar d>0\) favorise B. Les erreurs doivent être appariées sur les mêmes dates, horizons, cibles et observations. Pour des horizons qui se chevauchent, \(d_t\) est autocorrélé : l'incertitude doit tenir compte de cette dépendance, par exemple via une variance HAC/Newey-West et un test de Diebold-Mariano corrigé en petit échantillon, ou un bootstrap par blocs temporels. Une comparaison de moyennes naïve des erreurs n'est pas valide dans ce cas.

Pour plusieurs cibles, conserver les pertes propres à chaque cible. Une perte agrégée n'est admissible que si ses poids et normalisations sont préspécifiés avant le test final. Le gain doit aussi dépasser un seuil de pertinence opérationnelle \(\delta_{\min}\), défini avant analyse :
\[
\text{retenir B seulement si } \bar d > \delta_{\min}
\]
et si la stabilité, la calibration et les contrôles de robustesse sont satisfaisants. La significativité statistique seule ne suffit pas.

Pour les enquêtes, les répétitions de splits par PSU ne sont pas des observations indépendantes. Les intervalles de confiance doivent respecter le plan de sondage : poids répliqués officiels, bootstrap de grappes dans les strates ou autre estimateur design-based documenté. Les poids de sondage dans la fonction de perte corrigent la contribution à l'estimand pondéré ; ils ne calculent pas à eux seuls la variance de cette perte.

### Règle de sélection hiérarchique

1. Définir cible, horizon, population, information disponible et perte avant estimation.
2. Éliminer les modèles non identifiables ou qui fuient l'information future.
3. Sélectionner les hyperparamètres exclusivement dans les plis d'entraînement.
4. Comparer tous les candidats sur un échantillon de test commun et intact.
5. Tester la stabilité par origine, région, groupe, période et sous-population.
6. Vérifier calibration, intervalles prédictifs, résidus et dégradation en régime différent.
7. Contrôler la multiplicité des hypothèses testées ; publier les résultats négatifs et les analyses exploratoires séparément.
8. Ne retenir un modèle complexe que si le gain incrémental est stable et utile face à M0 et aux baselines naïves.

### Diagnostic d'échec

- **Gain train, perte test :** surapprentissage ou fuite.
- **Gain moyen, forte instabilité :** dépendance à une période ou à un groupe.
- **MAE correcte, mauvaise calibration :** prévision centrale utile, incertitude peu fiable.
- **Gain seulement sur une cible :** modèle spécifique à cette cible, pas modèle multivarié universel.
- **Group lasso meilleur sur une cible, pire sur l'autre :** transfert négatif possible ; conserver les modèles séparés.
- **Aucune extension ne bat M0 :** l'hypothèse d'information incrémentale n'est pas soutenue pour cette cible, cette population et cet horizon.


## 13. Gouvernance d'exécution indépendante

Le plan opérationnel transversal est versionné dans [`docs/PSYCHOBUSINESS_AUTONOMOUS_EXECUTION_PLAN_2026-12-16.md`](../docs/PSYCHOBUSINESS_AUTONOMOUS_EXECUTION_PLAN_2026-12-16.md). Il définit les chantiers qui continuent indépendamment du pilote Afrobarometer, les portes de validation, les limites de revendication et les critères de clôture. Cette référence ne modifie pas le gel WPIV/CES.


## 14. Audit mathématique indépendant de la spécification

L'audit ciblé des équations, de la ridge multi-sorties, du group lasso, des poids, des scores multi-cibles et de la validation groupée est consigné dans [`docs/PPM_V2_MATHEMATICAL_AUDIT_2026-12-16.md`](PPM_V2_MATHEMATICAL_AUDIT_2026-12-16.md). Il distingue les propriétés démontrées algébriquement des tests logiciels encore à exécuter. En particulier, la ridge multi-sorties à pénalité Frobenius est séparable conditionnellement à λ ; le group lasso par lignes partage la sélection des variables, pas la covariance des innovations. Cet audit n'atteste pas que les tests MATH-01 à MATH-10 ont déjà été exécutés.


## 15. Provenance obligatoire des variables retardées M3

Le moteur temporel exige désormais `lag_source_time` sur chaque observation après la première. Le champ doit identifier l'observation immédiatement précédente dans le panel fourni ; les variables `lag_confidence`, `lag_uncertainty` et `lag_expectation` sont contrôlées par rapport aux valeurs sources. La première observation, sans retard observable dans le panel, est exclue de l'entraînement de M3. Les panels irréguliers doivent documenter la règle d'admissibilité de l'observation précédente. Le contrôle logiciel ne remplace pas la vérification de provenance des données sources. Voir l'audit [`docs/PPM_V2_MATHEMATICAL_AUDIT_2026-12-16.md`](PPM_V2_MATHEMATICAL_AUDIT_2026-12-16.md).
