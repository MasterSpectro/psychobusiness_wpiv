# Partie III — Méthodes et infrastructure empirique

**Lot 3 — version de travail, 16 décembre 2026**  
**Auteur : Tété Etonam Kondo**

## Chapitre 11 — Enquêtes longitudinales et données répétées



### 11.1. Coupe transversale, panel et enquête répétée

Une enquête transversale observe plusieurs personnes à une période donnée. Elle permet de décrire une population et d'étudier des associations entre variables, mais elle ne renseigne pas directement sur les changements individuels.

Un panel suit les mêmes personnes à plusieurs périodes. Il permet d'observer les trajectoires individuelles, les changements de réponses et les relations temporelles. Il comporte toutefois des risques spécifiques : attrition, non-réponse intermittente, changement d'instrument, erreurs d'appariement et sélection des répondants qui restent observés.

Une enquête répétée peut interroger des échantillons différents à chaque vague. Elle renseigne sur l'évolution de la distribution dans la population, mais ne permet pas de conclure que les changements agrégés correspondent à des changements des mêmes individus.

Le chercheur doit identifier le type de données avant de choisir son modèle. Une série de coupes transversales, un panel équilibré et un panel non équilibré ne répondent pas aux mêmes questions.

### 11.2. Identifiants et appariements

Dans un panel, les clés d'appariement doivent être vérifiées avant toute estimation. Un identifiant individuel ne suffit pas si plusieurs pays, vagues ou modules peuvent être confondus. Le contrôle doit détecter les doublons, les clés manquantes et les correspondances ambiguës.

Le programme Psychobusiness doit conserver un journal d'appariement : fichiers utilisés, variables-clés, nombre d'observations avant et après fusion, taux de correspondance et raisons des exclusions. Une fusion approximative par proximité temporelle ne doit jamais remplacer une clé exacte sans protocole explicite.

L'appariement exact A0010 × A0030 utilisé dans l'analyse trimestrielle de l'emploi illustre une règle utile : documenter le taux de correspondance et ne pas imputer silencieusement les clés manquantes. Le taux élevé de correspondance ne garantit cependant pas que l'échantillon apparié représente toute la population cible.

### 11.3. Attrition et sélection

Si les personnes qui quittent l'enquête diffèrent systématiquement de celles qui restent, les estimations sur le panel équilibré peuvent être biaisées pour la population initiale. Les comparaisons entre répondants conservés et perdus, les pondérations longitudinales, les modèles de non-réponse et les analyses de sensibilité peuvent aider, mais aucune méthode ne corrige automatiquement un mécanisme de sélection mal compris.

Les effectifs et caractéristiques des populations successivement retenues doivent être publiés. Les auteurs doivent distinguer l'attrition permanente, l'absence à une vague, la non-réponse à un item et l'exclusion due à une règle de qualité.

### Développement pédagogique — comprendre le mécanisme

Une enquête transversale, un panel et des coupes répétées répondent à des questions différentes. Une coupe transversale décrit des personnes à un moment donné. Un panel suit les mêmes unités. Des coupes répétées décrivent une population à plusieurs moments, mais pas nécessairement les trajectoires des mêmes personnes.

### Exemple concret

En 2020, une enquête interroge 1 000 ménages ; en 2021, elle en interroge 1 000 autres. Si la proportion de ménages épargnant augmente, on peut dire que la proportion mesurée dans la population a changé, sous réserve de comparabilité. On ne peut pas dire que les mêmes ménages ont commencé à épargner davantage sans identifiants longitudinaux.

### Ce que cet exemple ne prouve pas

Une évolution agrégée ne doit pas être racontée comme une évolution individuelle si les répondants ne sont pas les mêmes.
## Chapitre 12 — Modèles de panel, effets fixes et inférence



### 12.1. Une équation ne constitue pas une stratégie d'identification

Un modèle de panel peut s'écrire de façon générale :

\[
Y_{it}=\alpha_i+\lambda_t+\beta X_{it}+\gamma'Z_{it}+\varepsilon_{it},
\]

où (Y_{it}\) désigne un résultat pour l'individu (i) à la période (t), (\alpha_i\) les effets individuels invariants, (\lambda_t\) les effets temporels communs, (X_{it}\) le prédicteur principal et (Z_{it}\) les covariables.

Les effets fixes individuels absorbent les caractéristiques qui ne varient pas dans le temps au niveau individuel. Les effets temporels absorbent les chocs communs à une vague. Ils ne contrôlent pas automatiquement les facteurs non observés qui varient dans le temps et affectent simultanément le prédicteur et le résultat.

Une estimation à effets fixes peut donc améliorer la comparaison intra-individuelle sans établir, à elle seule, une causalité.

### 12.2. Interpréter un coefficient

Un coefficient décrit une relation conditionnelle dans le modèle estimé, pour l'échantillon et la spécification retenus. Son interprétation dépend de l'échelle de la variable, de la transformation, de la pondération, des effets inclus et des observations qui contribuent à l'identification.

Il faut rapporter l'estimation, son erreur-type, un intervalle d'incertitude, l'effectif, le nombre d'individus et de périodes, les exclusions, les effets fixes et la méthode de covariance. Il faut aussi préciser si les poids sont des poids d'échantillonnage, des poids analytiques ou des poids de calibration.

### 12.3. Erreurs-types et dépendance

Les observations répétées d'un même répondant ne sont généralement pas indépendantes. Le regroupement des erreurs-types par individu vise à tenir compte d'une dépendance intra-individuelle. Lorsque des chocs communs à une période peuvent créer une dépendance transversale, une analyse de sensibilité avec regroupement temporel ou sur une seconde dimension peut être pertinente.

Le choix du regroupement dépend du plan de données et du nombre de groupes. Une correction de covariance ne répare pas une mauvaise mesure, un biais de sélection ou une spécification inadéquate.

### 12.4. Pondération et plan d'enquête

L'utilisation de poids comme poids analytiques dans une régression ne suffit pas à reproduire une inférence fondée sur un plan de sondage complexe. Il faut distinguer les poids de probabilité, les ajustements de non-réponse, les poids longitudinaux et les poids de réplication. Lorsque les informations de plan sont disponibles, elles doivent être exploitées selon les recommandations du producteur et des méthodes d'enquête.

Le prototype WLS présent dans le dépôt constitue un outil de calcul pondéré et de test de contrat. Il ne gère pas à lui seul les strates, unités primaires, poids répliqués, corrections de population finie ou ajustements de non-réponse. Le livre ne le présentera donc pas comme un moteur complet d'inférence pour enquêtes complexes.

### 12.5. Résultats nuls et robustesse

L'absence de significativité ne signifie pas nécessairement absence d'effet. Elle peut résulter d'une estimation imprécise ou d'un échantillon peu informatif. À l'inverse, une estimation significative n'est pas automatiquement importante ou robuste.

Les analyses de robustesse doivent répondre à des menaces identifiées : pondération, définition des variables, choix des échantillons, covariance, valeurs extrêmes, attrition et calendrier. Multiplier les spécifications jusqu'à obtenir un résultat favorable accroît le risque de sélection analytique.

### Développement pédagogique — comprendre le mécanisme

Les effets fixes permettent de contrôler certaines caractéristiques invariantes des individus ou des périodes, mais ne règlent pas tous les problèmes de causalité. Les variables qui changent dans le temps, les erreurs de mesure et les chocs simultanés peuvent encore biaiser une estimation. Un coefficient doit être interprété dans l'unité et le modèle où il a été estimé.

### Exemple concret

Si une personne devient plus inquiète au moment où son revenu diminue, et réduit simultanément ses dépenses prévues, un modèle peut associer inquiétude et dépenses. Mais la baisse du revenu peut expliquer les deux. Le fait de suivre la même personne aide à contrôler certaines différences permanentes, pas le choc de revenu qui varie dans le temps.

### Ce que cet exemple ne prouve pas

Un modèle de panel n'est pas, à lui seul, une preuve que la variable explicative cause le résultat.
## Chapitre 13 — Méthodes multivariées adaptées aux mesures



### 13.1. Une méthode par type de variable

Les variables quantitatives, ordinales, nominales et les distributions de probabilités n'ont pas les mêmes propriétés. Une méthode doit être choisie en fonction de la question et de l'échelle de mesure, et non parce qu'elle produit une représentation visuelle séduisante.

L'analyse des correspondances multiples (ACM) convient à l'étude de structures entre variables catégorielles. L'analyse factorielle multiple (AFM/MFA) permet de structurer des blocs de variables en tenant compte de leur organisation. L'analyse factorielle confirmatoire (CFA) teste un modèle de mesure défini à l'avance. L'analyse canonique des corrélations (CCA) étudie les relations linéaires entre deux ensembles de variables, avec un risque de surajustement élevé lorsque le nombre de variables est important relativement à l'échantillon.

Aucune de ces méthodes ne transforme automatiquement des réponses en mécanismes psychologiques.

### 13.2. Exploration et confirmation

Une structure découverte dans les données doit être traitée comme une hypothèse. Les choix de nombre d'axes, de variables, de pénalités et de transformations doivent être documentés. La validation doit se faire sur des observations qui n'ont pas servi à sélectionner la structure, ou sur une période nouvelle.

La stabilité d'une solution dans un split-half est utile, mais elle ne prouve pas l'invariance dans le temps ou entre pays. La stabilité statistique, la validité du construit et la transportabilité sont des propriétés différentes.

### 13.3. Régularisation et validation croisée

Lorsque de nombreux prédicteurs sont utilisés, la régularisation peut réduire la variance et limiter le surajustement. Le paramètre de pénalisation doit être choisi à l'intérieur des données d'entraînement, sans consulter le jeu de test final.

La validation croisée doit respecter la structure des données. Pour un panel temporel, une séparation aléatoire peut placer des observations futures dans l'entraînement et des observations passées dans le test. Une validation temporelle ou géographique est généralement plus adaptée à une question de transportabilité dans le temps ou entre pays.

### 13.4. Bootstrap et stabilité

Le bootstrap permet d'étudier la variabilité d'une statistique par rééchantillonnage. Le schéma de rééchantillonnage doit respecter l'unité indépendante pertinente : répondant, ménage, grappe ou autre unité prévue par le plan. Rééchantillonner des lignes d'un panel comme si elles étaient indépendantes peut sous-estimer l'incertitude.

Le bootstrap ne corrige pas un biais systématique et ne crée pas une validation externe. Il quantifie la variabilité sous le mécanisme de rééchantillonnage retenu.

### Développement pédagogique — comprendre le mécanisme

Le choix d'une méthode doit suivre le type de variable et la question. Une analyse de correspondances convient à des variables catégorielles ; une régression adaptée à une cible continue ou binaire répond à une autre question ; une analyse factorielle examine une structure latente sous des hypothèses spécifiques. Une méthode graphique n'établit pas automatiquement une structure psychologique.

### Exemple concret

Pour étudier les réponses « oui / non / ne sait pas » à plusieurs questions, une méthode pour variables catégorielles peut révéler des associations. Pour prédire un montant de dépense, il faut une méthode conçue pour une variable quantitative et vérifier ses erreurs. Utiliser une ACM pour représenter des profils ne suffit pas à prévoir un montant futur.

### Ce que cet exemple ne prouve pas

La sophistication d'une méthode ne remplace ni la bonne définition de la cible ni la validation de ses hypothèses.
## Chapitre 14 — Prévision, holdout temporel et valeur ajoutée



### 14.1. Prédire n'est pas expliquer

Une variable peut améliorer une prévision sans identifier un mécanisme causal. Inversement, un mécanisme théorique plausible peut ne pas améliorer la prévision d'un résultat particulier.

Pour revendiquer une valeur prédictive, Psychobusiness doit montrer que ses variables apportent une amélioration hors échantillon par rapport à des modèles de référence. Il ne suffit pas qu'un coefficient soit statistiquement significatif dans l'échantillon d'estimation.

### 14.2. Modèles de référence

Les modèles Psychobusiness doivent être comparés à des références pertinentes :
- prévision naïve ou persistance ;
- moyenne historique ou tendance ;
- modèle autorégressif ;
- variables macroéconomiques usuelles disponibles à la date de prévision ;
- indicateurs de confiance ou d'anticipations déjà établis.

La référence doit être suffisamment forte et choisie avant l'évaluation finale. Une comparaison à un modèle volontairement faible surestime la contribution du nouveau cadre.

### 14.3. Découpage temporel et fuite d'information

Le test doit utiliser uniquement les informations disponibles à la date de prévision. Les normalisations, sélections de variables, imputations et réglages doivent être calculés dans l'échantillon d'entraînement. Toute utilisation d'une information future dans la préparation des prédicteurs constitue une fuite d'information.

Une validation rolling-origin entraîne le modèle sur une fenêtre passée, produit une prévision pour la période suivante, puis avance l'origine de prévision. Elle permet d'évaluer la stabilité de la performance dans le temps.

### 14.4. Métriques et incertitude des performances

La MAE est la moyenne des erreurs absolues ; elle est interprétable dans l'unité de la variable. La RMSE pénalise davantage les erreurs importantes. Pour les prévisions probabilistes, des scores propres comme le Brier score ou le logarithmic score peuvent être préférables. Le choix doit correspondre à l'objet prédit.

Les différences de métriques doivent être accompagnées d'une mesure d'incertitude, par exemple un bootstrap temporel ou par blocs adapté à la dépendance des erreurs. Une faible différence ponctuelle ne suffit pas à établir un gain stable.

### 14.5. Ce que montre le premier holdout WPIV

Le holdout temporel disponible comporte 12 825 observations de test. Le modèle M0 obtient une MAE de 3,3105 et une RMSE de 7,5733. Le modèle M3 obtient une MAE de 3,3071 et une RMSE de 7,5808. La baisse de MAE est d'environ 0,10 %, tandis que la RMSE se dégrade légèrement.

Cette comparaison ne démontre pas de gain prédictif matériel. Elle fournit une information importante : l'ajout des mesures de dispersion n'a pas, dans ce test précis, amélioré de façon convaincante la prévision de l'anticipation de dépenses. Une évaluation plus complète doit utiliser des fenêtres rolling-origin, des références fortes et des intervalles d'incertitude.

### Développement pédagogique — comprendre le mécanisme

Expliquer et prédire sont deux objectifs différents. Une variable peut aider à anticiper un résultat sans en être la cause. Une explication causale plausible peut aussi ne pas améliorer la prévision. La valeur prédictive se mesure sur des observations qui n'ont pas servi à ajuster le modèle, avec des comparateurs crédibles.

### Exemple concret

Une enquête indique que les ménages qui s'attendent à une hausse des prix prévoient aussi une hausse de leurs dépenses. Cette association peut aider à prévoir les réponses futures. Elle ne prouve pas que l'anticipation de prix provoque la dépense : les deux peuvent répondre à une même information sur le marché.

### Ce que cet exemple ne prouve pas

La bonne question prédictive est : le modèle enrichi fait-il mieux que le meilleur modèle de référence, sur le même test ?
## Chapitre 15 — Réplication, transportabilité et validation externe



### 15.1. Réplication interne et réplication indépendante

Une analyse répétée avec une autre spécification dans le même fichier n'est pas une réplication indépendante. Une réplication temporelle peut utiliser une nouvelle période ; une réplication géographique peut utiliser un nouveau pays ; une réplication indépendante peut utiliser une autre équipe, une autre collecte ou une autre source.

Les trois types de réplication répondent à des questions différentes. Les résultats doivent préciser ce qui a été conservé et ce qui a changé : instrument, population, période, variable, méthode et protocole.

### 15.2. Transportabilité entre pays

La transportabilité exige que la mesure et la relation étudiées aient un sens suffisamment comparable dans les populations cibles. Des coefficients de signe similaire ne prouvent pas l'équivalence des mécanismes. Des tests d'hétérogénéité non significatifs ne prouvent pas non plus que les effets sont identiques ; ils peuvent manquer de puissance.

Les différences de langue, d'institution, de structure des revenus, de mode de collecte, de calendrier et de composition des échantillons doivent être examinées. Les résultats groupés doivent être accompagnés des résultats par pays et de leurs incertitudes.

### 15.3. Validation externe

Une validation externe utilise une variable ou une source qui n'a pas servi à construire le prédicteur. Elle doit définir avant l'analyse :
- le concept externe et son indicateur ;
- la population et la période ;
- la règle de correspondance ;
- la direction attendue ;
- les modèles de référence ;
- les exclusions et données manquantes ;
- les critères de succès et d'échec.

Un rapprochement exploratoire avec une autre enquête ne devient pas une validation simplement parce que deux variables sont corrélées.

### 15.4. Résultats comportementaux

Les anticipations déclarées sont des variables psychologiques ou subjectives observées dans une enquête. Pour montrer leur pertinence comportementale, il faut les relier à des résultats ultérieurs observés : dépenses réalisées, épargne, recours au crédit, changement d'emploi ou autre comportement documenté.

Les probabilités déclarées de trouver ou perdre un emploi ne sont pas des transitions effectivement réalisées. Elles peuvent constituer des outcomes subjectifs utiles, mais elles ne remplacent pas les observations de trajectoire professionnelle.

### 15.5. Règle de réplication

Une revendication forte sur Psychobusiness doit être soutenue par une réplication préenregistrée, sur des données nouvelles, avec une mesure comparable, une référence compétitive et des résultats complets. Les échecs de réplication et les résultats nuls doivent être publiés avec la même transparence que les résultats favorables.





### Développement pédagogique — comprendre le mécanisme

La réplication vérifie si un résultat résiste à un nouveau jeu de données, une autre période, une autre population ou une équipe indépendante. La transportabilité est plus exigeante qu'une simple répétition : elle demande de comprendre quelles différences de contexte peuvent modifier les relations estimées.

### Exemple concret

Un modèle construit sur des ménages français peut être testé sur une vague CES ultérieure : c'est une validation temporelle dans un dispositif proche. Le tester au Ghana ou au Togo exige de vérifier que les questions, les concepts, les prix, les marchés et les populations sont comparables. Les coefficients ne doivent pas être copiés d'un pays à l'autre.

### Ce que cet exemple ne prouve pas

Une réplication réussie dans un contexte proche ne garantit pas la validité universelle.

## Références méthodologiques à intégrer à la bibliographie générale

- Angrist, J. D., & Pischke, J.-S. (2009). *Mostly Harmless Econometrics: An Empiricist's Companion*. Princeton University Press.
- Arellano, M., & Bond, S. (1991). Some Tests of Specification for Panel Data: Monte Carlo Evidence and an Application to Employment Equations. *Review of Economic Studies*, 58(2), 277–297.
- Arellano, M., & Bover, O. (1995). Another Look at the Instrumental Variable Estimation of Error-Components Models. *Journal of Econometrics*, 68(1), 29–51.
- Driscoll, J. C., & Kraay, A. C. (1998). Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data. *Review of Economics and Statistics*, 80(4), 549–560.
- Efron, B., & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
- Gelman, A., & Hill, J. (2007). *Data Analysis Using Regression and Multilevel/Hierarchical Models*. Cambridge University Press.
- Hernán, M. A., & Robins, J. M. (2020). *Causal Inference: What If*. Chapman & Hall/CRC.
- Imbens, G. W., & Rubin, D. B. (2015). *Causal Inference for Statistics, Social, and Biomedical Sciences*. Cambridge University Press.
- Roberts, D. R., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, 40, 913–929.
- Wooldridge, J. M. (2010). *Econometric Analysis of Cross Section and Panel Data* (2nd ed.). MIT Press.

## Références méthodologiques à intégrer à la bibliographie générale

- Angrist, J. D., & Pischke, J.-S. (2009). *Mostly Harmless Econometrics: An Empiricist's Companion*. Princeton University Press.
- Arellano, M., & Bond, S. (1991). Some Tests of Specification for Panel Data: Monte Carlo Evidence and an Application to Employment Equations. *Review of Economic Studies*, 58(2), 277–297.
- Arellano, M., & Bover, O. (1995). Another Look at the Instrumental Variable Estimation of Error-Components Models. *Journal of Econometrics*, 68(1), 29–51.
- Driscoll, J. C., & Kraay, A. C. (1998). Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data. *Review of Economics and Statistics*, 80(4), 549–560.
- Efron, B., & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
- Gelman, A., & Hill, J. (2007). *Data Analysis Using Regression and Multilevel/Hierarchical Models*. Cambridge University Press.
- Hernán, M. A., & Robins, J. M. (2020). *Causal Inference: What If*. Chapman & Hall/CRC.
- Imbens, G. W., & Rubin, D. B. (2015). *Causal Inference for Statistics, Social, and Biomedical Sciences*. Cambridge University Press.
- Roberts, D. R., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, 40, 913–929.
- Wooldridge, J. M. (2010). *Econometric Analysis of Cross Section and Panel Data* (2nd ed.). MIT Press.

### Développement pédagogique — comprendre le mécanisme

La réplication vérifie si un résultat résiste à un nouveau jeu de données, une autre période, une autre population ou une équipe indépendante. La transportabilité est plus exigeante qu'une simple répétition : elle demande de comprendre quelles différences de contexte peuvent modifier les relations estimées.

### Exemple concret

Un modèle construit sur des ménages français peut être testé sur une vague CES ultérieure : c'est une validation temporelle dans un dispositif proche. Le tester au Ghana ou au Togo exige de vérifier que les questions, les concepts, les prix, les marchés et les populations sont comparables. Les coefficients ne doivent pas être copiés d'un pays à l'autre.

### Ce que cet exemple ne prouve pas

Une réplication réussie dans un contexte proche ne garantit pas la validité universelle.
