# Chapitre 31 — Construire une stratégie empirique : du Togo à la France

**Lot de travail — 17 décembre 2026**  
**Statut :** chapitre méthodologique en cours ; protocole de faisabilité, non résultat empirique.

## 31.1. Une discipline se construit par des tests, pas par des affirmations

L'ambition de Psychobusiness est d'étudier les mécanismes psychologiques et sociaux qui interviennent dans les comportements économiques, puis de mesurer leur contribution explicative et prédictive. La prévision financière n'en constitue qu'une application possible. Le programme scientifique doit d'abord répondre à une question plus fondamentale : les perceptions, croyances, attentes, normes, réseaux et formes de confiance apportent-ils une information qui n'est pas déjà contenue dans les ressources, les prix, les revenus, les contraintes institutionnelles et les caractéristiques démographiques ?

Cette question comporte plusieurs dimensions. Une variable subjective peut être associée à un comportement sans améliorer sa prévision. Elle peut améliorer une prédiction sans identifier un mécanisme causal. Elle peut être utile dans un pays et peu informative dans un autre. Elle peut contribuer à court terme et perdre son apport à des horizons plus éloignés. Il faut donc séparer les hypothèses plutôt que rechercher une validation globale et indifférenciée.

## 31.2. Trois structures de données, trois portées d'inférence

### 31.2.1. Coupe transversale : expliquer des différences entre unités

Une coupe transversale observe plusieurs individus ou ménages à une période donnée. Elle peut permettre d'étudier les associations entre perceptions et comportements, de comparer des profils et de tester si des variables subjectives améliorent la prédiction pour des répondants exclus de l'ajustement.

Elle ne permet pas, à elle seule, de reconstituer l'évolution d'une même personne ni de démontrer que la perception précède le comportement. La causalité inverse est plausible : une situation financière difficile peut dégrader la perception de l'économie, autant qu'une perception pessimiste peut accompagner certaines décisions.

Les analyses doivent respecter le plan de sondage : pondérations, strates, grappes, non-réponse et éventuelles corrections de population. Une séparation aléatoire des individus peut être insuffisante si les observations sont regroupées par ménage, village, région ou unité primaire. La validation doit retenir des groupes cohérents avec la population cible et le plan d'échantillonnage.

### 31.2.2. Panel : étudier des transitions intra-individuelles

Un panel suit des personnes ou ménages identifiables à plusieurs vagues. Il peut éclairer les transitions : entrée ou sortie de pauvreté, changement de statut d'emploi, évolution de l'épargne, modification des privations ou variation du bien-être.

La présence de plusieurs vagues ne garantit pas un panel exploitable. Il faut vérifier les identifiants longitudinaux, les règles de suivi, les ménages scindés ou recomposés, l'attrition, les poids longitudinaux, les périodes de référence et les changements de questionnaire. Les analyses doivent distinguer les variations au sein d'une même personne des différences entre personnes. Les effets fixes contrôlent les caractéristiques individuelles constantes non observées, mais n'éliminent pas les facteurs de confusion variant dans le temps et ne permettent pas d'estimer directement l'effet des variables strictement invariantes.

Un panel de quatre années permet d'étudier certaines transitions à l'intérieur de cette fenêtre. Il ne démontre pas une prévision individuelle à cinq ans. De même, deux vagues espacées de trois ans ne forment pas une série de prévisions mensuelles ou annuelles.

### 31.2.3. Série temporelle agrégée : prévoir des indicateurs collectifs

Une série temporelle agrégée observe un indicateur à intervalles réguliers : mensuels, trimestriels ou annuels. Elle peut permettre de tester si les perceptions collectives améliorent la prévision d'un résultat agrégé, sous réserve d'une profondeur historique suffisante, d'une définition stable et d'informations disponibles à chaque origine.

Une série agrégée ne décrit pas directement les mécanismes individuels. Un indice national de confiance n'est pas l'état psychologique d'un ménage moyen. L'inférence doit rester au niveau de l'indicateur collectif, afin d'éviter l'erreur écologique.

Les séries corrigées des variations saisonnières peuvent être révisées. Pour une véritable simulation en temps réel, chaque origine doit utiliser le millésime qui était alors disponible. Si les archives de millésimes ne sont pas accessibles, une politique de délai conservatrice peut réduire le risque de fuite, mais ne reconstitue pas intégralement l'information historique réellement connue.

## 31.3. Pourquoi Togo et France ne doivent pas être traités symétriquement

La recherche comparative ne consiste pas à imposer le même modèle et les mêmes horizons à deux pays dont les sources statistiques diffèrent.

Au Togo, l'EHCVM est une source particulièrement prometteuse pour relier les perceptions et évaluations subjectives aux conditions de vie, à la consommation, à l'emploi, à la pauvreté, aux chocs et à la sécurité alimentaire. Le dictionnaire public EHCVM 2021/22 documente dans le fichier `s20a_me_tgo2021` les variables `s20aq01` à `s20aq06` : perception de la pauvreté du pays, niveau de vie compte tenu du revenu du ménage, comparaison avec les voisins et les habitants de la capitale, rang sur une échelle de bien-être et montant minimum mensuel jugé nécessaire pour un niveau de vie décent. Ce module fournit des mesures subjectives contextualisées, mais elles ne forment pas automatiquement une échelle latente unidimensionnelle. Les contrôles économiques peuvent être construits à partir des fichiers individuels et ménages, sous réserve de vérifier les périodes de référence, les clés de fusion et les pondérations.

Une distinction essentielle concerne la structure temporelle. Les deux passages saisonniers EHCVM 2021/22 couvrent deux moitiés différentes de l'échantillon ; ils ne sont pas des observations répétées des mêmes ménages. En revanche, le fichier de couverture 2021/22 documente `PanelHH`, `s00q07d` (ménage interrogé en 2018/19), `s00q07e` (même logement), ainsi que les anciennes grappe et numéro de ménage (`s00q07f1`, `s00q07f2`). Le fichier de pondérations expose `poids` et `panel`. Ces champs signalent une possibilité de liaison entre éditions 2018/19 et 2021/22 ; ils ne prouvent pas encore que l'échantillon lié est complet, représentatif ou doté de poids longitudinaux valides. La taille du sous-panel, les ménages scindés/recomposés, l'attrition et la définition exacte du poids doivent être audités avant toute analyse de transition.

Le codebook Togo Afrobarometer R10 inspecté confirme notamment Q3 (orientation du pays), Q4A (situation économique actuelle du pays), Q4B (conditions de vie actuelles du répondant), Q5A/Q5B (comparaison avec douze mois auparavant), Q6 (anticipations économiques nationales à douze mois) et Q37A–Q37D (confiance envers différentes institutions). Ces items ne constituent pas une échelle psychologique unique : les évaluations économiques, les conditions de vie, la confiance institutionnelle et les privations doivent être analysées comme des construits distincts. R10 est une coupe transversale de 1 200 adultes interrogés du 14 au 30 novembre 2024 ; la diffusion publique postérieure au terrain (27 février 2026) interdit de traiter ces réponses comme des prédicteurs disponibles en novembre 2024 dans une simulation en temps réel. Global Findex constitue une suite de coupes répétées irrégulières, non un panel individuel. Les séries BCEAO et INSEED peuvent être étudiées indicateur par indicateur, après audit de fréquence, de profondeur, de publication et de révision.

En France, trois sources doivent être distinguées. Premièrement, le Consumer Expectations Survey (CES) de la BCE est la source microéconomique principale du WP IV : il dispose de microdonnées individuelles mensuelles, d'un identifiant de répondant permettant de relier les vagues, de poids mensuels/trimestriels et d'allocations probabilistes d'anticipations d'inflation. Le pré-protocole WP IV retient C1120 pour l'anticipation ponctuelle d'inflation, C1150/C1152 pour la distribution probabiliste, C6120 pour l'anticipation de dépenses, et C6020 comme mesure rétrospective secondaire. Il distingue explicitement l'incertitude intra-individuelle (entropie de l'allocation probabiliste) du désaccord interindividuel (dispersion des anticipations ponctuelles entre répondants). La rupture de huit à dix catégories entre C1150 et C1152 exige une partition commune documentée ; la date effective de disponibilité, les versions, l'attrition et les identifiants doivent être audités sur les fichiers réels. C6120 mesure une anticipation de dépenses, pas une dépense réalisée.

Deuxièmement, SRCV/EU-SILC offre des coupes annuelles et un suivi individuel. Depuis la refonte de 2020, le panel suit les unités pendant quatre ans ; les anciennes éditions avaient une architecture différente. La rupture de 2020 impose de séparer les périodes avant de prétendre les harmoniser. SRCV est une candidate pour les transitions individuelles de conditions de vie et de situation économique, après audit des identifiants, poids longitudinaux, attrition et périodes de référence.

Troisièmement, CAMME est une candidate pour la série temporelle agrégée mensuelle et la continuité historique avec WP III. Son panel rotatif de répondants sur trois mois ne doit pas être assimilé à un panel individuel pluriannuel. Les agrégats corrigés des variations saisonnières peuvent être révisés ; les vintages doivent être reconstitués ou les limites d'une validation pseudo-réelle explicitement reconnues.

Cette architecture est volontairement asymétrique : le CES est adapté au test distributionnel individuel de WP IV en France, l'EHCVM et Afrobarometer documentent des dimensions complémentaires au Togo, SRCV permet des transitions annuelles françaises, et CAMME apporte une série agrégée. Ces sources ne partagent ni les mêmes instruments ni les mêmes populations. Une comparaison Togo–France doit donc passer par une étude de comparabilité des items et ne pas fusionner artificiellement les microdonnées.

## 31.4. Cinq hypothèses distinctes

Le programme comparatif doit préenregistrer au moins cinq hypothèses :

- **H-EXPLAIN — contribution explicative :** les variables psychologiques et sociales apportent une contribution mesurable à l'explication des différences de comportement, au-delà des variables économiques et démographiques.
- **H-PREDICT — valeur prédictive :** leur ajout améliore les performances hors échantillon face à des modèles de référence conventionnels.
- **H-STABILITY — stabilité :** la contribution garde un signe et un ordre de grandeur suffisamment stables entre vagues, périodes ou sous-populations admissibles.
- **H-TRANSPORT — transportabilité :** certains résultats se répliquent entre pays ou sources, après audit de la comparabilité des concepts et mesures.
- **H-HORIZON — dépendance à l'horizon :** l'apport additionnel varie selon la distance temporelle et peut s'atténuer lorsque l'incertitude structurelle augmente.

Une hypothèse peut être soutenue et une autre non. Une relation explicative ne prouve pas un gain prédictif. Un gain prédictif ne prouve pas la causalité. Une réplication partielle ne valide pas un facteur psychologique universel.

## 31.5. Construire des modèles concurrents équitables

Pour chaque cible, les comparaisons doivent être réalisées sur les mêmes unités, les mêmes périodes, les mêmes origines et les mêmes fenêtres de cible.

- **B0 — référence naïve :** persistance, moyenne historique, référence saisonnière ou autre règle simple adaptée à la cible.
- **B1 — référence économique :** variables économiques et démographiques conventionnelles disponibles à l'origine.
- **P1 — apport psychologique minimal :** B1 augmenté d'un ensemble préspécifié de mesures subjectives.
- **P2 — enrichissement mesuré :** P1 augmenté de dimensions de dispersion, de désaccord ou de mesures sociales définies à l'avance.
- **P3 — interactions et non-linéarités :** modèle plus flexible dont le réglage est intégralement effectué à l'intérieur des fenêtres d'entraînement.

Les modèles doivent partager les mêmes cibles observées et les mêmes cas. Les transformations, imputations, sélections de variables, calibrations et réglages sont appris uniquement dans les données d'entraînement. Les références naïves ne sont jamais supprimées parce qu'un modèle plus complexe semble plus séduisant.

Les scores doivent être adaptés à la cible : MAE et RMSE pour les erreurs numériques, log-loss ou Brier pour les probabilités, métriques de calibration lorsque les probabilités sont émises. Les différences appariées, l'incertitude et la dépendance entre origines doivent être rapportées. Un score de compétence positif n'a de sens que par rapport à une référence explicitement définie.

## 31.6. Définir les horizons avant l'estimation

Les conventions de travail sont :
- court terme : 3 à 12 mois ;
- moyen terme : 1 à 3 ans ;
- long terme : au-delà de 3 ans.

Les horizons opérationnels H12, H24, H36 et H60 peuvent être utilisés lorsque les données le permettent. Ils ne sont pas automatiquement valides pour toutes les sources. Une coupe transversale isolée ne permet pas de valider un horizon temporel. Un panel de quatre vagues annuelles ne suffit pas à démontrer une prévision H60 individuelle. Une série agrégée mensuelle longue peut autoriser un test H60, mais seulement si les origines, les cibles, les millésimes et la profondeur historique sont disponibles.

Il faut distinguer la durée de l'horizon de la période d'apprentissage. Une prévision à cinq ans peut être évaluée à partir d'une longue histoire mensuelle, mais elle exige plusieurs origines historiques indépendantes et une inférence tenant compte des fenêtres cibles qui se chevauchent.

## 31.7. La comparabilité internationale est une hypothèse

Deux questionnaires qui utilisent les mots « confiance », « situation financière » ou « avenir » ne mesurent pas nécessairement le même construit. La correspondance doit être établie au niveau des items : formulation exacte, langue, traduction, modalités, population, unité, période de rappel, mode de collecte, plan de sondage et méthode de construction.

L'invariance de mesure et le fonctionnement différentiel des items doivent être testés lorsque les instruments et les effectifs le permettent. En cas d'échec ou d'information insuffisante, les analyses nationales doivent être conduites séparément et comparées avec prudence. Il est préférable de conclure que deux mesures ne sont pas directement comparables plutôt que de fabriquer un score commun artificiel.

## 31.8. Le calendrier de disponibilité est une propriété de la variable

Une donnée est caractérisée non seulement par sa valeur et sa période de référence, mais aussi par la date à laquelle elle devient accessible. Une enquête peut mesurer une situation en novembre et ne diffuser ses microdonnées que l'année suivante. Une série macroéconomique peut être publiée avec retard puis révisée. Une donnée administrative peut être disponible dans un millésime différent de sa période de référence.

Pour chaque prédicteur, le protocole enregistre la date de terrain, la période de référence, la date de première publication, la version utilisée, les révisions et la disponibilité à chaque origine. Si ces informations sont inconnues, le prédicteur est exclu d'une revendication de prévision en temps réel. Les données publiées après l'origine ne sont pas rétroactivement considérées comme connues.

## 31.9. Résultats possibles et règles de conclusion

Le protocole doit accepter quatre issues :
1. **Contribution soutenue :** gain ou association compatible avec les critères préenregistrés, robuste et suffisamment précis.
2. **Contribution faible ou non pertinente :** effet détectable mais inférieur au seuil d'importance pratique.
3. **Contribution non soutenue :** résultats nuls, défavorables ou instables dans les conditions testées.
4. **Résultat indéterminé :** données, puissance, qualité de mesure ou accès insuffisants pour conclure.

Le résultat indéterminé n'est pas un succès. Un résultat négatif n'est pas un échec du programme : il réduit l'espace des mécanismes plausibles et protège contre les affirmations excessives. Le livre doit présenter les quatre issues avec la même rigueur.

## 31.10. Programme de travail prioritaire

La séquence la plus réaliste est la suivante :

1. Finaliser les registres de sources, questionnaires, dictionnaires, plans de sondage, accès et droits.
2. Cartographier les variables exactes et vérifier les périodes de référence, les codes de non-réponse et les pondérations.
3. Lancer d'abord PBM-TOGO-001 sur l'EHCVM 2021/22 : tester si les évaluations subjectives s20aq01–s20aq06 améliorent, hors échantillon et au-delà des fondamentaux économiques, la prédiction de l'indicateur de bien-être pcexp. La validation doit retenir des grappes entières et exclure les composantes qui construisent mécaniquement la cible. Conduire ensuite une analyse transversale Afrobarometer R10 distincte ; ne pas fusionner les deux enquêtes. Une comparaison Togo–France ne sera envisagée qu'après audit de comparabilité des mesures.
4. Vérifier le suivi SRCV post-2020 et le sous-panel EHCVM avant les modèles de transition.
5. Construire une étude temporelle agrégée à partir de CAMME, avec B0/B1/P1/P2/P3 et un audit des millésimes.
6. Répliquer les analyses et publier les résultats nuls, négatifs ou instables.
7. N'assembler le manuscrit complet qu'après vérification des références, des résultats et de la cohérence des chapitres.

## 31.11. Conclusion

La construction scientifique de Psychobusiness ne dépend pas de la quantité de variables psychologiques ajoutées à un modèle, mais de la capacité à démontrer ce qu'elles apportent, dans quelles conditions, pour quelles populations, à quel niveau d'analyse et avec quelle incertitude. Les données transversales, les panels et les séries temporelles répondent à des questions différentes. Leur distinction n'est pas une contrainte administrative : elle détermine la nature même des conclusions possibles.

L'ambition est donc de construire une science empirique cumulative, capable de montrer aussi bien quand les facteurs psychologiques et sociaux améliorent l'explication ou la prévision que lorsqu'ils n'apportent rien de mesurable. C'est cette capacité de réfutation, de réplication et de limitation des conclusions qui pourra progressivement donner une assise scientifique au programme.


## Références documentaires de départ

Les références suivantes étayent les caractéristiques institutionnelles et méthodologiques des sources. Elles ne remplacent pas l'examen des questionnaires, dictionnaires et rapports de pondération de chaque millésime.

- Insee. *Enquête mensuelle de conjoncture auprès des ménages (CAMME) — description de la source*. https://www.insee.fr/fr/metadonnees/source/serie/s1208
- Insee. *CAMME — documentation méthodologique*. https://www.insee.fr/fr/metadonnees/source/serie/s1208/documentation-methodologique
- Insee. *CAMME — traitement statistique*. https://www.insee.fr/fr/metadonnees/source/serie/s1208/processus-statistique
- Insee. *SRCV 2025 — présentation statistique*. https://www.insee.fr/fr/metadonnees/source/operation/s2277/presentation
- Insee. *SRCV 2025 — traitement statistique et documents de collecte*. https://www.insee.fr/fr/metadonnees/source/operation/s2277/processus-statistique
- Insee. *SRCV — présentation de l'enquête et suivi en panel*. https://www.insee.fr/fr/information/4230346
- World Bank Microdata Library. *EHCVM Togo 2021/22 — catalogue et documentation*. https://microdata.worldbank.org/catalog/6521
- Afrobarometer. *Survey resources — Togo*. https://www.afrobarometer.org/surveys-and-methods/survey-resources/


## Complément documentaire — WP IV et codebook Afrobarometer R10

- European Central Bank. *Consumer Expectations Survey — Microdata Guide*, version 10 (référence de travail citée dans le pré-protocole WP IV ; vérifier la dernière version et les conditions de diffusion avant analyse).
- Tété Etonam Kondo. *WP IV — Protocole empirique révisé : Des attentes individuelles aux distributions collectives*, pré-protocole v0.2, décembre 2026 (document de travail interne du programme).
- Afrobarometer. *Round 10 Survey in Togo — Data Codebook*, préparé en juillet 2025 ; questionnaire français révisé le 13 novembre 2024. Les codes Q3, Q4A, Q4B, Q5A, Q5B, Q6, Q7A et Q37A–Q37D sont repris du codebook Togo fourni au projet.

- INSEED / World Bank Microdata Library. *EHCVM Togo 2021–2022*, catalogue et métadonnées : https://microdata.worldbank.org/catalog/6279
- INSEED / World Bank Microdata Library. *EHCVM 2021–2022 — dictionnaire du module de pauvreté subjective* : https://microdata.worldbank.org/catalog/6279/data-dictionary/F38
- INSEED / World Bank Microdata Library. *EHCVM 2021–2022 — fichier de couverture et identifiants de liaison* : https://microdata.worldbank.org/catalog/6279/data-dictionary/F1
- INSEED / World Bank Microdata Library. *EHCVM 2021–2022 — dictionnaire des pondérations* : https://microdata.worldbank.org/catalog/6279/data-dictionary/F55
- INSEED / World Bank Microdata Library. *EHCVM Togo 2018–2019*, catalogue et documentation : https://microdata.worldbank.org/catalog/4298


## Complément méthodologique — statut du panel EHCVM Togo

Une lecture plus fine des métadonnées EHCVM 2021/22 impose de préciser le statut du suivi des ménages. Le dictionnaire version 02 classe explicitement 4 377 lignes comme « ménage panel » (`PanelHH=1`) et 2 085 comme « ménage non-panel » (`PanelHH=0`). Ces effectifs sont des comptages du fichier public et ne doivent pas être interprétés comme des estimations de population ni comme un nombre de liaisons exactes déjà vérifiées.

Une divergence documentaire doit être résolue avant toute analyse longitudinale : les pages de détail consultées pour les variables de rappel de l'édition 2021/22 (version 01 du dictionnaire) affichent 1 941 valeurs renseignées pour les anciens identifiants de grappe et de ménage (`s00q07f1`, `s00q07f2`) et 2 077 réponses valides pour la question sur l'occupation du même logement (`s00q07e)). Ces effectifs ne coïncident pas avec les 4 377 observations classées panel dans la version 02. Il faut donc vérifier la définition de `PanelHH`, les versions des fichiers et les règles de collecte avant de fixer l'échantillon longitudinal.

Le protocole empirique doit en conséquence distinguer trois objets :
1. le flag administratif/de classification `PanelHH` ;
2. la déclaration d'interview en 2018/19 et les identifiants historiques rappelés ;
3. l'appariement exact, univoque et contrôlé entre les deux éditions.

Le nombre de ménages appariés ne sera annoncé qu'après l'audit des fichiers autorisés, des clés anciennes, des doublons et des éventuelles scissions/recompositions. La continuité du logement ne suffit pas à établir la continuité du ménage ou du répondant.

Enfin, les deux passages saisonniers 2021/22 couvrent deux moitiés de l'échantillon : ils ne constituent pas des observations répétées des mêmes ménages au sein de l'année. Le panel potentiel est inter-édition (2018/19–2021/22), pas saisonnier intra-annuel. Cette distinction conditionne la définition des transitions et des poids.

Références complémentaires :
- World Bank Microdata Library, EHCVM Togo 2021/22, modalités `PanelHH` : https://microdata.worldbank.org/catalog/6279/variable/F1/V4?name=PanelHH
- World Bank Microdata Library, `s00q07e` : https://microdata.worldbank.org/catalog/6279/variable/V15
- World Bank Microdata Library, `s00q07f1` et `s00q07f2` : https://microdata.worldbank.org/catalog/6279/data-dictionary/F1


## 31.10. Précision opérationnelle du pilote EHCVM PBM-TOGO-001

Le premier test EHCVM doit respecter une distinction supplémentaire entre l'unité de résultat et l'unité de réponse. `pcexp` est une mesure de bien-être au niveau du ménage, tandis que le module de pauvreté subjective recueille la réponse d'une personne sélectionnée dans le ménage (`s20q00`). L'analyse porte donc sur la capacité d'une réponse individuelle sélectionnée à informer la prédiction du bien-être du ménage auquel elle appartient. Elle ne mesure pas la psychologie de chaque membre du ménage. La clé reliant `s20q00` au roster individuel, l'unicité de la réponse par ménage et le processus de sélection doivent être vérifiés avant estimation. Les caractéristiques du répondant sélectionné et celles du chef de ménage doivent être conservées séparément.

Les six items subjectifs ne doivent pas être fusionnés dans un score global par commodité. Le test primaire porte sur l'auto-évaluation du niveau de vie compte tenu du revenu (`s20aq02`). Les comparaisons avec les voisins et la capitale (`s20aq03`, `s20aq04`), la position sur l'échelle de bien-être (`s20aq05`) et le montant minimum jugé nécessaire (`s20aq06`) constituent des dimensions secondaires distinctes. La perception que le pays est pauvre (`s20aq01`) est une perception macro et doit être traitée séparément. La proximité conceptuelle de `s20aq02` avec la consommation mesurée par `pcexp` rend indispensable une interprétation prudente : un gain prédictif montrerait une information déclarative complémentaire, non un mécanisme causal.

La validation par grappes exige des identifiants de PSU et des strates officielles authentifiés. Une région croisée avec le milieu urbain/rural ne doit pas être substituée à une strate sans preuve documentaire. Tant que les éléments du plan de sondage et les règles de variance ne sont pas réconciliés, aucune incertitude dite « design-based » ne doit être annoncée. Les imputations, transformations, encodages, sélections de variables et réglages doivent être appris exclusivement dans les données d'entraînement ; les modèles doivent partager exactement les mêmes ménages de test et les mêmes poids d'évaluation.

Enfin, PBM-TOGO-001 est une épreuve de généralisation prédictive transversale entre ménages d'une même enquête. Même positive, elle ne constitue ni une prévision temporelle, ni une trajectoire à un, deux ou trois ans, ni une preuve de causalité psychologique. La formule exacte et l'unité de `pcexp`, les clés, les poids, les PSU et les strates restent des critères bloquants. En l'absence de microdonnées acquises et d'audit achevé, le statut du pilote demeure « protocole de faisabilité ».


### Vérification documentaire complémentaire du plan EHCVM

La Version 02 du DDI public précise que le module de pauvreté subjective compte 6 462 ménages et que `s20q00` est numérique, avec des valeurs observées documentées de 1 à 16. Le DDI ne fournit toutefois pas les libellés de ces valeurs. Il serait prématuré de traiter cette variable comme un identifiant individuel confirmé : elle doit être rapprochée du questionnaire et du roster avant toute jointure. Le fichier welfare expose de son côté `hhweight`, `grappe`, `menage`, `vague`, `month`, `zae`, `region`, `milieu` et plusieurs déflateurs. La documentation de l'échantillonnage décrit 540 zones de dénombrement et 12 ménages par zone, puis une répartition des ménages entre deux vagues saisonnières. Ces éléments confirment l'intérêt d'une validation groupée par PSU, mais ne suffisent pas à identifier les strates de variance ni à reproduire toutes les estimations design-based.

Le rapport technique INSEED 2018/19 décrit historiquement une formule de bien-être qui divise la consommation annuelle totale par la taille du ménage et par des déflateurs temporel et spatial. Le DDI 2021/22 expose plusieurs variantes de déflateurs. La formule historique éclaire la logique de construction, mais la version 2021/22 doit être auditée séparément avant de figer la cible `pcexp`. Le nombre identique de lignes dans les fichiers subjectif et welfare ne prouve pas, à lui seul, une fusion correcte.

Sources de contrôle : DDI EHCVM Version 02 (modules subjectif, couverture et welfare), description officielle de l'échantillonnage et rapport méthodologique INSEED 2018/19. Les métadonnées sont documentaires ; elles ne remplacent ni les microdonnées autorisées ni leur audit.
