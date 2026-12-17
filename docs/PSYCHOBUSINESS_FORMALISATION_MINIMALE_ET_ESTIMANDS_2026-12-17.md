# Psychobusiness — formalisation minimale, estimands et stratégie de test

**Version :** 0.1 — 17 décembre 2026  
**Statut :** formalisation de travail. Les équations organisent des hypothèses ; elles ne constituent ni une théorie validée ni des résultats empiriques.

## 1. Pourquoi formaliser

Le programme doit pouvoir transformer une intuition en propositions qui sont :
- définies sans ambiguïté ;
- traduisibles en variables observables ;
- comparables à des explications concurrentes ;
- réfutables par des observations ;
- limitées à une population, un contexte et un horizon explicites.

Il n'existe pas une équation universelle de « la psychologie de l'économie ». Les mécanismes et paramètres peuvent varier selon le comportement, le niveau d'analyse, le contexte institutionnel et la période.

## 2. Architecture fonctionnelle

Pour une unité d'analyse *i* et une période *t*, on distingue :

- **Cᵢₜ** : contexte et contraintes objectives (ressources, prix, emploi, accès, institutions, chocs) ;
- **Iᵢₜ** : information disponible et exposition ;
- **Pᵢₜ** : perceptions et interprétations subjectives ;
- **Eᵢₜ** : attentes concernant des états futurs ;
- **Sᵢₜ** : facteurs sociaux et institutionnels (normes, confiance, réseaux, réputation) ;
- **Dᵢₜ** : décision ou intention déclarée ;
- **Aᵢₜ₊₁** : action effectivement réalisée ;
- **Yᵢₜ₊ₕ** : résultat économique observé à un horizon *h*.

Schéma conceptuel :

C, I, S → P, E → D → A → Y

Des effets directs de C et S sur D, A et Y sont plausibles. Des rétroactions de Y vers P, E et S peuvent exister, mais ne peuvent être estimées correctement qu'avec des observations temporelles adaptées. Ce schéma est un répertoire de mécanismes possibles, pas une affirmation que toutes les flèches existent.

## 3. Trois questions scientifiques à ne pas confondre

### Q1 — Association conditionnelle

Pour un résultat observé Y, on peut estimer une relation conditionnelle :

E(Yᵢ | Xᵢ, Zᵢ) = m(Xᵢ, Zᵢ; θ)

où X représente le mécanisme étudié et Z les variables de contexte ou de contrôle. Une association conditionnelle ne suffit pas à établir que X cause Y.

### Q2 — Valeur explicative incrémentale

Comparer un modèle de référence R et un modèle augmenté PBM :

M₀ : Y ~ Z  
M₁ : Y ~ Z + X

La question est de savoir si l'ajout préspécifié de X améliore l'explication selon une métrique adaptée, avec le même échantillon analytique, la même définition du résultat, les mêmes contrôles admissibles et les mêmes règles de traitement des données manquantes.

Pour un modèle emboîté, un test de rapport de vraisemblance peut être pertinent sous ses conditions ; AIC/BIC et tailles d'effet complètent l'analyse. Un gain de fit en échantillon ne démontre pas une capacité prédictive future.

### Q3 — Valeur prédictive prospective

Pour prévoir Y à t+h, seuls les prédicteurs disponibles à la date t sont admissibles :

Ŷᵢ,ₜ₊ₕ = f(Zᵢ,≤ₜ, Xᵢ,≤ₜ)

Le test exige une séparation chronologique, une période de test intacte, une calibration évaluée et des benchmarks. Une variable mesurée après le résultat ou issue de sa réalisation crée une fuite d'information. Les données transversales ne satisfont pas ce protocole.

## 4. Forme statistique selon la nature du résultat

Le modèle dépend de l'échelle de Y et du plan d'étude.

- Résultat continu : régression linéaire ou modèle adapté à la distribution et à l'hétéroscédasticité.
- Résultat binaire : logit/probit, avec probabilités prédites et calibration.
- Résultat ordinal : logit/probit ordinal ; vérifier l'hypothèse des odds proportionnelles et prévoir une alternative si elle échoue.
- Comptage : Poisson ou binomiale négative selon dispersion et structure.
- Durée jusqu'à événement : analyse de survie avec hypothèses explicites.
- Données répétées : modèles tenant compte de la dépendance intra-unité et du temps.

Les erreurs-types, poids et estimations de variance doivent respecter le plan d'échantillonnage lorsqu'il est complexe. Le choix du modèle ne doit pas être dicté par le seul résultat le plus favorable.

## 5. Traduction prudente pour le pilote Afrobarometer Togo R10

Le pilote Togo R10 est transversal. Il peut évaluer des associations entre conditions socio-économiques, expérience de privation, perceptions, confiance et attentes déclarées. Il ne peut pas établir que les attentes de 2024 prédisent la situation économique réalisée en 2025, ni que la confiance cause une décision économique.

Pour Q6 (« attente concernant l'économie nationale dans les 12 prochains mois »), le résultat est une **attente subjective ordinale**, non la croissance future observée. Une spécification exploratoire peut être :

Q6ᵢ* = β₀ + Zᵢ'γ + Xᵢ'β + εᵢ

où Q6 observé est obtenu en appliquant des seuils ordonnés à Q6*. Le modèle de base Z doit être défini avant estimation. X peut être testé par blocs préspécifiés, par exemple :
- évaluations économiques actuelles/rétrospectives (Q4A, Q5A) ;
- privation vécue (LivedPoverty, reproduit ou contrôlé par l'indicateur officiel) ;
- perceptions de performance gouvernementale (Q47A–E), séparément et à titre exploratoire ;
- confiance institutionnelle (Q37A–F), séparément et à titre exploratoire.

Les items Q37 et Q47 ne doivent pas être agrégés sans justification et évaluation d'un modèle de mesure. La pauvreté vécue n'est pas un revenu monétaire. Le résultat Q6 est national dans son libellé : ne pas le réinterpréter comme une prévision du revenu individuel.

### Contrastes à rapporter
- distribution des réponses et non-réponses ;
- probabilités prédites par catégorie et effets marginaux ;
- coefficients et incertitudes ;
- comparaison des modèles sur échantillons identiques ;
- sensibilité aux contrôles, à la pondération et au traitement des données manquantes ;
- diagnostics de spécification et de proportionalité.

Le plan d'échantillonnage (PSU, strates et poids) doit être confirmé par la documentation officielle et les variables du fichier avant toute inférence tenant compte du plan.

## 6. Programme de preuve sur trois horizons

### Court terme — audit et associations (Togo R10)
Objectif : démontrer la qualité de la chaîne de mesure et tester des associations préspécifiées. Sortie possible : résultats descriptifs et associatifs, y compris nuls. Aucune revendication causale ou prospective.

### Moyen terme — validation externe et comparaison
Reproduire les analyses sur une autre enquête/population et tester la stabilité des mesures. Les variables comparées doivent réellement représenter des concepts comparables ; l'harmonisation ne doit pas être supposée. Tester l'invariance ou documenter les limites de comparabilité.

### Long terme — transitions, causalité et prévision
Constituer ou identifier des panels, données répétées, séries temporelles ou cohortes prospectives. Définir des résultats comportementaux/économiques réalisés, des dates d'observation, des horizons et des benchmarks. Pour les effets causaux, établir une stratégie d'identification propre à chaque mécanisme.

## 7. Conditions d'abandon ou de révision

Une proposition doit être révisée ou abandonnée si :
1. ses indicateurs ne représentent pas le construit annoncé ;
2. le résultat n'est pas mesuré indépendamment du prédicteur ;
3. l'association disparaît dans des spécifications raisonnables préspécifiées ;
4. le gain incrémental face au benchmark est nul ou négligeable ;
5. les performances hors échantillon ne s'améliorent pas ou se dégradent ;
6. les résultats ne se répliquent pas dans des contextes annoncés comme comparables ;
7. les coûts de collecte et les erreurs rendent l'usage décisionnel non pertinent.

Un résultat négatif est une information scientifique et doit rester dans le registre, pas être supprimé du récit.

## 8. Décision de vocabulaire

Tant que les tests n'ont pas été réalisés, employer :
- « cadre conceptuel proposé » ;
- « hypothèse PBM » ;
- « modèle candidat » ;
- « analyse exploratoire » ;
- « association estimée ».

Réserver « validé », « prédictif », « causal », « loi » et « théorie confirmée » aux cas où les preuves et protocoles correspondants existent et sont documentés.
