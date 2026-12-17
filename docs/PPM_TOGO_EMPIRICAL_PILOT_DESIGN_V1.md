# PPM — protocole du pilote empirique Togo V1

**Statut :** plan de données et protocole à préenregistrer. Les fichiers microdonnées n'ont pas encore été téléchargés, harmonisés ni analysés.  
**Objectif :** passer des tests synthétiques à une validation prédictive réelle, sans confondre coupe transversale, prévision temporelle et causalité.

## 1. Sources identifiées

### A. Afrobarometer — Togo Round 10

La page officielle présente le jeu Togo Round 10, daté du 27 février 2026, avec téléchargements SAV et CSV. Afrobarometer met également à disposition des jeux fusionnés, codebooks et une politique d'accès/usage. Les thèmes couvrent notamment les attitudes citoyennes, l'économie, la gouvernance et les expériences de vie.

**Usage possible :** indicateurs d'expérience économique vécue, de perception, de confiance et d'évaluation de la situation, à confirmer dans le questionnaire et le codebook.

**Plan de sondage désormais confirmé par le codebook officiel Togo R10 :** stratification par région et milieu urbain/rural ; PSU tirées avec probabilité proportionnelle à la taille ; huit ménages par PSU ; sélection individuelle par quota de genre puis tirage aléatoire ; cadre RGPH5 de novembre 2022. Taux de réponse publié : 56,34 % ; substitution des aires d'énumération : 0,6 %. Les poids nationaux sont withinwt_ea (taille de population de l'EA) et withinwt_hh (taille de population de l'EA et taille du ménage). Pour un estimand individuel, withinwt_hh est le candidat principal, withinwt_ea restant une sensibilité.

**Blocage technique maintenu :** les exports CSV/SAV fournis ne contiennent pas de champ PSU/EA ni de champ stratum explicite. REGION et URBRUR sont documentés comme dimensions de stratification, mais leur combinaison ne sera pas transformée en identifiant de strate sans confirmation du nombre et de la définition exacts des strates. La méthode de variance/poids de réplication n'est pas documentée dans les fichiers. Les variables exactes ne doivent pas être supposées avant inspection des libellés, modalités, dates et filtres.

**Limite :** une enquête transversale ne permet pas de prédire directement un comportement individuel futur. Elle permet d'abord une prédiction concurrente sur répondants tenus à l'écart, ou une validation temporelle entre vagues si les items sont harmonisables.

### B. EHCVM Togo 2021–2022 — INSEED / Banque mondiale / UEMOA

La version publique v02 décrit une enquête nationale d'environ 6 100 ménages, avec unités ménage, individu et communauté. Les thèmes documentés incluent emploi, revenus, épargne et crédit, consommation, sécurité alimentaire, actifs, chocs, stratégies de survie et appréciation subjective de la pauvreté.

Le plan documenté est à deux degrés : 540 zones de dénombrement, puis 12 ménages sélectionnés par zone. Les deux vagues de collecte couvrent des moitiés distinctes de l'échantillon pour tenir compte de la saisonnalité. **Il ne faut donc pas traiter les deux vagues comme un panel des mêmes ménages.** Les mêmes grappes peuvent servir à des comparaisons de contexte, sous réserve du dictionnaire et des identifiants autorisés.

**Usage possible :** prédire une situation de sécurité alimentaire, une épargne déclarée, un recours au crédit ou un niveau de vulnérabilité, à partir d'indicateurs disponibles avant la cible et non dérivés de celle-ci.

**Limite :** la collecte 2021–2022 est une coupe transversale organisée en deux vagues saisonnières, pas un suivi longitudinal individuel. La version publique impose un engagement de confidentialité et des règles de non-réidentification.

### C. Global Findex 2025 — Togo

La base Global Findex 2025 propose près de 300 indicateurs sur la détention de compte, l'épargne, le crédit, les paiements, l'usage numérique et la résilience financière. Les vagues publiées couvrent 2011, 2014, 2017, 2021 et 2024. Les données sont proposées au niveau pays et en microdonnées individuelles. Le Togo est bien couvert.

**Usage possible :** indicateurs de détention de compte, épargne formelle, emprunt, paiements numériques et résilience financière. Les variables psychologiques candidates (inquiétude financière, capacité déclarée à réunir des fonds d'urgence, confiance ou contrôle perçu si présents) doivent être confirmées dans le questionnaire et le codebook.

**Limite :** cinq vagues transversales ne forment pas une série annuelle longue. Les agrégats nationaux seuls sont insuffisants pour entraîner un modèle temporel complexe. La microdonnée permet une analyse individuelle, mais la disponibilité des variables et le plan d'enquête doivent être audités.

## 2. Rôle des sources et stratégie de triangulation

| Source | Unité principale | Ce qu'elle peut tester | Ce qu'elle ne permet pas à elle seule |
|---|---|---|---|
| Afrobarometer Togo R10 | Individu | Perceptions, expériences, attitudes et évaluations déclarées | Suivi futur du même répondant |
| EHCVM 2021/22 | Ménage, individu, communauté | Épargne, crédit, consommation, sécurité alimentaire, chocs, pauvreté subjective | Panel individuel entre les deux vagues |
| Global Findex 2011–2024 | Individu et agrégat pays | Inclusion financière, épargne, emprunt, paiements, résilience | Série annuelle nationale ou mesure complète des croyances |
| WDI / BCEAO / autres séries officielles | Pays-période | Contexte macroéconomique et institutionnel daté | Mesure psychologique individuelle |

Les sources ne doivent pas être fusionnées simplement parce qu'elles concernent le Togo. Il faut établir une table de correspondance : unité, période de référence, géographie, population, définition des variables, pondération, date de collecte et date de publication. Les données macro nationales peuvent enrichir une analyse individuelle seulement si la période et l'information disponible à la date de prévision sont cohérentes ; les erreurs écologiques doivent être évitées.

## 3. Deux voies empiriques à ne pas confondre

### Voie 1 — prédiction transversale hors échantillon

Objectif initial réaliste : vérifier si des variables de perception/attitude ajoutent de l'information pour prédire un résultat économique observé dans la même enquête, sur des individus ou grappes jamais utilisés pour ajuster le modèle.

Cela reste une **prédiction concurrente** et non une prévision du futur. Le vocabulaire des résultats doit le préciser.

### Voie 2 — généralisation temporelle entre vagues

Entraîner sur une vague antérieure et tester sur une vague ultérieure, uniquement lorsque les questionnaires, populations, concepts, codages et plans sont suffisamment comparables. Afrobarometer R9/R10, EHCVM 2018/19 et 2021/22, et les vagues Global Findex peuvent être étudiés pour cette voie.

Les vagues ne sont pas des panels individuels sauf preuve explicite d'un identifiant longitudinal valide et d'un suivi des mêmes unités. Les variations de composition, de questionnaire et de contexte doivent être séparées des changements de comportement.

## 4. Hypothèses à préenregistrer sur les données réelles

- **R0 — aucune valeur incrémentale :** les variables psychologiques ne réduisent pas la perte prédictive de M0.
- **R1 — valeur moyenne :** le niveau moyen d'une mesure validée améliore la prévision.
- **R2 — valeur distributionnelle :** dispersion, quantiles ou asymétrie ajoutent une information au-delà de la moyenne.
- **R3 — hétérogénéité :** les relations diffèrent entre groupes, régions ou niveaux individuels/communautaires.
- **R4 — non-linéarité :** une relation lisse ou à seuil améliore la prévision hors échantillon.
- **R5 — stabilité temporelle :** les gains se transportent entre vagues comparables.
- **R6 — stabilité géographique :** les gains se transportent entre régions ou grappes non utilisées à l'ajustement.

Les hypothèses R1–R6 sont réfutées si leurs gains ne résistent pas aux références, aux tests temporels/géographiques et à la propagation de l'incertitude. Les hypothèses nouvelles après inspection des résultats seront enregistrées dans un protocole distinct.

## 5. Modèles et références

Pour une cible binaire : régression logistique pondérée, puis modèle non linéaire simple seulement si la taille d'échantillon et le plan le permettent. Pour une cible ordinale : modèle ordinal et score de probabilité ordonnée. Pour une cible continue : régression linéaire, modèle robuste, puis régression quantile si elle correspond à la question. Les modèles multiniveaux sont réservés aux données avec nombre suffisant de grappes/groupes.

Références minimales :
1. prédiction majoritaire ou fréquence pondérée de base, selon la cible ;
2. dernière valeur ou moyenne historique, si la structure temporelle le justifie ;
3. modèle socio-économique/institutionnel M0 ;
4. M0 + niveau moyen ;
5. M0 + distribution ;
6. modèle non linéaire ou multiniveau préspécifié.

Les modèles complexes ne sont introduits qu'après établissement de la performance de ces références.

## 6. Plan d'évaluation

- Découpage par grappes/aires de dénombrement lorsque possible, afin d'éviter que des ménages d'une même zone apparaissent dans l'entraînement et le test.
- Validation temporelle entre vagues lorsque les variables sont comparables.
- Validation géographique en laissant de côté des régions ou grappes.
- Prétraitements, imputations, sélection de variables, standardisation et choix des seuils ajustés uniquement sur l'entraînement.
- Métriques pondérées : MAE/RMSE pour cible continue ; log-loss, Brier, calibration et PR-AUC pour cible binaire ; scores ordinaux pour cible ordonnée.
- Intervalles d'incertitude et tests de comparaison adaptés au plan d'enquête, aux grappes et aux dépendances.
- Analyses de sensibilité aux valeurs manquantes, aux définitions de cible, aux pondérations et aux changements de questionnaire.
- Rapport explicite des résultats nuls, des sous-groupes où le modèle se dégrade et des différences de calibration.

La performance prédictive et l'inférence de plan d'enquête sont deux objets distincts. Les poids de cas seuls ne justifient pas des erreurs-types de plan complexe. Le codebook confirme désormais les dimensions de stratification, le tirage PPPS des PSU, la taille de grappe et les poids withinwt_ea/withinwt_hh. Il manque encore dans les exports la clé PSU et le champ de strate opérationnel, ainsi qu'une méthode de variance ou des poids répliqués ; aucun intervalle de confiance design-based ne doit être calculé avant réception de ces éléments.

## 7. Gouvernance et confidentialité

1. Télécharger les données uniquement depuis les portails officiels et respecter chaque politique d'usage.
2. Conserver les fichiers bruts hors du dépôt GitHub, dans un espace local sécurisé et chiffré.
3. Ne jamais versionner les microdonnées, identifiants, coordonnées sensibles ou fichiers permettant une ré-identification.
4. Versionner seulement le code, les métadonnées, le dictionnaire non sensible, les manifests, les scripts et les sorties agrégées autorisées.
5. Conserver les versions, dates de téléchargement, empreintes cryptographiques, citations et licences.
6. Ne pas fusionner les enquêtes individuelles au niveau du répondant sans clé de correspondance légitime et documentée.

## 8. Conditions de passage à l'analyse

Le pilote ne commencera qu'après :
- téléchargement légal et inventaire des fichiers ;
- inspection des questionnaires, dictionnaires et plans d'échantillonnage ;
- cartographie des variables candidates avec libellés et modalités exactes ;
- choix d'une seule cible primaire et d'un horizon défendable ;
- vérification des variables qui pourraient créer une fuite ou un chevauchement tautologique ;
- préenregistrement des modèles, métriques et découpages ;
- validation de la politique de conservation des données.

**Décision actuelle :** Afrobarometer Togo Round 10, EHCVM 2021/22 et Global Findex 2025 constituent des sources plausibles et documentées pour un pilote togolais. Elles ne forment pas ensemble un panel longitudinal individuel. La première analyse devra être présentée comme une validation prédictive transversale ou une généralisation entre vagues, pas comme une preuve de prévision comportementale future.

## 9. Sources officielles consultées

- Afrobarometer, *Togo Round 10 data (2025)* : https://www.afrobarometer.org/survey-resource/togo-round-10-data-2024/
- Afrobarometer, *Survey resources and data* : https://www.afrobarometer.org/surveys-and-methods/survey-resources/
- World Bank Microdata Library / INSEED, *Togo EHCVM 2021–2022*, Ref. TGO_2021_EHCVM-2_v02_M : https://microdata.worldbank.org/catalog/6279
- World Bank, *Global Findex Database 2025 — Download data* : https://www.worldbank.org/en/publication/globalfindex/download-data
- World Bank, *Global Findex — Togo country profile* : https://digitalfinance.worldbank.org/country/togo
