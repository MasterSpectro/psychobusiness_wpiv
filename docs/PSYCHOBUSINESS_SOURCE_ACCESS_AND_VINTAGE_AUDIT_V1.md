# Audit documentaire des sources et de la disponibilité temporelle — V1.1

**Date de mise à jour :** 17 décembre 2026  
**Statut :** registre de travail enrichi par inspection de documents de référence disponibles dans le projet. Aucun microfichier individuel CES, Afrobarometer, EHCVM ou SRCV n'a été traité dans cette étape.

## 1. Principe d'admissibilité

Une variable n'est pas admissible parce que son concept paraît pertinent. Chaque mesure doit être vérifiée dans le questionnaire, le dictionnaire et les données du millésime concerné. Les dates de terrain, de référence, de première diffusion et de révision sont des attributs distincts.

Une variable destinée à une prévision doit avoir été réellement disponible à l'origine considérée. Une enquête recueillie avant une origine mais publiée après celle-ci n'est pas un prédicteur disponible en temps réel à cette origine.

## 2. Décision méthodologique prioritaire : CES avant CAMME pour WP IV

L'examen du document interne **WP_IV_Protocole_Empirique_CES_v0_2.docx** conduit à préciser le classement des sources : le **Consumer Expectations Survey (CES) de la BCE** est la source principale du WP IV français, tandis que CAMME devient une source complémentaire/historique. Ce choix repose sur la disponibilité de microdonnées mensuelles individuelles, d'un identifiant de répondant pour relier les vagues, de pondérations mensuelles et trimestrielles et d'allocations probabilistes individuelles des anticipations d'inflation.

Le pré-protocole WP IV indique une couverture mensuelle à partir d'avril 2020 et des fichiers publics identifiés jusqu'au troisième trimestre 2026. Ces dates doivent être confirmées sur les fichiers réellement téléchargés ; le registre n'affirme pas que les microdonnées ont déjà été acquises ou auditées. Le guide CES v10 cité dans le pré-protocole donne notamment :
- `A0010` : identifiant stable du répondant ;
- `A0020` : pays ;
- `A0030` : vague ;
- `WGT` et `WGT_Q` : pondérations mensuelle et trimestrielle ;
- `C1120` : anticipation ponctuelle de l'inflation à 12 mois ;
- `C1150_1–8` jusqu'à la vague 30 (juin 2022), puis `C1152_1–10` à partir de la vague 31 (juillet 2022) : allocation probabiliste de 100 points sur des catégories d'inflation ;
- `C6120` : anticipation de variation des dépenses du ménage sur les 12 prochains mois ;
- `C6020` : variation rétrospective déclarée des dépenses sur les 12 derniers mois ;
- `C3010/C3110` : situation financière passée/anticipée ;
- `B7040_QUINTILE` : quintile de revenu disponible dérivé/imputé et calculé par pays-vague ;
- `B4050` : mesure d'attitude face au risque ;
- `B4100` : mesure de confiance interpersonnelle ;
- `Q2302/Q2352` : probabilités de retrouver/perdre un emploi, dans les sous-populations concernées.

### 2.1. Ruptures et limites CES à conserver

1. Ne pas comparer directement les entropies calculées sur huit catégories avant juillet 2022 et dix catégories après juillet 2022. Le pré-protocole propose une partition commune en six classes, dont la construction et les sommes de probabilité doivent être testées sur les fichiers.
2. Le recodage mensuel `EMP_STATUS` commence à la vague 32 (août 2022) selon le pré-protocole ; son harmonisation antérieure n'est pas présumée.
3. `C6120` est une anticipation déclarée de dépenses, pas une consommation observée. Le test primaire t→t+1 mesure l'évolution d'une anticipation au panel, pas la réalisation des dépenses anticipées.
4. `C6020` est rétrospectif et auto-déclaré ; il n'est pas une transaction administrative.
5. Les pondérations combinent des échantillons probabilistes et non probabilistes. La calibration ne garantit pas l'absence de biais de sélection.
6. Le guide signale une mise à jour des identifiants de panel autour de la diffusion T2 2024 ; le chaînage doit suivre le guide et les fichiers officiels, sans reconstruire des liens spéculatifs.
7. Les conditions d'utilisation CES décrites dans le pré-protocole réservent les fichiers à un usage scientifique, excluent l'usage commercial et la ré-identification, et interdisent la redistribution des microdonnées. Vérifier la version actuelle des conditions avant téléchargement ou diffusion.

### 2.2. Hypothèses WP IV distinctes

- H1 : l'incertitude subjective intra-individuelle dérivée des allocations probabilistes apporte une information incrémentale sur `C6120` à la vague suivante, au-delà de `C1120`, de l'anticipation de dépenses antérieure et des contrôles.
- H2 : le désaccord interindividuel dans les anticipations ponctuelles `C1120` apporte une information supplémentaire, au-delà de la moyenne du groupe et de l'incertitude individuelle.
- H3 : robustesse aux spécifications, valeurs extrêmes et pondérations.
- H4 : réplication externe dans d'autres pays CES après audit de comparabilité.

H1 et H2 ne doivent pas être fusionnées. L'entropie d'un répondant et la dispersion des réponses entre répondants sont deux objets statistiques différents. Les résultats du WP IV ne valideraient qu'une sous-partie observable de Psychobusiness, pas la théorie entière.

## 3. Togo — Afrobarometer R10 : variables vérifiées dans le codebook fourni

Le codebook Togo R10 et le questionnaire français révisé du 13 novembre 2024 ont été retrouvés dans les fichiers du projet et inspectés. Le codebook confirme notamment :
- `Q3` : orientation du pays ;
- `Q4A` : situation économique actuelle du pays ;
- `Q4B` : conditions de vie actuelles du répondant ;
- `Q5A` : conditions économiques du pays comparées à il y a 12 mois ;
- `Q5B` : conditions de vie personnelles comparées à il y a 12 mois ;
- `Q6` : conditions économiques du pays pour les 12 mois à venir ;
- `Q7A` : fréquence de manque de nourriture ;
- `Q37A` : confiance envers le président ;
- `Q37B` : confiance envers l'Assemblée nationale ;
- `Q37C` : confiance envers la commission électorale nationale ;
- `Q37D` : confiance envers le conseil communal.

Ces items ne forment pas un score psychologique unique. Q4A/Q4B/Q5A/Q5B/Q6 sont des évaluations subjectives économiques distinctes ; Q37A–Q37D mesurent la confiance institutionnelle envers des institutions différentes ; Q7A est une expérience de privation alimentaire et doit être distinguée des perceptions. Les modalités de refus et « ne sait pas » sont explicites dans le codebook et doivent être recodées selon la documentation, jamais traitées comme des niveaux ordinaux ordinaires.

Le guide technique du codebook décrit une enquête nationale auprès des citoyens de 18 ans et plus, échantillon aléatoire stratifié, en grappes et à plusieurs degrés ; stratification par région et milieu urbain/rural ; sélection des PSU avec probabilité proportionnelle à la taille ; huit ménages par PSU ; sélection du répondant avec alternance de quotas de genre ; taille d'échantillon 1 200 ; terrain du 14 au 30 novembre 2024. Les poids pays incluent `withinwt_ea` et `withinwt_hh`. Les identifiants exacts de PSU/EA et le poids à privilégier doivent encore être vérifiés dans le fichier de données et le guide de l'édition.

La date de diffusion publique indiquée dans les métadonnées du projet est le 27 février 2026. Cette vague ne peut donc pas être utilisée comme prédicteur connu en novembre 2024 dans une expérience de prévision pseudo-réelle. Elle reste utilisable pour une analyse transversale rétrospective, sous réserve des conditions de licence/citation.

## 4. Togo — EHCVM, Global Findex et séries macroéconomiques

Les dictionnaires publics de l'EHCVM 2021/22 confirment déjà plusieurs familles de variables : le fichier `s20a_me_tgo2021` contient `s20aq01` (perception de la pauvreté du pays), `s20aq02` (niveau de vie compte tenu du revenu du ménage), `s20aq03` et `s20aq04` (comparaisons avec les voisins et la capitale), `s20aq05` (rang sur une échelle de bien-être) et `s20aq06` (montant mensuel minimum jugé nécessaire pour un niveau de vie décent). Le fichier `ehcvm_individu_tgo2021` documente notamment `hhid`, `grappe`, `menage`, `vague`, `numind`, `hhweight`, `activ7j`, `activ12m`, `salaire` et `bank`. Le fichier `ehcvm_menage_tgo2021` documente `hhid`, `grappe`, `menage`, `vague`, les actifs et plusieurs catégories de chocs. Le fichier de pondérations expose `poids` et `panel`. Les libellés sont confirmés dans le dictionnaire, mais les modalités, valeurs manquantes, clés de fusion et propriétés des poids doivent être contrôlées sur les fichiers réels.

La métadonnée officielle précise que les deux passages saisonniers 2021/22 couvrent chacun une moitié différente de l'échantillon : ils ne constituent donc pas deux observations répétées des mêmes ménages. En revanche, le dictionnaire du fichier de couverture 2021/22 expose `PanelHH`, `s00q07d` (ménage interrogé en 2018/19 ?), `s00q07e` (même logement ?), `s00q07f1` (ancienne grappe) et `s00q07f2` (ancien numéro de ménage). Ces champs fournissent une piste réelle de liaison 2018/19–2021/22, mais ne prouvent pas à eux seuls un panel représentatif ou une pondération longitudinale valide : il faut vérifier le codage, la concordance des identifiants, les ménages suivis, les scissions/recompositions, l'attrition et les poids appropriés sur les fichiers téléchargés.

Pour EHCVM 2018/19, les catalogues publics confirment deux passages saisonniers sur des sous-échantillons distincts. Les identifiants exacts de variables pour le millésime 2018/19 doivent encore être cartographiés ; les champs de liaison figurant dans le questionnaire 2021/22 doivent être vérifiés contre la version 2018/19. Ne pas traiter les deux passages saisonniers comme un panel des mêmes ménages.

Global Findex doit être cartographié vague par vague. Les vagues espacées et les évolutions du questionnaire interdisent de présumer un panel individuel ou une mesure identique.

Les séries BCEAO/INSEED doivent être enregistrées individuellement par indicateur : fréquence, période de référence, date de publication, révisions, changements de définition et disponibilité historique.

## 5. France — CAMME et SRCV

### 5.1 CAMME

La documentation Insee décrit CAMME comme une enquête mensuelle auprès des ménages. Le plan est un panel rotatif de trois mois : les ménages sont réinterrogés sur trois mois consécutifs, et non suivis sur plusieurs années. Les résultats agrégés sont corrigés des variations saisonnières ; les coefficients sont réestimés et les historiques peuvent être révisés. CAMME est donc une candidate pour l'étude agrégée temporelle et une source complémentaire à WP IV, mais non le socle principal du test distributionnel individuel. Voir la [documentation méthodologique Insee](https://www.insee.fr/fr/metadonnees/source/serie/s1208/documentation-methodologique) et la [description de la source](https://www.insee.fr/fr/metadonnees/source/serie/s1208).

### 5.2 SRCV / EU-SILC

SRCV est une enquête annuelle transversale et longitudinale. Depuis la refonte de 2020, le suivi du panel est de quatre ans ; les périodes antérieures ont une architecture différente et doivent être séparées jusqu'à audit des questionnaires, identifiants et poids longitudinaux. La présence d'un panel ne garantit ni la disponibilité d'une variable identique chaque année ni la représentativité des répondants qui restent.

Références : [présentation SRCV 2025](https://www.insee.fr/fr/metadonnees/source/operation/s2277/presentation) et [traitement statistique et documents de collecte](https://www.insee.fr/fr/metadonnees/source/operation/s2277/processus-statistique).

## 6. Statuts d'admissibilité

- `UNVERIFIED` : item ou code non confirmé dans le questionnaire/dictionnaire.
- `DOCUMENTED` : libellé/code repéré dans une documentation, sans validation sur les données.
- `ACCESS_PENDING` : variable documentée, fichier non encore acquis.
- `ADMISSIBLE_CROSS_SECTION` : utilisable pour une coupe transversale sous réserve du plan d'échantillonnage.
- `ADMISSIBLE_PANEL_TRANSITION` : identifiants, suivi, attrition et poids longitudinaux vérifiés.
- `ADMISSIBLE_TEMPORAL_ORIGIN` : disponibilité et millésime vérifiés à l'origine.
- `REJECTED` : fuite temporelle, mesure incompatible, droits non conformes ou défaut bloquant.

Le statut est attaché à une source-version et à un dessin empirique, jamais au concept seul.

## 7. Opérations suivantes

1. Télécharger et auditer les fichiers CES France, leur guide v10, dictionnaires, révisions et liens d'identifiants ; ne pas supposer que les fichiers sont déjà présents.
2. Produire les effectifs bruts et effectifs pondérés/efficaces, attrition, doublons, complétude des variables et cohérence de l'allocation probabiliste.
3. Exécuter les contrôles du pré-protocole WP IV avant toute estimation confirmatoire.
4. Pour Afrobarometer R10, relier le codebook au fichier de données, confirmer poids/PSU, contrôler les modalités et préparer uniquement une analyse transversale rétrospective.
5. Obtenir les questionnaires/dictionnaires EHCVM et vérifier le panel avant de créer un jeu de transition.
6. Garder SRCV, CAMME et CES comme trois produits statistiques distincts.
7. Ne jamais déposer les microdonnées dans GitHub ; publier uniquement code, documentation et résultats agrégés autorisés.

## 8. Références documentaires

- European Central Bank. *Consumer Expectations Survey — Microdata Guide*, version 10 (référence citée dans le pré-protocole WP IV).
- Insee. [CAMME — description de la source](https://www.insee.fr/fr/metadonnees/source/serie/s1208).
- Insee. [CAMME — documentation méthodologique](https://www.insee.fr/fr/metadonnees/source/serie/s1208/documentation-methodologique).
- Insee. [SRCV 2025 — présentation statistique](https://www.insee.fr/fr/metadonnees/source/operation/s2277/presentation).
- Insee. [SRCV 2025 — traitement statistique et documents de collecte](https://www.insee.fr/fr/metadonnees/source/operation/s2277/processus-statistique).
- World Bank Microdata Library. [EHCVM Togo 2021/22](https://microdata.worldbank.org/catalog/6521).
- Afrobarometer. [Survey resources — Togo](https://www.afrobarometer.org/surveys-and-methods/survey-resources/).
