# Pré-enregistrement provisoire — pilote Afrobarometer Togo R10

**Statut :** protocole de travail bloqué ; audit local du CSV effectué le 16 décembre 2026 ; aucune analyse prédictive réelle exécutée.  
**Source :** Afrobarometer Togo Round 10, terrain du 14 au 30 novembre 2024, n = 1 200.  
**Nature du test envisagé :** généralisation transversale vers des grappes non observées, pas prévision temporelle future. Le CSV livré ne contient pas de champ PSU/cluster ni de strate explicitement identifiable : le split PSU et l'inférence design-based restent bloqués faute de clé PSU et de champ de strate opérationnel dans les exports.

## 1. Question empirique

Les perceptions économiques, anticipations et dimensions de confiance institutionnelle améliorent-elles la prédiction de la pauvreté vécue déclarée, au-delà des caractéristiques socio-démographiques et territoriales, lorsque le modèle est évalué sur des unités primaires d'échantillonnage non utilisées pour l'estimation ?

Cette question porte sur une association prédictive conditionnelle. Elle ne teste pas l'effet causal des croyances sur la pauvreté.

## 2. Cible principale

- **Cible continue :** indice officiel de pauvreté vécue (Lived Poverty Index), calculé comme la moyenne des cinq items Q7A–Q7E, après reproduction exacte du codage officiel.
- **Cible secondaire :** Q7E, fréquence de manque de revenu en espèces, traitée comme variable ordinale.
- **Cible de robustesse :** catégorie officielle de pauvreté vécue (si sa définition et son champ sont confirmés).

Les items Q7A–Q7E et toute variable dérivée de ces items sont exclus des prédicteurs. La variable dérivée exacte dans le fichier brut doit être vérifiée ; à défaut, elle sera reconstruite et comparée au calcul officiel.

## 3. Blocs de prédicteurs

| Modèle | Bloc | Variables candidates |
|---|---|---|
| M0 | Socio-démographique et territorial | âge Q1, sexe, éducation, emploi, milieu urbain/rural, région ; les noms exacts des champs doivent être vérifiés dans le fichier et le questionnaire. |
| M1 | Perceptions et anticipations | Q3, Q4A, Q5A, Q6 ; conserver chaque item séparé. |
| M2 | Confiance institutionnelle | Q37A–Q37M ; pas de somme globale imposée. |
| M3 | Structures non linéaires et contextuelles | splines ou termes quadratiques préspécifiés, interactions limitées ; dispersion/polarisation uniquement si elles sont calculées sur les répondants d'entraînement, sans inclure le groupe test. |

Q4B et Q5B (conditions de vie personnelles actuelles et leur évolution) sont exclues de l'analyse principale afin de limiter le chevauchement conceptuel avec la cible de pauvreté vécue. Elles peuvent être ajoutées uniquement dans une analyse de sensibilité explicitement étiquetée.

## 4. Estimand et validation

- Population visée : citoyens togolais adultes couverts par le plan Afrobarometer R10.
- Estimand principal : erreur prédictive moyenne pondérée sur des grappes (PSU) laissées de côté.
- Unité de séparation : PSU/zone de dénombrement, jamais le répondant seul si plusieurs personnes d'une même grappe peuvent être réparties entre entraînement et test.
- Dimensions de stratification confirmées par le codebook : région et milieu urbain/rural. Le champ opérationnel de strate et la clé PSU restent absents des exports ; ne pas construire un stratum ID à partir de REGION × URBRUR sans confirmation du nombre et de la définition exacts des strates.
- Poids : le codebook confirme que withinwt_ea tient compte de la population de l'EA, tandis que withinwt_hh tient compte de la population de l'EA et de la taille du ménage. Pour un estimand individuel, withinwt_hh est le candidat principal ; withinwt_ea sera une sensibilité. Vérifier l'équivalence CSV/SAV.
- Répétitions : 50 partitions groupées à graines fixées, avec sélection d'hyperparamètres uniquement au sein des grappes d'entraînement.
- Échantillon commun : tous les modèles sont comparés sur exactement les mêmes répondants admissibles ; aucun modèle ne bénéficie d'un échantillon plus facile.
- Prétraitement, normalisation, imputation éventuelle, réduction de dimension et sélection de variables sont estimés dans les seuls plis d'entraînement. Le protocole principal n'impute pas les données avant le split.

## 5. Scores et modèles concurrents

Pour l'indice continu : MAE et RMSE pondérées, erreur par région/milieu, stabilité entre splits et calibration des intervalles si un modèle probabiliste est ajouté.

Pour Q7E et les classes ordinales : modèle ordinal (logit/probit ordinal) et scores propres aux distributions ordinales ; une régression ridge continue ne suffit pas à elle seule pour conclure sur une cible ordinale.

Comparaisons minimales :
1. moyenne pondérée de l'entraînement ;
2. ridge pondérée M0 ;
3. ridge pondérée M1–M3 ;
4. ablation de chaque item psychologique ;
5. modèle ordinal de référence ;
6. GAM/splines, elastic net et arbres/boosting uniquement dans une validation imbriquée ;
7. modèle combiné uniquement après estimation des candidats séparés.

Le premier moteur groupé implémenté est une référence ridge pondérée. Il ne couvre pas encore les modèles ordinaux, forêts, boosting, GAM ou apprentissage multi-tâches ; ceux-ci restent des comparateurs à développer, pas des résultats déjà acquis.

## 6. Règles d'interprétation

- Un gain M1/M2/M3 sur le holdout PSU indique une amélioration de généralisation transversale, pas une prévision de l'avenir.
- Si les gains disparaissent sur les grappes test, l'hypothèse de transport est rejetée ou doit être restreinte.
- Si M0 égale ou dépasse les extensions, la valeur incrémentale psychologique n'est pas démontrée.
- Les poids de sondage utilisés pour les scores ne fournissent pas, à eux seuls, des intervalles de confiance design-based. Il faut les poids répliqués officiels ou une méthode de variance respectant strates et PSU.
- Aucun facteur psychologique général ne sera créé sans validation de mesure ; les dimensions de confiance restent distinctes tant que la structure n'est pas étayée.
- Les scores et décisions seront rapportés pour toutes les cibles et tous les modèles préspécifiés, y compris les échecs.

## 7. Limite temporelle non négociable

Q7A–Q7E décrivent des privations passées, alors que Q3/Q4/Q5/Q6 et Q37 sont recueillis au même entretien. Le protocole teste une prédiction transversale de pauvreté vécue, pas un modèle (Y_{t+h}) avec (t) antérieur à l'événement. Pour établir une prévision temporelle, il faudra une cible économique datée postérieure à la collecte ou un suivi longitudinal réel. R10 seul ne fournit pas ce suivi.

## 8. Conditions de démarrage

Le pilote reste bloqué tant que :
- les noms exacts de la clé PSU et du champ de strate opérationnel ne sont pas présents dans les exports, malgré la confirmation des dimensions de stratification par le codebook ;
- les poids et leur documentation ne sont pas inspectés ;
- le calcul officiel de la cible a été reproduit sur le CSV reçu (1 192 cas complets) selon la syntaxe du codebook ;
- les codes de non-réponse et filtres de chaque item ne sont pas traités ;
- les règles d'accès, de confidentialité et de citation ne sont pas respectées.

Aucune microdonnée ne doit être ajoutée au dépôt Git.


## 9. Addendum après audit du fichier reçu

Le fichier CSV fourni a été audité localement. Le Lived Poverty Index a été reconstruit conformément à la syntaxe du codebook : Q7A–Q7E recodés de 0 à 4, autres modalités en valeurs manquantes, moyenne des cinq items uniquement lorsque les cinq sont renseignés. Le calcul donne 1 192 cas complets sur 1 200. La moyenne pondérée est 1,6875 avec `withinwt_hh` et 1,6739 avec `withinwt_ea`. Les résultats descriptifs complets sont consignés dans `docs/PPM_AFROBAROMETER_TOGO_R10_FILE_AUDIT_2026-12-16.md`.

**Décision de protocole :** la cible LPI est désormais techniquement constructible dans le CSV. Toutefois, l'évaluation prédictive confirmatoire reste bloquée : aucun identifiant PSU/cluster ni strate explicite n'a été identifié. Le champ `RESPNO` ne sera pas utilisé comme PSU et `LOCATION.LEVEL.1` (préfecture) ne sera pas présenté comme un cluster. Il faut obtenir une version de diffusion comportant un identifiant PSU/EA pseudonymisé, un champ de strate opérationnel et la méthode de variance ou les poids de réplication pour une validation respectant le plan d'échantillonnage. En attendant, seules les statistiques descriptives et analyses exploratoires explicitement non confirmatoires sont autorisées.


## 10. Contrôle du fichier SPSS reçu — PSU toujours absent

Le fichier SPSS reçu a été contrôlé au niveau de son dictionnaire et de son en-tête : 1 200 cas annoncés, 376 variables, SPSS 30, date de fichier du 14 février 2025. Les variables `REGION`, `URBRUR` et `LOCATION` (préfecture) sont présentes, ainsi que `WITHINWT` et `V373_A`, tous deux décrits comme facteurs de pondération nationale. L'en-tête indique toutefois un index de pondération actif égal à zéro. Les deux variables ne sont donc pas à considérer automatiquement comme poids appliqués dans le fichier.

Aucun identifiant PSU/cluster ni variable de strate explicite n'a été identifié dans le dictionnaire SPSS. Le fichier comporte 376 variables contre 373 colonnes dans le CSV ; les variables de poids ne portent pas les mêmes noms. L'identité exacte des versions et l'équivalence numérique des poids ne sont pas établies par ce seul contrôle de métadonnées.

**Décision maintenue :** pas de split PSU, pas d'estimation design-based et pas de validation prédictive confirmatoire avant obtention d'un identifiant de grappe/strate documenté par Afrobarometer. Ne jamais remplacer ces champs par `RESPNO`, `LOCATION` ou les variables descriptives EA.
