# Contrat de cible collective CES — Psychobusiness

**Date :** 26 décembre 2026  
**Statut :** spécification candidate à auditer ; aucune estimation ou performance empirique nouvelle.  
**Périmètre :** modèle collectif prioritaire ; France-CES comme terrain candidat, non définitivement sélectionné.  
**Protection :** aucune modification des analyses confirmatoires WPIV/CES ; aucune microdonnée ajoutée.

## 1. Décision de modélisation

Le premier modèle Psychobusiness doit prévoir des **statistiques de distribution collective**, et non les réponses futures de personnes prises séparément.

La cible candidate est la distribution des anticipations de variation des dépenses des ménages dans le Consumer Expectations Survey (CES) de la BCE. Le guide CES publié le 23 octobre 2026 documente C6110 (attente qualitative), C6120 (attente numérique en pourcentage) et C6130 (tranches). C6120 est mensuelle, porte sur le changement attendu des dépenses du ménage au cours des douze mois suivants, accepte −100 à +100 et code −999 pour « ne sait pas ». Lorsque C6110 indique « inchangé », C6120 peut être automatiquement renseigné à zéro.

Sources officielles consultées le 26 décembre 2026 :
- https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
- https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.et.pdf

## 2. Estimand collectif

Pour le pays c et la vague t, soit Y_it la réponse C6120 valide du ménage i et w_it son poids CES. La distribution pondérée empirique est :

F_ct(y) = Σ_i w_it 1(Y_it ≤ y) / Σ_i w_it.

Construire séparément :
- moyenne pondérée μ_ct et médiane q50_ct ;
- quantiles q10_ct et q90_ct, et dispersion robuste q90_ct − q10_ct ;
- écart-type pondéré, en complément ;
- parts pondérées hausse/stabilité/baisse selon les modalités officielles C6110 ;
- taux de réponses « ne sait pas », taux de validité et effectif efficace, comme diagnostics de mesure.

Ne pas traiter les lignes répondants comme autant d'observations temporelles indépendantes. Le modèle prédit une série de statistiques agrégées par vague. Les identifiants individuels ne sont pas des prédicteurs. Le panel répondant peut alimenter des analyses de sensibilité de composition, sans devenir l'unité de prévision principale.

## 3. Deux horizons à ne pas confondre

C6120 demande une anticipation portant sur les douze mois suivants. Le premier test proposé est une **prévision à une vague d'avance** : avec l'information effectivement disponible à la date t, prévoir les statistiques collectives de la vague t+1. La cible est donc la distribution des anticipations à douze mois déclarées au mois suivant.

Prévoir les dépenses réellement réalisées douze mois plus tard est une autre étude : elle exige une mesure indépendante de dépenses réalisées. C6120 ne peut pas être utilisé à la fois comme prédicteur et comme preuve de réalisation des dépenses annoncées.

## 4. Comparateurs

Tous les modèles doivent utiliser exactement les mêmes pays-vagues, origines et horizons.

| Modèle | Information disponible à l'origine t | Rôle |
|---|---|---|
| B0 | Dernière valeur disponible de la statistique cible | Persistance naïve |
| B1 | Retards de la cible et calendrier/saisonnalité admissibles | Référence temporelle |
| B2 | B1 + variables macroéconomiques publiées et disponibles à t | Référence économique |
| P1 | Retards d'autres statistiques collectives d'anticipations et de dispersion | Signal subjectif collectif |
| P2 | B2 + P1 | Valeur ajoutée candidate de Psychobusiness |

Chaque prédicteur doit avoir une date de disponibilité documentée. Ne jamais utiliser une donnée publiée après l'origine t, même si sa période de référence est antérieure. Les agrégats CES de la vague t ne sont admissibles que s'ils étaient réellement disponibles au moment où la prévision est réputée émise.

## 5. Validation temporelle

1. Vérifier le calendrier de terrain officiel des vagues ; ne pas déduire les dates uniquement du numéro de vague.
2. Vérifier les effectifs français valides, modalités, poids et changements de questionnaire par vague.
3. Fixer les premières origines et la taille minimale d'entraînement avant de calculer les scores.
4. Utiliser une validation à origine glissante ou fenêtre croissante ; toutes les transformations et sélections sont ajustées uniquement sur le passé.
5. Réserver un bloc chronologique final, non utilisé pour choisir variables ou hyperparamètres.
6. Conserver les mêmes origines et observations cibles entre modèles.
7. Rapporter MAE/RMSE pour les statistiques numériques, erreurs des parts, gains absolus/relatifs, incertitude des différences, calibration, couverture et largeur des intervalles prédictifs.
8. Conserver les échecs, les origines impossibles et les cas où P2 dégrade les références.

Le nombre exact de vagues françaises utilisables doit être établi à partir de l'inventaire de fichiers et de la métadonnée officielle. L'audit local existant couvre les fichiers mensuels 2022–2026, soit les vagues 25–81 (57 vagues) ; cela ne signifie pas que le CES français ne commence qu'en 2022, puisque la France appartient au groupe initial depuis 2020. La couverture et l'accès aux vagues antérieures doivent être vérifiés avant de fixer le nombre total de points. Même si les microdonnées contiennent beaucoup de répondants par vague, cela n'augmente pas le nombre d'observations temporelles indépendantes. Le premier essai doit donc être parcimonieux ; les modèles à forte dimension et interactions nombreuses sont proscrits sans justification et validation imbriquée convaincantes.

Le poids seul ne suffit pas à calculer une variance design-based. Sans informations officielles de plan, un bootstrap naïf des répondants ne doit pas être présenté comme un intervalle de sondage valide.

## 6. Stabilité collective et ruptures

L'agrégation peut atténuer les fluctuations idiosyncratiques, mais ne garantit pas la stabilité : chocs communs, crises, changements institutionnels, modifications du questionnaire et composition de l'échantillon peuvent déplacer toute la distribution.

Distinguer stabilité de la moyenne, dispersion/quantiles, paramètres prédictifs, calibration, composition et mesure. L'audit CES existant documente notamment le changement de grille probabiliste C1150 vers C1152 : une variation d'indicateur peut être instrumentale plutôt que comportementale.

## 7. Critères d'arrêt

Ne lancer l'estimation que si la séquence française est vérifiée, si C6110/C6120/C6130 sont interprétées par vague, si les dates de disponibilité sont documentées, si la pondération et l'incertitude sont explicites et si un holdout final peut être réservé sans fuite.

Si la série est trop courte ou trop instable, ne pas gonfler artificiellement le nombre d'observations. Rapporter séparément : (a) une analyse descriptive/nowcasting sans revendication de prévision robuste ; (b) un panel multi-pays avec validation laissant des pays de côté. Le second n'est pas une réplication française.

P2 ne sera retenu que s'il améliore B0/B1/B2 hors échantillon avec une incertitude compatible avec un gain utile et sans dégradation majeure de calibration ou de stabilité. En l'absence de gain, conserver le résultat négatif.

## 8. Droits, données et reproductibilité

La page BCE indique que les microdonnées CES sont destinées à des usages scientifiques et ne doivent pas être utilisées à des fins commerciales. Maintenir une séparation stricte entre environnement de recherche CES, code générique testé sur données synthétiques, artefacts agrégés autorisés et tout éventuel produit commercial. Vérifier les conditions de la version effectivement téléchargée, les exigences de citation, les règles de confidentialité et les restrictions de redistribution ; cette note n'est pas un avis juridique.

Consigner version du guide, date de téléchargement, empreintes des fichiers locaux, versions logicielles, règles d'agrégation, origines, graines et empreintes des artefacts agrégés. Aucun fichier répondant, identifiant individuel, secret ou extrait de microdonnées ne doit être ajouté au dépôt.

## 9. Statut de preuve

- **Documentaire :** le guide BCE décrit C6110/C6120/C6130 ; C6120 est une anticipation de dépenses à douze mois.
- **Méthodologique :** prévoir à une vague d'avance les statistiques de cette distribution.
- **Hypothèse à tester :** les informations subjectives collectives ajoutent une valeur prédictive aux références temporelles et économiques.
- **Empirique :** aucun résultat nouveau dans cette note.
- **Validation :** non atteinte. La cible reste candidate, sous réserve de l'audit de disponibilité, de qualité et de faisabilité temporelle.


## 10. Vérification documentaire actualisée — 27 décembre 2026

Une nouvelle consultation de la documentation officielle BCE confirme que la version affichée du guide microdonnées est datée du 23 octobre 2026. La page méthodologique indique également que les microdonnées sont publiées trimestriellement, que les fichiers de l'année courante sont généralement actualisés, et qu'un jeu complémentaire de variables trimestrielles non régulières a été ajouté en juillet 2026. Cette mise à jour impose de consigner la version exacte du guide et la date de chaque extraction ; elle ne permet pas de supposer que tous les fichiers historiques ont été révisés de manière identique.

La documentation officielle confirme les points de codage suivants :
- C6120 est en usage depuis la première vague CES ; son domaine valide est −100 à +100 et −999 signifie « ne sait pas ».
- C6120 est automatiquement renseignée à zéro lorsque C6110 vaut 5 (« exactement inchangé »).
- C6110 distingue hausse importante (1), baisse importante (2), hausse légère (3), baisse légère (4) et stabilité exacte (5).

### Conséquence pour l'estimand

Le protocole doit conserver deux vues complémentaires :
1. **Distribution ordinale principale**, construite à partir des cinq catégories C6110, avec les parts hausse/baisse/stabilité obtenues par regroupement explicitement documenté.
2. **Distribution numérique secondaire**, construite à partir de C6120 valide, avec moyenne, médiane, quantiles et dispersion.

Les zéros de C6120 associés à C6110=5 sont des valeurs structurellement auto-renseignées. Ils ne doivent pas être interprétés comme des estimations numériques indépendantes fournies spontanément. Le rapport doit afficher leur proportion parmi les C6120 valides et distinguer, lorsque les fichiers le permettent, les valeurs auto-renseignées des réponses numériques réellement saisies. Si le fichier ne permet pas cette distinction autrement que par C6110=5, cette règle de classification doit être explicite.

C6130 (tranches) ne doit pas être fusionnée silencieusement avec C6120. Elle constitue une mesure catégorisée à analyser séparément ou dans une analyse de sensibilité dont les règles de correspondance sont définies avant estimation. Les valeurs « ne sait pas », les absences structurelles et les non-réponses doivent rester des états distincts si les métadonnées les distinguent.

### Comparabilité avec les agrégats publiés par la BCE

Le guide de calcul des statistiques agrégées présente notamment la moyenne et la médiane pour C6120, ainsi que les parts hausse/baisse/stabilité et le solde net pour C6110. Les communiqués récents précisent que la statistique par défaut est généralement la moyenne winsorisée à 2 %. En conséquence :
- ne pas comparer directement une moyenne brute calculée localement à la moyenne officielle winsorisée comme s'il s'agissait du même estimand ;
- reproduire d'abord la règle officielle à partir du guide de calcul applicable à la période ;
- rapporter séparément la moyenne brute, la moyenne winsorisée selon la règle documentée et la médiane ;
- documenter toute différence de couverture, de pondération, de traitement des valeurs extrêmes ou de millésime.

La BCE indique que le CES compte actuellement environ 19 000 adultes dans onze pays de la zone euro. Cet effectif global ne doit pas être présenté comme l'effectif français ni comme le nombre d'observations temporelles indépendantes. Pour la France, les effectifs valides et l'effectif efficace doivent être calculés vague par vague à partir des fichiers et poids admissibles.

### Statut de preuve et disponibilité

Cette vérification est **documentaire**. Elle n'apporte aucune estimation nouvelle, ne valide pas la représentativité d'un sous-échantillon français et ne démontre aucune performance prédictive. La page BCE consultée annonce la prochaine publication de résultats au 7 janvier 2027 ; au 27 décembre 2026, aucun résultat de janvier ne doit être anticipé ou traité comme disponible.

Sources officielles consultées le 27 décembre 2026 :
- BCE, Data and methodological information, version affichée du 23 octobre 2026 : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- BCE, Microdata guide, entrées C6110 et C6120 : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.fr.pdf
- BCE, Guide to the computation of aggregate statistics : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.en.pdf
- BCE, Consumer Expectations Survey : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/index.en.html
