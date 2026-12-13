# Audit documentaire des séries macroéconomiques Eurostat — 13 décembre 2026

Cet audit valide les identifiants des jeux et les modalités visibles dans les sélections officielles Eurostat. Il ne remplace pas l'archivage des data structures/codelists SDMX, l'extraction des observations et le contrôle des flags.

## 1. Résultat principal : ventes au détail

Jeu : `sts_trtu_m`, « Turnover and volume of sales in wholesale and retail trade — monthly data ».

Dimensions candidates confirmées dans le navigateur Eurostat :
- `freq=M` : mensuel ;
- `indic_bt=VOL_SLS` : volume of sales ;
- `nace_r2=G47` : retail trade except motor vehicles and motorcycles ;
- `s_adj=SCA` : seasonally and calendar adjusted ;
- `unit=I21` : index, 2021=100.

La variable cible candidate est la variation logarithmique mensuelle du volume des ventes G47. Le choix SCA est la convention principale envisagée ; une robustesse avec CA ou NSA devra être documentée. Les codes devront être recoupés avec la data structure archivée au moment de l'extraction.

## 2. Chômage mensuel

Jeu : `une_rt_m`, « Unemployment by sex and age — monthly data ».

Sélection candidate confirmée :
- `freq=M` ;
- `s_adj=SA` ;
- `age=TOTAL` ;
- `unit=PC_ACT` ;
- `sex=T`.

Le taux correspond au pourcentage de la population active. Les valeurs manquantes et les flags (rupture de série, définition différente, faible fiabilité, données provisoires) doivent être conservés et audités, non supprimés silencieusement. La data structure reste à archiver.

## 3. HICP

Jeu actuel : `prc_hicp_minr`, HICP ECOICOP version 2. La sélection officielle consultée permet de confirmer les dimensions candidates :
- `freq=M` ;
- `unit=RCH_A` : taux annuel de changement ;
- `coicop18=TOTAL` : total / all items.

La transition vers ECOICOP version 2 s'applique à partir des données de janvier 2026, avec des séries rétropolées publiées sous la nouvelle classification. La documentation Eurostat indique que le HICP all-items historique est préservé à deux décimales dans la transition. Il faut néanmoins inspecter les flags et vérifier la continuité de la série dans l'extraction.

Sources officielles :
- https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_minr
- https://ec.europa.eu/eurostat/web/hicp/information-data

## 4. Confiance des consommateurs

Le jeu `ei_bsco_m` est le jeu mensuel officiel des indicateurs de confiance des consommateurs. Les modalités documentées par la sélection Eurostat sont :
- `freq=M` ;
- `indic=BS-CSMCI` : consumer confidence indicator ;
- `unit=BAL` : balance ;
- `s_adj=SA` : seasonally adjusted.

La série est candidate pour le contrôle conventionnel. La version NSA devra être conservée comme robustesse, sans mélanger les deux conventions dans une même spécification. La page Eurostat indique une couverture du jeu allant de 1980-01 à 2026-11 au dernier rafraîchissement consulté. La data structure/codelist doit encore être archivée. Ne pas confondre `ei_bsco_m` avec `ei_bssi_m_r2`, qui couvre des indicateurs de confiance sectoriels.

Sources :
- https://ec.europa.eu/eurostat/databrowser/view/ei_bsco_m/default/table?lang=en
- https://db.nomics.world/Eurostat/ei_bsco_m (contrôle secondaire des dimensions et identifiants de séries)

## 5. Décisions de prétraitement avant gel

1. Résultat primaire : variation mensuelle logarithmique du volume de ventes G47, horizon h=1 ; h=3 secondaire.
2. Contrôles macro candidats : inflation HICP annuelle all-items, chômage total SA et confiance des consommateurs SA.
3. Télécharger et archiver les data structures/codelists des quatre jeux, avec date de récupération et SHA-256.
4. Extraire les observations et leurs flags séparément ; ne pas transformer les statuts spéciaux en zéros.
5. Comparer disponibilité par pays et mois avant de choisir un échantillon commun.
6. Vérifier dates de publication et vintages. Sans vintages historiques, qualifier le backtest de pseudo-temps-réel.
7. Appliquer le crosswalk géographique CES–Eurostat et vérifier la cohérence des codes à chaque merge.

## Statut

- Identifiants des quatre jeux : repérés.
- Dimensions et modalités candidates : documentées ; HICP `TOTAL` et confiance `BS-CSMCI/BAL/SA` sont désormais identifiés.
- Data structures et codelists téléchargées/archivées : non.
- Observations macro téléchargées : non.
- Panel CES–Eurostat construit : non.
- Backtest prédictif : non.
