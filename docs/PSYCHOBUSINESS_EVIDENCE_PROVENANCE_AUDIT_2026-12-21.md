# Audit de provenance empirique — manuscrit Psychobusiness

**Date :** 21 décembre 2026  
**Périmètre :** chapitres 18, 19, 22 et 23 ; contrôle des sorties agrégées, commits, scripts, workflows et limites de traçabilité.  
**Nature :** audit documentaire et numérique interne, non une expertise scientifique indépendante ni un avis juridique.

## 1. Résultat général

Les chiffres principaux des chapitres 18, 19, 22.2, 22.4 et 23 ont été rapprochés des artefacts réels des exécutions GitHub Actions. Les cinq exécutions examinées sont terminées avec succès. Les analyses confirmatoires WPIV n'ont pas été modifiées : le présent travail porte uniquement sur la traçabilité, les rapports documentaires et la rédaction du livre.

| Chapitre / résultat | Run | Commit de code | Statut |
|---|---:|---|---|
| 18 — WPIV France, estimation principale | 49599603940 | `23add674dc3f086c21295d3c391522c721fb4f79` | Succès ; chiffres rapprochés |
| 18 — sensibilité dynamique | 49724872292 | `6c1bf2374aa7df73eb229985570bf1f25c5c5adb` | Succès ; rapport agrégé archivé |
| 19 — cohortes CES à six et onze pays | 49599603940 | `23add674dc3f086c21295d3c391522c721fb4f79` | Succès ; chiffres rapprochés |
| 22.2 — holdout temporel Background–Monthly, vague 73 vers 81 | 49741050072 | `4ea8adf8c55cb26364717980d6b0cb83183164a7` | Succès ; une plage de gains corrigée |
| 22.4 — leave-one-country-out, vague 81 | 49725489963 | `c729689887a710d63bcd2f796200d65f9818aef9` | Succès ; chiffres rapprochés |
| 23 — pont externe partiel NY Fed SCE | 50017870307 | `36d33b4ca410aef55179d5ed4ee58c3733781d10` | Succès ; résultats actualisés et limites précisées |

Les rapports techniques durables sont :
- `docs/WPIV_DYNAMIC_PANEL_BIAS_RUN_49724872292.md`
- `docs/PSYCHOBUSINESS_TEMPORAL_HOLDOUT_RUN_49741050072.md`
- `docs/LOCO_BACKGROUND_MONTHLY_RUN_49725489963.md`
- `docs/psychobusiness_nyfed_sce_external_bridge_validation.md`

Les liens des exécutions sont conservés dans ces rapports. Le dépôt étant privé à la date de l'audit, ces liens ne constituent pas encore un supplément public accessible aux lecteurs.

## 2. WPIV France — chapitre 18

Le run 49599603940 a terminé avec succès. L'artefact `wpiv-audit-reports` (ID 16912188780) porte le SHA-256 `f8d9dfa7b47dbb08f6bc6d3c1ae66e66cf0544f231a9d7beb0250c84025234ec`. Le manifeste analytique interne identifie le run `20261215T171438Z`, le modèle et la configuration par empreintes SHA-256.

L'audit des données a enregistré les fichiers CES mensuels et Background suivants :

| Fichier | SHA-256 |
|---|---|
| `ecb.CES_data_2020_monthly.en.csv` | `0d4bc32fe251ac9f3c9668235f1a46cda3c13a39a2f37412c15a2f709ea43214` |
| `ecb.CES_data_2021_monthly.en.csv` | `7fd24b8192e7b65dc261e044dcc11f0cc1e36c7f35db054d5f94a8012f638ec8` |
| `ecb.CES_data_2022_monthly.en.csv` | `eff44316eabd9e00d9ccfae26ddfaa8df19cff9878f5e014a0449b340a620e91` |
| `ecb.CES_data_2023_monthly.en.csv` | `765a383d33870e65afa68f4a1a7ddbadf707cd6c242ca66e9e13503bda0dc914` |
| `ecb.CES_data_2024_monthly.en.csv` | `73123736a0be68d5cf7d0663bcd1bad1f0ef72fc57fa244ae2a0f0f7782bc5ea` |
| `ecb.CES_data_2025_monthly.en.csv` | `3ac15f1021d62e2fd63811da4517f0dc0712eeb9520ad8412a0f4950ed9aefb3` |
| `ecb.CES_data_2026_monthly.en.csv` | `8384f6b6881aa613241427e0bf69cae23ece25b8515c869276402f6632c6197d` |
| `ecb.CES_data_background.en.csv` | `ea4e9821864cfb763288bab8d0067532b5d4aefb673a6feaf12445652d0e37a3` |

L'audit signale 231 240 lignes françaises, zéro doublon individu-vague, 218 540 distributions probabilistes valides et 12 700 invalides. L'échantillon complet des modèles principaux comprend 140 352 observations et 13 475 répondants. Les résultats confirmatoires pondérés demeurent négatifs au sens du test : U_it, β = −0,2549, p = 0,1533 ; D_g,t, β = +0,00750, p = 0,8019 ; test conjoint χ²(2) = 2,096, p = 0,3507. Le holdout WPIV rapporte une amélioration de MAE d'environ 0,10 %, mais une légère dégradation de RMSE : aucun gain prédictif matériel n'est démontré.

### Sensibilité dynamique

Le run 49724872292 utilise le même échantillon complet M3, 140 352 observations et 13 475 répondants. L'estimation à effets fixes sans résultat retardé donne U_it β = −0,3242, p = 0,0849 ; la version non pondérée donne β = −0,4374, p = 0,0081. Cette différence souligne la sensibilité à la pondération.

Quatre des cinq spécifications Difference-GMM présentent un rejet AR(2) ou Hansen. La seule spécification dont les deux diagnostics ne rejettent pas les conditions usuelles inclut deux retards du résultat ; elle est non pondérée et ne soutient ni U_it (p = 0,772), ni D_g,t (p = 0,771). Elle ne fournit donc pas de résultat dynamique positif robuste.

## 3. Comparaisons internationales — chapitre 19

Le run 49599603940 contient les résultats groupés à six pays (BE, DE, ES, FR, IT, NL) sur les vagues 4 à 80 pour les issues à t+1, et à onze pays (AT, BE, DE, EL, ES, FI, FR, IE, IT, NL, PT) sur les vagues 28 à 80.

Les valeurs du manuscrit ont été vérifiées :
- modèle groupé M3 à six pays : U_it β = −0,3642, p = 0,000062 ; D_g,t p = 0,7955 ;
- modèle groupé M3 à onze pays : U_it β = −0,2404, p = 0,0183 ; D_g,t p = 0,3358 ;
- sensibilité stricte au support M3 : six pays β(U_it) = −0,3678, p = 0,000078 ; onze pays β(U_it) = −0,2285, p = 0,0354 ;
- test Cochran Q pour U_it : p = 0,498 (six pays) et p = 0,276 (onze pays).

Ces résultats sont exploratoires, pondérés par WGT avec erreurs-types regroupées par répondant. Le non-rejet de Cochran Q ne démontre pas l'équivalence des pays. Les résultats ne sont pas causaux et ne constituent pas une réplication indépendante.

**Limite non résolue :** la sous-section 19.5 sur les séries BCS agrégées et Eurostat n'est pas couverte par les cinq artefacts audités ici. Ses classeurs source, versions, empreintes, scripts, runs et résultats doivent être reliés à un registre spécifique avant publication. Ne pas la présenter comme vérifiée par le run WPIV.

## 4. Holdout temporel Background–Monthly — chapitre 22.2

Le run 49741050072 a été vérifié sur son artefact ID 16971853276. Le train est la vague 73 (19 364 observations complètes) et le test la vague 81 (19 272). Les deux vagues partagent 8 377 répondants ; 10 895 répondants du test ne sont pas observés dans la vague d'entraînement.

La correction suivante a été appliquée au manuscrit : sur l'ensemble du test, les gains incrémentaux de R² vont de 0,27 à 3,66 points ; le gain de 4,09 points concerne uniquement les nouveaux répondants pour l'anticipation des prix MAM. Chez les nouveaux répondants, le gain pour l'anticipation des revenus MAM est pratiquement nul (+0,009 point). Cette nuance doit rester visible.

Le test est temporel mais interne à la CES ; certains répondants réapparaissent. Les poids Monthly combinés ne constituent pas une variance complète fondée sur le plan de sondage. L'artefact ne contient pas les empreintes des fichiers CES d'entrée : cette traçabilité reste à compléter.

## 5. Transport géographique — chapitre 22.4

Le run 49725489963 a testé 19 272 cas complets de la vague 81 sur onze pays. Chaque pays a été entièrement exclu de l'entraînement. La comparaison pertinente est le modèle démographique + variables Psychobusiness contre le modèle démographique seul.

Les gains de R² sont positifs pour quatre issues sur six : prix MAM (+0,02844), prix ERPS (+0,02155), logement ERPS (+0,01703) et revenus ERPS (+0,01661). Ils sont légèrement négatifs pour logement MAM (−0,00209) et revenus MAM (−0,00025). Les MAE suivent la même tendance générale. Aucun intervalle d'incertitude des différences de performance n'est disponible dans l'artefact.

Il s'agit d'un transport géographique interne à la même enquête, pas d'une validation externe indépendante. L'artefact ne fournit pas les empreintes des fichiers d'entrée.

## 6. Pont externe partiel NY Fed SCE — chapitre 23

Le run 50017870307 a terminé avec succès le 17 décembre 2026. Son artefact ID 17099436623 porte le SHA-256 `c86729f6575d373348a327fdc7d0e07b617352003615756aa7ff5f08ae7e385b`. Le script est `scripts/run_nyfed_sce_external_bridge_validation.py`, blob `5a1ccb4e8cd5744d6fc49855bd1f4bafc6a825b6`.

Les fichiers sont identifiés par empreinte :
- archive 2020–2024 : SHA-256 `1b57ffb75c2170d767f46a001002db8c40c228fe5691f6dd19e39777ffe469c6`, période 2020-01 à 2024-12, 8 184 répondants ayant un bloc QNUM complet ;
- extraction récente : SHA-256 `91ed17a541aea463158a38dee9f3f2a5613a432dd5d5b458962b31224ba05d65`, période 2025-01 à 2026-01, 1 551 répondants ayant un bloc QNUM complet.

Les corrélations de Spearman pondérées entre les scores de connaissances et l'IQR de la densité d'inflation à un an sont négatives dans les deux périodes. Les régressions pondérées utilisent HC3 et contrôlent la médiane Q9_cent50. Les intervalles bootstrap reposent sur 999 rééchantillonnages de répondants et ne sont pas des intervalles de variance design-based. Les items QNUM sont administrés aux nouveaux répondants ; le score total à sept items est exploratoire et ne constitue pas une échelle unidimensionnelle validée.

L'analyse est un pont externe partiel : Q9_iqr n'est pas la mesure d'entropie CES/WPIV ; la SCE est une enquête américaine ; les pondérations et erreurs-types ne reproduisent pas intégralement son plan complexe. Elle ne démontre ni invariance de mesure ni causalité.

L'attribution inscrite dans l'artefact est conservée : « Source: Survey of Consumer Expectations, © 2013-2026 Federal Reserve Bank of New York (FRBNY). The SCE data are available without charge at newyorkfed.org and may be used subject to license terms posted there. FRBNY disclaims any responsibility for this analysis and interpretation of SCE data. » Les conditions générales de la New York Fed demandent de conserver les avis de copyright et identifiants de source, de distinguer clairement les modifications et de ne pas suggérer un soutien ou un endossement de la Banque.

## 7. Droits et diffusion

La page officielle BCE, mise à jour le 23 octobre 2026, exige la citation « ECB Consumer Expectations Survey », la mention exacte « This paper uses data from the ECB Consumer Expectations Survey », l'envoi d'une copie de toute recherche fondée sur les données à `ecb-ces@ecb.europa.eu`, et indique que les données ne doivent pas être employées ou divulguées à des fins commerciales. La portée de cette restriction sur un livre vendu qui présente uniquement des résultats agrégés dérivés doit être clarifiée par écrit auprès de la BCE. Aucune autorisation commerciale écrite n'est enregistrée à la date de cet audit.

En conséquence, **la diffusion commerciale de la version actuelle doit rester suspendue jusqu'à la réponse écrite de la BCE**. Cette recommandation est une précaution éditoriale ; elle ne prétend pas trancher juridiquement la portée de la licence.

## 8. Actions restantes avant publication

1. Envoyer la demande de clarification BCE préparée dans `docs/ECB_CES_PUBLICATION_RIGHTS_REQUEST_DRAFT.md` et archiver la réponse.
2. Ajouter au prochain run temporel et LOCO les SHA-256 de chaque fichier CES d'entrée, ainsi que le manifeste de variables, les règles d'éligibilité et le script versionné.
3. Compléter le registre BCS/Eurostat de la section 19.5, ou retirer provisoirement cette sous-section.
4. Ajouter des citations auteur-date dans le corps du manuscrit pour les sources théoriques et méthodologiques, et relier les chiffres aux rapports techniques.
5. Préparer un supplément de réplication public composé uniquement de sorties agrégées, scripts et métadonnées autorisés, après clarification des droits CES.
6. Faire relire les résultats par un chercheur indépendant et vérifier les tableaux, arrondis, unités et citations.
7. Ne pas annoncer la validation de CI comme validation scientifique : l'audit présent est documentaire et numérique.

