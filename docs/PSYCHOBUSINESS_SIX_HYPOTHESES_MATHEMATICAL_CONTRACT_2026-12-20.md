# Contrat mathématique minimal des hypothèses H1–H6

**Date :** 20 décembre 2026  
**Statut :** formalisation candidate, non estimée et non validée empiriquement.  
**Dépendance :** opérationnalisation H1–H6 (PR #70).  
**Portée :** définir les objets, conditions et non-identifications avant de choisir un estimateur. Ce document ne constitue ni une théorie générale identifiée ni une revendication de nouveauté mathématique.

## 1. Notation et niveaux

Soit une population cible de taille (N_t), observée à la période (t). Pour l'unité (i), (Y_{it}) désigne un comportement ou résultat économique, (X_{it}) les conditions observées, (Z_i) les caractéristiques relativement stables, (C_{it}) le contexte historique, institutionnel et culturel mesuré, et (I_{it}) l'information effectivement reçue. Les observations peuvent être pondérées par (w_{it}), uniquement si le plan et l'estimand justifient ces poids.

L'agrégat pondéré est défini, lorsque le dénominateur est positif, par :

[
\mu_t^{(w)}=\frac{\sum_{i\in S_t}w_{it}Y_{it}}{\sum_{i\in S_t}w_{it}}.
]

Cette quantité est descriptive de la population couverte par le plan et les poids. Elle n'est pas automatiquement la moyenne d'une population stable si la composition, la non-réponse ou l'instrument changent.

Pour une coupe transversale, (i) est une unité échantillonnée à (t). Pour un panel, l'identifiant (i) doit être stable et authentifié. Une succession de coupes transversales ne devient pas un panel par simple indexation temporelle.

## 2. H1 — Régularités agrégées et imprévisibilité individuelle

H1 autorise la coexistence de prévisibilité agrégée et d'incertitude individuelle. Une écriture descriptive est :

[
Y_{it}=m_t(X_{it})+\varepsilon_{it},\qquad
\mathbb E(\varepsilon_{it}\mid X_{it},t)=0.
]

La variance conditionnelle individuelle peut rester strictement positive :

[
\operatorname{Var}(Y_{it}\mid X_{it},t)>0,
]

alors que la moyenne agrégée ou une autre statistique (T_t=\mathcal A(Y_{1t},\ldots,Y_{N_tt})) présente une structure temporelle reproductible. La variance de l'agrégat peut diminuer avec la taille de la population sous indépendance et moments finis, mais cette conclusion ne tient pas en présence de dépendance forte, de chocs communs ou de grappes.

**Test admissible :** comparer, sur les mêmes origines et horizons temporels, une référence naïve et un modèle préspécifié pour (T_{t+h}). Évaluer séparément la performance individuelle et agrégée. Une bonne prévision de (T_t) ne démontre pas une bonne prévision de (Y_{it}).

**Non-identification :** sans données individuelles ou hypothèses supplémentaires, la distribution de (Y_{it}) ne se déduit pas de la seule série des agrégats.

## 3. H2 — Hétérogénéité

Une décomposition de travail peut s'écrire :

[
Y_{it}=\alpha+X_{it}'\beta+Z_i'\gamma+X_{it}'B Z_i+u_i+\epsilon_{it}.
]

Les termes (u_i) et (B) ne sont estimables que si le plan, le nombre d'unités/groupes, la variation intra-groupe et la structure temporelle sont suffisants. Ils ne doivent pas être introduits automatiquement. Une différence brute entre groupes peut provenir de la composition de (X), d'une mesure non invariante ou d'un plan d'échantillonnage différent.

**Contraste pertinent :** comparer un modèle homogène à une extension d'hétérogénéité préspécifiée sur un échantillon de validation commun. Rapporter l'incertitude du contraste et la stabilité par groupe, sans transformer un sous-groupe exploratoire en résultat confirmatoire.

**Limite :** l'hétérogénéité prédictive n'est pas nécessairement une hétérogénéité causale des effets.

## 4. H3 — Dépendance historique et culturelle

Une forme réduite candidate est :

[
Y_{it}=f(X_{it},Z_i,C_{it},Y_{i,t-1})+\epsilon_{it}.
]

Cette équation ne sépare pas à elle seule transmission culturelle, persistance institutionnelle, sélection résidentielle, environnement commun et causalité inverse. Pour interpréter un coefficient de (C_{it}), il faut une variation et un plan d'identification défendables, une chronologie documentée et une mesure comparable entre lieux et périodes.

**Condition de temporalité :** (C_{it}) doit être mesuré avant (Y_{it}) lorsque l'interprétation suppose une antériorité. Une variable culturelle transversale mesurée au même moment ne suffit pas à établir une transmission.

**Non-identification âge-période-cohorte :** l'identité âge = période − cohorte implique une dépendance linéaire exacte ; les trois effets ne sont pas séparément identifiés sans restrictions supplémentaires, qui doivent être explicites et soumises à sensibilité.

## 5. H4 — Adaptation et changement

On peut représenter la dérive par des paramètres dépendant du temps :

[
Y_{it}=f(X_{it};\theta_t)+\epsilon_{it}.
]

Une rupture à une date (\tau) peut être décrite par (\theta_t=\theta_0) pour (t<\tau) et (\theta_t=\theta_1) pour (t\geq\tau). La détection statistique de (\tau) ne prouve pas que l'événement historique associé a causé le changement.

La date de rupture doit être fixée indépendamment des résultats ou sa sélection doit être intégrée à l'incertitude. Il faut distinguer rupture de mécanisme, changement de composition, changement de mesure, révision statistique et simple fluctuation.

**Test minimal :** comparer un modèle stable à une alternative de dérive/rupture sur un protocole temporel commun, avec diagnostics de calibration et validation post-rupture lorsque la longueur de série le permet.

## 6. H5 — Événements rares et influence

Pour un événement (e), définir une trajectoire agrégée observée (T_t) et un contraste d'influence :

[
\Delta_e=T_{t+h}^{\mathrm{obs}}-T_{t+h}^{(-e)},
]

où (T^{(-e)}) est une trajectoire contrefactuelle construite selon une procédure explicite. Ce contraste n'est pas directement observable : il dépend du modèle contrefactuel et de ses hypothèses. Le simple retrait d'une observation extrême mesure une sensibilité statistique, pas nécessairement une influence sociale réelle.

Il faut séparer :
- rareté statistique (probabilité ou fréquence faible) ;
- atypie conditionnelle (écart à une distribution de référence) ;
- influence (changement de résultat attribuable à l'acteur/événement sous un contrefactuel défendable) ;
- propagation (transmission dans un réseau ou une séquence).

Les seuils, fenêtres, métriques d'influence et règles de traitement des extrêmes sont préspécifiés. Les queues lourdes, dépendances et événements multiples rendent les approximations gaussiennes et les tests asymptotiques fragiles.

## 7. H6 — Réflexivité des prévisions diffusées

Soit (F_t) une prévision archivée avant diffusion, (D_i\in\{0,1\}) une exposition définie, (R_i(d)) le comportement potentiel sous exposition (d), et (Y_i(d)) le résultat potentiel. L'effet de l'exposition sur le comportement peut être défini comme :

[
\tau_R=\mathbb E[R_i(1)-R_i(0)],
\qquad
\tau_Y=\mathbb E[Y_i(1)-Y_i(0)].
]

Ces estimands ne sont identifiés par une comparaison brute exposés/non exposés que sous des hypothèses fortes (assignation échangeable, positivité, cohérence, absence d'interférence ou modélisation de celle-ci, mesure correcte de l'exposition). Si l'information circule entre individus, l'hypothèse d'absence d'interférence est souvent peu plausible.

La réflexivité ne se réduit pas à l'erreur (Y_{t+h}-F_t). Une prévision peut être exacte malgré une réaction qui compense un choc, ou devenir inexacte pour des raisons sans rapport avec sa diffusion. Il faut mesurer la prévision scellée, sa version diffusée, le canal, l'exposition et la compréhension, les comportements intermédiaires et le résultat.

**Dispositif privilégié :** expérimentation éthique ou variation quasi expérimentale crédible, avec protocole d'exposition et contamination documentés. Le résultat doit être comparé à un groupe/état contrefactuel pertinent.

## 8. Dépendances entre hypothèses et architecture de modèle

Les six hypothèses ne justifient pas un modèle unique contenant mécaniquement six blocs. Une architecture prudente est modulaire :

- module agrégé H1 ;
- module d'hétérogénéité H2 ;
- module historique/contextuel H3 ;
- module de dérive et de rupture H4 ;
- module événementiel/réseau H5 ;
- module d'exposition et de rétroaction H6.

Chaque module requiert ses propres unités, données, estimands, comparateurs et validations. Leur combinaison n'est admissible qu'après validation séparée et test de valeur ajoutée sur un protocole indépendant. Les interactions entre modules sont des hypothèses supplémentaires, non des conséquences logiques de H1–H6.

## 9. Conditions d'arrêt et falsification transversales

Un module est déclaré **non testable avec les données présentes** si l'unité, la temporalité, la mesure, l'exposition, les poids ou le contrefactuel requis ne sont pas disponibles. Il est **non soutenu dans le domaine étudié** si le contraste préspécifié est absent ou instable avec une précision suffisante. Il est **inconclusif** si l'incertitude ne permet pas de distinguer les valeurs scientifiquement pertinentes.

Ne pas assimiler :
- absence de significativité à preuve d'absence ;
- association à causalité ;
- prédiction à explication ;
- changement statistique à mécanisme historique ;
- observation extrême à influence ;
- diffusion potentielle à exposition effective ;
- simulation à preuve empirique.

## 10. Références de cadrage

- Manski, C. F. (1993). Identification of Endogenous Social Effects: The Reflection Problem. *Review of Economic Studies*, 60(3), 531–542. https://doi.org/10.2307/2298123
- Moulton, B. R. (1990). An Illustration of a Pitfall in Estimating the Effects of Aggregate Variables on Micro Units. *Review of Economics and Statistics*, 72(2), 334–338. https://doi.org/10.2307/2109724
- Hernán, M. A., & Robins, J. M. (2020). *Causal Inference: What If*. Chapman & Hall/CRC. https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/
- Diebold, F. X., & Mariano, R. S. (1995). Comparing Predictive Accuracy. *Journal of Business & Economic Statistics*, 13(3), 253–263. https://doi.org/10.1080/07350015.1995.10524599

Références de cadrage connues ; la bibliographie complète et la vérification de chaque source primaire restent un lot séparé. Aucune de ces références ne démontre Psychobusiness.

## 11. Décision de statut

Cette formalisation fournit un vocabulaire mathématique commun et rend visibles les conditions de test et de non-identification. Elle ne démontre pas que les six hypothèses sont vraies, qu'elles sont exhaustives, ni que leur assemblage constitue un modèle original. Les estimateurs, simulations et analyses empiriques doivent être choisis ensuite, module par module, selon les données réellement admissibles.
