# Psychobusiness — positionnement théorique, périmètre et critères de différenciation

**Version :** 1.0  
**Date :** 17 décembre 2026  
**Statut :** document de cadrage critique et programme de recherche ; aucune revendication de discipline autonome ou de nouveauté théorique démontrée.  
**Dépendance :** PR #52 — résultats synthétiques PPM V2.  
**Niveau de preuve visé :** T0 (positionnement et hypothèses), préparatoire à T1/T5.

## 1. Décision de positionnement

À ce stade, Psychobusiness doit être présenté comme un **programme interdisciplinaire de recherche sur les interactions entre états subjectifs, contextes sociaux, décisions économiques et résultats matériels**, et non comme une discipline scientifique déjà constituée.

Cette décision est volontairement conservatrice. Plusieurs de ses objets sont déjà étudiés par l'économie comportementale, la psychologie économique, l'économie du bien-être subjectif, la sociologie économique, la psychométrie et l'économétrie. La simple juxtaposition de ces domaines, l'emploi d'un nouveau vocabulaire ou la construction d'un logiciel ne constituent pas une originalité scientifique.

La question d'originalité devient donc : **Psychobusiness apporte-t-il une architecture conceptuelle, une mesure, une méthode de comparaison ou des résultats reproductibles qui ne sont pas déjà fournis par les cadres existants ?** La réponse doit être démontrée par comparaison, et peut être négative.

## 2. Définition de travail, volontairement falsifiable

> Psychobusiness étudie, dans des unités économiques et des contextes explicitement définis, comment les perceptions, attentes, croyances, évaluations de position relative et autres états subjectifs mesurables s'associent aux décisions et résultats économiques, et dans quelles conditions ces informations améliorent — ou n'améliorent pas — l'explication et la prévision au-delà des caractéristiques matérielles, institutionnelles et sociales observées.

Cette définition ne suppose pas :
- que tous les états subjectifs forment un construit latent unique ;
- qu'ils aient toujours un effet positif ou prédictif ;
- qu'ils soient des causes plutôt que des conséquences des résultats économiques ;
- que les relations soient universelles entre pays, groupes, périodes ou unités ;
- qu'un gain prédictif établisse un mécanisme psychologique.

Le domaine d'application doit toujours être précisé : individu, ménage, entrepreneur, entreprise ou population ; résultat économique étudié ; contexte institutionnel ; période et horizon.

## 3. Carte des disciplines voisines et frontière revendicable

| Domaine établi | Objet et méthodes proches | Ce que Psychobusiness ne peut pas revendiquer comme nouveau en soi | Question de différenciation à tester |
|---|---|---|---|
| Économie comportementale | Décisions sous rationalité limitée, heuristiques, biais, préférences, incitations et expériences | L'idée que les décisions économiques s'écartent parfois du modèle standard | Une architecture empirique spécifique relie-t-elle plusieurs familles de perceptions aux résultats matériels, au-delà des modèles comportementaux déjà publiés ? |
| Psychologie économique | Relations réciproques entre facteurs psychologiques et comportements économiques | L'étude des liens entre attitudes, émotions, croyances et choix économiques | Le programme propose-t-il des hypothèses mieux délimitées, des mesures plus valides ou des tests prédictifs reproductibles ? |
| Économie du bien-être subjectif | Satisfaction, bonheur, affect, évaluations de vie et leurs déterminants économiques | L'utilisation de réponses subjectives pour enrichir l'analyse du bien-être | Psychobusiness étudie-t-il des perceptions spécifiques à la décision et aux résultats économiques, distinctes du bien-être subjectif général ? |
| Sociologie économique | Réseaux, normes, institutions, confiance, statut et encastrement social des activités économiques | L'influence des relations sociales et des institutions sur l'activité économique | Peut-on définir et tester les interactions contextuelles sans réduire le social à un simple score individuel ? |
| Psychométrie / théorie de la mesure | Construction, fiabilité, validité et invariance des instruments de mesure | La création d'échelles à partir de questions subjectives | Existe-t-il une structure de mesure stable, répliquée et discriminante entre populations et contextes ? |
| Économétrie / apprentissage statistique | Identification, estimation, prévision, validation et comparaison de modèles | Le recours à des modèles prédictifs ou à des variables supplémentaires | Le protocole d'évaluation et les estimands de Psychobusiness apportent-ils une contribution méthodologique distincte et vérifiable ? |
| Gestion / comportement organisationnel | Motivation, leadership, climat, décisions, performance et comportements au travail | L'application des variables psychologiques aux entreprises | Des hypothèses multi-niveaux et des mesures d'entreprise produisent-elles une valeur ajoutée répliquée face aux modèles de gestion existants ? |

**Conclusion provisoire :** la différenciation ne peut être déclarée sur la base du seul périmètre thématique. Elle doit être recherchée dans des propositions précises, une architecture de mesure défendable, des tests comparatifs pré-enregistrés et des réplications indépendantes.

## 4. Architecture conceptuelle à mettre à l'épreuve

On distingue cinq familles de variables, sans supposer qu'elles sont toutes présentes dans chaque étude :

1. **Conditions matérielles et institutionnelles** : ressources, revenus, actifs, prix, emploi, contraintes, règles, accès aux marchés et institutions.
2. **États subjectifs** : perceptions de situation, attentes, croyances, évaluations, préoccupations, sentiment de contrôle et comparaisons sociales.
3. **Environnement social** : relations, normes, réseaux, confiance, statut, exposition à l'information et contraintes collectives.
4. **Décisions et comportements** : consommation, épargne, emprunt, investissement, recherche d'emploi, entrepreneuriat, adoption, coopération et prise de risque.
5. **Résultats** : bien-être matériel, performance, stabilité, résilience, mobilité et résultats sociaux pertinents.

Schéma causal candidat — **non identifié par la seule observation** :

```text
Conditions matérielles / institutions ──► États subjectifs
             │                                  │
             │                                  ▼
             ├────────────────────────────► Décisions
             │                                  │
Environnement social ─► États subjectifs ───────┤
             │                                  ▼
             └────────────────────────────► Résultats
                                                │
                                                └──► perceptions ultérieures
```

Ce schéma inclut des rétroactions plausibles : les résultats passés peuvent modifier les perceptions futures. Une enquête transversale ne permet généralement pas d'ordonner ces relations ni d'identifier leurs effets causaux. Les facteurs non observés peuvent influencer simultanément perceptions, décisions et résultats.

### 4.1 Représentation formelle minimale

Pour une unité (i), une période (t), et un horizon (h), on peut distinguer :

- (X_{it}) : conditions matérielles et institutionnelles observées ;
- (S_{it}) : mesures subjectives observées ;
- (C_{it}) : contexte social observé ;
- (B_{it}) : décision ou comportement ;
- (Y_{i,t+h}) : résultat à expliquer ou prévoir ;
- (U_{it}) : facteurs non observés.

Une relation prédictive candidate est :

[
widehat{Y}_{i,t+h}^{(0)} = f_0(X_{it}, C_{it})
]

[
widehat{Y}_{i,t+h}^{(1)} = f_1(X_{it}, C_{it}, S_{it})
]

L'apport prédictif incrémental est évalué hors échantillon sur des unités et des partitions identiques, selon une perte préspécifiée (L) :

[
Delta_L = mathbb{E}_{test}[L(Y,widehat{Y}^{(0)}) -
L(Y,widehat{Y}^{(1)})]
]

Une valeur positive favorise le modèle augmenté pour la perte considérée. Cette quantité est une comparaison prédictive conditionnelle au jeu de données, à la population, à la période, à l'horizon, au protocole et aux modèles comparés. Elle n'est ni un effet causal de (S), ni une mesure universelle de la valeur psychologique.

Une relation explicative conditionnelle, par exemple (E[Ymid X,C,S]), ne devient causale que sous hypothèses d'identification distinctes et défendables. Le langage des résultats doit refléter exactement le niveau d'identification obtenu.

## 5. Hypothèses scientifiques minimales

Les hypothèses ci-dessous sont des familles de tests, non des vérités admises.

| Hypothèse | Proposition testable | Conditions de soutien | Résultat qui la fragilise ou la réfute dans le domaine étudié |
|---|---|---|---|
| H1 — information incrémentale | Certaines mesures subjectives contiennent une information prédictive au-delà des fondamentaux observés | Gain hors échantillon reproductible, calibration non dégradée et utilité pratique définie | Gain nul, instable ou négatif sur le test indépendant |
| H2 — spécificité dimensionnelle | Les dimensions subjectives n'ont pas toutes la même relation avec chaque résultat | Effets prédictifs/associations différenciés, préspécifiés et répliqués | Résultats indistinguables ou dépendants de choix opportunistes |
| H3 — dépendance contextuelle | Les relations varient selon institutions, groupes, marchés ou périodes | Hétérogénéité mesurée avec puissance et réplication suffisantes | Absence d'hétérogénéité lorsque la théorie prédit une différence, ou hétérogénéité non reproductible |
| H4 — dynamique et rétroaction | Les états subjectifs et les résultats peuvent se modifier mutuellement dans le temps | Données longitudinales adéquates, temporalité et modèles dynamiques justifiés | Relations temporelles absentes, inversées ou explicables par tendances/confusions |
| H5 — validité de mesure | Les indicateurs subjectifs mesurent de façon suffisamment fiable les concepts annoncés | Validité de contenu, structure, convergente/discriminante, fiabilité et invariance lorsque requise | Mesures non fiables, non invariantes ou fortement dépendantes de la formulation |
| H6 — utilité décisionnelle | L'information subjective peut améliorer une décision réelle dans certaines conditions | Gain de décision net compte tenu des coûts, erreurs, contraintes et alternatives | Gain statistique sans utilité opérationnelle, ou coûts supérieurs aux bénéfices |

Les hypothèses doivent être reformulées pour chaque source et chaque unité d'analyse. Un résultat positif dans l'EHCVM sur les perceptions de pauvreté ne validerait pas automatiquement une hypothèse sur les entrepreneurs, les entreprises ou les décisions d'investissement.

## 6. Ce que le programme doit mesurer séparément

Ne pas confondre :

- **Perception** : évaluation subjective d'un état ou d'une situation.
- **Attente** : croyance sur un état futur.
- **Préférence** : classement relatif d'options ou de résultats.
- **Émotion / affect** : état affectif, qui nécessite une mesure adaptée.
- **Norme / influence sociale** : perception ou exposition à des attentes et comportements d'autrui.
- **Comportement observé** : action déclarée ou enregistrée.
- **Résultat matériel** : consommation, revenu, actifs, ventes, productivité ou autre variable définie.
- **Bien-être subjectif** : jugement de vie, satisfaction ou affect, qui n'est pas interchangeable avec pauvreté perçue ou confiance financière.

Une variable de questionnaire ne devient pas une échelle psychologique par simple recodage numérique. Les catégories ordinales, les réponses « ne sait pas », les refus et les non-applicables doivent conserver leur sens documentaire. Toute agrégation nécessite une théorie de mesure et une validation.

## 7. Portée et limites du PPM dans l'architecture

Le PPM (Predictive Mathematics) doit être positionné comme un **cadre méthodologique et logiciel candidat** pour formaliser, comparer et auditer des modèles prédictifs multi-blocs et multi-horizons. Il ne constitue pas à lui seul une théorie des comportements humains.

Pour justifier une contribution méthodologique propre, il doit démontrer :
- des définitions mathématiques non ambiguës ;
- des propriétés prouvées sous hypothèses explicites, ou des résultats présentés comme conjectures ;
- des comparaisons équitables contre des références simples et reconnues ;
- des contrôles de fuite, d'instabilité, de dépendance, de dérive et de non-convergence ;
- des gains ou avantages spécifiques répliqués, au-delà d'une implémentation logicielle fonctionnelle.

Les simulations PPM du 17 décembre 2026 restent au niveau T3. Elles indiquent que les gains du modèle étendu dépendent du DGP et de la qualité de mesure. Elles ne démontrent ni une supériorité universelle de M3, ni une validité empirique de Psychobusiness.

## 8. Programme de validation par étapes

### Étape A — clarification des construits
- Établir un dictionnaire conceptuel avec définition, unité, niveau, indicateurs, période de référence et hypothèses concurrentes.
- Séparer les construits subjectifs spécifiques ; ne pas construire un score global prématurément.
- Documenter la formulation des items, le répondant, le mode d'enquête et les modalités.

### Étape B — tests de mesure
- Évaluer qualité des items, distributions, non-réponse, fiabilité et structure lorsque plusieurs items sont censés mesurer une dimension.
- Tester validité convergente et discriminante.
- Évaluer l'invariance avant de comparer des scores entre groupes, pays ou vagues.
- Refuser les interprétations psychologiques fortes pour des items isolés non validés.

### Étape C — tests empiriques ciblés
- EHCVM : perceptions de pauvreté et de niveau de vie face au bien-être matériel mesuré ; premier test limité et transversal.
- Afrobarometer : privation vécue et perceptions publiques ; distinguer LPI et autres perceptions.
- Global Findex : inquiétudes et résilience financières face aux comportements d'inclusion ; ne pas présenter un item unique comme trait psychométrique.
- Entreprises / entrepreneurs : créer ultérieurement un protocole distinct avec unité entreprise, mesures comportementales et résultats opérationnels vérifiables.

### Étape D — dynamique
- Réserver les affirmations de transition et de rétroaction aux véritables panels ou mesures répétées sur les mêmes unités.
- Distinguer panel individuel, panel ménage, panel entreprise, séries temporelles agrégées et répétitions transversales.
- Tester les décalages temporels, la stabilité des mesures, l'attrition et les ruptures institutionnelles.

### Étape E — réplication et démarcation
- Répliquer les hypothèses sur une autre source ou période sans réutiliser les données de test pour le choix des modèles.
- Comparer explicitement à des modèles issus des disciplines voisines.
- Faire évaluer les instruments, les protocoles et les résultats par des chercheurs indépendants.
- Publier les résultats nuls, négatifs et les limites de généralisation.

## 9. Critères pour revendiquer une contribution originale

Aucune revendication de nouveauté ne sera retenue sans satisfaire les points suivants :

1. **Antériorité :** revue documentée des théories, concepts, instruments et méthodes déjà publiés.
2. **Différence explicite :** énoncé précis de ce que Psychobusiness propose en plus ou autrement.
3. **Nécessité :** démonstration qu'une question importante reste insuffisamment traitée par les cadres existants.
4. **Opérationnalisation :** variables, unités, mesures et prédictions observables définies.
5. **Falsifiabilité :** résultats qui soutiendraient, affaibliraient ou réfuteraient chaque proposition.
6. **Comparaison :** confrontation aux meilleures références concurrentes, et pas seulement à un modèle faible.
7. **Réplication :** résultats reproductibles sur données et contextes indépendants.
8. **Revue externe :** évaluation critique par des spécialistes des domaines concernés.

Si ces critères ne sont pas remplis, le positionnement doit rester celui d'un cadre intégratif ou d'un programme de recherche interdisciplinaire.

## 10. Conséquences pour le livre et le logiciel

### Livre
Le livre doit distinguer les propositions théoriques, les résultats publiés par d'autres, les hypothèses propres au programme, les simulations et les résultats empiriques obtenus. Les formulations affirmatives non étayées doivent être remplacées par des hypothèses ou des questions ouvertes. Une présentation pédagogique peut être ambitieuse sans transformer une intuition en loi scientifique.

### Logiciel
Le logiciel doit rendre visibles :
- la provenance et la définition des variables ;
- le statut de validation des mesures ;
- le type de données (coupe transversale, panel, série temporelle) ;
- la cible, l'horizon et la population ;
- le modèle de référence et les blocs ajoutés ;
- la séparation entraînement/validation/test ;
- les métriques, incertitudes, échecs et limites ;
- l'étiquette de preuve T0–T7.

Le logiciel ne doit pas produire automatiquement une étiquette « Psychobusiness validé » à partir d'un score prédictif ou d'un workflow réussi.

## 11. Références de départ vérifiées

Ces références montrent que plusieurs éléments centraux du programme sont déjà couverts par des littératures établies. Elles constituent un point de départ, pas une revue exhaustive ni une preuve d'originalité.

1. Kahneman, D., & Krueger, A. B. (2006). *Developments in the Measurement of Subjective Well-Being*. Journal of Economic Perspectives, 20(1), 3–24. DOI: [10.1257/089533006776526030](https://doi.org/10.1257/089533006776526030). Distinction entre différentes conceptions du bien-être et limites d'interprétation des réponses subjectives.
2. Dolan, P., Peasgood, T., & White, M. (2008). *Do we really know what makes us happy? A review of the economic literature on the factors associated with subjective well-being*. Journal of Economic Psychology, 29(1), 94–122. DOI: [10.1016/j.joep.2007.09.001](https://doi.org/10.1016/j.joep.2007.09.001). Revue des déterminants du bien-être subjectif et des difficultés d'inférence causale.
3. Clark, A. E. (2018). *Four Decades of the Economics of Happiness: Where Next?* Review of Income and Wealth, 64(2). DOI: [10.1111/roiw.12369](https://doi.org/10.1111/roiw.12369). Synthèse de l'évolution de l'économie du bonheur et des pistes de recherche.
4. Voukelatou, V., Gabrielli, L., Miliou, I., Cresci, S., Sharma, R., Tesconi, M., & Pappalardo, L. (2021). *Measuring objective and subjective well-being: dimensions and data sources*. International Journal of Data Science and Analytics, 11, 279–309. DOI: [10.1007/s41060-020-00224-2](https://doi.org/10.1007/s41060-020-00224-2). Revue des dimensions et sources de mesure du bien-être objectif et subjectif.
5. Lane, T. (2017). *How does happiness relate to economic behaviour? A review of the literature*. Journal of Behavioral and Experimental Economics, 68, 62–78. DOI: [10.1016/j.socec.2017.04.001](https://doi.org/10.1016/j.socec.2017.04.001). Revue des relations entre bien-être subjectif et comportements économiques.
6. *From Happiness Data to Economic Conclusions* (Annual Review of Economics, 2024). DOI: [10.1146/annurev-economics-081623-021136](https://doi.org/10.1146/annurev-economics-081623-021136). Revue récente des hypothèses requises pour interpréter les données de bien-être subjectif en économie.

**Contrôle bibliographique à poursuivre :** récupérer les textes intégraux, vérifier les auteurs, pages et versions éditeur, puis élargir la recherche à l'économie comportementale, aux attentes, à la comparaison sociale, à la confiance, à la psychométrie et aux modèles multi-niveaux. Ne pas qualifier cette liste de revue systématique.

## 12. Décision et prochaine étape

**Décision actuelle :** Psychobusiness est un programme interdisciplinaire à construire et à tester. Sa valeur scientifique éventuelle dépendra de la précision de ses construits, de la validité de ses mesures, de la qualité de ses comparaisons et de la réplication de ses résultats. Le statut de discipline autonome reste une question ouverte, non un objectif à présupposer.

**Prochaine étape scientifique :** établir une matrice de correspondance détaillée entre chaque proposition PB-01 à PB-08, les théories concurrentes, les construits effectivement mesurés, les variables observables, les tests de réfutation et les données admissibles. Cette matrice servira de contrôle commun au manuscrit, au registre des preuves et au logiciel.
