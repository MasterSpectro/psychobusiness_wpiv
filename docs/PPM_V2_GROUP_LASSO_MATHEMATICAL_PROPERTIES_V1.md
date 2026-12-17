# PPM V2 — propriétés mathématiques du group lasso multi-sorties et portée exacte

**Version :** 1.0  
**Date :** 17 décembre 2026  
**Statut :** note de démonstration mathématique conditionnelle et d'audit de correspondance code/équations ; pas de validation empirique.  
**Code inspecté :** `research_architecture/predictive_mathematics/multivariate_engine.py` sur le commit de référence de la branche de recherche.

## 1. Objet et résultat principal

Cette note formalise les propriétés effectivement revendicables pour le solveur group lasso multi-sorties du PPM V2.

**Résultat central :** sous les hypothèses énoncées ci-dessous, l'objectif group lasso est convexe ; le seuil `lambda_max` donne une condition exacte de solution nulle ; le proximal par groupe est un seuillage doux vectoriel ; et la borne de Lipschitz fondée sur la norme de Frobenius fournit un pas conservateur pour la descente proximale.

Ces propriétés établissent des faits mathématiques sur un estimateur défini. Elles ne prouvent pas que ses groupes correspondent à des dimensions psychologiques réelles, qu'il sélectionne les bons prédicteurs dans une population, ni qu'il améliore la prévision.

## 2. Objectif et hypothèses

Soient :
- (Xinmathbb R^{n	imes p}), matrice de prédicteurs centrée et mise à l'échelle ;
- (Yinmathbb R^{n	imes q}), matrice de (q) résultats centrés et mis à l'échelle ;
- (Binmathbb R^{p	imes q}), matrice de coefficients ;
- (lambdageq 0), paramètre de régularisation.

L'objectif implémenté, après centrage des données d'entraînement, est :

[
F(B)=rac{1}{2n}|Y-XB|_F^2
+lambdasum_{j=1}^{p}|B_{j,cdot}|_2.
]

Hypothèses de cette note :
1. (ngeq 1), (X) et (Y) sont finis et de dimensions compatibles ;
2. les groupes correspondent aux lignes de (B), un groupe par prédicteur ;
3. l'intercept est traité par centrage et n'est pas pénalisé ;
4. la même normalisation (1/(2n)) est utilisée dans la perte et dans le calcul de (lambda_{max}) ;
5. l'optimisation porte sur les variables standardisées calculées uniquement à partir du train.

Si les poids, les groupes ou les échelles changent, les formules doivent être réécrites selon la convention correspondante.

## 3. Proposition 1 — convexité

**Proposition.** Pour (lambdageq0), (F(B)) est une fonction convexe de (B).

**Démonstration.** La fonction (Bmapsto Y-XB) est affine. La norme au carré de Frobenius est convexe ; sa composition avec une application affine reste convexe. Le terme (sum_j|B_{j,cdot}|_2) est une somme de normes, donc convexe. Une somme de fonctions convexes à coefficients non négatifs est convexe. Ainsi (F) est convexe. (square)

**Conséquence.** Tout minimum global est un minimum de l'objectif convexe. Cette propriété ne garantit pas qu'un algorithme numérique donné atteigne ce minimum en un nombre fini d'itérations.

### 3.1 Unicité : condition plus forte nécessaire

Si (X) est de rang colonne plein, la partie quadratique est strictement convexe en (B), car (X^	op X) est définie positive. L'objectif total est alors strictement convexe et son minimiseur est unique.

Si (X) est de rang déficient, l'objectif reste convexe mais les coefficients (B) ne sont pas nécessairement uniques. La régularisation groupée ne suffit pas à garantir l'unicité dans toutes les configurations. Il faut distinguer unicité des coefficients, unicité des valeurs ajustées et stabilité de sélection.

## 4. Proposition 2 — condition exacte de solution nulle

Posons le gradient de la perte quadratique en (B=0) :

[

abla ell(0)=-rac{X^	op Y}{n}.
]

Pour chaque prédicteur (j), notons (g_j=X_{cdot,j}^{	op}Y/n), vecteur de dimension (q).

**Proposition.** (B=0) est un minimiseur global si et seulement si :

[
lambdageqlambda_{max}
quad	ext{où}quad
lambda_{max}=max_{1leq jleq p}|g_j|_2.
]

**Démonstration par les conditions KKT.** Le sous-différentiel de la norme euclidienne en zéro est la boule unité :
[
partial|B_{j,cdot}|_2ig|_{B_{j,cdot}=0}
={uinmathbb R^q:|u|_2leq1}.
]
La condition stationnaire au bloc nul exige qu'il existe (u_j) de norme au plus un tel que :
[
-g_j+lambda u_j=0.
]
Pour (lambda>0), cela est possible exactement lorsque (|g_j|_2leqlambda) pour chaque (j), soit (lambdageqmax_j|g_j|_2). La convexité de (F) rend cette condition suffisante pour un minimum global. Si la condition échoue pour au moins un groupe, le point nul ne satisfait pas les conditions KKT et n'est pas optimal. (square)

**Correspondance code :** `_fit_multitask_group_lasso` calcule les corrélations (X^	op Y/n), puis prend le maximum de leurs normes de ligne. La formule est cohérente avec l'objectif affiché, compte tenu du centrage et de la standardisation d'entraînement.

## 5. Proposition 3 — opérateur proximal par groupe

Pour une matrice (Z), le proximal du terme (	aulambdasum_j|B_{j,cdot}|_2) se sépare par ligne :

[
operatorname{prox}_{	aulambda|cdot|_{2,1}}(Z)_{j,cdot}
=
egin{cases}
left(1-dfrac{	aulambda}{|Z_{j,cdot}|_2}ight)Z_{j,cdot},
&|Z_{j,cdot}|_2>	aulambda,\[6pt]
0,&|Z_{j,cdot}|_2leq	aulambda.
end{cases}
]

**Justification.** L'objectif proximal est une somme indépendante de problèmes vectoriels :
[
min_b rac12|b-z|_2^2+	aulambda|b|_2.
]
Par symétrie et convexité, le minimiseur est colinéaire à (z). En posant (b=az), la minimisation scalaire donne (a=max(0,1-	aulambda/|z|_2)). L'expression ci-dessus en découle.

**Correspondance code :** la boucle `shrink = max(0, 1-step*lam/norm)` puis multiplication de chaque ligne par `shrink` implémente cet opérateur avec (	au=	ext{step}).

**Interprétation exacte :** un prédicteur peut être conservé ou éliminé conjointement sur plusieurs résultats. Les coefficients conservés peuvent être différents en signe et en amplitude selon le résultat. L'opérateur ne force ni coefficients égaux, ni corrélation des résidus, ni facteur latent commun.

## 6. Proposition 4 — borne conservatrice du pas

La partie lisse est (ell(B)=|Y-XB|_F^2/(2n)). Son gradient est :

[

ablaell(B)=rac{X^	op(XB-Y)}{n}.
]

Pour toute paire (B_1,B_2) :

[
|
ablaell(B_1)-
ablaell(B_2)|_F
leq
left|rac{X^	op X}{n}ight|_2
|B_1-B_2|_F.
]

Le gradient est donc Lipschitz avec constante
(L=|X^	op X/n|_2). Or :

[
left|rac{X^	op X}{n}ight|_2
leq rac{|X|_F^2}{n},
]

car la norme spectrale d'une matrice semi-définie positive est au plus sa trace, et (operatorname{tr}(X^	op X)=|X|_F^2).

Ainsi (L_{ub}=|X|_F^2/n) est une borne supérieure conservatrice. Un pas (	au=1/L_{ub}) satisfait la condition usuelle de descente proximale pour la partie lisse convexe.

**Correspondance code :** `lipschitz_bound = sum(value*value ...)/n`, puis `step = 1/max(lipschitz_bound, 1e-12)`.

**Limite :** si (X=0), la borne brute est nulle et le plancher numérique intervient ; le cas est traité séparément par `lambda_max < 1e-12` dans le solveur. Pour des matrices non nulles mais extrêmement mal mises à l'échelle, la stabilité numérique reste à tester.

## 7. Conditions KKT et contrôle d'optimalité

Pour un groupe non nul :
[

abla_jell(B)+lambdarac{B_{j,cdot}}{|B_{j,cdot}|_2}=0.
]

Pour un groupe nul :
[
|
abla_jell(B)|_2leqlambda.
]

Le résidu calculé par `_group_lasso_kkt_residual` mesure la violation maximale de ces conditions par groupe, puis la normalise par une échelle globale. Le solveur déclare la convergence seulement si :
- le changement relatif entre itérations est inférieur à (10^{-8}) ;
- le résidu KKT normalisé est au plus (10^{-6}).

C'est un contrôle plus pertinent qu'un simple arrêt sur le nombre d'itérations ou le changement des coefficients. Toutefois, le seuil numérique (|B_{j,cdot}|_2>10^{-12}) classe les groupes proches de zéro comme nuls : il doit être documenté comme convention numérique, et sa sensibilité doit être testée.

## 8. Ce que le modèle partage — et ce qu'il ne partage pas

| Propriété | Statut mathématique |
|---|---|
| Sélection commune d'un prédicteur sur plusieurs cibles | Oui, par pénalité L2 des lignes |
| Coefficients identiques entre cibles | Non |
| Même signe des coefficients entre cibles | Non |
| Covariance des innovations apprise | Non, la perte de Frobenius est séparable sur les cellules |
| Facteur psychologique latent commun identifié | Non |
| Amélioration prédictive nécessaire | Non |
| Solution nulle pour (lambdageqlambda_{max}) | Oui, sous la convention de perte définie |
| Convexité de l'objectif | Oui |
| Unicité des coefficients en toute situation | Non |
| Convergence numérique certifiée par KKT | Contrôle implémenté ; garantie empirique dépend des tolérances et du calcul |

## 9. Risques et tests qui restent nécessaires

Les résultats mathématiques ci-dessus n'éliminent pas les risques suivants :

1. **Erreur d'échelle et de normalisation :** le ratio de pénalité dépend de la standardisation des prédicteurs et des cibles. Les comparaisons doivent garder une convention cohérente.
2. **Cibles de variance quasi nulle :** les échelles de cibles et le score conjoint doivent être contrôlés ; une valeur de repli ne doit pas masquer une cible dégénérée.
3. **Colinéarité :** les prédicteurs corrélés peuvent produire des coefficients et sélections instables, même si les prédictions restent proches.
4. **Comparaison équitable :** le group lasso et le lasso par cible ne doivent pas être comparés avec des ratios de pénalité nominaux supposés équivalents. Le réglage imbriqué commun et l'analyse à sparsité comparable restent nécessaires.
5. **Transfert négatif :** le partage de sélection peut nuire à une cible. Il faut publier les scores par cible et conserver les modèles indépendants.
6. **Sélection après inspection :** toute grille, tolérance et règle d'arrêt doit être préspécifiée ; le holdout final reste intact.
7. **Dépendance temporelle ou géographique :** les splits doivent correspondre à l'estimand de généralisation.
8. **Validité de mesure :** le group lasso ne transforme pas des items mal mesurés en construits valides.

### Tests numériques à maintenir

- cas analytique avec un seul prédicteur et plusieurs cibles ;
- vérification que (B=0) lorsque (lambdageqlambda_{max}) ;
- cas juste au-dessus et juste au-dessous de (lambda_{max}) ;
- comparaison de l'opérateur proximal à une solution numérique de référence ;
- vérification des KKT pour groupes nuls et non nuls ;
- matrices de rang déficient et prédicteurs colinéaires ;
- (p>n), cible constante et colonnes constantes ;
- convergence ou rejet explicite au plafond d'itérations ;
- changement uniforme d'échelle avant standardisation ;
- scénarios de partage total, partiel, nul et transfert négatif.

## 10. Verdict scientifique

Les propositions démontrées établissent la cohérence mathématique de l'objectif et de plusieurs éléments de son solveur sous les hypothèses déclarées. Elles ne démontrent pas une nouvelle loi économique ou psychologique. Le group lasso PPM V2 est un estimateur standard de sélection groupée appliqué à une architecture multi-sorties ; l'originalité éventuelle doit être recherchée dans la question scientifique, la spécification des groupes, les tests comparatifs, les mesures et les résultats reproductibles — et non dans la seule réécriture de cet estimateur.

**Statut :** propriétés mathématiques établies sur le papier ; correspondance du code inspectée ; les tests supplémentaires listés ici ne sont pas tous réputés exécutés par cette note ; aucune validation empirique de Psychobusiness.

**Prochaine étape :** vérifier par tests analytiques dédiés les seuils KKT et (lambda_{max}), puis comparer le group lasso, les modèles par cible et ridge dans un protocole imbriqué à plis identiques, en rapportant explicitement le transfert négatif par cible.
