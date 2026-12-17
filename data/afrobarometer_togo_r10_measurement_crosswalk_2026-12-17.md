# Afrobarometer Togo Round 10 — registre de mesure et crosswalk initial
**Version :** 1.0  
**Date :** 17 décembre 2026  
**Statut :** audit documentaire réalisé sur le questionnaire français et le codebook pays ; crosswalk provisoire en attente de vérification sur le fichier microdonnées brut.

## 1. Sources effectivement inspectées

1. **Questionnaire français** : `TOG_R10_questionnaire-Fr-complet_13Nov24_FINAL.docx` (PDF transmis dans la bibliothèque), 53 pages. Les questions économiques principales sont sur les pages 6–7 du questionnaire.
2. **Codebook pays** : `TOG_R10.Codebook_11Jul25.final` (PDF transmis dans la bibliothèque), 153 pages. Les variables et fréquences des items Q3–Q7 sont documentées notamment aux pages 31–34 ; le formulaire technique et les règles de pondération figurent aux pages 2–4.
3. **Script local d'audit** : `audit_pbm_togo001.py`, présent dans la bibliothèque. Il inventorie les colonnes, les valeurs, les poids et les candidats d'identifiants, mais ne remplace pas l'exécution sur les microdonnées.

Les microdonnées brutes Togo R10 (.sav/.dta/.csv) n'ont pas été retrouvées dans la bibliothèque au moment de cet audit. En conséquence, aucune colonne du fichier brut, aucun identifiant de PSU et aucune distribution recalculée directement depuis les microdonnées ne sont certifiés ici.

## 2. Fiche de l'enquête et plan de sondage

Selon le formulaire technique du codebook :
- Univers : citoyens togolais âgés de 18 ans ou plus.
- Taille publiée : 1 200 répondants.
- Terrain : 14–30 novembre 2024.
- Base de sondage : 5e Recensement général de la population et de l'habitat (RGPH5), novembre 2022.
- Plan : probabiliste, national, stratifié, en grappes et à plusieurs degrés.
- Stratification annoncée : région et milieu urbain/rural.
- Séquence : PSU tirées dans les strates, points de départ, ménages, répondants.
- Tirage des PSU : probabilité proportionnelle à la taille (PPS/PPPS).
- Taille de grappe annoncée : 8 ménages par PSU.
- Sélection du répondant : quota de genre alterné, liste des personnes éligibles du genre approprié puis sélection aléatoire informatique.
- Langues d'enquête : français, éwé, kabyè, tem, moba.
- Taux de réponse annoncé : 56,34 %.

Le codebook précise que les poids nationaux `withinwt_ea` et `withinwt_hh` corrigent les probabilités de sélection et les déséquilibres de sur/sous-échantillonnage. `withinwt_ea` tient compte de la population de la zone de dénombrement ; `withinwt_hh` tient aussi compte de la taille du ménage. Le choix entre les deux doit suivre l'estimand et les recommandations du producteur ; ne pas sélectionner un poids par simple préférence technique. Les poids de fusion `combinwt_*` sont destinés aux analyses multi-pays et ne doivent pas être utilisés pour une estimation nationale du Togo.

**Point à vérifier :** le codebook documente la structure du plan et les poids, mais l'audit documentaire effectué ici n'a pas identifié de nom explicite et vérifiable de variable PSU dans le dictionnaire consulté. `REGION`, `URBRUR`, `LOCATION.LEVEL.1` (préfecture) et `LOCATION.LEVEL.2` (commune) sont des variables géographiques ; elles ne doivent pas être assimilées à l'identifiant de PSU. La disponibilité d'un identifiant de grappe et des strates dans le fichier microdonnées doit être contrôlée sur les métadonnées de la version exacte et, si nécessaire, confirmée auprès d'Afrobarometer/CROP. Aucun identifiant ne sera reconstruit à partir de la géographie administrative.

Le formulaire technique donne une marge d'erreur de ±3 points à 95 %. Le guide général du codebook mentionne ±2,8 points pour un échantillon de 1 200. Conserver la valeur spécifique du formulaire technique (±3 points, arrondie) dans les descriptions de cette enquête ; ne pas traiter les deux nombres comme deux estimations empiriques différentes.

## 3. Crosswalk questionnaire–codebook : noyau économique

| Construct/role | Questionnaire | Variable codebook | Échelle observée | Codage analytique initial | Statut |
|---|---|---|---|---|---|
| Orientation générale du pays | Q3 | `Q3` | 1 mauvaise direction, 2 bonne direction, 9 NSP | Catégorielle binaire ; 9 en non-réponse | Item observé, pas une échelle |
| Évaluation de l'économie nationale actuelle | Q4A | `Q4A` | 1 très mal … 5 très bien ; 8 refus, 9 NSP | Ordinale 1–5, direction positive ; 8/9 manquants analytiques | Item observé |
| Évaluation des conditions de vie propres | Q4B | `Q4B` | 1 très mal … 5 très bien ; 8/9 non-réponse | Ordinale 1–5, direction positive | Item observé distinct |
| Évolution rétrospective de l'économie nationale sur 12 mois | Q5A | `Q5A` | 1 bien pires … 5 bien meilleures ; 8/9 non-réponse | Ordinale 1–5, direction positive | Item observé |
| Évolution rétrospective des conditions de vie | Q5B | `Q5B` | 1 bien pires … 5 bien meilleures ; 8/9 non-réponse | Ordinale 1–5, direction positive | Item observé distinct |
| Anticipation économique nationale à 12 mois | Q6 | `Q6` | 1 bien pires … 5 bien meilleures ; 8/9 non-réponse | Ordinale 1–5, direction positive | Cible principale candidate ; anticipation subjective, pas résultat macroéconomique réalisé |
| Privation vécue — nourriture | Q7A | `Q7A` | 0 jamais … 4 toujours ; 8/9 non-réponse | Ordinale 0–4, direction de privation positive | Item distinct |
| Privation vécue — eau potable | Q7B | `Q7B` | 0 jamais … 4 toujours ; 8/9 non-réponse | Ordinale 0–4 | Item distinct |
| Privation vécue — soins médicaux | Q7C | `Q7C` | 0 jamais … 4 toujours ; 8/9 non-réponse | Ordinale 0–4 | Item distinct |
| Privation vécue — combustible de cuisson | Q7D | `Q7D` | 0 jamais … 4 toujours ; 8/9 non-réponse | Ordinale 0–4 | Item distinct |
| Privation vécue — revenu en espèces | Q7E | `Q7E` | 0 jamais … 4 toujours ; 8/9 non-réponse | Ordinale 0–4 | Item distinct |

### Règles de codage

- Les valeurs 8 (refus), 9 (ne sait pas), 7/97/997/9997 (non applicable selon les variables) et -1 (missing dans le codebook) ne sont jamais des catégories substantielles. Les codes exacts autorisés doivent être contrôlés variable par variable.
- Pour Q4A/Q4B/Q5A/Q5B/Q6, une valeur élevée correspond à une évaluation/anticipation plus favorable.
- Pour Q7A–Q7E, une valeur élevée correspond à une privation plus fréquente ; le sens est donc opposé à celui des évaluations économiques.
- Ne pas inverser les items Q7 pour les inclure dans un score de privation orienté « plus élevé = plus de privation ». Ne pas les mélanger aux items d'anticipation.
- Q3 est nominal/dichotomique et ne doit pas être traité comme une échelle ordinale 1–2 de qualité économique.
- Q4A, Q5A et Q6 concernent la situation économique nationale à trois horizons conceptuellement différents (niveau actuel, changement rétrospectif, anticipation). Ils ne forment pas automatiquement une échelle réflexive.
- Q4B et Q5B portent sur les conditions de vie propres du répondant ; ils sont distincts des évaluations de l'économie nationale.

## 4. Fréquences publiées dans le codebook : contrôle documentaire, non recalcul microdonnées

Les fréquences ci-dessous sont celles imprimées dans le codebook pour N=1 200. Elles ne sont pas des estimations recalculées à partir du fichier brut.

| Variable | Réponses substantielles | Refus / NSP | Observation importante |
|---|---:|---:|---|
| Q4A | 1 192 | 1 refus + 7 NSP | 99,3 % de réponses substantielles |
| Q4B | 1 198 | 0 refus + 2 NSP | 99,8 % de réponses substantielles |
| Q5A | 1 189 | 0 refus + 11 NSP | 99,1 % de réponses substantielles |
| Q5B | 1 196 | 0 refus + 4 NSP | 99,7 % de réponses substantielles |
| Q6 | 1 082 | 1 refus + 117 NSP | 90,2 % de réponses substantielles ; non-réponse NSP nettement plus élevée que Q4A/Q5A |
| Q7A | 1 200 | 0 refus + 0 NSP | Codebook : toutes les observations sur 0–4 |
| Q7B | 1 200 | 0 refus + 0 NSP | Codebook : toutes les observations sur 0–4 |
| Q7C | 1 197 | 0 refus + 3 NSP | À traiter comme donnée manquante |
| Q7D | 1 199 | 0 refus + 1 NSP | À traiter comme donnée manquante |
| Q7E | 1 196 | 0 refus + 4 NSP | À traiter comme donnée manquante |

**Conséquence pour le modèle Q6 :** l'analyse complète-cas perd au moins 118 observations (9,8 %) sur la seule non-réponse Q6, avant les exclusions des autres covariables. Le mécanisme de non-réponse peut être informatif. Rapporter le profil des répondants et non-répondants à Q6, les sensibilités aux hypothèses de données manquantes et les effectifs analytiques exacts. Ne pas imputer automatiquement les NSP comme « identiques » ou « pessimistes ».

## 5. Lived Poverty Index : indicateur calculé existant

Le codebook décrit le Lived Poverty Index (LPI) officiel comme la moyenne des cinq items Q7A–Q7E, chacun codé de 0 (jamais) à 4 (toujours), avec catégories :
- 0 : aucune pauvreté vécue ;
- 0,2 à 1,0 : faible ;
- 1,2 à 2,0 : modérée ;
- 2,2 à 4,0 : élevée.

Le codebook signale 1 192 valeurs valides et 8 manquantes pour l'indicateur continu. Cette définition doit être reproduite exactement avant toute variante. Vérifier le traitement des manquants : la syntaxe imprimée calcule la moyenne arithmétique des cinq items après recodage des valeurs non substantielles en système manquant ; elle ne précise pas une règle de moyenne partielle alternative. Ne pas inventer de seuil minimum d'items répondus. La variable catégorielle officielle est une variable dérivée distincte ; ne pas la reconstruire si la variable calculée est disponible et vérifiée.

Le LPI est un indicateur d'expérience matérielle rapportée, pas un construit psychologique. Il peut être un prédicteur contextuel ou un critère convergent dans une hypothèse préspécifiée, mais ne doit pas être renommé « perception », « optimisme » ou « confiance ».

## 6. Modèle empirique admissible pour le pilote

### Question de recherche restreinte

Parmi les citoyens adultes du Togo interrogés en novembre 2024, quelles caractéristiques individuelles et expériences matérielles sont associées à l'anticipation subjective de l'évolution de l'économie nationale à 12 mois (Q6) ?

Cette question n'est ni une prévision de la croissance réelle du Togo, ni une transition individuelle dans le temps, ni une affirmation causale.

### Comparateurs préspécifiés à finaliser après inspection du fichier brut

- **B0 — référence de fréquence :** distribution de Q6 et règle modale / probabilités marginales, sans prédicteurs.
- **B1 — référence socio-économique :** caractéristiques individuelles et ménages disponibles et vérifiées dans le codebook (âge, sexe, éducation, emploi, situation matérielle, milieu, région), sans sélectionner de variables sur la seule base de leur p-value.
- **P1 — perceptions macroéconomiques :** Q4A et Q5A, traitées comme items ordinals distincts.
- **P2 — expériences matérielles :** Q7A–Q7E ou LPI officiel, en évitant de mettre simultanément les cinq items et leur agrégat sans justification.
- **P3 — modèle augmenté :** B1 + P1 + P2 ; la valeur ajoutée doit être évaluée par comparaison sur le même échantillon et sous les mêmes hypothèses.

Modèle primaire candidat : logit ordinal ou probit ordinal pour Q6, après vérification de la distribution, des seuils et de l'hypothèse de proportional odds (ou alternative partielle si l'hypothèse est violée). Les analyses descriptives doivent conserver les catégories originales. Les erreurs-types et intervalles de confiance doivent tenir compte du plan de sondage dès que les PSU/strates/poids sont authentifiés.

### Limites irréductibles de la coupe transversale

- Pas de prédiction temporelle individuelle ou macroéconomique.
- Pas de test de calibration sur une réalisation future : Q6 est une attente déclarée en novembre 2024.
- Pas de causalité : simultanéité, causalité inverse et biais de méthode commune restent possibles.
- Les associations entre Q4A/Q5A et Q6 peuvent refléter une cohérence d'opinion ou une méthode de réponse commune ; elles ne suffisent pas à valider un mécanisme psychologique.
- Le pilote sert à établir la faisabilité, la qualité des mesures et les associations contemporaines ; il ne peut pas démontrer la théorie générale.

## 7. Statut des informations de plan et conditions de déblocage

| Élément | Ce que le codebook établit | Ce qui reste à obtenir/vérifier | Statut |
|---|---|---|---|
| Strates | Région × milieu urbain/rural annoncés | Codage exact de la strate et éventuelles règles d'allocation | Partiellement documenté |
| PSU | Tirage PPS et séquence en grappes documentés | Nom et sémantique de l'identifiant PSU dans le fichier | Bloquant pour variance design-based |
| Poids | `withinwt_ea` et `withinwt_hh` définis | Présence effective, valeurs, normalisation, poids recommandé pour l'estimand | À vérifier sur le fichier |
| Géographie | `REGION`, `URBRUR`, `LOCATION.LEVEL.1/2` documentés | Ne pas confondre avec PSU | Disponible au niveau descriptif |
| Données brutes | Codebook et questionnaire disponibles | Fichier microdonnées version exacte et métadonnées SPSS/Stata | Non retrouvé dans la bibliothèque |

### Porte de sortie avant estimation design-based

1. Obtenir le fichier brut Togo R10 et son dictionnaire/metadata associés à la même version.
2. Inventorier les variables réelles et vérifier les libellés, modalités, codes spéciaux, doublons et valeurs manquantes.
3. Identifier formellement le PSU et la strate ; faire confirmer la correspondance par la documentation du producteur si les métadonnées du fichier ne suffisent pas.
4. Vérifier les poids, les valeurs positives, extrêmes, leur somme et la cohérence avec le guide.
5. Vérifier les effectifs par strate/PSU, PSU singleton, tailles de grappes et éventuelles unités substituées.
6. Seulement ensuite, lancer l'estimation design-based ; sinon limiter les résultats à des descriptions non inférentielles ou exploratoires explicitement qualifiées.

## 8. Corrections requises au script PBM-TOGO-001

Le script existant est un audit initial et doit être renforcé avant utilisation confirmatoire :

- La détection regex générique `r"ea"` pour les PSU est trop large et peut produire des faux positifs dans des noms de colonnes contenant ces lettres. Elle ne doit jamais servir à identifier automatiquement une PSU.
- Les poids ne doivent pas être considérés confirmés sur la seule base d'un nom détecté ; leur label, leur présence, leur distribution et leur définition doivent être contrôlés.
- `numeric_clean` limité aux valeurs 1–5 ne convient qu'aux items explicitement codés 1–5. Q3 est 1–2 et Q7A–Q7E sont 0–4 : il faut des validateurs spécifiques par variable.
- Le script doit lire et conserver les métadonnées SPSS (labels de variables et de valeurs) lorsque disponibles ; le chargement actuel avec `apply_value_formats=False` conserve les codes mais abandonne l'usage de la métadonnée au niveau du rapport.
- Les non-réponses ne doivent pas être regroupées sans distinction : refus, NSP, non applicable, pas posé, missing système et no further response doivent rester identifiables.
- L'audit doit produire des contrôles d'intégrité, des profils de pondération, les tableaux de fréquence des items cibles et un rapport de blocage explicite si PSU/strates non résolus.

## 9. Conclusion de l'audit documentaire

Le questionnaire et le codebook établissent un noyau d'items économiques et matériels exploitables pour un pilote transversal. Le Q6 est une cible ordinale d'anticipation économique subjective ; Q4A et Q5A sont des perceptions distinctes, tandis que Q7A–Q7E et le LPI décrivent des privations matérielles vécues. Le codebook donne une documentation utile du plan et des poids, mais la clé PSU et la configuration de variance ne sont pas encore authentifiées dans le fichier microdonnées.

**Décision :** poursuivre le crosswalk et la préparation analytique ; bloquer toute affirmation design-based, tout modèle confirmatoire et toute prétention prédictive jusqu'à obtention et audit des microdonnées et métadonnées exactes.

## 10. Source officielle du fichier microdonnées retrouvée

Après l'audit initial, la page officielle Afrobarometer du jeu Togo Round 10 a été retrouvée. Elle confirme deux liens de téléchargement, SAV et CSV, et est datée du 27 février 2026 :

- Page officielle : https://www.afrobarometer.org/survey-resource/togo-round-10-data-2024/
- CSV : https://www.afrobarometer.org/wp-content/uploads/2025/12/TOG_R10.Data_11Dec24.wtd_.final_.release_updated.13Feb25-1.csv
- SAV : https://www.afrobarometer.org/wp-content/uploads/2025/12/TOG_R10.Data_11Dec24.wtd_.final_.release_updated.13Feb25-1.sav

Le lien direct est donc connu et la donnée est publiée en accès téléchargeable par Afrobarometer. Toutefois, le téléchargement automatisé depuis cet environnement a échoué (limitation réseau/exécution), et le fichier brut n'est pas présent dans la bibliothèque. Ce n'est pas une restriction d'accès scientifique déduite du site : il s'agit d'une impossibilité technique de récupération dans cette session.

Le registre machine-readable est conservé dans `data/registry/afrobarometer_togo_r10_2026-12-17.yml`. Il versionne les sources, les variables principales, leurs domaines de valeurs et les champs de plan qui restent à authentifier. Aucun microdata n'est ajouté au dépôt.

## 11. Automatisation de l'audit microdonnées

Le dépôt contient désormais :
- `scripts/afrobarometer_togo_r10_audit.py` : audit des domaines de réponse, non-réponses, poids et champs candidats au niveau agrégé uniquement ;
- `tests/test_afrobarometer_togo_r10_audit.py` : tests ciblant notamment les domaines distincts Q6 (1–5) et Q7A–Q7E (0–4), les codes spéciaux, les poids non positifs et la non-confusion entre variables EA descriptives et PSU ;
- `.github/workflows/afrobarometer-togo-r10-audit.yml` : workflow qui tente de récupérer le CSV public officiel dans un stockage temporaire du runner, exécute les tests et ne publie qu'un rapport agrégé. Le fichier microdonnées est supprimé du runner après l'audit et n'est jamais ajouté au dépôt ni à l'artifact.

**Statut au moment de cette version :** code et workflow enregistrés ; aucune exécution CI concluante n'a encore été observée. Ne pas présenter les tests ou le téléchargement comme réussis avant confirmation d'un workflow terminé avec succès.

## 12. Variables de référence socio-économiques pour B1

L'inspection complémentaire du questionnaire et du codebook identifie un ensemble de contrôles candidats qui précisent le benchmark B1 :

| Variable | Définition documentée | Codage / statut |
|---|---|---|
| `Q1` | Âge du répondant en années | Continu ; moyenne publiée 35,34 ans ; valeurs 998/999 non substantielles |
| `Q101` | Sexe du répondant | Nominal : 1 homme, 2 femme |
| `Q96` | Plus haut niveau d'instruction | Ordinal : 0 à 9 ; 98 refus, 99 NSP |
| `Q94A` | Statut d'emploi et recherche d'emploi | 0 sans emploi et ne cherche pas ; 1 sans emploi et cherche ; 2 emploi à temps partiel ; 3 emploi à plein temps ; 8/9 non-réponse |
| `Q94B` | Activité/occupation principale | Nominal ; catégories 0–12 et 9995 « autre » ; 9998/9999 non-réponse |
| `REGION` | Région administrative | Codes 1140–1145 ; dimension de stratification annoncée |
| `URBRUR` | Milieu urbain/rural | 1 urbain, 2 rural ; dimension de stratification annoncée |

Le codebook donne 601 hommes et 599 femmes. Pour Q94A, les fréquences publiées sont 539 sans emploi et ne recherchant pas, 460 sans emploi et recherchant, 55 à temps partiel, 145 à plein temps et 1 NSP. Ces fréquences restent des contrôles documentaires du codebook, pas des recalculs microdonnées.

**Décision B1 :** commencer par Q1, Q101, Q96, Q94A, Q94B, REGION et URBRUR, après vérification de leur présence et de leurs valeurs dans le fichier brut. Éviter d'inclure simultanément Q94A et Q94B dans une interprétation naïve : Q94A décrit l'état d'emploi/recherche, Q94B la profession principale, avec des univers potentiellement différents.

Aucune variable de revenu monétaire direct du ménage n'est encore confirmée dans ce noyau de contrôle. Le LPI ne doit pas être présenté comme revenu ou richesse objective. L'inventaire complet du fichier devra rechercher d'autres proxys de ressources et actifs, avec leurs libellés exacts, avant de déclarer le benchmark B1 « économique » complet.

La variable `EDUC_COND` agrégée du codebook ne doit pas remplacer automatiquement `Q96`. Conserver Q96 dans sa granularité native pour les analyses principales ; toute catégorisation simplifiée doit être justifiée et documentée séparément.

La dimension de strate candidate est `REGION × URBRUR`, car le formulaire technique annonce la stratification par région et milieu et le codebook fournit les deux variables. Cette construction reste à confirmer sur le fichier et le plan officiel. Elle ne remplace jamais l'identifiant PSU.


## 13. Variables psychosociales supplémentaires repérées

L'audit du questionnaire/codebook a révélé deux blocs directement pertinents pour le programme Psychobusiness. Ils sont ajoutés comme variables exploratoires distinctes, sans agrégation automatique.

### 13.1 Perception de la performance gouvernementale sur les enjeux économiques — Q47A–Q47E

Le questionnaire demande d'évaluer la manière dont le gouvernement actuel répond aux préoccupations sur plusieurs domaines. Les items économiques pertinents sont :

| Variable | Domaine évalué | Codage |
|---|---|---|
| Q47A | Gestion de l'économie | 1 très mal à 4 très bien |
| Q47B | Amélioration des conditions de vie des pauvres | 1 très mal à 4 très bien |
| Q47C | Création d'emplois | 1 très mal à 4 très bien |
| Q47D | Stabilité des prix | 1 très mal à 4 très bien |
| Q47E | Réduction du fossé entre riches et pauvres | 1 très mal à 4 très bien |

Les codes 8 (refus), 9 (ne sait pas/n'a pas assez entendu parler) et 9994 (non demandé) sont non substantiels. Les fréquences documentaires du codebook donnent respectivement 1 169, 1 193, 1 193, 1 190 et 1 177 réponses substantielles. Le libellé Q47A porte sur l'évaluation de l'action gouvernementale, non sur la situation économique objective.

**Interprétation :** ce bloc peut représenter des perceptions de performance économique publique. Les cinq items ne sont pas automatiquement une échelle réflexive ; ils couvrent des domaines politiques distincts. Les conserver séparés dans l'analyse exploratoire, sauf validation de mesure ultérieure.

### 13.2 Confiance institutionnelle — Q37A–Q37F

Le codebook documente les items suivants :

| Variable | Institution | Codage |
|---|---|---|
| Q37A | Président | 0 pas du tout à 3 beaucoup |
| Q37B | Assemblée nationale | 0 pas du tout à 3 beaucoup |
| Q37C | Commission électorale nationale | 0 pas du tout à 3 beaucoup |
| Q37D | Conseil communal | 0 pas du tout à 3 beaucoup |
| Q37E | Parti au pouvoir | 0 pas du tout à 3 beaucoup |
| Q37F | Partis de l'opposition | 0 pas du tout à 3 beaucoup |

Les codes 8 (refus), 9 (ne sait pas/n'a jamais entendu parler) et 9994 (non demandé) sont non substantiels. Les fréquences documentaires donnent respectivement 1 186, 1 182, 1 179, 1 175, 1 189 et 1 182 réponses substantielles.

**Interprétation :** il s'agit de confiance envers des institutions/acteurs distincts. Ne pas créer un score global de confiance institutionnelle sans tester la structure, la fiabilité, la validité discriminante et l'invariance. L'analyse exploratoire doit traiter chaque item séparément ou comparer des structures de mesure explicitement justifiées.

### 13.3 Place dans le programme empirique

- Q47A–Q47E constituent un bloc exploratoire de perceptions de performance économique publique, potentiellement complémentaire à Q4A/Q5A.
- Q37A–Q37F constituent un bloc exploratoire de confiance institutionnelle, potentiellement pertinent pour les anticipations économiques.
- Ces blocs ne sont pas les hypothèses primaires du pilote ; ils sont examinés séparément pour limiter la multiplicité et la surparamétrisation.
- Les associations avec Q6 restent contemporaines et non causales. Elles ne démontrent ni médiation ni mécanisme institutionnel.
- Les comparaisons de blocs doivent utiliser un échantillon identique et rapporter l'attrition induite par les non-réponses.


## 14. État d'exécution CI — transparence

Trois exécutions du workflow ont été observées (runs 9, 10 et 15) et se sont terminées en échec. La récupération des journaux de jobs a renvoyé une erreur de ressource de logs introuvable ; le run 15 n'a pas exposé d'artifact de diagnostic. La cause précise de l'échec n'a donc pas pu être établie à partir des éléments disponibles. Le workflow a été renforcé une seconde fois pour initialiser les diagnostics avant l'installation des dépendances et conserver les résultats de chaque étape, même en cas d'échec.

Aucune exécution postérieure concluante n'a encore été confirmée ; les dernières modifications de workflow n'ont pas produit de run observable au moment de la vérification. En conséquence :
- les tests du script ne sont pas déclarés réussis ;
- le téléchargement du CSV sur runner n'est pas déclaré réussi ;
- aucun résultat empirique sur microdonnées n'est revendiqué ;
- l'audit documentaire et le code d'automatisation restent distincts de toute preuve empirique.

## 15. Indicateurs observés d'infrastructure du ménage

Le questionnaire et le codebook permettent d'ajouter un bloc de conditions matérielles observées, utile pour comparer le LPI à des caractéristiques d'infrastructure :

| Variable | Définition | Codage / fréquences publiées |
|---|---|---|
| Q91A | Emplacement de la toilette/latrine | 0 aucune latrine (268), 1 intérieur maison (280), 2 intérieur concession (372), 3 extérieur concession (280) |
| Q91B | Emplacement de la source d'eau du ménage | 1 intérieur maison (201), 2 intérieur concession (264), 3 hors concession (734), 9 NSP (1) |
| Q92 | Source principale d'eau | Catégories nominales : réseau public/communautaire 261 ; forage 474 ; puits protégé 184 ; puits non protégé 167 ; source protégée 11 ; source non protégée 18 ; pluie 3 ; eau de surface 82 |
| Q93A | Raccordement du domicile au réseau CEET | 0 non (426), 1 oui (774) |
| Q93B | Fréquence de disponibilité de l'électricité | 1 jamais (7), 2 parfois (101), 3 environ moitié du temps (114), 4 la plupart du temps (420), 5 tout le temps (129), 7 non applicable (426), 9 NSP (3) |
| Q93C | Utilisation d'une autre source d'électricité | 0 non (940), 1 oui (260) |

Ces indicateurs sont des conditions d'infrastructure rapportées au niveau du ménage, pas des mesures directes de revenu ou de patrimoine. Q93B est structurellement conditionnel à Q93A : les 426 cas « non applicable » correspondent aux domiciles non raccordés ; ne pas les traiter comme une non-réponse ordinaire ni les imputer comme une fréquence nulle sans construire une variable dérivée justifiée.

**Proposition de benchmark B1 enrichi :** conserver les contrôles démographiques et d'emploi (Q1, Q101, Q96, Q94A) et ajouter Q91A (assainissement) et Q93A (accès au réseau électrique) comme indicateurs matériels principaux. Q91B et Q92 peuvent être utilisés en sensibilité descriptive ou en catégories regroupées uniquement après justification substantielle. Q93B doit être analysé conditionnellement aux ménages raccordés ; Q93C est une sensibilité d'accès énergétique.

Le LPI peut alors être évalué au-delà de ces conditions matérielles observées. Cette comparaison ne transforme pas le LPI en mesure objective de revenu : elle teste si les privations vécues apportent une information distincte des infrastructures déclarées.

