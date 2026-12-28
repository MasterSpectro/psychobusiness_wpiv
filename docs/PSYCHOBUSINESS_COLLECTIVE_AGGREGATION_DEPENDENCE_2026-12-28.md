# Stabilité des agrégats : dépendance et chocs communs

**Date :** 28 décembre 2026  
**Statut :** formalisation analytique et tests logiciels déterministes ; aucune validation empirique.  
**Périmètre :** module autonome non confirmatoire ; aucune modification des analyses gelées WPIV/CES.

## 1. Proposition centrale

L'agrégation peut réduire la variance des fluctuations idiosyncratiques, mais cette réduction dépend de la covariance entre individus. La taille de l'échantillon ne suffit donc pas à garantir la stabilité d'un agrégat.

Pour des observations de même variance marginale \(\sigma^2\), de même poids et de corrélation paire à paire commune \(\rho\), la variance de la moyenne est :

\[
\operatorname{Var}(\bar Y)=\frac{\sigma^2}{N}\left[1+(N-1)\rho\right].
\]

Cette identité découle de la somme des variances et covariances :
\[
\operatorname{Var}\left(\frac{1}{N}\sum_iY_i\right)
=\frac{1}{N^2}\left[N\sigma^2+N(N-1)\rho\sigma^2\right].
\]

Sous indépendance (\(\rho=0\)), on retrouve \(\sigma^2/N\). Si \(\rho>0\), le gain lié à l'augmentation de \(N\) est limité. Pour \(\rho=1\), la variance de la moyenne reste égale à \(\sigma^2\) : l'agrégation ne réduit rien.

L'effectif équivalent en variance dans ce cas particulier est :
\[
N_{\mathrm{eff}}=\frac{N}{1+(N-1)\rho},
\]
lorsque le dénominateur est strictement positif.

## 2. Contre-exemple par facteur commun

Supposons :
\[
Y_i=\mu+F+\varepsilon_i,
\]
où \(F\) est un choc commun à tous les individus et les \(\varepsilon_i\) sont indépendants, de variance \(\sigma_\varepsilon^2\). Alors :
\[
\operatorname{Var}(\bar Y)=\sigma_F^2+\frac{\sigma_\varepsilon^2}{N}.
\]

Quand \(N\to\infty\), la composante idiosyncratique disparaît, mais la variance du choc commun demeure. Une crise, une réforme, une variation commune des prix ou une information largement partagée peut donc déplacer simultanément les comportements.

## 3. Conditions mathématiques

La matrice de corrélation équicorrélée est semi-définie positive si, pour \(N>1\) :
\[
-\frac{1}{N-1}\leq\rho\leq1.
\]
Le module rejette les valeurs situées hors de cet intervalle. À la borne inférieure, la variance de la moyenne est nulle dans ce modèle singulier ; l'effectif équivalent est alors infini au sens de la variance, sans signifier qu'il existe réellement une infinité d'observations indépendantes.

## 4. Conséquences pour Psychobusiness

La proposition « le collectif est plus stable que l'individuel » doit être reformulée :

> À mesure que la population observée augmente, l'agrégation peut atténuer les fluctuations idiosyncratiques. Le degré d'atténuation dépend toutefois de la dépendance entre comportements, de la présence de chocs communs, des pondérations et de la stabilité du processus générateur.

Il faut donc auditer séparément :
- le bruit idiosyncratique ;
- la dépendance intra-groupe et inter-groupes ;
- les facteurs communs et chocs systémiques ;
- les changements de composition et de pondération ;
- les ruptures de mesure ou de questionnaire ;
- la stabilité temporelle des paramètres et de la calibration.

La corrélation équicorrélée est un cas pédagogique, non un modèle réaliste universel. Pour des poids inégaux ou une structure de dépendance complexe, il faut la matrice de covariance complète et les informations de plan pertinentes.

## 5. Implémentation et tests

Le module `wpiv/collective_stability.py` fournit trois identités analytiques :
- variance d'une moyenne sous corrélation équicorrélée ;
- effectif équivalent en variance dans ce cas ;
- variance d'une moyenne avec facteur commun et bruit idiosyncratique.

Les tests couvrent indépendance, dépendance positive, corrélation parfaite, choc commun, borne singulière négative et entrées invalides. Ils utilisent uniquement la bibliothèque standard Python et des valeurs déterministes.

**Limite importante :** ces fonctions ne calculent pas une variance d'enquête CES. Elles ne remplacent ni poids, ni strates, ni PSU, ni estimateur de variance officiel. Elles ne doivent pas être appliquées aux données confirmatoires WPIV/CES gelées.

## 6. Scénarios adversariaux à ajouter aux simulations multi-seeds

1. Indépendance : \(\rho=0\), l'écart-type de la moyenne décroît comme \(N^{-1/2}\).
2. Faible dépendance positive : le gain est inférieur à celui prédit sous indépendance.
3. Dépendance forte : l'effectif équivalent plafonne.
4. Choc commun : la variance agrégée converge vers une borne strictement positive.
5. Rupture de facteur commun : la relation historique devient mal calibrée.
6. Dépendance hétérogène : une valeur unique de \(\rho\) ne résume plus la structure de covariance.
7. Pondérations inégales : l'effectif de Kish ne suffit pas à représenter la variance sous dépendance.

Ces scénarios sont des spécifications de falsification, non des résultats de simulation. Leur exécution multi-graines et la mesure de la couverture des intervalles restent à réaliser.

## 7. Décision scientifique

Cette formalisation ne prouve pas que le modèle collectif CES sera plus stable que les modèles individuels. Elle établit seulement une condition mathématique sous laquelle l'agrégation réduit la variance, et donne des contre-exemples explicites à une affirmation inconditionnelle de stabilité.

La stabilité prédictive devra être évaluée hors échantillon, avec les mêmes origines temporelles, cibles et ensembles d'information. Une réduction de variance descriptive ne constitue pas, à elle seule, une amélioration de prévision.

## Références méthodologiques à vérifier dans la revue générale

- Kish, L. (1965). *Survey Sampling*. Wiley. Référence classique sur les effets de plan et les tailles effectives.
- Lohr, S. (2021). *Sampling: Design and Analysis* (3e éd.). CRC Press. Référence sur l'estimation sous plans d'échantillonnage complexes.
- Les formules ci-dessus sont dérivées directement des identités de variance et ne dépendent pas d'une revendication de nouveauté bibliographique.
