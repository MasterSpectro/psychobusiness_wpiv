# Psychobusiness — plan d'analyse préalable BCS agrégé UE

**Version :** 0.1 — 17 décembre 2026  
**Statut :** plan d'analyse exploratoire, non enregistré ; extraction et audit initial de couverture réussis ; **estimation bloquée en attente de résolution des ruptures de comparabilité documentées**.  
**Unité :** agrégat UE × mois.  
**Question centrale :** les caractéristiques de la distribution des réponses des consommateurs apportent-elles une information prédictive supplémentaire sur l'évolution du commerce de détail, au-delà des fondamentaux économiques et des soldes moyens conventionnels ?

> Ce document n'est pas une préinscription confirmatoire. Les fichiers sources et leurs couvertures ont été inspectés pour vérifier l'admissibilité des mesures. Le protocole doit être gelé avant toute estimation des modèles et tout examen des performances prédictives.

## 1. Rôle dans le programme Psychobusiness

Cette étude est un test empirique ciblé de la proposition distributionnelle de Psychobusiness. Elle ne vise pas à valider l'ensemble du programme, ni à démontrer un mécanisme psychologique individuel.

La proposition mise à l'épreuve est limitée :

> À information macroéconomique comparable et à solde moyen des réponses contrôlé, la forme de la distribution des réponses des consommateurs sur leur situation financière future et leurs intentions d'achats importants peut-elle améliorer la prévision à court terme du volume des ventes au détail dans l'Union européenne ?

Le test est pertinent parce que les questions BCS Q2 et Q9 portent directement sur la situation financière future des ménages et les achats importants envisagés. La Commission inclut déjà les soldes de ces deux questions dans le Consumer Confidence Indicator (CCI). Le test doit donc établir si les propriétés distributionnelles ajoutent une information au-delà des soldes, et non simplement montrer que les anticipations sont associées à l'activité.

## 2. Niveau d'analyse et admissibilité des données

### 2.1 Unité

L'unité primaire est **l'agrégat de l'Union européenne par mois**. Les séries de parts de réponses BCS détaillées Q2 et Q9 disponibles dans le classeur officiel sont des agrégats UE et zone euro ; le classeur indique que les séries détaillées correspondantes ne sont pas disponibles au niveau de chaque pays.

Il est interdit :
- de présenter ces observations comme des microdonnées individuelles ;
- de construire artificiellement un panel pays-mois à partir des agrégats UE/EA ;
- d'interpréter les coefficients comme des effets psychologiques individuels ;
- de traiter UE et zone euro comme deux réplications indépendantes : les deux agrégats se chevauchent fortement.

L'agrégat zone euro sera uniquement une analyse de sensibilité.

### 2.2 Sources et couverture auditée

| Source | Mesure | Couverture actuelle auditée |
|---|---|---|
| Commission BCS, parts de réponses NSA | Q2 et Q9, six catégories de réponse, UE et EA | 1985-01 à 2026-11 ; 503 mois par question et agrégat |
| Eurostat `sts_trtu_m` | Volume des ventes de détail, NACE G47, SCA, indice 2021=100, EU27_2020 | 2000-01 à 2026-10 ; 322 mois |
| Eurostat `prc_hicp_minr` | Inflation HICP, taux annuel, EU27_2020 | 2000-12 à 2026-10 ; 311 mois |
| Eurostat `une_rt_m` | Taux de chômage mensuel, désaisonnalisé, EU27_2020 | 2000-01 à 2026-10 ; 322 mois |
| Eurostat `ei_bsco_m` | Consumer Confidence Indicator, EU27_2020 | 1995-01 à 2026-11 ; 383 mois |
| Commission BCS, `uncertainty_total_nsa` | Solde officiel de l'incertitude des consommateurs, UE et EA | 2019-04 à 2026-11 ; 92 mois |

La fenêtre commune actuelle entre le volume de détail, HICP, chômage et CCI est 2000-12 à 2026-10, soit 311 mois, avant fusion des caractéristiques BCS. Les données Eurostat archivées sont les dernières valeurs disponibles ; elles ne constituent pas des millésimes historiques en temps réel.

### 2.3 Limites temporelles et de composition

Les parts de réponses BCS sont non désaisonnalisées. Les analyses doivent donc inclure des effets de mois de l'année ou une procédure saisonnière définie uniquement sur l'échantillon d'apprentissage.

Les agrégats UE/EA ont connu des changements de composition et de pondération (élargissements de l'UE et de la zone euro, révisions des pondérations). Les notes officielles signalent notamment des changements en 2004, 2007 et 2013. Ces changements doivent être traités comme des ruptures potentielles, pas comme de simples détails administratifs.

Le CCI a été redessiné à compter de janvier 2019. Il ne doit pas être supposé strictement homogène sur toute la période sans test de rupture ou analyse par sous-période.

La question d'incertitude est devenue un élément obligatoire du programme BCS en mai 2021 ; des observations de la phase de test permettent de calculer l'indicateur UE à partir d'avril 2019. Le solde `CONS_UNC` sera donc un benchmark secondaire sur un échantillon plus court. Son signe source sera conservé jusqu'à vérification définitive de la convention de codage.

## 3. Variables et construction des mesures

### 3.1 Variables BCS primaires

- **Q2 :** évolution attendue de la situation financière du ménage au cours des douze prochains mois.
- **Q9 :** intention de dépenser davantage ou moins pour des achats importants au cours des douze prochains mois, par rapport aux douze mois précédents.

Les six modalités sont codées `PP`, `P`, `E`, `M`, `MM` et `N` (ne sait pas). Les parts mensuelles sont contrôlées pour leur somme, avec tolérance de ±1 point de pourcentage en raison des arrondis, puis normalisées à 1 pour calculer les caractéristiques distributionnelles.

### 3.2 Variables de niveau moyen

Pour chaque question, le solde est calculé selon la convention BCS :

[
B_{q,t}=100[(p_{PP}+p_P)-(p_M+p_{MM})].
]

La modalité neutre et la modalité « ne sait pas » ne contribuent pas au solde. Ces soldes représentent l'information de tendance centrale à contrôler avant de tester les mesures distributionnelles.

### 3.3 Caractéristiques distributionnelles primaires

Pour chaque question (q), la mesure principale est l'entropie de Shannon sur les six catégories, y compris « ne sait pas » :

[
H_{q,t}=-sum_{k=1}^{6}p_{k,q,t}log(p_{k,q,t}),
qquad
H^{*}_{q,t}=H_{q,t}/log(6).
]

L'entropie normalisée varie entre 0 et 1. Elle mesure la diversité de la distribution agrégée des réponses ; elle ne mesure pas directement l'incertitude subjective d'un individu.

Les caractéristiques secondaires, non substituables à la mesure principale, sont :
- entropie normalisée sur les cinq réponses substantielles, conditionnellement à une réponse autre que « ne sait pas » ;
- part « ne sait pas » ;
- part des réponses extrêmes (PP+MM) ;
- variance d'un score ordinal ((2,1,0,-1,-2)), sous hypothèse explicite d'espacement égal entre les cinq catégories substantielles.

Aucun indice de polarisation n'est calculé dans cette étude : une mesure de polarisation nécessiterait une définition formelle et une justification distinctes.

### 3.4 Benchmark d'incertitude officiel

Le solde BCS `CONS_UNC` est un indicateur direct distinct du CCI et de l'entropie Q2/Q9. Il sera utilisé uniquement dans des analyses secondaires à partir de 2019-04, avec une sensibilité limitée à la période obligatoire à partir de 2021-05. Il ne sera pas interprété directionnellement avant validation de sa convention de signe.

## 4. Variable économique cible, horizon et calendrier d'information

La cible primaire est la croissance mensuelle du volume des ventes de détail :

\[
Y_{t+1}=100[\log(R_{t+1})-\log(R_t)],
\]

où \(R_t\) est l'indice Eurostat du volume des ventes de détail, NACE G47, ajusté des effets saisonniers et calendaires.

L'horizon primaire est un mois. Un horizon cumulé de trois mois sera secondaire. Cette cible représente le commerce de détail, et non la consommation totale des ménages, le PIB ou le bien-être économique.

### 4.1 Convention de disponibilité à l'origine

L'audit des calendriers officiels permet de fixer une convention de retards conservatrice pour une origine de prévision à la fin du mois \(t\) :

| Variable | Disponibilité publiée | Retard retenu à l'origine \(t\) |
|---|---|---|
| Parts BCS Q2/Q9 et CONS_UNC | Résultats détaillés publiés deux jours ouvrés avant la fin du mois ; transmission des réponses consommateurs à la Commission généralement sept jours ouvrés avant la fin du mois | \(t\) |
| CCI agrégé UE/EA | Flash publié autour du 20 du mois ; résultats détaillés BCS peu avant la fin du mois | \(t\), uniquement dans les modèles secondaires post-2019 |
| HICP complet UE | Publication généralement 15 à 18 jours après la fin du mois de référence ; le mois \(t-1\) est disponible avant la fin de \(t\) | \(t-1\) |
| Volume de détail G47 | Publication Eurostat autour de \(T+1\) mois ; au dernier jour du mois \(t\), le dernier mois raisonnablement disponible est \(t-2\) | \(t-2\) |
| Chômage mensuel | Calendrier mensuel Eurostat ; un mois de publication supplémentaire est laissé par prudence | \(t-2\) |

La cible primaire reste \(Y_{t+1}=100[\log(R_{t+1})-\log(R_t)]\). Les retards de \(R\) dans M0 seront calculés uniquement à partir des données disponibles au plus tard en \(t-2\). Les effets saisonniers des parts BCS NSA seront contrôlés par des indicatrices de mois de l'année. Cette convention conservatrice sera appliquée identiquement à M0, M1 et M2.

En l'absence de millésimes historiques, les séries utilisées sont les dernières valeurs révisées. La validation sera donc **pseudo-réaliste**, et non une simulation parfaite de l'information réellement disponible à chaque date. Les dates de publication varient selon les mois et doivent être conservées dans le rapport d'exécution.

### 4.2 Sources du calendrier de publication

- Commission européenne, *User Guide to the Joint Harmonised EU Programme of Business and Consumer Surveys* : terrain consommateur dans les deux à trois premières semaines, transmission des réponses sept jours ouvrés avant la fin du mois, résultats détaillés publiés deux jours ouvrés avant la fin du mois et flash CCI autour du 20 : https://economy-finance.ec.europa.eu/document/download/426aefda-4888-42e7-ac02-1ac85f979b3d_en?filename=bcs_user_guide_Mar_26.pdf
- Eurostat, métadonnées HICP : données complètes généralement publiées 15 à 18 jours après le mois de référence ; flash euro-area à la fin du mois : https://ec.europa.eu/eurostat/cache/metadata/en/prc_hicp_esms.htm
- Eurostat, calendrier des indicateurs européens : https://ec.europa.eu/eurostat/news/euro-indicators/release-calendar
- Eurostat, *Statistical Requirements Compendium 2025* : délai T+1M pour les statistiques mensuelles du commerce de détail : https://ec.europa.eu/eurostat/documents/3859598/21351893/KS-01-25-009-EN-N.pdf
- Eurostat, métadonnées chômage mensuel : publication selon un calendrier mensuel spécifique : https://ec.europa.eu/eurostat/cache/metadata/en/une_rt_m_esms.htm

## 5. Comparaison des modèles

Les modèles seront estimés sur le même échantillon, avec la même cible et les mêmes origines de prévision.

- **M0 — Référence économique :** retards admissibles de la croissance du volume de détail, HICP, chômage, effets de mois de l'année et indicateurs de rupture préspécifiés.
- **M1 — Ajout des soldes moyens :** M0 + soldes BCS Q2 et Q9.
- **M2 — Ajout distributionnel primaire :** M1 + entropie normalisée Q2 et entropie normalisée Q9.

Le contraste primaire est **M2 contre M1**. Il teste si la forme de la distribution ajoute une information au-delà des soldes moyens des mêmes questions et des fondamentaux économiques.

Analyses secondaires :
- M2 avec les parts « ne sait pas », réponses extrêmes et variances ordinales ;
- comparaison avec le CCI officiel sur une période postérieure à son redesign de janvier 2019 ;
- ajout du solde officiel `CONS_UNC` sur la période disponible, en distinguant phase de test (2019-04 à 2021-04) et phase obligatoire (à partir de 2021-05) ;
- répétition sur l'agrégat EA, sans le considérer comme réplication indépendante.

Aucune sélection automatique de variables à partir de l'échantillon complet n'est autorisée. Toute standardisation, imputation ou transformation estimée doit être ajustée uniquement sur les données d'apprentissage à chaque origine.

## 6. Validation prédictive

### 6.1 Validation temporelle primaire

Une validation à origine glissante/expansive sera utilisée, avec fenêtre initiale d'apprentissage de 120 mois, puis prévision à un mois. Les origines de test seront les mois suivants jusqu'à la dernière observation commune disponible. La spécification sera gelée avant la première estimation.

Une analyse de stress séparée utilisera 2020-01 à 2026-10 comme période de test postérieure à la pandémie et au Brexit, sous réserve d'un nombre suffisant d'observations et de l'audit des retards.

### 6.2 Mesures de performance

- RMSE et MAE hors échantillon ;
- (R^2_{OOS}) par rapport à la référence économique ;
- différence appariée des erreurs de prévision M2–M1 ;
- intervalles d'incertitude obtenus par bootstrap en blocs temporels (blocs de douze mois, avec sensibilité à d'autres longueurs).

Un coefficient statistiquement significatif dans l'échantillon d'apprentissage ne constitue pas une preuve de gain prédictif. Une amélioration ne sera considérée comme robuste que si elle apparaît hors échantillon, est accompagnée d'une incertitude rapportée et résiste aux sensibilités préspécifiées.

### 6.3 Comparabilité et fuite d'information

- mêmes observations, dates d'origine et horizons pour M0, M1 et M2 ;
- aucune variable dont la publication est postérieure à l'origine ;
- aucun calcul de transformation ou de normalisation sur l'échantillon de test ;
- aucun réglage de modèle sur la période de test ;
- conservation des drapeaux, révisions et dates de diffusion.

## 7. Ruptures, robustesse et analyses de sensibilité

Les analyses suivantes seront rapportées :
1. période complète admissible à partir de 2000-12 ;
2. sous-période à partir de 2004, après l'élargissement majeur de l'UE ;
3. sous-période à partir de 2013, après l'élargissement à la Croatie ;
4. sous-période à partir de 2020, après le Brexit et les perturbations liées à la pandémie ;
5. test de rupture autour de janvier 2019 pour le CCI ;
6. comparaison des spécifications avec et sans les mois affectés par les changements de méthode documentés ;
7. analyses avec et sans la modalité « ne sait pas » dans l'entropie ;
8. agrégat EA en analyse de sensibilité.

Les sous-périodes courtes ne seront pas utilisées pour soutenir seules une conclusion prédictive générale. Les résultats dépendant fortement d'une seule période ou d'une seule spécification seront qualifiés d'instables.

### 7.1. Règle d'arrêt pour la comparabilité des parts détaillées

Le registre officiel des mises à jour BCS signale que les parts détaillées de réponses n'ont pas été corrigées de manière cohérente après plusieurs changements de collecte : Allemagne/Finlande (mai 2019), Suède (novembre 2020), Roumanie (avril 2024), Espagne (mai 2025), Estonie (mai 2026) et Pologne (rupture potentielle des parts en janvier 2018). Des changements de mode liés au COVID-19 et des révisions de pondérations s'ajoutent à ces événements.

Ces avertissements affectent les statistiques de distribution elles-mêmes. Une série peut être complète, sommer à 100 % et rester non comparable dans le temps. En conséquence :
- le modèle confirmatoire M0–M2 sur l'ensemble 2000–2026 est **suspendu** ;
- une simple variable muette de rupture ne suffit pas à déclarer les distributions comparables ;
- les analyses descriptives avec marqueurs de rupture restent possibles, mais ne peuvent être présentées comme validation prédictive ;
- la reprise de l'estimation exige soit des séries originales/pré-restauration et des périodes de chevauchement, soit une méthode de correction documentée et validée.

La Commission indique que certaines données originales et périodes de chevauchement sont disponibles sur demande à ECFIN-BCS-MAIL@ec.europa.eu. Aucune demande externe n'a été envoyée. L'étude BCS ne reprendra pas le statut confirmatoire avant résolution de cette porte.

## 8. Hypothèses et règles de décision

- **H0 :** l'ajout des entropies Q2/Q9 à M1 n'améliore pas les prévisions hors échantillon.
- **H1 :** l'ajout d'au moins une des deux entropies apporte un gain prédictif incrémental, stable et reproductible.
- **H2 secondaire :** l'apport éventuel est différent entre la situation financière attendue (Q2) et les intentions d'achats importants (Q9).

L'absence de gain, un gain imprécis ou une dégradation des prévisions seront rapportés comme tels. Il n'y aura pas de changement de métrique primaire, d'horizon ou de période après consultation des résultats sans déclaration explicite comme analyse exploratoire additionnelle.

## 9. Interprétation autorisée et interdite

Si M2 améliore les prévisions, la conclusion autorisée sera limitée à l'information prédictive incrémentale des distributions agrégées de réponses BCS pour le volume du commerce de détail dans l'UE, sur la période et l'horizon étudiés.

Cela ne démontrera pas :
- un mécanisme causal psychologique ;
- une loi universelle ;
- une relation individuelle ;
- une validité pour toutes les économies ou tous les résultats économiques ;
- une capacité de prévision en temps réel tant que les millésimes et calendriers ne sont pas reproduits.

Si M2 n'améliore pas les prévisions, le résultat limitera la portée de la proposition distributionnelle dans cette application précise, sans réfuter à lui seul l'ensemble de Psychobusiness.

## 10. Conditions avant estimation

Aucune estimation ne doit commencer avant :
1. [x] réussite de l'extraction automatique des parts Q2/Q9 et du solde CONS_UNC ;
2. [x] vérification initiale des sommes, valeurs manquantes, dates, catégories et empreintes SHA-256 ;
3. fusion exacte des séries EU BCS avec `EU27_2020` et audit des mois communs ;
4. résolution des ruptures de comparabilité documentées et validation des corrections/chevauchements ;
5. [x] audit des calendriers officiels et définition d'une convention conservatrice de retards ;
6. gel de la spécification M0–M2, des origines et des métriques ;
7. [x] conservation d'un rapport d'audit qui distingue données, transformations, résultats et limites.

**Statut au 17 décembre 2026 :** le workflow #50014509819 a réussi ; l'artefact european-bcs-empirical-inputs-50014509819 (ID 17097137057) contient les séries brutes, les structures SDMX, les parts de réponses Q2/Q9 dérivées, les entropies, les parts extrêmes, les soldes et le benchmark CONS_UNC. Les contrôles initiaux de sommes et de couverture sont réussis. Une convention conservatrice de retards est documentée à partir des calendriers officiels. La fusion mensuelle exacte avec EU27_2020 reste à terminer. Le registre des ruptures a identifié plusieurs changements non corrigés au niveau des parts détaillées ; le test confirmatoire est donc bloqué jusqu'à obtention des séries originales ou d'une correction validée. Aucune estimation prédictive BCS n'est encore revendiquée.

## Sources méthodologiques officielles

- European Commission, *Methodological Concepts — Business and Consumer Surveys* : https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/methodology-business-and-consumer-surveys/methodological-concepts_en
- European Commission, *User Guide to the Joint Harmonised EU Programme of Business and Consumer Surveys* (édition consultée : mars 2026) : https://economy-finance.ec.europa.eu/document/download/426aefda-4888-42e7-ac02-1ac85f979b3d_en?filename=bcs_user_guide_Mar_26.pdf
- Eurostat, *Business and consumer surveys (ei_bcs) — metadata* : https://ec.europa.eu/eurostat/cache/metadata/en/ei_bcs_esms.htm
- European Commission, *A revised Consumer Confidence Indicator* : https://economy-finance.ec.europa.eu/system/files/2022-12/new_cci_en.pdf
- European Commission, *European Economic Forecast — Autumn 2021*, section sur le nouvel indicateur d'incertitude : https://economy-finance.ec.europa.eu/system/files/2021-11/ecfin_forecast_autumn_2021_box-1-2-1_en.pdf

