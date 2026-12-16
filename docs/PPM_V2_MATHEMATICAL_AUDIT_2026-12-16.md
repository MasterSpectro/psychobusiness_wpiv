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
