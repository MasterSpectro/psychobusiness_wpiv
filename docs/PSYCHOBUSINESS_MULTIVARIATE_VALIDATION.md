# Psychobusiness — protocole de validation empirique multivariée

**Statut :** protocole de recherche pré-enregistré au niveau exploratoire ; aucune dimension ni typologie n'est encore validée.

## 1. Question scientifique

Peut-on extraire des microdonnées CES une structure multidimensionnelle reproductible des perceptions, anticipations et comportements économiques, puis démontrer que cette structure apporte une information utile pour caractériser et anticiper les comportements économiques collectifs ?

L'objet n'est pas de fabriquer immédiatement un score global. Il s'agit d'identifier des dimensions mesurables, d'en tester la cohérence et la stabilité, puis seulement d'évaluer la pertinence d'indicateurs synthétiques.

## 2. Unités et niveaux d'analyse

- **Individu-vague :** unité élémentaire pour les perceptions et comportements répétés.
- **Individu :** hétérogénéité interindividuelle et trajectoires.
- **Pays × vague :** contexte macro-comportemental.
- **Groupes socio-économiques × vague :** structures collectives, sans confondre agrégation et mécanisme psychologique.

Les poids CES seront documentés et utilisés selon les estimands. Les analyses pondérées et non pondérées seront comparées en sensibilité.

## 3. Familles de construits candidates

| Famille candidate | Variables candidates déjà repérées | Statut |
|---|---|---|
| Perception de la situation financière | C3010, C3110 | À vérifier dans le dictionnaire |
| Anticipations et incertitude inflationnistes | C1120, C1150, C1152, U_it | À vérifier ; U_it est une transformation dérivée |
| Dépenses et intentions de consommation | C6120, C6020 | À vérifier dans les questionnaires |
| Situation socio-économique | revenu/quintile, âge, emploi | Variables de stratification ou de contrôle, pas automatiquement des construits psychologiques |
| Confiance, risque, attitudes et caractéristiques du ménage | Codes à identifier dans le codebook CES et le questionnaire | Non confirmés à ce stade |

Aucune variable ne sera affectée à un construit sur la seule base de son code ou d'une intuition. Il faut vérifier le libellé, les modalités, la période de référence, le sens de codage, la population interrogée et les ruptures de questionnaire.

## 4. Pipeline de validation

### Phase A — Audit des instruments et de la couverture
1. Extraire les libellés et modalités depuis les métadonnées CES officielles.
2. Relier chaque variable à son questionnaire, sa vague, sa fréquence et son univers de réponse.
3. Cartographier les valeurs manquantes, non-réponses, modalités rares et changements de codage.
4. Vérifier la comparabilité entre pays et dans le temps.
5. Classer chaque variable : indicateur direct, proxy, variable de contexte, outcome ou identifiant technique.

**Livrable A :** dictionnaire analytique avec preuve documentaire et statut de comparabilité pour chaque variable.

### Phase B — Structure latente
- Variables continues : ACP exploratoire, puis analyse factorielle lorsque le modèle de mesure le justifie.
- Variables ordinales : corrélations polychorïques et méthodes factorielles adaptées, si les effectifs et distributions le permettent.
- Variables nominales/catégorielles : ACM ou modèles latents catégoriels.
- Données mixtes : méthodes adaptées au type de mesure, avec justification explicite ; ne pas appliquer mécaniquement une ACP à des codes catégoriels.
- Pondération : documenter l'estimand et comparer les solutions pondérées/non pondérées.

Le nombre de dimensions sera choisi à l'aide de critères combinés (analyse parallèle, scree plot, interprétabilité, stabilité bootstrap), et non d'un seuil arbitraire unique.

### Phase C — Profils comportementaux
La classification sera menée sur des scores/dimensions validés, non sur un grand nombre de variables brutes. Comparer plusieurs méthodes (p. ex. k-means si hypothèses appropriées, clustering hiérarchique, modèles de classes latentes) et évaluer la stabilité, les tailles effectives, la sensibilité aux poids et la réplication hors échantillon.

Les noms des profils seront attribués après examen des résultats et resteront descriptifs, non essentialisants.

### Phase D — Validation
- Validité convergente et discriminante des dimensions.
- Stabilité temporelle et invariance de mesure entre pays/vagues avant comparaison des scores.
- Validation externe avec des variables non utilisées pour construire les dimensions.
- Validation prédictive sur des comportements ultérieurs, avec séparation temporelle stricte et comparaison à des modèles de référence.
- Robustesse aux données manquantes, choix de pondération, valeurs extrêmes et définitions alternatives.

ACP, ACM et clustering ne démontrent pas de causalité. Toute interprétation causale exigera un design distinct.

### Phase E — Indicateurs Psychobusiness
Des sous-indices ne seront produits que si la mesure est suffisamment fiable, valide et comparable. Un indice global ne sera envisagé qu'après validation de sa structure et de son interprétation. Chaque score devra inclure sa méthode de calcul, son domaine de validité et son incertitude.

## 5. Séparation stricte avec WPIV

- Le protocole confirmatoire WPIV reste gelé.
- Les analyses multivariées sont un programme exploratoire indépendant.
- Aucun choix de variables, seuil, profil ou résultat multivarié ne sera utilisé rétroactivement pour modifier les hypothèses ou l'échantillon WPIV.
- Les sorties exportées seront agrégées ; aucun identifiant ni enregistrement individuel ne sera publié.

## 6. Critères de passage

La Phase B ne commence qu'après livraison de l'audit des instruments. La classification ne commence qu'après validation/stabilité minimale des dimensions. Les indices ne sont calculés qu'après validation externe et invariance suffisante.

## 7. Premier livrable attendu

Un inventaire reproductible des variables CES, avec codes, libellés exacts, modalités, échelles, vagues disponibles, taux de couverture, données manquantes, ruptures et rôle analytique proposé. Il devra distinguer clairement les variables disponibles de celles qui restent à confirmer dans les questionnaires.

## 8. Disponibilité des microdonnées et audit de couverture

L'inventaire du dépôt a identifié les fichiers CES mensuels 2022–2026, le fichier trimestriel 2026 et le fichier Background. Les fichiers mensuels inventoriés contiennent chacun 147 colonnes ; les volumes observés dans l'inventaire sont respectivement de 223 417, 240 099, 252 744, 247 347 et 176 090 lignes. Le fichier trimestriel 2026 compte 57 908 lignes et le fichier Background 169 785 lignes. Ces volumes décrivent les fichiers présents dans le dépôt, pas nécessairement des individus uniques ni une couverture homogène.

Une première version du scanner de métadonnées a lu les CSV pour relever leur schéma et leur nombre de lignes, sans exporter de lignes individuelles. Cette ambiguïté de périmètre a été corrigée : le scanner de métadonnées exclut désormais explicitement les fichiers répondants `ecb.CES_data_*.csv`. Un workflow distinct réalise les diagnostics de couverture par agrégats uniquement : effectifs pays × vague, non-réponses par variable, distributions de modalités et empreintes SHA-256. Aucun identifiant individuel ni enregistrement individuel n'est exporté.

**Porte de validation avant méthodes multivariées :** vérifier les clés de liaison, les effectifs pays × vague, les distributions et valeurs manquantes, les ruptures de codage et les univers de réponse. Le fait qu'un fichier soit présent ou qu'une variable figure dans son en-tête ne suffit pas à autoriser son inclusion dans une ACP, une ACM ou un modèle latent.

## 9. Résultats de l'audit agrégé de couverture (10 décembre 2026)

Le pipeline a parcouru cinq fichiers mensuels CES (2022–2026), un fichier trimestriel 2026 et le fichier Background. Les cinq fichiers mensuels totalisent 1 139 697 lignes; le fichier trimestriel 57 908 lignes et le fichier Background 169 785 lignes. Ces volumes sont des lignes de fichiers et ne doivent pas être additionnés comme s'il s'agissait de répondants uniques.

**Couverture géographique et temporelle.** Les fichiers mensuels 2023–2026 couvrent 11 pays sur toutes les vagues présentes. En 2022, les vagues 25–27 ne couvrent que BE, DE, ES, FR, IT et NL; à partir de la vague 28, les 11 pays apparaissent. La comparaison brute 2022–2026 doit donc tenir compte de cette rupture de couverture.

**Structure de panel.** Les identifiants répondants se répètent entre vagues mensuelles et permettent un diagnostic de rétention, sans exporter les identifiants. La médiane des taux de présence d'une vague à la suivante, calculée sur les couples pays-vagues consécutifs, est de 85,06 % en 2022, 81,49 % en 2023, 77,71 % en 2024, 77,39 % en 2025 et 72,00 % en 2026. Ce sont des diagnostics descriptifs non pondérés; ils ne remplacent pas une analyse d'attrition et de non-réponse.

**Ruptures de variables.** Dans les fichiers 2023–2026, les items C1150 et C3250 sont entièrement absents/non renseignés, tandis que C1152 et C3251 sont renseignés. En 2022, les deux familles apparaissent dans le fichier annuel avec des périodes de renseignement distinctes. Les anciennes et nouvelles grilles ne doivent donc pas être concaténées comme des échelles identiques. Les codes -888 des items Background et -999 des variables C6020/C6120 sont isolés comme codes spéciaux dans les diagnostics, et non assimilés à des réponses valides.

**Données manquantes.** La variable d'emploi mensuelle `emp_status` présente environ 32,5–34,1 % de cellules vides selon l'année; la variable Background `emp_status_b` environ 10,0 %. Les univers de réponse et les raisons de non-réponse doivent être vérifiés avant toute imputation ou comparaison.

**Statut de la porte empirique.** L'audit de couverture et de continuité des identifiants est réussi comme diagnostic technique. La porte autorisant l'analyse multivariée n'est pas encore franchie : il reste à valider le dictionnaire complet des codes spéciaux, la liaison Background–Monthly, les univers par variable, les poids appropriés, les distributions pondérées, la comparabilité des items et l'attrition. Aucune ACP, ACM, analyse factorielle, classification ou construction d'indice n'est exécutée à ce stade.
