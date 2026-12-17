# Psychobusiness — protocole prioritaire de validation empirique
**Version :** 1.0  
**Date :** 17 décembre 2026  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Branche :** `research/empirical-proof-program-2026-12-17`  
**Statut :** protocole de recherche à exécuter ; ce document ne constitue pas un résultat empirique.

## 1. Décision scientifique

La priorité passe de l'enrichissement des simulations à l'évaluation empirique des mesures, des construits et de la valeur ajoutée de Psychobusiness. Les simulations restent utiles pour tester les propriétés des estimateurs et du logiciel, mais elles ne prouvent ni la validité des variables, ni l'existence d'un construit psychologique, ni la supériorité prédictive sur des données réelles.

La question générale est formulée de manière réfutable :

> Dans quelles conditions des informations psychologiques, perceptuelles et sociales mesurées de façon défendable améliorent-elles la description ou la prévision de comportements et d'anticipations économiques, au-delà des références économiques, démographiques et temporelles pertinentes ?

Il faut traiter séparément quatre objets : (i) qualité des indicateurs observés ; (ii) validité des construits ; (iii) associations explicatives conditionnelles ; (iv) performance prédictive hors échantillon. Aucun de ces objets ne prouve automatiquement les autres. La causalité constitue une question distincte, qui exige un dessin d'identification approprié.

## 2. État des preuves à préserver

### 2.1 CES — résultats réels déjà disponibles

Les travaux CES ont produit des analyses empiriques réelles, et non de simples simulations. Ils ne valident toutefois pas une théorie générale de Psychobusiness.

- Le benchmark confirmatoire français WPIV doit rester gelé et séparé des extensions exploratoires. Dans l'analyse confirmatoire documentée, H1 (incertitude individuelle) et H2 (désaccord agrégé) ne sont pas soutenues au seuil de 5 %.
- Les extensions internationales sont exploratoires. Les associations négatives de l'incertitude individuelle avec certaines anticipations sont observées dans des cohortes internationales, mais les résultats du désaccord agrégé restent non concluants et les différences temporelles ne se généralisent pas uniformément.
- L'ACM Background fournit des profils descriptifs reproductibles, pas des facteurs psychologiques validés.
- La cohérence des quatre items de connaissances objectives est faible (KR-20 = 0,462) : ne pas les traiter comme une échelle unidimensionnelle validée.
- Le facteur réflexif unique de confiance institutionnelle a échoué aux critères d'ajustement CFA ordinale. Les cinq items restent séparés.
- Deux ponts CCA inter-blocs ont été observés et transportés dans plusieurs vagues/pays. Ils demeurent des associations statistiques conditionnelles, non des facteurs latents universels et non des mécanismes causaux.
- Les validations externes NY Fed SCE sont partielles et conceptuelles ; elles ne constituent pas une réplication exacte de tous les construits ou du second pont.

Ces résultats négatifs et partiels sont des résultats centraux à conserver dans les manuscrits, le logiciel et le livre. Une nouvelle analyse ne doit pas les effacer rétroactivement.

### 2.2 Togo — statut du pilote

Afrobarometer Round 10 Togo est une coupe transversale pour le pilote présent. Elle peut soutenir des analyses de distributions, de structures descriptives et d'associations contemporaines si les variables et leurs modalités sont correctement documentées. Elle ne peut pas, à elle seule, établir une dynamique individuelle, une transition temporelle, une causalité ou une prévision longitudinale.

L'inférence tenant compte du plan complexe reste bloquée tant que les identifiants PSU, les strates, les poids pertinents et les informations de variance ne sont pas authentifiés dans la documentation officielle. Ne jamais reconstruire ces éléments à partir de RESPNo, d'une localisation approximative ou d'une variable proxy. En attendant, toute analyse doit être étiquetée descriptive/exploratoire et ses limites d'échantillonnage explicitement rapportées.

Les vagues EHCVM, les enquêtes répétées et les séries macroéconomiques doivent être classées selon leur véritable structure : coupe transversale, répétition transversale, panel répondant ou série temporelle agrégée. Une succession de vagues n'est pas automatiquement un panel.

## 3. Programme de validation des mesures

Pour chaque indicateur et chaque construit candidat, créer une fiche de mesure avec les champs suivants :

| Champ | Exigence |
|---|---|
| Définition conceptuelle | Définition issue de la littérature et frontière avec les concepts voisins |
| Unité et niveau | Individu, ménage, groupe, pays, vague ou période |
| Instrument | Source, item exact, formulation, langue, modalités et univers |
| Règle de codage | Recodage documenté, valeurs spéciales, non-réponses et sens de l'échelle |
| Provenance | Producteur, version, date, licence, fichier, empreinte et dictionnaire |
| Qualité | Couverture, taux de réponse, distributions, plancher/plafond, valeurs manquantes |
| Validité | Contenu, convergente, discriminante, critérielle et invariance si pertinente |
| Fiabilité | Estimateur adapté au type d'items et à la structure des données |
| Limites | Biais possibles, hypothèses non vérifiées et populations non couvertes |
| Statut | Observé, proxy, exploratoire, construit validé dans un périmètre donné, ou rejeté |

### 3.1 Ordre des contrôles

1. **Validité de contenu :** vérifier que les items couvrent le domaine conceptuel sans confondre perception, attitude, préférence, connaissance et comportement.
2. **Validité de processus de réponse :** vérifier la compréhension des libellés, les traductions, les catégories et les effets de formulation lorsque des informations sont disponibles.
3. **Qualité des données :** documenter les filtres, non-réponses, valeurs extrêmes, distributions, effets de plancher/plafond et attrition.
4. **Fiabilité :** utiliser un estimateur adapté au type de mesure. Pour des items dichotomiques, KR-20/oméga catégoriel selon le modèle ; pour des items ordinaux, oméga ordinal ou modèles IRT/CFA appropriés. L'alpha seul n'est jamais une preuve de validité.
5. **Structure interne :** comparer les modèles théoriquement justifiés, contrôler l'identification, les résidus, les seuils, les charges et l'ajustement global/local.
6. **Validité externe :** tester des relations préspécifiées avec des critères distincts et théoriquement pertinents, en évitant les critères qui répètent simplement les items du construit.
7. **Invariance et DIF :** avant de comparer des scores latents entre pays, langues, groupes ou périodes, examiner l'invariance configural, métrique et scalaire/seuils selon le modèle, ainsi que le fonctionnement différentiel des items. Si les critères échouent, ne pas comparer les moyennes latentes ; conserver les items séparés ou restreindre explicitement le périmètre.
8. **Stabilité :** distinguer stabilité de paramètres, stabilité des profils, test-retest et stabilité longitudinale. Ces notions ne sont pas interchangeables.

### 3.2 Règles de décision

- Un item isolé est un indicateur observé, pas une échelle.
- Une forte corrélation entre items peut refléter une redondance, un effet de méthode ou un facteur commun ; elle ne suffit pas à établir la validité.
- Une ACP/ACM est descriptive ; ses axes ne deviennent pas automatiquement des construits latents.
- Une CCA/MFA stable décrit une relation entre blocs ; elle ne démontre pas une dimension psychologique commune.
- Si la fiabilité ou l'invariance est insuffisante, ne pas agréger les items en score.
- Les seuils numériques doivent être justifiés avant analyse par le modèle, la littérature et les conséquences de décision ; éviter les seuils universels appliqués mécaniquement.

## 4. Comparaison aux modèles économiques de référence

Chaque étude doit définir une cible et un estimand avant d'estimer les modèles. Les comparaisons doivent utiliser exactement le même échantillon admissible, les mêmes origines temporelles, le même horizon, les mêmes règles de pondération et les mêmes informations disponibles à la date de prévision.

### 4.1 Hiérarchie minimale des modèles

| Niveau | Modèle | Rôle |
|---|---|---|
| B0 | Référence naïve pertinente (moyenne, dernière valeur, saisonnier ou fréquence de base) | Vérifier que toute méthode bat une règle simple |
| B1 | Référence économique standard (variables macro, prix, emploi, revenu, taux, contrôles usuels disponibles) | Benchmark économique |
| B2 | Référence socio-démographique et institutionnelle | Isoler la contribution des caractéristiques de population/contexte |
| P1 | Variables Psychobusiness observées, seules ou par blocs préspécifiés | Tester leur signal propre |
| P2 | B1 + blocs Psychobusiness | Mesurer la valeur ajoutée au-delà du benchmark |
| P3 | Modèle intégré/interactionnel ou régularisé | Tester une complexité supplémentaire, sans présumer de sa supériorité |

La comparaison B1 contre P2 est prioritaire. B0 et B1 doivent être conservés même si un modèle Psychobusiness est plus performant. Les modèles latents ou composites ne sont autorisés qu'après validation de mesure et ne doivent pas être utilisés pour contourner l'échec des mesures.

### 4.2 Évaluation explicative

Rapporter les estimands, coefficients, intervalles de confiance, erreurs-types adaptées au plan, taille d'effet, R² pertinent, gain incrémental, diagnostics de colinéarité, support des variables et sensibilité aux observations influentes. Utiliser des tests d'ajout de blocs uniquement si les modèles sont comparables et les hypothèses du test explicitées.

Une association conditionnelle ne démontre pas un mécanisme. Les effets fixes éliminent certaines sources de variation mais ne règlent pas automatiquement la confusion par variables omises, la causalité inverse ou les erreurs de mesure.

### 4.3 Évaluation prédictive

- Validation temporelle pour les prévisions futures ; validation groupée par répondant ou ménage lorsque des observations répétées existent.
- Toute imputation, sélection de variables, standardisation, réduction dimensionnelle et optimisation doit être apprise uniquement sur le pli d'entraînement.
- Séparer les performances sur répondants récurrents et nouveaux entrants si le contexte d'usage le justifie.
- Rapporter MAE, RMSE et métriques propres à la cible ; pour les probabilités, calibration, score de Brier ou score logarithmique lorsque le support le permet.
- Rapporter les intervalles d'incertitude, la stabilité par sous-groupe, le transfert entre périodes/pays et les cas où la performance se dégrade.
- Rapporter le gain absolu et relatif face à B0/B1, pas seulement le score du modèle final.
- Ne jamais utiliser une coupe transversale pour revendiquer une prévision temporelle d'un individu.
- Un gain prédictif ne prouve ni causalité ni validité psychométrique.

## 5. Études empiriques prioritaires

### E1 — Audit et validation des mesures CES

**But :** reprendre les blocs candidats déjà analysés et produire un registre unique des indicateurs, des construits et de leurs statuts.  
**Population/unité :** répondant-vague, selon le module et l'univers de chaque item.  
**Livrables :** dictionnaire de mesure versionné, matrice de disponibilité par pays/vague, audit des valeurs spéciales et données manquantes, tableau de décisions par construit.  
**Critère d'arrêt :** toute variable dont le libellé, le codage, l'univers ou la comparabilité n'est pas vérifié reste exclue des scores et des affirmations confirmatoires.

### E2 — Réplication temporelle et transportabilité des deux ponts CCA

**But :** réévaluer les deux relations inter-blocs retenues comme hypothèses statistiques provisoires, sans les transformer en construits.  
**Protocole :** figer les blocs et les cibles avant estimation ; comparer aux modèles pays seuls et aux références démographiques ; conserver des plis temporels et leave-one-country-out ; rapporter les corrélations hors échantillon, intervalles bootstrap, congruence des sous-espaces et résultats par pays.  
**Critère d'arrêt :** si les relations dépendent d'une vague, d'un pays, d'une grille de pénalisation ou d'un choix de catégories, les qualifier de contextuelles et réduire leur portée.

### E3 — Afrobarometer Togo Round 10 : pilote transversal

**But :** tester si un petit nombre de perceptions/attitudes économiques observées au Togo présente une association reproductible avec des indicateurs économiques observés dans la même enquête.  
**Précondition :** crosswalk questionnaire-codebook-fichier vérifié variable par variable ; modalités et non-réponses officielles ; documentation des poids et du plan.  
**Analyse admissible avant résolution du plan :** distributions, taux de non-réponse, tableaux descriptifs et associations exploratoires clairement non design-based, avec analyses de sensibilité et réserves sur la représentativité.  
**Analyse après authentification du plan :** estimations tenant compte des poids, strates, PSU et variance selon les recommandations du producteur.  
**Interdictions :** pas de panel, pas de causalité, pas de prévision temporelle, pas de PSU reconstruite, pas d'indice de pauvreté vécue recalculé sans reproduction de la définition officielle.  
**Livrable :** rapport de faisabilité et de mesure avant tout modèle intégré.

### E4 — Réplication externe sur données indépendantes

**But :** vérifier si les associations retenues se reproduisent dans une source indépendante et si les mesures sont suffisamment proches pour soutenir une réplication conceptuelle ou exacte.  
**Règle :** classer chaque comparaison comme réplication exacte, réplication conceptuelle ou simple convergence indirecte. Documenter différences de population, item, échelle, période, mode d'enquête et résultat.  
**Critère d'arrêt :** si les items ne sont pas équivalents, ne pas présenter la comparaison comme une validation exacte.

### E5 — Prévision économique avec et sans Psychobusiness

**But :** mesurer la valeur prédictive incrémentale de blocs psychologiques/sociaux face aux références économiques.  
**Précondition :** source ayant une vraie structure temporelle et des prédicteurs disponibles avant l'issue.  
**Protocole :** origines/horizons préspécifiés, benchmark naïf, modèle macro-économique, modèle augmenté, holdout temporel final, calibration et intervalles.  
**Critère d'arrêt :** aucune revendication prédictive si les dates d'information, les origines ou les horizons ne peuvent être reconstruits sans fuite.

## 6. Réplication et niveaux de preuve

Chaque résultat reçoit une étiquette :

- **T0 — Théorique :** définition, proposition ou mécanisme argumenté.
- **T1 — Mathématique :** résultat démontré sous hypothèses explicites.
- **S — Simulation :** comportement vérifié sous mécanisme générateur connu.
- **E1 — Exploratoire empirique :** résultat réel, mais choix ou validation encore exploratoires.
- **E2 — Empirique préspécifié :** protocole, critères et comparaison documentés avant l'analyse confirmatoire.
- **R — Réplication :** reproduction dans une source, période ou population indépendante.
- **C — Confirmatoire :** hypothèse et plan d'analyse gelés, données admissibles, estimation conforme et résultats complets.

La réussite logicielle ne fait progresser que le statut logiciel. La réplication d'un même pipeline sur les mêmes données est une preuve de reproductibilité computationnelle, pas une réplication indépendante. Une réplication conceptuelle doit être nommée comme telle.

## 7. Exigences pour le logiciel Psychobusiness

Le logiciel doit matérialiser ces garde-fous plutôt que simplement produire des scores et des graphiques.

### Modules fonctionnels requis

1. **Registre des sources :** producteur, version, licence, période, unité, fréquence, pays, dictionnaire, empreinte et restrictions.
2. **Contrat de données :** schéma, valeurs autorisées, univers, poids, identifiants, clés de jointure, doublons et règles de non-réponse.
3. **Registre de mesure :** définition des construits, items, codages, fiabilité, validité, invariance, limites et statut.
4. **Plan d'analyse :** hypothèses, cible, unité, estimand, prédicteurs, comparateurs, pondération, validation, métriques et critères d'arrêt.
5. **Moteur de comparaison :** modèles B0/B1/B2/P1/P2/P3 sur échantillon et information identiques.
6. **Validation :** séparation temporelle/groupe, imbrication des transformations, détection de fuite, calibration, incertitude et stabilité.
7. **Rapport de preuve :** résultats agrégés, provenance, exclusions, versions, graines, empreintes, limites et étiquette de preuve.
8. **Journal d'audit :** conserver les échecs, décisions, modifications de spécification et résultats négatifs.

### Règles d'interface

- Afficher clairement « exploratoire », « non validé » ou « insuffisant » lorsque cela s'applique.
- Bloquer la génération d'un score composite si les critères de mesure ne sont pas satisfaits.
- Bloquer une comparaison de moyennes latentes si l'invariance requise n'est pas démontrée.
- Bloquer une prévision temporelle si la structure temporelle ou la disponibilité ex ante n'est pas établie.
- Ne jamais convertir automatiquement une association en effet causal.
- Exporter les rapports agrégés et les manifestes ; protéger les microdonnées et identifiants.

## 8. Conséquences éditoriales pour le livre

Le livre doit présenter Psychobusiness comme un cadre de recherche en construction, et non comme une science déjà établie. Chaque chapitre doit séparer :
- les concepts proposés ;
- les résultats mathématiques démontrés ;
- les simulations ;
- les résultats empiriques réels ;
- les résultats répliqués indépendamment ;
- les hypothèses non validées et les limites.

Les résultats CES non concluants, le KR-20 faible, l'échec de la CFA unidimensionnelle et la validation externe partielle doivent être visibles dans le récit scientifique. Les applications logicielles doivent refléter le même statut de preuve que les manuscrits.

## 9. Portes de décision et ordre d'exécution

| Porte | Critère | Décision si échec |
|---|---|---|
| G1 — Mesure | Instrument, codage, univers et provenance vérifiés | Exclure ou garder l'item séparé |
| G2 — Construit | Fiabilité, structure, validité externe et invariance adaptées | Ne pas créer de score latent |
| G3 — Association | Comparateur, estimand, support et incertitude documentés | Réduire la portée de l'affirmation |
| G4 — Prédiction | Gain hors échantillon face à B0/B1, sans fuite | Ne pas revendiquer de gain prédictif |
| G5 — Réplication | Résultat reproduit sur données indépendantes | Rester au statut empirique initial |
| G6 — Causalité | Stratégie d'identification crédible et tests de falsification | Ne pas employer de langage causal |

**Ordre opérationnel immédiat :**
1. Achever le registre des sources et le crosswalk questionnaire-codebook-fichier pour le pilote Togo.
2. Consolider le registre de mesure CES et les décisions déjà acquises, sans rouvrir les analyses confirmatoires gelées.
3. Préspécifier les réplications des deux ponts CCA et les benchmarks économiques.
4. Auditer la disponibilité de données temporelles réelles pour E5 avant de coder une prévision.
5. Traduire les portes G1–G6 en contrats, statuts et tests du logiciel.
6. Synchroniser le manuscrit et le livre uniquement après archivage des preuves et limites correspondantes.

## 10. Gouvernance et sécurité

- Ne pas pousser directement sur `main`.
- Ne pas fusionner automatiquement de pull request.
- Ne pas modifier les analyses confirmatoires WPIV/CES gelées.
- Ne jamais publier de microdonnées, d'identifiants individuels ou de secrets.
- Les branches de recherche sont isolées ; les résultats ne deviennent pas confirmatoires par simple fusion.
- Toute modification de protocole doit être datée, motivée et conservée.
- Les rapports publics doivent être agrégés et conformes aux conditions d'utilisation des producteurs de données.

## 11. Définition de clôture scientifique

Psychobusiness ne pourra être présenté comme un cadre scientifique empiriquement étayé que lorsque les construits revendiqués auront des mesures défendables, que leur valeur ajoutée aura été comparée à des références économiques crédibles, que les résultats auront résisté à des validations hors échantillon adaptées et qu'au moins une réplication indépendante pertinente aura été obtenue. La portée de chaque conclusion devra rester limitée aux populations, instruments, périodes et résultats effectivement validés.

La présente version formalise le programme à exécuter. Elle ne déclare aucune porte franchie par anticipation.
