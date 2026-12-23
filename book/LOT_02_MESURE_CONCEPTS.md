# Partie II — Construire les concepts et les mesures

**Lot 2 — version de travail, 15 décembre 2026**  
**Auteur : Tété Etonam Kondo**

## Chapitre 6 — Perceptions, croyances et anticipations économiques



### 6.1. Des notions proches, mais distinctes

Une perception est une appréciation subjective d'une situation présente ou passée. Une croyance est une représentation qu'un individu tient pour plausible, avec un degré de certitude qui peut varier. Une anticipation porte sur un événement ou une variable future. Une attente déclarée dans une enquête est une mesure de cette anticipation, et non une observation directe de l'avenir.

Ces notions ne sont pas interchangeables. Une personne peut percevoir que les prix ont fortement augmenté, croire que cette évolution va continuer et anticiper une hausse plus modérée pour les douze prochains mois. Elle peut aussi répondre à une question d'enquête en utilisant une stratégie de réponse ou un point de référence différent de celui d'un autre répondant.

### 6.2. L'anticipation comme objet probabiliste

Lorsque l'enquête demande une distribution de probabilités sur plusieurs scénarios, elle fournit davantage qu'une prévision ponctuelle. Elle permet d'étudier à la fois le centre de la distribution et sa dispersion. Deux personnes peuvent déclarer la même inflation moyenne anticipée, mais des distributions de probabilités très différentes : l'une concentre sa masse autour d'un scénario, l'autre attribue une probabilité importante à plusieurs scénarios éloignés.

Cette distinction est centrale pour Psychobusiness. Une moyenne décrit le niveau anticipé ; une mesure de dispersion décrit une partie de l'incertitude subjective. Ces informations peuvent être associées à des décisions différentes, mais cette possibilité doit être testée et non supposée.

### 6.3. Attentes déclarées et réalisations

Une anticipation de dépense n'est pas une dépense observée. Une probabilité déclarée de trouver un emploi n'est pas une transition vers l'emploi. Une prévision d'inflation n'est pas l'inflation réalisée. Les résultats d'une enquête doivent être nommés selon ce qu'ils mesurent effectivement.

Lorsque les données le permettent, il est utile de relier les anticipations aux réalisations ultérieures. Il faut alors documenter la correspondance temporelle, l'attrition, les changements d'instrument et les événements survenus entre la réponse et le résultat.

### 6.4. Les erreurs de réponse

Les réponses peuvent être affectées par la compréhension de la question, les arrondis, les réponses en heaping, les valeurs extrêmes, la mémoire, les normes sociales et la difficulté à exprimer une probabilité. L'erreur de mesure peut être aléatoire ou systématique. Elle peut aussi varier selon le niveau d'éducation, la langue, le pays et le contexte économique.

Un protocole sérieux doit documenter les règles de validation, les valeurs manquantes, les réponses impossibles, les filtres de population et les éventuelles ruptures de questionnaire. Une distribution de réponses ne devient pas une mesure psychologique valide du seul fait qu'elle est numérique.

### Développement pédagogique — comprendre le mécanisme

Il faut séparer ce qu'une personne observe, ce qu'elle croit et ce qu'elle attend. La perception porte sur une situation interprétée ; la croyance représente ce que la personne tient pour probable ou vrai ; l'anticipation concerne un résultat futur. Les enquêtes mesurent des réponses à des questions, qui sont des indicateurs imparfaits de ces états subjectifs.

### Exemple concret

Une commerçante constate que le prix du transport a augmenté (perception). Elle pense que cette hausse va durer (croyance). Elle prévoit alors que ses coûts du mois prochain seront plus élevés de 10 % (anticipation). Le mois suivant, le coût réel peut augmenter de 4 %, de 10 % ou diminuer. La réponse initiale ne devient pas un fait simplement parce qu'elle est chiffrée.

### Ce que cet exemple ne prouve pas

Une anticipation déclarée est une donnée sur une attente, pas une observation de l'avenir.
## Chapitre 7 — Incertitude subjective, désaccord et distributions de croyances



### 7.1. Incertitude individuelle

Lorsque les répondants attribuent des probabilités à des scénarios, on peut mesurer la concentration ou la dispersion de leur distribution. Pour une distribution discrète (q_{it1},\ldots,q_{itK}), où les probabilités sont non négatives et totalisent un, l'entropie de Shannon est :

\[
H_{it}=-\sum_{k=1}^{K}q_{itk}\ln(q_{itk}).
\]

L'entropie est minimale lorsque toute la probabilité est concentrée sur un seul scénario et maximale lorsque la distribution est uniforme. Pour rendre l'indicateur comparable entre distributions ayant le même nombre de catégories, on peut la normaliser :

\[
U_{it}=\frac{H_{it}}{\ln(K)}.
\]

Alors (U_{it}\) appartient à l'intervalle [0,1], sous réserve que les probabilités aient été correctement harmonisées et normalisées. Une valeur proche de zéro indique une distribution très concentrée ; une valeur proche de un indique une distribution proche de l'uniformité.

Cette mesure est une propriété de la distribution déclarée. Elle ne doit pas être appelée « anxiété », « pessimisme » ou « confusion » sans instrument distinct et validation spécifique.

### 7.2. Les limites de l'entropie

L'entropie dépend du découpage en catégories. Si les bornes des scénarios changent entre vagues ou pays, les valeurs ne sont pas directement comparables. Une harmonisation peut être nécessaire, mais elle doit préserver le sens des catégories et être justifiée par les instruments officiels.

L'entropie ne renseigne pas à elle seule sur le niveau moyen anticipé. Une distribution concentrée autour d'une inflation très élevée peut avoir une entropie faible ; une distribution diffuse autour d'une inflation modérée peut avoir une entropie élevée. Niveau et incertitude doivent être conservés comme dimensions distinctes.

Enfin, une distribution déclarée uniforme peut refléter une réelle indécision, mais aussi une difficulté à répondre. Les analyses de sensibilité et la validation externe sont donc essentielles.

### 7.3. Désaccord collectif

Le désaccord collectif décrit la dispersion des réponses entre individus dans un groupe défini et à une date donnée. Il n'est pas identique à l'incertitude de chaque individu. Un groupe peut être composé de personnes chacune très certaine, mais qui anticipent des scénarios différents. À l'inverse, tous les membres peuvent être incertains tout en partageant des distributions similaires.

Dans le programme WPIV, la dispersion des anticipations ponctuelles est approchée par un écart-type pondéré au sein de cellules groupe-vague. Cette mesure dépend de la définition du groupe, de la pondération, de la variable observée et du nombre effectif de répondants.

Une formule générale de variance pondérée, pour des poids positifs (w_i), est :

\[
\bar{x}_w=\frac{\sum_i w_i x_i}{\sum_i w_i},
\qquad
s_w^2=\frac{\sum_i w_i(x_i-\bar{x}_w)^2}{\sum_i w_i}.
\]

Cette écriture décrit une dispersion pondérée descriptive ; elle ne prétend pas à elle seule fournir un estimateur sans biais de variance sous un plan de sondage complexe.

### 7.4. Pourquoi le calcul leave-one-out ?

Lorsqu'une mesure de groupe est attribuée à chaque individu, inclure la réponse de cet individu dans la statistique du groupe crée une dépendance mécanique entre le prédicteur et sa propre observation. Le calcul leave-one-out exclut l'individu (i) de la statistique qui lui est assignée :

\[
D_{g,t}^{(-i)}=SD_w\{x_{j,t}:j\in g, j\ne i\}.
\]

Cette procédure réduit la contamination mécanique, mais ne résout pas les problèmes de confusion, de sélection dans les groupes ou d'endogénéité. Le choix des groupes et la taille effective minimale doivent être préspécifiés.

### 7.5. Incertitude et désaccord ne sont pas des substituts

L'incertitude individuelle porte sur la distribution de croyances d'une personne. Le désaccord porte sur les différences entre personnes. Les deux peuvent évoluer indépendamment. Il faut donc les mesurer séparément, les inclure séparément dans les modèles et éviter de les fusionner dans un score sans justification théorique et empirique.

### Développement pédagogique — comprendre le mécanisme

L'incertitude d'une personne et le désaccord entre plusieurs personnes sont deux objets distincts. Une personne peut être très incertaine tout en ayant une moyenne identique à celle des autres. À l'inverse, chaque personne peut être sûre de sa réponse, mais les réponses peuvent être très différentes entre personnes. Les moyennes seules masquent ces configurations.

### Exemple concret

Dix ménages prévoient tous une inflation de 5 %. Certains attribuent presque toute leur probabilité à 5 % ; d'autres répartissent leurs probabilités entre 0 %, 5 % et 10 %. La moyenne peut être identique, mais l'incertitude individuelle diffère. Dans un autre groupe, chacun est certain de sa prévision, mais cinq prévoient 2 % et cinq 8 % : l'incertitude individuelle est faible, le désaccord collectif élevé.

### Ce que cet exemple ne prouve pas

La dispersion des réponses ne doit pas être interprétée automatiquement comme une mesure de peur, de confusion ou d'irrationalité.
## Chapitre 8 — Connaissances financières, confiance, risque et horizon temporel



### 8.1. Connaissance objective et connaissance subjective

La connaissance objective est évaluée par des questions dont les réponses peuvent être correctes ou incorrectes selon un référentiel défini. La connaissance subjective est l'autoévaluation par la personne de ce qu'elle sait. Ces deux mesures ne sont pas équivalentes : un répondant peut être compétent mais peu confiant, ou se croire compétent sans maîtriser les notions évaluées.

Il faut donc rapporter séparément les réponses objectives, les réponses « ne sait pas », les scores éventuels et l'autoévaluation. Un score agrégé n'est défendable que si les items couvrent un domaine cohérent et si sa structure est examinée.

### 8.2. Fiabilité et validité

La fiabilité concerne la précision ou la cohérence d'une mesure dans un contexte donné. La validité concerne la justification de l'interprétation des scores et de leur usage. Une mesure peut être cohérente sans mesurer le concept annoncé. Un coefficient de cohérence interne élevé ne suffit donc pas à démontrer la validité d'un construit.

La validation doit combiner théorie, contenu des items, structure interne, relations avec d'autres variables, stabilité, sensibilité au contexte et, lorsque nécessaire, invariance entre groupes. Les critères dépendent de l'usage prévu : description, comparaison, prédiction ou décision individuelle.

### 8.3. Confiance et attitudes face au risque

La confiance peut porter sur des personnes, des institutions, des marchés ou des informations. Ces formes doivent être distinguées. Une question générale de confiance ne mesure pas nécessairement la confiance envers une banque centrale, un établissement financier ou un partenaire commercial.

L'attitude face au risque est également dépendante du domaine et du contexte. Une réponse sur le risque financier ne doit pas être interprétée automatiquement comme une propension générale au risque dans toutes les décisions.

### 8.4. Horizon de planification

L'horizon temporel concerne la période sur laquelle une personne pense et organise ses décisions. Il peut être associé à l'épargne, l'investissement, l'endettement ou la formation, mais son effet dépend des ressources et des opportunités. Une personne qui planifie à long terme peut être incapable d'épargner à court terme si ses revenus sont insuffisants.

Les mesures d'horizon doivent donc être interprétées avec les contraintes matérielles et les événements de vie.

### Développement pédagogique — comprendre le mécanisme

Les connaissances objectives, la confiance déclarée et la tolérance au risque doivent être mesurées séparément. Une personne peut connaître la différence entre taux nominal et taux réel sans se sentir capable de gérer un placement. Une autre peut avoir confiance en elle tout en donnant des réponses incorrectes. L'horizon de planification dépend aussi des revenus, de la stabilité de l'emploi et des obligations familiales.

### Exemple concret

Un questionnaire demande si 100 000 FCFA placés à 5 % d'intérêt annuel deviennent plus ou moins que 105 000 FCFA après un an, en supposant l'absence de frais. La réponse teste une connaissance définie. Une question « êtes-vous à l'aise pour prendre une décision d'épargne ? » mesure une confiance subjective. Les deux réponses peuvent diverger.

### Ce que cet exemple ne prouve pas

Il serait erroné de transformer automatiquement une faible confiance en manque de compétence ou une confiance élevée en compétence réelle.
## Chapitre 9 — Mesures latentes, indicateurs observés et indices composites



### 9.1. La tentation du score global

Un score unique est séduisant : il simplifie les tableaux de bord et facilite la comparaison. Mais la simplicité d'un indice ne garantit ni sa cohérence ni sa validité. Additionner des indicateurs de confiance, de connaissances, d'incertitude et de planification suppose implicitement qu'ils peuvent être agrégés selon une règle défendable.

Avant de construire un indice, il faut préciser s'il s'agit :
- d'un score formatif, où plusieurs composantes définissent un indice ;
- d'un score réflexif, où les indicateurs sont supposés refléter un construit latent ;
- d'un indice purement prédictif, optimisé pour une tâche de prévision ;
- d'un tableau de bord multidimensionnel, qui conserve des dimensions séparées.

Ces objets ont des interprétations différentes et ne doivent pas être confondus.

### 9.2. Analyse exploratoire et validation confirmatoire

Une analyse exploratoire peut suggérer une structure. Elle sert à formuler des hypothèses sur le nombre de dimensions et les relations entre variables. Une analyse confirmatoire teste ensuite une structure préspécifiée sur des données appropriées, idéalement nouvelles ou tenues à l'écart du processus exploratoire.

Si les mêmes données servent à découvrir, choisir et confirmer une structure, le risque de surajustement est élevé. La séparation entre échantillons, périodes ou cohortes doit être planifiée et documentée.

### 9.3. Comparabilité entre pays et dans le temps

Comparer des moyennes ou des coefficients entre pays suppose que les instruments ont un sens suffisamment comparable. Il faut examiner la traduction, les catégories de réponse, les filtres, les populations interrogées, les modes de collecte et les distributions de réponses.

Pour les construits latents, les tests d'invariance de mesure sont souvent nécessaires avant de comparer les relations ou les moyennes latentes. Si l'invariance n'est pas soutenue, il faut limiter la comparaison, recourir à des modèles adaptés ou rapporter séparément les résultats.

### 9.4. La règle de prudence du programme

À ce stade du programme Psychobusiness, les analyses multivariées CES ont permis de documenter des structures statistiques et des associations exploratoires. Les documents d'architecture du dépôt précisent qu'aucune dimension latente générale ni aucun indice composite global n'est validé. Le livre conservera cette distinction jusqu'à l'obtention d'une validation indépendante.

### Développement pédagogique — comprendre le mécanisme

Un construit latent est une dimension théorique qui n'est pas observée directement. Un indice composite est une combinaison calculée d'indicateurs ; il peut être utile sans représenter un trait psychologique unique. Avant d'additionner plusieurs réponses, il faut préciser si elles sont censées refléter une même dimension ou former conventionnellement un indicateur.

### Exemple concret

On pourrait vouloir créer un « score de comportement économique » en additionnant connaissance financière, confiance, tolérance au risque et planification. Mais une personne peut être très instruite financièrement, peu confiante et très prudente. Un score moyen pourrait cacher ces profils différents. Il est parfois plus juste de présenter quatre dimensions séparées.

### Ce que cet exemple ne prouve pas

Un score unique facilite la communication, mais peut détruire de l'information et créer une validité fictive.
## Chapitre 10 — Erreurs de mesure, non-réponse, pondérations et comparabilité



### 10.1. La qualité des données précède le modèle

Un modèle sophistiqué ne compense pas un mauvais appariement, une variable mal interprétée ou une couverture incomplète. Avant toute estimation, il faut contrôler :
- la provenance et la version des fichiers ;
- les identifiants et clés de fusion ;
- les doublons ;
- la couverture pays-vague ;
- les filtres de population ;
- les distributions et valeurs hors domaine ;
- les valeurs manquantes et les exclusions ;
- les poids et leur signification.

Les contrôles doivent produire des rapports lisibles et conserver les empreintes des fichiers sources.

### 10.2. Pondérations et taille effective

Les poids d'enquête peuvent corriger certains déséquilibres de sélection et contribuer à rapprocher l'estimation de la population cible, sous réserve du plan et de la documentation du producteur. Ils ne rendent pas automatiquement l'échantillon représentatif et ne remplacent pas les informations sur les strates, grappes, probabilités d'inclusion et ajustements de non-réponse.

Une mesure descriptive de la concentration des poids est la taille effective de Kish :

\[
n_{eff}=\frac{(\sum_i w_i)^2}{\sum_i w_i^2}.
\]

Elle indique la taille d'un échantillon à poids égaux ayant une concentration de poids comparable. Elle ne remplace pas une estimation complète de variance tenant compte d'un plan complexe.

Le prototype WLS pondéré présent dans le dépôt est explicitement limité à une estimation ponctuelle pondérée. Il ne gère pas à lui seul les strates, unités primaires, poids répliqués, corrections de population finie ou ajustements de non-réponse. Le livre ne le présentera pas comme un moteur d'inférence de sondage complet.

### 10.3. Attrition et données manquantes

Dans un panel, les répondants peuvent manquer certaines vagues ou quitter l'enquête. L'attrition peut être liée aux caractéristiques observées et non observées. Une analyse sur les seuls cas complets peut donc modifier la population étudiée.

Il faut rapporter les effectifs à chaque étape, comparer les répondants conservés et exclus, examiner les motifs de non-réponse lorsque disponibles et conduire des analyses de sensibilité appropriées. Toute imputation doit être justifiée par le mécanisme de données manquantes et par la structure du panel.

### 10.4. Une harmonisation ne doit pas fabriquer la comparabilité

Lorsque les questionnaires changent, les catégories peuvent être regroupées pour construire un indicateur commun. Cette opération doit être justifiée par les définitions officielles, les bornes, les libellés et la continuité du concept. Une somme de probabilités qui dépasse la tolérance autorisée ne doit pas être silencieusement renormalisée sans règle préspécifiée.

L'audit des instruments C1150 et C1152 du programme WPIV illustre cette exigence : une harmonisation statistique doit rester subordonnée à une justification documentaire et à des tests de sensibilité. Une réussite logicielle ne tranche pas, à elle seule, la question de la validité conceptuelle.





### Développement pédagogique — comprendre le mécanisme

La qualité d'une estimation dépend de la manière dont les observations ont été recueillies. Les pondérations corrigent certains déséquilibres de représentation ; elles ne corrigent pas automatiquement toutes les erreurs de mesure ou de couverture. Les non-réponses, les données manquantes et les changements de questionnaire peuvent modifier les résultats.

### Exemple concret

Si une enquête interroge beaucoup plus de ménages urbains que leur part réelle dans la population, une moyenne calculée sans pondération peut surestimer les caractéristiques urbaines. Mais appliquer un poids ne résout pas le fait que les ménages les plus pauvres ou les moins connectés aient été absents du cadre d'enquête.

### Ce que cet exemple ne prouve pas

Un grand échantillon n'est pas nécessairement représentatif ; il faut auditer le plan et la non-réponse.

## Références de base à vérifier et compléter dans la bibliographie finale

- Cronbach, L. J. (1951). Coefficient alpha and the internal structure of tests. *Psychometrika*, 16, 297–334.
- Groves, R. M., Fowler, F. J., Couper, M. P., Lepkowski, J. M., Singer, E., & Tourangeau, R. (2009). *Survey Methodology* (2nd ed.). Wiley.
- Kish, L. (1965). *Survey Sampling*. Wiley.
- Messick, S. (1995). Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning. *American Psychologist*, 50(9), 741–749.
- Shannon, C. E. (1948). A Mathematical Theory of Communication. *Bell System Technical Journal*, 27, 379–423, 623–656.
- Vandenberg, R. J., & Lance, C. E. (2000). A review and synthesis of the measurement invariance literature. *Organizational Research Methods*, 3(1), 4–70.
- Manski, C. F. (2004). Measuring Expectations. *Econometrica*, 72(5), 1329–1376.

## Références de base à vérifier et compléter dans la bibliographie finale

- Cronbach, L. J. (1951). Coefficient alpha and the internal structure of tests. *Psychometrika*, 16, 297–334.
- Groves, R. M., Fowler, F. J., Couper, M. P., Lepkowski, J. M., Singer, E., & Tourangeau, R. (2009). *Survey Methodology* (2nd ed.). Wiley.
- Kish, L. (1965). *Survey Sampling*. Wiley.
- Messick, S. (1995). Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning. *American Psychologist*, 50(9), 741–749.
- Shannon, C. E. (1948). A Mathematical Theory of Communication. *Bell System Technical Journal*, 27, 379–423, 623–656.
- Vandenberg, R. J., & Lance, C. E. (2000). A review and synthesis of the measurement invariance literature. *Organizational Research Methods*, 3(1), 4–70.
- Manski, C. F. (2004). Measuring Expectations. *Econometrica*, 72(5), 1329–1376.

### Développement pédagogique — comprendre le mécanisme

La qualité d'une estimation dépend de la manière dont les observations ont été recueillies. Les pondérations corrigent certains déséquilibres de représentation ; elles ne corrigent pas automatiquement toutes les erreurs de mesure ou de couverture. Les non-réponses, les données manquantes et les changements de questionnaire peuvent modifier les résultats.

### Exemple concret

Si une enquête interroge beaucoup plus de ménages urbains que leur part réelle dans la population, une moyenne calculée sans pondération peut surestimer les caractéristiques urbaines. Mais appliquer un poids ne résout pas le fait que les ménages les plus pauvres ou les moins connectés aient été absents du cadre d'enquête.

### Ce que cet exemple ne prouve pas

Un grand échantillon n'est pas nécessairement représentatif ; il faut auditer le plan et la non-réponse.
