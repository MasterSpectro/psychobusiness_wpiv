# Plan d'exécution autonome — Psychobusiness
**Date de cadrage :** 16 décembre 2026  
**Dépôt de référence :** `MasterSpectro/psychobusiness_wpiv`  
**Statut :** plan opérationnel versionné ; ce document ne certifie aucun résultat scientifique.

## Décision directrice
La progression théorique, mathématique, logicielle et expérimentale de Psychobusiness ne dépend pas de la disponibilité complète des identifiants du plan de sondage Afrobarometer. Le Round 10 Togo reste un pilote transversal exploratoire. Toute inférence tenant compte du plan complexe attend la confirmation des PSU, strates, poids et informations de variance.

## Invariants de gouvernance
1. Ne jamais pousser directement sur `main` depuis ce chantier.
2. Ne jamais fusionner automatiquement une pull request.
3. Ne pas modifier les analyses confirmatoires WPIV/CES ni leur gel scientifique.
4. Ne jamais reconstruire un identifiant PSU ou une strate à partir de RESPNo, d'un lieu approximatif ou d'une variable proxy.
5. Ne jamais publier de microdonnées, d'identifiants individuels ou de secrets dans Git.
6. Étiqueter chaque résultat : théorique, démonstration mathématique, simulation, exploratoire, empirique, confirmatoire ou non validé.
7. Les simulations démontrent le comportement du logiciel sous des mécanismes déclarés ; elles ne démontrent pas la validité empirique de Psychobusiness.
8. Les résultats négatifs, échecs, limites et changements de spécification doivent être conservés.

## Flux de travail indépendants d'Afrobarometer
### A. Fondements et littérature
- Maintenir un registre des concepts, définitions opérationnelles, hypothèses et prédictions réfutables.
- Comparer explicitement Psychobusiness aux disciplines voisines : économie comportementale, psychologie économique, économie subjective, économétrie, psychométrie, sociologie économique et science des données.
- Vérifier les références, DOI, versions et portée réelle des articles ; distinguer métadonnées vérifiées et texte intégral examiné.
- Ne revendiquer une originalité qu'après comparaison systématique avec les travaux antérieurs.

### B. Formalisation mathématique
- Définir unités d'analyse, variables, estimands, horizons, information disponible et hypothèses.
- Documenter les conditions d'identifiabilité, les hypothèses d'existence/unicité et les cas de non-identification.
- Distinguer prédiction, association, mesure, mécanisme et causalité.
- Fournir contre-exemples et conditions d'échec pour chaque proposition mathématique.
- Ne pas transformer une définition ou une notation en théorème sans démonstration.

### C. Méthodes et modèles
- Comparer systématiquement les références naïves, M0 et les blocs incrémentaux M1–M3.
- Ajouter les familles de modèles uniquement avec justification, comparateur crédible et protocole préspécifié.
- Imbrication de la sélection, de l'imputation, de la standardisation et du réglage dans les plis d'entraînement.
- Conserver les mêmes observations, origines et horizons entre modèles comparés.
- Rapporter scores par cible, calibration, incertitude, stabilité, dégradation et ablations.
- Ne pas supposer qu'un modèle complexe, latent, multi-tâches ou combiné est supérieur.

### D. Simulation et falsification
- Définir explicitement les mécanismes générateurs, tailles d'effet, bruit, dépendances, valeurs manquantes et ruptures.
- Exécuter des expériences multi-seeds reproductibles avec graines, versions et empreintes consignées.
- Mesurer récupération du mécanisme, faux positifs, faux négatifs, biais, couverture, calibration et robustesse.
- Inclure des scénarios nuls, adversariaux et de transfert négatif.
- Réserver un holdout final et ne pas l'utiliser pour choisir les modèles.
- Ne pas interpréter la réussite d'un test unitaire comme une preuve scientifique.

### E. Données empiriques indépendantes
- Prioriser les sources documentées et légalement accessibles : séries macroéconomiques officielles, enquêtes ménages et données internationales.
- Créer un registre par source : propriétaire, licence, unité, période, fréquence, géographie, variables, poids, plan, qualité et restrictions.
- Distinguer coupes transversales, répétitions transversales et véritables panels.
- Pour chaque étude, préenregistrer question, cible, prédicteurs, estimand, comparateurs, validation et critères d'arrêt.
- N'effectuer aucune affirmation temporelle si la structure des données ne fournit pas une observation future admissible.

## Voie Afrobarometer — pilote exploratoire
- Exploiter le questionnaire, le codebook et les métadonnées vérifiées pour affiner le dictionnaire de variables.
- Auditer les modalités textuelles et les non-réponses selon les règles officielles ; ne pas convertir les libellés arbitrairement.
- Ne pas calculer l'indice de pauvreté vécue sans reproduire sa définition officielle.
- Ne pas effectuer de split PSU sans identifiant de grappe authentifié.
- Ne pas assimiler RESPNo ou LOCATION.LEVEL.1 à une PSU.
- Demander à Afrobarometer/CROP : identifiant PSU pseudonymisé, strates exactes, informations de variance, correspondance CSV/SAV des poids et poids recommandé selon l'estimand.
- À réception, vérifier provenance, version, empreinte, dictionnaire, valeurs manquantes et cohérence CSV/SAV avant analyse.
- Tant que les informations manquent, poursuivre uniquement les analyses descriptives et exploratoires explicitement limitées ; aucune inférence design-based.

## Automatisation et contrôles qualité
Chaque modification scientifique doit déclencher, lorsque le code concerné est touché :
1. compilation syntaxique ;
2. tests unitaires déterministes ;
3. tests des contrats de données et de provenance ;
4. tests des cas limites et scénarios adversariaux ;
5. benchmarks synthétiques reproductibles ;
6. audit des fuites temporelles et géographiques ;
7. génération d'artefacts agrégés sans données individuelles ;
8. rapport de validation et empreinte SHA-256 ;
9. revue humaine avant toute fusion ou revendication confirmatoire.

Les workflows GitHub sont des outils de contrôle logiciel. Ils ne constituent pas des agents persistants et ne doivent pas être décrits comme tels. Toute automatisation externe doit respecter permissions minimales, journaux, limites de coût, reprises contrôlées et points d'approbation humaine.

## Portes de validation
| Porte | Critère de sortie | Statut au cadrage |
|---|---|---|
| G0 — Gouvernance | branches séparées, provenance et limites documentées | En place, à auditer continuellement |
| G1 — Fondements | concepts et hypothèses réfutables, revue critique | En cours |
| G2 — Mathématiques | définitions, preuves et contre-exemples vérifiés | En cours |
| G3 — Logiciel | tests, contrats, reproductibilité et audit | En cours |
| G4 — Simulations | DGP adversariaux, multi-seeds, holdout et rapports | En cours |
| G5 — Empirique indépendant | au moins une réplication sur données réelles admissibles | À réaliser |
| G6 — Afrobarometer design-based | PSU/strates/poids et variance officiellement documentés | Bloqué par métadonnées externes |
| G7 — Synthèse scientifique | réplications, limites, revue externe et reproductibilité | À réaliser |

## Définition de « terminé »
Le programme ne sera pas déclaré terminé par la seule réussite des workflows ou par la rédaction du livre. La clôture exige :
- théorie clairement délimitée et comparée aux disciplines voisines ;
- propositions mathématiques démontrées ou explicitement présentées comme hypothèses ;
- logiciels et données de test reproductibles ;
- validations indépendantes et hors échantillon sur données réelles ;
- résultats négatifs et limites publiés ;
- distinction stricte entre prédiction, explication et causalité ;
- réplication indépendante et revue scientifique externe ;
- manuscrit final cohérent avec les preuves effectivement obtenues.

**Décision :** poursuivre immédiatement les chantiers G1 à G5 sans attendre G6. La porte G6 reste séparée et se rouvrira lorsque les métadonnées officielles manquantes seront obtenues.


---

## Mise à jour d'exécution — 17 décembre 2026

Cette section actualise les portes de validation sans remplacer les critères de clôture ci-dessus.

### G0 — Gouvernance
- Travaux poursuivis sur des branches dédiées et PR en brouillon.
- Aucune fusion automatique, aucun push direct sur `main`, aucun microfichier ni identifiant individuel versé dans Git.
- Les PR dépendantes restent empilées ; leur ordre de revue doit être respecté.

### G2 — Formalisation et G3 — Logiciel
- Le contrat EHCVM 2021/22 exige désormais le champ officiel `poids` du fichier `ehcvm_ponderations_tgo2021`; `hhweight` seul ne peut pas le remplacer.
- Les alias de poids divergents bloquent le contrat et leur nombre est rapporté.
- Un validateur de cohorte EHCVM 2018/19–2021/22 a été ajouté. Il vérifie les clés `(grappe, menage)` de référence et les identifiants rétrospectifs `(s00q07f1, s00q07f2)`, ainsi que la cohérence de `PanelHH` et `s00q07d`. Les codes panel/non-panel et oui/non sont des paramètres obligatoires : le DDI public consulté ne fournit pas les libellés de catégories. Il n'effectue aucun appariement tant que les fichiers réels ne sont pas fournis.
- GitHub Actions run 49941294289 : succès des tests de contrats, tests de lien de cohorte, tests synthétiques et moteur PPM.
- GitHub Actions run 49942550414 : suite complète réussie après durcissement du validateur ; les codes `PanelHH` et `s00q07d` sont des paramètres obligatoires, et aucune correspondance de catégories n'est présumée.
- GitHub Actions run 49943584467 : succès de 90 tests globaux (dont les 6 tests Afrobarometer), des fixtures EHCVM, des smoke tests, du moteur PPM et du Monte-Carlo 100 graines ; le script d'analyse Afrobarometer et le rapport agrégé sont intégrés à la branche dédiée.
- GitHub Actions run 49942682562 : succès du test de registre des sources, y compris les deux rôles de poids EHCVM 2018/19, le poids ménage `poids` 2021/22, le lien de cohorte et le statut non vérifié des codes de catégorie.
- GitHub Actions run 49941042049 : succès de la suite complète, y compris les tests EHCVM et Global Findex, benchmark de stabilité PPM à 30 graines, Monte-Carlo à 100 graines et dépôt des artefacts agrégés.

### G4 — Simulations et falsification
- Les benchmarks synthétiques passent leurs contrôles logiciels.
- Les résultats restent des propriétés des DGP simulés. Ils ne valident pas les mécanismes psychologiques dans la population togolaise et ne prouvent ni causalité ni supériorité universelle du group lasso.
- Les résultats négatifs et les compromis de faux positifs/rappel restent consignés dans les rapports dédiés.

### G5 — Données empiriques indépendantes
- Afrobarometer Togo R10 : le CSV fourni a été audité (1 200 répondants, 373 colonnes) et le Lived Poverty Index a été reproduit selon la syntaxe officielle. Le fichier SPSS a aussi été examiné au niveau du dictionnaire. Les identifiants PSU/strates restent absents des exports audités ; pas d'inférence design-based ni de validation temporelle à partir de cette vague transversale seule.
- Test exploratoire supplémentaire Afrobarometer : Leave-One-Region-Out sur le LPI (1 192 cas complets), M0–M3, deux poids et quatre pénalisations. M1 n'apporte qu'un gain très faible sous `withinwt_ea` et dégrade sous `withinwt_hh`; M2/M3 dégradent dans les spécifications principales. Les gains personnels Q4B/Q5B sont exclus du modèle principal pour chevauchement conceptuel avec le LPI. Résultat négatif/mixte, non design-based et non temporel ; rapport `docs/AFROBAROMETER_TOGO_R10_REGION_HELDOUT_EXPLORATORY_2026-12-17.md`. G5 reste non satisfaite.
- EHCVM Togo 2021/22 : le DDI Version 02 confirme 6 462 ménages, le poids `poids`, les grappes `grappe`, les ménages `menage`, les vagues saisonnières et un indicateur `PanelHH` (4 377 panel / 2 085 non-panel dans le dictionnaire). Le DDI expose aussi `s00q07d`, `s00q07f1` et `s00q07f2`. Le rapport INSEED décrit une cohorte entre les éditions 2018/19 et 2021/22. Cette découverte rend une validation longitudinale potentiellement admissible, mais l'appariement, l'attrition, l'harmonisation et les poids de panel n'ont pas été vérifiés sur les microdonnées.
- EHCVM 2018/19 Version 03 (catalogue 4298) est désormais enregistré comme base de référence nécessaire à l'analyse de cohorte.
- Contrôle des poids par DDI : en 2018/19, `ehcvm_ponderations_tgo2018` contient un poids de grappe `hhweight` pour 540 grappes, tandis que `ehcvm_welfare_tgo2018` expose un poids ménage `hhweight` pour 6 171 ménages ; ne jamais diffuser le poids de grappe aux ménages. En 2021/22, `ehcvm_ponderations_tgo2021` contient `poids` au niveau ménage pour 6 462 lignes et un indicateur `panel`. Les ajustements de pondération spécifiques au panel restent à vérifier.
- Global Findex 2025 Togo 2024 : catalogue individuel identifié (1 000 cas, 199 variables) et voie de téléchargement des agrégats pays CSV documentée. Les microdonnées individuelles ne sont pas téléchargées.
- BCEAO EDEN : les séries candidates sont documentées, mais aucun export d'observations n'est encore archivé.

### Portes réévaluées
| Porte | Statut au 17 décembre 2026 | Motif |
|---|---|---|
| G0 — Gouvernance | En place, contrôle continu | Branches et PR séparées ; aucune fusion automatique |
| G1 — Fondements | En cours | La revue critique et la délimitation des construits doivent continuer |
| G2 — Mathématiques | En cours | Formalisation et benchmarks avancés, mais revue indépendante et limites à compléter |
| G3 — Logiciel | Tests automatisés verts sur les runs cités | Les contrats et simulateurs passent ; cela ne prouve pas la validité empirique |
| G4 — Simulations | Avancé, non clôturé | Multi-seeds et DGP exécutés ; revue des résultats et scénarios adversariaux à poursuivre |
| G5 — Empirique indépendant | Non clôturé | Afrobarometer reste transversal exploratoire ; EHCVM/Findex non acquis et non analysés au niveau micro |
| G6 — Afrobarometer design-based | Bloqué | PSU/strates/variance officielles toujours manquantes |
| G7 — Synthèse scientifique | Non clôturé | Pas de validation empirique indépendante complète ni de revue externe |

### Prochaines tâches prioritaires
1. Obtenir légalement les fichiers EHCVM 2018/19 V03 et 2021/22 V02, puis vérifier les versions, empreintes, unités et dictionnaires.
2. Tester l'appariement de cohorte sur `(s00q07f1, s00q07f2)` vers `(grappe, menage)`, sans publier de clés ; quantifier appariements, non-appariements, doublons, attrition et remplacements.
3. Vérifier les codes de `s00q07d`, la comparabilité des mesures subjectives, les déflateurs et les poids appropriés par vague et pour le panel.
4. Pré-enregistrer une analyse longitudinale distincte des vagues saisonnières, avec comparateurs M0–M3, effets temporels, validation hors échantillon et tests de robustesse.
5. Télécharger les agrégats Global Findex et les séries BCEAO lorsque les voies officielles le permettent ; documenter unités, fréquences, révisions et périodes manquantes.
6. Maintenir séparées les analyses CES France, Afrobarometer Togo, EHCVM Togo et Global Findex ; ne pas transférer une conclusion d'une source à l'autre sans test de transportabilité.

**Décision de clôture inchangée :** aucune porte G5, G6 ou G7 n'est déclarée franchie sur la base des tests logiciels ou des simulations. Le programme continue jusqu'à validation sur données réelles admissibles, réplication indépendante et revue scientifique externe.
