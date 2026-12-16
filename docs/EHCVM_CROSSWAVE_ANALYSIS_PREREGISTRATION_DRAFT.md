# Protocole de réplication EHCVM1 → EHCVM2 — pré-enregistrement de travail

**Statut :** brouillon méthodologique à finaliser après obtention des documents officiels et accès autorisé aux microdonnées. Aucune analyse des microdonnées n'a été effectuée. Les choix ci-dessous doivent être gelés avant examen des résultats.

## 1. Question scientifique circonscrite

Les réponses subjectives concernant la pauvreté, le niveau de vie et la position relative du ménage apportent-elles une information prédictive hors échantillon sur le bien-être matériel, au-delà des caractéristiques socio-économiques observables ?

Cette étude teste un sous-domaine précis : **perception économique subjective et bien-être matériel des ménages togolais**. Elle ne valide pas une théorie générale des traits psychologiques, des décisions d'affaires ou de la causalité comportementale.

## 2. Hypothèses préspécifiées

- **H1 — Apport prédictif incrémental :** le bloc de perceptions subjectives améliore les performances prédictives hors grappe par rapport à une référence fondée sur les caractéristiques socio-économiques.
- **H2 — Réplication temporelle :** l'apport incrémental observé sur l'EHCVM1 2018–2019 conserve un signe et un ordre de grandeur compatibles lorsqu'il est évalué sur l'EHCVM2 2021–2022.
- **H3 — Comparabilité des mesures :** les cinq items catégoriels communs présentent des distributions et des relations suffisamment comparables pour justifier le crosswalk, après examen des libellés, modalités, répondants et non-réponses.
- **H4 — Hétérogénéité :** les résultats peuvent différer selon le milieu, la région ou la vague ; ces analyses restent exploratoires tant que les paramètres du plan de sondage et les tailles de sous-échantillons ne sont pas vérifiés.

Aucune hypothèse causale n'est formulée.

## 3. Mesures subjectives

Noyau primaire candidat :
- `s20q01–s20q05` pour 2018–2019 ;
- `s20aq01–s20aq05` pour 2021–2022.

Les codes catégoriels sont convertis en libellés canoniques ; « Ne sait pas » et « Non-concerné » restent des modalités distinctes, jamais des rangs numériques. Le sens ordinal des réponses est documenté explicitement ; aucun score composite n'est créé sans justification psychométrique et test de structure.

**Exclusion primaire :** `s20q06/s20aq06`, montant minimal mensuel pour une vie décente. Les plages documentaires divergent fortement ; ce montant ne sera analysé qu'en secondaire après vérification des unités, des prix, des déflateurs, des valeurs extrêmes et de la comparabilité de formulation.

Les items spécifiques à une seule édition sont exclus du crosswalk primaire.

## 4. Résultats matériels

### Résultat primaire candidat

- `pcexp`, consommation par personne, après vérification de sa définition exacte, des unités, des déflateurs et de la comparabilité entre éditions.
- Transformation primaire candidate : logarithme naturel pour les observations strictement positives ; les valeurs nulles/négatives et manquantes sont comptées et traitées selon une règle définie avant estimation.

### Résultats secondaires

- statut de pauvreté monétaire dérivé de `pcexp` et `zref`, uniquement après vérification que le seuil et l'agrégat sont comparables ;
- `dtot` et indicateurs de sécurité alimentaire, épargne/crédit, emploi ou chocs, sous réserve de définitions harmonisées et d'une justification substantielle.

Les variables utilisées pour construire un résultat ne doivent pas être réintroduites comme prédicteurs. Le statut pauvre/non-pauvre ne sera pas utilisé comme outcome si le modèle contient déjà une variable qui le détermine mécaniquement.

## 5. Modèles comparés

1. **M0 — Référence naïve :** moyenne d'apprentissage, pondérée si le poids approprié est confirmé.
2. **M1 — Référence socio-économique :** modèle ridge sur les variables matérielles préspécifiées (composition du ménage, éducation, emploi, actifs, accès aux services, région/milieu).
3. **M2 — Référence augmentée :** même modèle et mêmes variables, avec ajout du noyau de perceptions subjectives.
4. **M3 — Sensibilité parcimonieuse :** lasso ou elastic net, avec hyperparamètres réglés uniquement dans les plis d'apprentissage.

Le group lasso multi-sorties PPM ne sera pas imposé à cette question à outcome unique. Il ne sera testé que si plusieurs résultats distincts et non mécaniquement dérivés sont préspécifiés et si le partage de support entre résultats est scientifiquement défendable.

## 6. Schémas de validation

### Validation interne par grappe

- groupes d'apprentissage et de test constitués par `grappe`, jamais par ligne ménage aléatoire ;
- aucun PSU ne peut apparaître simultanément dans l'apprentissage et le test ;
- réglage des hyperparamètres dans des plis groupés internes ;
- répétition avec graines préspécifiées pour évaluer la variabilité du protocole, sans traiter les graines comme des observations indépendantes.

### Réplication temporelle EHCVM1 → EHCVM2

Deux estimands doivent être distingués :

1. **Transfert temporel global :** apprentissage EHCVM1 et test EHCVM2 sur l'ensemble des grappes ; cela mesure le transfert de période, mais peut inclure des grappes et ménages revisités.
2. **Transfert temporel hors grappes :** partition des grappes communes en ensembles train/test ; apprentissage sur EHCVM1 des grappes d'apprentissage et test sur EHCVM2 des grappes tenues à l'écart. Cela réduit la fuite de contexte PSU et combine transfert temporel et géographique.

Le second estimand sera le test principal si la correspondance des grappes et la couverture le permettent. Le premier sera présenté comme analyse secondaire de transfert temporel, non comme échantillon indépendant.

### Panel et vagues

- vérifier les clés `grappe`, `menage`, `vague` et `panel` ;
- documenter les ménages réinterrogés, remplacés, perdus de vue et les changements de répondant ;
- contrôler les vagues/saisons et ne pas confondre différences saisonnières avec évolution économique ;
- aucune analyse longitudinale au niveau ménage sans appariement vérifié et audit de l'attrition.

## 7. Métriques

Résultat continu :
- RMSE pondérée et MAE pondérée ;
- (R^2) hors échantillon, accompagné de la référence et de la distribution du résultat ;
- amélioration incrémentale (Delta RMSE), (Delta MAE) et variation relative par rapport à M1.

Résultat binaire secondaire :
- Brier score et log-loss ;
- calibration, intercept et pente de calibration ;
- AUC uniquement comme métrique secondaire, jamais seule.

Les métriques pondérées seront rapportées avec les définitions exactes des poids. Les métriques non pondérées pourront être ajoutées en sensibilité, clairement étiquetées.

## 8. Sondage, pondérations et incertitude

- vérifier le niveau d'observation et la définition des champs `poids` et `hhweight` pour chaque fichier et édition ;
- ne jamais substituer un poids au niveau grappe à un poids au niveau ménage ;
- obtenir la variable de strate ménage officielle, la documentation de variance et les éventuels poids de réplication ;
- tant que ces éléments ne sont pas vérifiés, aucune erreur-type, intervalle de confiance ou valeur p design-based ne sera publiée ;
- un bootstrap par grappe, s'il est utilisé pour la variabilité prédictive, sera explicitement qualifié d'analyse de sensibilité et non de remplacement automatique de l'inférence de sondage.

## 9. Données manquantes, non-réponse et fuite

- rapporter les taux de réponse par item et édition ;
- ne pas coder « Ne sait pas » ou « Non-concerné » comme une catégorie ordinale ;
- imputation, normalisation, sélection de variables et réglage des hyperparamètres ajustés uniquement sur les données d'apprentissage ;
- documenter les ménages non appariés et les valeurs extrêmes ;
- ne jamais utiliser les outcomes, leurs composantes ou leurs transformations comme prédicteurs ;
- préserver les résultats négatifs et les cas où M2 n'améliore pas M1.

## 10. Règles de conclusion

- H1 soutenue uniquement si M2 améliore M1 sur les métriques principales hors grappes, sans dégradation majeure de calibration et sans dépendre d'une seule graine.
- H2 soutenue uniquement si l'apport incrémental conserve un signe et une ampleur raisonnablement compatibles sur l'EHCVM2 ; toute dérive de distribution doit être rapportée.
- H3 non soutenue si les modalités, répondants ou non-réponses diffèrent de façon empêchant une harmonisation défendable.
- Aucun résultat ne sera interprété comme effet causal.
- Même si H1–H3 sont soutenues, la conclusion restera limitée à la prédiction de bien-être matériel à partir des perceptions subjectives dans le programme EHCVM Togo.

## 11. Conditions préalables non satisfaites

- accès autorisé aux deux éditions et acceptation des accords par l'utilisateur habilité ;
- authentification institutionnelle du document de plan de sondage et confirmation des 11 strates ;
- identification du champ opérationnel de strate ménage et des informations de variance ;
- vérification des définitions de `pcexp`, `dtot`, `zref`, des déflateurs et des poids ;
- confirmation des identifiants panel, de l'appariement ménage et des règles de remplacement ;
- audit des différences de valeurs extrêmes sur `s20q06/s20aq06`.

**Aucun résultat empirique n'est disponible à ce stade.**
