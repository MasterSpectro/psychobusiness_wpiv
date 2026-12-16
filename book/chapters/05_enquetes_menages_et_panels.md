# Chapitre 5 — Enquêtes de ménages et données de panel : possibilités et pièges

*Version de travail — lot 5 du livre. Les références bibliographiques et les renvois aux jeux de données du programme seront audités avant compilation.*

## 5.1. Une enquête n'est pas un simple tableau de réponses

Une enquête de ménages est un dispositif de production de données. Les manuels de méthodologie d'enquête et d'échantillonnage rappellent que la qualité d'une estimation dépend du plan, de la collecte et du traitement, pas seulement du nombre de réponses (Groves et al., 2009 ; Lohr, 2021). Les réponses observées dépendent de la population cible, de la base de sondage, du plan de sélection, du questionnaire, du mode de collecte, du calendrier, de la non-réponse et des procédures de traitement.

Un fichier contenant des milliers de lignes ne garantit donc pas que les observations représentent la population souhaitée. Le volume de données ne remplace ni la qualité du plan ni la documentation de sa réalisation.

Pour Psychobusiness, cette distinction est essentielle. Les mesures de connaissance, de perception, de confiance et d'anticipation sont souvent recueillies par questionnaire. Leur analyse doit tenir compte à la fois du processus de réponse et du processus d'échantillonnage. Une erreur dans l'un ou l'autre peut affecter les moyennes, les dispersions, les corrélations et les modèles prévisionnels.

## 5.2. Population cible, base de sondage et unité d'échantillonnage

La population cible est l'ensemble auquel le chercheur souhaite généraliser ses résultats. Elle doit être définie par des critères précis : personnes ou ménages, territoire, âge, statut de résidence et période de référence.

La base de sondage est le dispositif à partir duquel les unités peuvent être sélectionnées. Elle peut être constituée de listes administratives, de recensements, d'aires géographiques ou de combinaisons de sources. Une base incomplète peut exclure certains groupes ; une base contenant des doublons peut donner à certaines unités une probabilité de sélection excessive.

L'unité d'observation n'est pas nécessairement l'unité d'échantillonnage. Une enquête peut sélectionner des zones, puis des ménages, puis une personne au sein de chaque ménage. Les probabilités de sélection et les poids doivent refléter ces étapes.

Il faut également distinguer l'unité d'analyse et l'unité d'inférence. Un modèle peut utiliser des réponses individuelles, mais viser une moyenne nationale ou une relation entre pays. La documentation doit préciser le niveau auquel chaque estimation est interprétée.

## 5.3. Plans probabilistes et probabilités de sélection

Dans un échantillonnage probabiliste, chaque unité de la population cible possède une probabilité de sélection connue ou calculable, généralement positive. Cette propriété permet de construire des estimateurs tenant compte du plan.

Les plans peuvent être :
- aléatoires simples ;
- stratifiés ;
- en grappes ;
- à plusieurs degrés ;
- systématiques ;
- combinés.

La stratification peut améliorer la précision ou garantir la représentation de sous-populations importantes. L'échantillonnage en grappes peut réduire les coûts, mais les unités d'une même grappe tendent parfois à se ressembler, ce qui affecte la variance. Les plans à plusieurs degrés exigent de prendre en compte les probabilités de sélection à chaque étape.

Un échantillon de convenance ou un panel en ligne volontaire ne devient pas probabiliste par le seul fait qu'il est grand. Des procédures de calibration ou de pondération peuvent corriger certains déséquilibres observés, mais elles ne garantissent pas l'absence de biais lié à des facteurs non mesurés.

## 5.4. Poids d'enquête : rôle et limites

Le poids de base d'une unité est généralement lié à l'inverse de sa probabilité de sélection. Il représente le nombre d'unités de la population que l'observation contribue à représenter dans l'estimation.

Les poids peuvent ensuite être ajustés pour tenir compte :
- de la non-réponse ;
- de la couverture imparfaite ;
- de la calibration sur des totaux connus ;
- du post-stratification ;
- d'autres corrections prévues par le producteur de l'enquête.

Ces ajustements ne doivent pas être reconstruits à partir d'une intuition. Il faut utiliser les variables et les méthodes documentées par le producteur, ou expliciter toute correction supplémentaire.

Un poids ne rend pas automatiquement un estimateur sans biais. Il corrige certaines différences de représentation sous des hypothèses qui doivent être discutées. Si la non-réponse dépend de caractéristiques non observées liées au phénomène étudié, une pondération basée uniquement sur les variables disponibles peut laisser subsister un biais.

Les poids extrêmes peuvent aussi augmenter la variance. Le trimming ou la winsorisation peut réduire cette instabilité, mais modifie l'estimateur et introduit un compromis biais-variance. Toute modification doit être préspécifiée ou présentée comme une analyse de sensibilité.

## 5.5. Strates, grappes et variance d'échantillonnage

La variance d'une estimation dépend du plan de sondage. Les méthodes d'analyse des enquêtes complexes doivent intégrer les strates, grappes et poids selon le plan effectivement utilisé (Lumley, 2010). Deux échantillons de même taille peuvent fournir des précisions différentes selon la stratification, le regroupement, les probabilités de sélection et les corrections appliquées.

La variance de Kish fondée sur les poids est parfois utilisée comme indicateur descriptif de taille effective. Elle ne remplace pas une variance complète tenant compte des strates et des unités primaires de sondage. La taille effective ne doit donc pas être interprétée comme le nombre réel d'observations indépendantes.

Les erreurs-types robustes ordinaires ne corrigent pas automatiquement tous les éléments d'un plan complexe. Lorsque les strates et les grappes sont disponibles, elles doivent être intégrées à l'estimation de variance selon une méthode adaptée.

Les corrections de population finie peuvent être pertinentes lorsque la fraction échantillonnée est importante. Leur usage dépend du plan et de l'estimateur ; elles ne doivent pas être ajoutées arbitrairement.

## 5.6. Poids répliqués : BRR, jackknife et bootstrap d'enquête

Certains producteurs fournissent des poids répliqués afin de permettre l'estimation de la variance. Chaque réplication correspond à une perturbation de l'échantillon ou des poids construite selon un schéma défini.

Les familles de méthodes comprennent notamment :
- balanced repeated replication (BRR) ;
- Fay-BRR ;
- jackknife ou delete-a-group jackknife ;
- bootstrap adapté au plan.

Les formules de variance dépendent du schéma, du nombre de réplications, des facteurs globaux et individuels et de la convention de centrage. Les méthodes pratiques de conception et de pondération documentent ces procédures et leurs hypothèses (Valliant, Dever & Kreuter, 2018). Il n'existe pas un facteur universel applicable à toutes les matrices de poids répliqués.

Le chercheur doit consulter la documentation officielle et conserver les métadonnées associées. Une covariance calculée avec des facteurs erronés peut produire une précision artificielle.

Le module PPM V1.2 introduit une interface logicielle générique dans laquelle le facteur global, les facteurs de réplication, la convention de centrage et le nom du schéma doivent être fournis explicitement. Il ne déduit pas automatiquement les paramètres BRR, Fay, jackknife ou bootstrap. Le module doit être confronté à des poids répliqués réels avant toute utilisation inférentielle.

## 5.7. Non-réponse et données manquantes

La non-réponse totale correspond à l'absence d'entretien ou de réponse d'une unité sélectionnée. La non-réponse partielle concerne certaines questions ou certains modules.

Les mécanismes de données manquantes sont souvent décrits en trois catégories :
- MCAR : absence indépendante des données observées et non observées ;
- MAR : absence conditionnellement indépendante des valeurs manquantes, compte tenu des variables observées ;
- MNAR : absence dépendant encore des valeurs non observées après conditionnement.

Ces catégories sont des hypothèses de modélisation, pas des propriétés directement lisibles dans un fichier. Les données ne permettent généralement pas de distinguer définitivement MAR et MNAR sans informations supplémentaires ou analyses de sensibilité.

La suppression des lignes incomplètes peut réduire la taille d'échantillon et modifier la composition. L'imputation simple par moyenne peut réduire artificiellement la variance et déformer les relations. Les méthodes d'imputation multiple ou de pondération par probabilité de réponse peuvent être pertinentes, mais elles reposent elles aussi sur des hypothèses.

Pour les mesures psychologiques, les réponses « ne sait pas », « refuse », « sans objet » et les non-réponses techniques doivent être distinguées lorsque le questionnaire le permet. Les traiter comme une catégorie neutre peut transformer une absence d'information en position déclarée.

## 5.8. Échantillons transversaux répétés et panels longitudinaux

Une enquête transversale observe une population à une date ou période donnée. Une enquête transversale répétée réalise des observations comparables à plusieurs dates, sans nécessairement interroger les mêmes personnes.

Un panel longitudinal suit les mêmes unités au fil du temps. Il permet d'étudier les changements individuels, mais expose à l'attrition, aux effets de panel et aux changements de mesure.

Ces dispositifs ne répondent pas aux mêmes questions. Une hausse de la moyenne nationale entre deux vagues transversales peut provenir d'un changement de composition ou d'une évolution des réponses. Un panel permet de séparer plus directement les changements au sein des personnes et les différences entre personnes, mais la perte de participants peut créer une sélection.

L'attrition doit être documentée : qui quitte le panel, à quel moment et pour quelles raisons ? Les poids longitudinaux, les modèles d'attrition et les analyses de sensibilité doivent suivre la documentation de l'enquête.

Les échantillons transversaux répétés et les panels peuvent être complémentaires. Ils ne doivent pas être fusionnés sans harmonisation des populations, des calendriers, des poids et des instruments.

## 5.9. Harmonisation des vagues et comparabilité des instruments

Une variable portant le même nom dans deux vagues n'est pas nécessairement identique. Les catégories peuvent changer, les questions peuvent être reformulées, les modalités de collecte peuvent évoluer et les filtres de questionnaire peuvent être modifiés.

L'harmonisation doit conserver :
- le texte et la version de chaque item ;
- les modalités de réponse ;
- les règles de recodage ;
- les unités et périodes de référence ;
- les filtres et conditions d'éligibilité ;
- le mode de collecte ;
- les dates de terrain ;
- les changements de plan de sondage.

Une table de correspondance peut aider à rapprocher les variables, mais elle ne doit pas masquer les différences de contenu. Lorsque la comparabilité est partielle, il faut limiter l'analyse aux dimensions réellement communes ou traiter les ruptures explicitement.

Pour les construits latents, l'harmonisation statistique ne remplace pas les tests d'invariance de mesure. Les comparaisons de scores exigent que les items aient un fonctionnement suffisamment comparable.

## 5.10. Confidentialité, accès et reproductibilité

Les données d'enquête peuvent contenir des informations sensibles ou permettre une ré-identification lorsqu'elles sont croisées. Les règles d'accès, les licences, les conditions d'utilisation et les exigences de confidentialité doivent être vérifiées avant tout traitement.

La reproductibilité ne signifie pas publier les microdonnées. Elle peut reposer sur :
- un manifeste des sources et versions ;
- les scripts de préparation et d'analyse ;
- les dictionnaires de variables ;
- les paramètres et graines aléatoires ;
- les journaux d'exécution ;
- les résultats agrégés autorisés ;
- des contrôles empêchant la publication de cellules trop petites ou de sorties identifiantes.

Les fichiers de données ne doivent pas être copiés vers un dépôt public ou un artifact CI sans autorisation explicite. Les artifacts de workflow doivent être contrôlés, limités aux sorties nécessaires et dotés d'une durée de conservation adaptée.

## 5.11. Application à Psychobusiness et PPM

Avant d'utiliser une enquête réelle pour évaluer les modèles PPM, il faut obtenir et documenter :
1. le questionnaire et ses versions ;
2. la population cible et la couverture ;
3. les probabilités de sélection ou les poids officiels ;
4. les strates et unités primaires, ou les poids répliqués ;
5. les ajustements de non-réponse ;
6. les variables et règles de calibration ;
7. les périodes de terrain et dates de disponibilité des données ;
8. la structure longitudinale éventuelle ;
9. les restrictions d'accès et de publication.

Pour chaque vague, les indicateurs psychométriques doivent être calculés selon les règles définies à l'avance. Les réplications officielles peuvent ensuite fournir les covariances entre moyenne, dispersion et asymétrie. Lorsque les unités sont suivies dans le temps, les réplications doivent préserver l'alignement intertemporel afin de construire une covariance conjointe.

Le moteur PPM ne doit jamais utiliser des données publiées après l'origine de prévision. La validation doit respecter les dates réelles de disponibilité, et pas seulement les dates de référence des variables.

Aucune donnée réelle ne doit être déclarée « validée » tant que les métadonnées du plan, la qualité des mesures, les règles de confidentialité et les tests de transportabilité ne sont pas examinés.

## 5.12. Conclusion

Une enquête est un processus d'observation construit, et non une fenêtre parfaite sur la population. Les poids, strates, grappes, non-réponses, changements de questionnaire et pertes de panel déterminent la portée des estimations.

Pour Psychobusiness, la rigueur commence avant la régression. Comprendre comment les données ont été produites est indispensable pour interpréter les indicateurs psychologiques, estimer leur incertitude et évaluer les modèles prédictifs. Sans cette documentation, la sophistication mathématique ne peut garantir la validité de l'inférence.

## Références bibliographiques — métadonnées vérifiées

- Groves, R. M., Fowler, F. J., Couper, M. P., Lepkowski, J. M., Singer, E., & Tourangeau, R. (2009). *Survey Methodology* (2nd ed.). Hoboken, NJ: Wiley.
- Lohr, S. L. (2021). *Sampling: Design and Analysis* (3rd ed.). Boca Raton, FL: CRC Press.
- Lumley, T. (2010). *Complex Surveys: A Guide to Analysis Using R*. Hoboken, NJ: Wiley. https://doi.org/10.1002/9780470580066
- Valliant, R., Dever, J. A., & Kreuter, F. (2018). *Practical Tools for Designing and Weighting Survey Samples* (2nd ed.). Cham: Springer. https://doi.org/10.1007/978-3-319-93632-1

Les métadonnées bibliographiques ont été confrontées aux pages éditeurs et notices de catalogue. Les textes intégraux n'ont pas tous été consultés ; les références ne valent pas revue systématique.
