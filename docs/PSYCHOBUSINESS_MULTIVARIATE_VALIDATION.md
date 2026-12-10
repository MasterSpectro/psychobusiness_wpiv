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


## 10. Audit des métadonnées officielles CES — résultat et implications (10 décembre 2026)

Le correctif de conservation des tableaux complets a été exécuté avec succès dans les deux workflows (commit `91be7cee68fe5c5f93935ae203646970523b60f8`). L'artefact `psychobusiness-multivariate-metadata-audit` (run `48544135743`) a été téléchargé et inspecté.

**Périmètre confirmé.** Le rapport indique `audited_metadata_inventory`, recense 3 classeurs, 1 CSV autonome et 1 archive officielle contenant 3 classeurs et 25 tableaux interprétés. Les sept fichiers de microdonnées `ecb.CES_data_*.csv` sont exclus du scanner de métadonnées. Les 25 tableaux conservent désormais toutes leurs lignes, en plus du sous-ensemble de lignes candidates. Aucun fichier de répondants n'est lu par ce scanner.

**Variables et libellés confirmés dans le dictionnaire officiel.**

- Monthly : `C1120` (anticipation quantitative ouverte des prix à 12 mois); `C1150_1...C1150_8` et `C1152_1...C1152_10` (distributions probabilistes d'inflation); `C3010` (situation financière passée) et `C3110` (situation financière future); `C3210` (anticipation qualitative du revenu) et `C3220` (anticipation ouverte); `C3250_1...C3250_8` et `C3251_1...C3251_10` (grilles probabilistes du revenu); `C4010` (perspectives économiques); `C4031` (anticipation ouverte du chômage); `C6010/C6020` (dépenses passées, qualitative/ouverte); `C6110/C6120` (dépenses futures, qualitative/ouverte); `C7010` (liquidités suffisantes); `C7111/C7121` (accès passé/futur au crédit); `C8010_*` et `C8011_*` (confiance dans des institutions).
- Background : `B4010` (qui prend les décisions financières), `B4020` (horizon de planification), `B4050` (choix dans un jeu de loterie, proxy spécifique et non échelle générale de tolérance au risque), `B4100` (confiance interpersonnelle), `B4150` (inégalité perçue), `B5010` (auto-évaluation des connaissances financières) et `B5020–B5050` (questions objectives de connaissances financières).
- Les variables de structure sont `A0010` (identifiant répondant), `A0020` (pays), `A0030` (vague). Les poids sont spécifiques aux fichiers/modules : `WGT` (Monthly), `WGT_Q` (Quarterly) et `WGT_T` (Topical). Les quintiles `B7040_QUINTILE`, `B7040_QUINTILE_Q` et `B7040_QUINTILE_T` sont des positions relatives pondérées par vague et par module, pas des mesures psychométriques.

**Pièges de codage révélés par les libellés officiels.**

- Les catégories de `C3210` ne suivent pas une échelle ordinale croissante par numéro : 1 = forte hausse, 2 = forte baisse, 3 = légère hausse, 4 = légère baisse, 5 = stabilité. Un codage naïf 1–5 comme score monotone serait erroné.
- Les grilles `C1150` et `C1152`, ainsi que `C3250` et `C3251`, ont un nombre de classes et des seuils différents. Elles doivent rester distinctes tant qu'une harmonisation documentée n'a pas été validée.
- `B4050` mesure une préférence dans un jeu de loterie précis; il ne doit pas être présenté comme une échelle générique de risque. `B4100` concerne la confiance envers les personnes en général, distincte de la confiance institutionnelle `C8010/C8011`.
- Les modalités `-888` de plusieurs variables Background sont libellées « Skipped » dans le dictionnaire. `C8010_*` utilise `-999` pour « Do not know ». Cette confirmation ne suffit pas à attribuer automatiquement la même signification à `-999` dans les variables numériques ouvertes `C6020/C6120`; leurs codes doivent encore être rapprochés du questionnaire et des spécifications de données.

**Module et pondération.** Les métadonnées séparent explicitement Background, Monthly, Monthly Non Regular, Quarterly, Quarterly Non Regular et quatre modules Topical (Cf, Ho, Lm, Cb). Les poids et quintiles ne sont pas interchangeables entre modules. Une analyse combinant Background et Monthly exige donc une vérification empirique de la clé répondant, de la cardinalité de jointure, des dates de référence et des populations admissibles; il ne faut pas fusionner les fichiers sur la seule présence de `A0010`.

**Écart de dénombrement à résoudre.** Le classeur officiel `CES_microdata_numobs.xlsx` indique 157 951 observations uniques pour le fichier Background, alors que le fichier Background audité dans le dépôt comporte 169 785 lignes. Ces deux quantités ne sont pas équivalentes par définition; l'écart de 11 834 lignes doit être expliqué par la version du fichier, les doublons, les règles de diffusion ou le périmètre du classeur avant de fixer un dénominateur analytique. Les effectifs officiels par pays et vague doivent également être rapprochés des fichiers bruts effectivement utilisés.

**Décision.** L'inventaire officiel des variables et des modalités est désormais exploitable; cela améliore la faisabilité et permet de définir des blocs candidats sans préjuger des dimensions latentes. La porte multivariée reste fermée jusqu'à la résolution de l'écart Background, la validation de la jointure et des poids, la confirmation des univers et codes spéciaux, puis l'audit de comparabilité pays-vagues. Aucune ACP, ACM, analyse factorielle, classification ni construction d'indice n'est autorisée par ce seul inventaire.


## 11. Diagnostic d'intégrité des identifiants et rapprochement Background (10 décembre 2026)

Le workflow agrégé `48545795648` s'est terminé avec succès (commit `f419814d1c091a4b7b26418fb13a8c6639502ed7`). Le diagnostic ne publie aucune valeur d'identifiant : les identifiants sont utilisés uniquement en mémoire pour calculer des agrégats.

**Résultat d'intégrité.** Dans le fichier Background présent dans le dépôt, les 169 785 lignes contiennent 169 785 identifiants non vides et distincts; aucun identifiant n'est associé à plusieurs pays. Il n'y a donc aucun doublon d'identifiant dans ce fichier et l'écart avec le chiffre officiel ne s'explique pas par des répétitions de `A0010`. Les fichiers mensuels et trimestriel ont des identifiants répétés entre observations/vagues; ces répétitions sont attendues dans une structure de panel et ne sont pas qualifiées de doublons erronés par ce diagnostic.

**Rapprochement pays.** Les effectifs bruts Background sont supérieurs aux effectifs du classeur officiel pour chacun des 11 pays. L'écart total reste de 11 834 observations (169 785 contre 157 951). Les différences par pays sont : AT +979; BE +759; DE +1 503; EL +880; ES +1 568; FI +773; FR +1 518; IE +852; IT +1 411; NL +743; PT +848. Le fait que l'écart soit réparti sur tous les pays, sans identifiants manquants ni doublons dans le fichier local, renforce l'hypothèse d'une différence de version, de date d'extraction ou de périmètre entre le CSV du dépôt et le classeur `CES_microdata_numobs.xlsx`; cette hypothèse n'est pas encore démontrée.

**Conséquence analytique.** Le fichier Background du dépôt ne doit pas être réduit artificiellement de 11 834 lignes ni son échantillon assimilé au total officiel. Le dénominateur utilisable sera défini après identification de la version exacte des deux sources et rapprochement des dates de diffusion, empreintes, notes de version et règles d'inclusion. En attendant, les analyses Background doivent être étiquetées comme portant sur le fichier local audité (169 785 répondants distincts), et toute comparaison au décompte officiel doit signaler l'écart.

**Prochaine vérification.** Auditer la provenance et les dates des fichiers CES du dépôt, rechercher une note de version ou un historique officiel expliquant l'écart, puis comparer les effectifs pays du fichier source à ceux du classeur officiel. Ensuite seulement, contrôler la cardinalité de la jointure Background–Monthly par `A0010`, pays et éventuelles variables temporelles disponibles. Aucun rapprochement individuel ne sera exporté. La porte multivariée reste fermée jusqu'à cette vérification, à l'audit des univers et des poids et à la validation des codes spéciaux.


## 12. Rapprochement avec la diffusion ECB en ligne (10 décembre 2026)

Le workflow `48546833333` a téléchargé directement depuis le site de la BCE le CSV Background courant et l'archive de métadonnées courante, puis a comparé leurs agrégats au dépôt. Exécution réussie; rapport `psychobusiness_ces_release_provenance.json` agrégé uniquement.

**Résultat décisif.** Le CSV Background présent dans le dépôt et le CSV Background téléchargé en direct depuis la BCE ont exactement les mêmes agrégats : 169 785 lignes, 169 785 identifiants distincts non vides, aucun doublon, aucun identifiant manquant, et les mêmes effectifs dans chacun des 11 pays. Les empreintes SHA-256 diffèrent, ce qui interdit de déclarer les fichiers binaires identiques, mais aucun écart de couverture ou d'intégrité d'identifiants n'est observé dans les diagnostics exécutés.

En revanche, l'archive de métadonnées téléchargée au même moment indique toujours 157 951 observations uniques dans le tableau Background. L'écart de 11 834 est donc reproduit au sein de la diffusion officielle récupérée en direct : il ne s'agit pas d'un simple décalage entre le CSV local du dépôt et le CSV actuellement publié par la BCE. Les effectifs par pays du tableau de métadonnées sont eux aussi inférieurs aux effectifs du CSV courant pour chacun des 11 pays.

**Conclusion révisée.** Le problème est désormais localisé dans l'incohérence entre le fichier CSV Background et le tableau `CES_microdata_numobs.xlsx` contenu dans l'archive de métadonnées téléchargée simultanément. Il est plausible que le tableau numobs soit obsolète ou non synchronisé avec le CSV, mais cette cause doit être confirmée par la BCE ou par une correction ultérieure des métadonnées. Le total de 157 951 ne doit pas servir de dénominateur de référence pour le CSV Background courant tant que cette incohérence subsiste. Pour les analyses fondées sur le CSV Background actuel, le périmètre observé est de 169 785 répondants distincts; cette définition et la date de récupération doivent être explicitement indiquées.

**Action de traçabilité.** Conserver dans les rapports de recherche les deux empreintes SHA-256, l'horodatage UTC de récupération, les effectifs agrégés et les URL officielles. Le workflow de provenance permet de répéter cette comparaison à chaque nouvelle diffusion. Aucune valeur d'identifiant ni donnée individuelle n'est exportée.

**Porte suivante.** La question du nombre d'observations Background est suffisamment documentée pour ne plus bloquer la description du fichier courant. En revanche, avant une fusion analytique Background–Monthly, il reste nécessaire de vérifier les clés et la cardinalité de jointure, les univers des variables, les poids et les dates de référence. Les analyses multivariées restent bloquées jusqu'à validation de ces éléments et de la comparabilité des mesures.


## 13. Contrôle agrégé de la jointure Background–Monthly (10 décembre 2026)

Le workflow combiné `48547512405` s'est terminé avec succès sur le commit `7e52f64830681f78bfa2c46f62837068f5c53614`. Les deux étapes ont réussi : audit de couverture et audit de provenance de la diffusion ECB en direct. Le rapport de couverture a été inspecté; les diagnostics de liaison sont agrégés uniquement et ne contiennent aucune valeur de `A0010`, aucune ligne individuelle ni table de correspondance.

**Résultat de la jointure testée.** La clé testée est `A0010` seule; `A0020` est conservée comme contrôle de cohérence pays, et non ajoutée à la clé. Le fichier Background contient 169 785 identifiants distincts. Les fichiers Monthly 2022–2026 contiennent 1 139 697 lignes et 158 347 identifiants distincts. Les 158 347 identifiants Monthly sont retrouvés dans Background (taux de correspondance 100,0 %); aucun identifiant Monthly n'est absent de Background. Aucun identifiant Monthly n'est associé à plusieurs pays et aucun désaccord de pays entre les observations appariées n'est détecté. Il reste 11 438 identifiants Background non observés dans les fichiers Monthly 2022–2026.

**Interprétation limitée.** Ce résultat confirme une correspondance technique complète des identifiants Monthly observés vers le fichier Background audité et une cohérence pays sur les correspondances. Il ne démontre pas que tous les répondants Background devraient figurer dans les fichiers Monthly 2022–2026 : le fichier Background est cumulatif et peut inclure des répondants ayant participé à d'autres modules, périodes ou vagues. Les 11 438 identifiants non observés dans le périmètre Monthly testé ne sont donc pas qualifiés d'anomalies. De même, le taux de 100 % ne valide pas à lui seul une fusion analytique : les univers, dates de référence, vagues, cardinalités au niveau individu-vague, règles de sélection et poids restent à documenter.

**Validation de confidentialité.** Le rapport exporte seulement les nombres agrégés ci-dessus. Les identifiants sont utilisés en mémoire pour les calculs et ne sont ni sérialisés ni publiés. Le même workflow a exécuté avec succès l'audit de provenance ECB, avec dépendances `pandas` et `openpyxl`; la comparaison live reproduit l'incohérence antérieure entre le CSV Background (169 785) et le tableau numobs des métadonnées (157 951).

**Décision.** La liaison technique par `A0010` et le contrôle de cohérence pays franchissent leur test agrégé initial. La porte autorisant les méthodes multivariées reste néanmoins fermée. La prochaine étape est l'audit des univers et de la disponibilité par module/vague, des pondérations (`WGT`, `WGT_Q`, `WGT_T`), des dates de référence et de la structure individu-vague. Une matrice analytique variable × module × vague × univers × poids devra être livrée avant toute ACP, ACM, analyse factorielle ou classification. WPIV demeure inchangé et séparé.


## 14. Résultats multivariés réalisés — mise à jour du 10 décembre 2026

Les analyses ont maintenant franchi plusieurs portes exploratoires décrites ci-dessus. Les sections antérieures qui indiquaient que la porte multivariée était entièrement fermée décrivent l'état historique au moment de l'audit ; elles sont remplacées, pour le statut courant, par les résultats ci-dessous et par la synthèse empirique dédiée : [PSYCHOBUSINESS_EMPIRICAL_SYNTHESIS.md](PSYCHOBUSINESS_EMPIRICAL_SYNTHESIS.md).

### 14.1 Structures par blocs

- Background : ACM à dix variables, 165 882 cas complets ; cinq premiers axes = 18,44 % d'inertie. Les profils de contributions split-half sont corrélés de 0,994 à 1,000. Les axes tardifs sont moins stables entre pays. Les modalités « Don't know » influencent les premiers axes.
- Monthly qualitatif : ACM pondérée sur treize items, cinq vagues (73, 76, 79, 80, 81), 19 268–20 111 cas par vague ; cinq premiers axes = 30,37–31,23 % d'inertie ; corrélations des profils temporels = 0,914–0,998.
- Confiance institutionnelle : cinq items sur les vagues 74, 77 et 80 ; alpha standardisé = 0,9392–0,9406 et PC1 = 80,56–80,91 % de variance des rangs. La redondance des items et l'invariance ordinale restent à tester.
- Probabilités : bloc MAM–ERPS à six caractéristiques sur la vague 81 ; le premier axe est principalement un axe d'incertitude ERPS commune. MAM reste une approximation par milieux de classes ; ERPS est une mesure ordinale non paramétrique.

### 14.2 Associations inter-blocs et réplication

- Vague 81 : 19 272 cas complets dans onze pays ; R² pondérés de 3,41 % à 6,95 %. Le bloc confiance/inégalité contribue le plus à l'anticipation des prix (partial R² = 2,70 %). Le bloc connaissances contribue le plus aux trois issues d'incertitude ERPS (partial R² = 2,57–2,99 %).
- Holdout aléatoire 70/30 stratifié par pays, toujours dans la vague 81 : R² pondérés de test de 2,15 % à 6,22 %. Ce résultat est un contrôle interne, pas une validation temporelle.
- Réplication sur les vagues 73, 76 et 81 : partial R² confiance/inégalité = 2,24–2,70 % pour l'anticipation des prix ; partial R² connaissances = 2,01–3,03 % pour l'incertitude ERPS. Les R² globaux restent modestes.
- Modération pays sur la vague 81 : les pentes ajustées de confiance vers l'anticipation des prix sont négatives dans les onze pays ; celles d'accord avec l'énoncé sur l'inégalité sont positives dans les onze pays ; les pentes ajustées du score descriptif de connaissance vers les trois ERPS sont négatives dans les onze pays. Les interactions n'ajoutent que 0,33–0,47 % de R² partiel. Les erreurs-types HC3 ne remplacent pas l'inférence tenant compte du plan de sondage.

### 14.3 Interprétation permise et interdite

L'ensemble constitue un soutien empirique initial à l'idée que les anticipations économiques déclarées sont associées à plusieurs caractéristiques observées des répondants, et que certains profils multivariés se reproduisent dans les blocs et périodes testés.

Il ne valide pas :
- une échelle unidimensionnelle de connaissances financières (KR-20 = 0,462) ;
- des facteurs psychologiques latents sans CFA/IRT ;
- une invariance de mesure formelle entre pays ou vagues ;
- une typologie de ménages ou un indice Psychobusiness global ;
- une prédiction individuelle forte ou une relation causale.

### 14.4 Test temporel strict ajouté

Le script `scripts/run_psychobusiness_temporal_holdout.py` et le workflow `.github/workflows/psychobusiness-temporal-holdout.yml` entraînent les modèles sur la vague 73 et les évaluent sur la vague 81. Les performances sont calculées pour l'ensemble de test, puis pour les répondants de la vague 81 absents de la vague d'entraînement. Cette seconde évaluation réduit le risque de fuite liée à la répétition des mêmes répondants. Les résultats ne sont pas considérés comme acquis avant le succès du workflow et l'inspection de l'artefact agrégé.

### 14.5 Prochaines portes obligatoires

1. Vérifier le run temporel strict et ses métriques sur l'échantillon complet et sur les nouveaux répondants.
2. Estimer des modèles de mesure ordinaux adaptés (CFA/IRT ou modèles latents catégoriels) par bloc.
3. Tester l'invariance configurationnelle, métrique puis scalaire, entre pays et vagues avant toute comparaison des moyennes latentes.
4. Réaliser une validation externe/prédictive sur des variables ou vagues non utilisées pour construire les dimensions, avec comparaison à un modèle de référence.
5. Seulement après ces étapes, tester des profils/classes latentes et la stabilité bootstrap.
6. Ne construire aucun indice global avant validation de mesure, invariance suffisante, validité convergente/discriminante et documentation de l'incertitude.

## 15. Référentiel méthodologique

Les décisions d'analyse factorielle exploratoire, de sélection des dimensions, de validation indépendante et d'invariance doivent suivre des recommandations explicites et être rapportées sans sélection opportuniste des résultats. Voir notamment Watkins (2018), *Exploratory Factor Analysis: A Guide to Best Practice* (https://doi.org/10.1177/0095798418771807), les recommandations récentes de développement et validation des mesures (https://doi.org/10.3389/fpsyg.2024.1494261), et les travaux sur l'invariance de mesure (https://pmc.ncbi.nlm.nih.gov/articles/PMC5145197/).


### 14.6 Validation hors pays — leave-one-country-out

Le workflow `.github/workflows/psychobusiness-leave-one-country-out.yml` a réussi (run [48588712241](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48588712241)). Sur les 19 272 cas complets de vague 81, chaque pays a été retiré à tour de rôle et prédit à partir des dix autres pays, sans indicatrice du pays tenu à l'écart. La référence est la moyenne pondérée des dix pays d'entraînement.

Les R² pondérés agrégés hors pays du modèle Background sont : anticipation des prix 2,43 % ; incertitude des prix 3,24 % ; anticipation des prix immobiliers −1,94 % ; incertitude immobilière 2,26 % ; anticipation des revenus −0,34 % ; incertitude des revenus 2,28 %. Les gains par rapport à la référence sont positifs pour cinq issues sur six, mais la généralisation échoue pour l'anticipation immobilière et l'anticipation des revenus.

Le R² du modèle est positif dans 7/11 pays pour l'anticipation des prix, 9/11 pour l'incertitude des prix, 2/11 pour l'anticipation immobilière, 9/11 pour l'incertitude immobilière, 4/11 pour l'anticipation des revenus et 7/11 pour l'incertitude des revenus. Les résultats d'incertitude se transportent donc mieux que certaines approximations de changement attendu. Cette validation est un test de transport interne à la CES et à la vague 81, pas une validation externe indépendante.

### 14.7 Livrables de synthèse

- [Synthèse empirique et limites](PSYCHOBUSINESS_EMPIRICAL_SYNTHESIS.md).
- [Manuscrit exploratoire CES multivarié](../manuscript/PSYCHOBUSINESS_CES_MULTIVARIATE.md).
- [Rapport Background MCA](background_mca_pilot.md).
- [Rapport des associations inter-blocs temporelles](background_monthly_temporal_associations.md).
- [Rapport des interactions pays](country_moderation_interactions_wave81.md).


### Validation de mesure ordinale — en cours

Un premier protocole CFA ordinale WLSMV a été préspécifié pour le bloc de cinq items de confiance institutionnelle (c8011_1–c8011_5), distinct de la confiance interpersonnelle Background. Il prévoit l'invariance configural, métrique et scalaire ordinale entre les onze pays en vague 80, ainsi qu'une comparaison temporelle indépendante des vagues 74, 77 et 80 par attribution d'une seule vague par répondant. Script : `scripts/run_psychobusiness_ordinal_cfa_invariance.R`; protocole : [ordinal CFA et invariance](ordinal_cfa_invariance_trust_protocol.md). Les workflows 48591202471 et 48591296076 sont en cours ; aucun résultat CFA n'est encore interprété ni intégré au manuscrit. Les catégories 0–10 ne seront pas fusionnées post-hoc.


### 14.8 Architecture gate and first cross-block test

The [architecture gate](PSYCHOBUSINESS_ARCHITECTURE_GATE.md) now distinguishes block-level measurement, shared statistical axes and validated latent psychological constructs. The first block-balanced MFA Background–Monthly wave 81 completed on run [48593858030](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593858030): N = 19,272; first-axis projected-score correlation r = 0.168 weighted and 0.191 unweighted; axes 2–5 are predominantly block-specific. No strong shared Background–probability factor is established by this pilot.

A regularized CCA workflow has been added to test whether reproducible cross-block associations remain after within-country centering, with ridge tuning inside training data, an untouched test set and within-country permutations. Its outputs are interpreted as cross-block statistical associations, not as latent psychological factors. The factor names and any composite index remain withheld until the variable structure and stability are examined.
