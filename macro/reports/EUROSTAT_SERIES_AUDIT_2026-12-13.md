# Audit documentaire des séries macroéconomiques Eurostat — 13 décembre 2026

Cet audit valide des identifiants de jeux et plusieurs dimensions à partir des pages officielles Eurostat. Il ne remplace pas le téléchargement des data structures/codelists ni le contrôle des observations et flags.

## 1. Résultat principal : ventes au détail

Jeu : `sts_trtu_m`, « Turnover and volume of sales in wholesale and retail trade — monthly data ».

Dimensions et modalités candidates confirmées dans le navigateur Eurostat :
- `freq=M` : mensuel ;
- `indic_bt=VOL_SLS` : volume of sales ;
- `nace_r2=G47` : retail trade except motor vehicles and motorcycles ;
- `s_adj=SCA` : seasonally and calendar adjusted ;
- `unit=I21` : index, 2021=100.

La série mesure les variations mensuelles du volume des ventes à prix constants. Le choix SCA est proposé pour l'analyse des variations mensuelles, afin de traiter les effets saisonniers et calendaires. Une robustesse avec CA ou NSA peut être examinée, mais la convention principale doit être gelée avant le test confirmatoire.

Source officielle : https://ec.europa.eu/eurostat/databrowser/view/sts_trtu_m/default/table?lang=en

## 2. Chômage mensuel

Jeu : `une_rt_m`, « Unemployment by sex and age — monthly data ».

Sélection confirmée :
- `freq=M` ;
- `s_adj=SA` ;
- `age=TOTAL` ;
- `unit=PC_ACT` ;
- `sex=T`.

Le taux correspond au pourcentage de la population active. Il existe des valeurs manquantes et des flags (notamment rupture de série, définition différente, faible fiabilité, données provisoires) ; ceux-ci doivent être conservés dans l'extraction et audités, non supprimés silencieusement.

Source officielle : https://ec.europa.eu/eurostat/databrowser/view/une_rt_m/default/table?lang=en

## 3. HICP

Jeu actuel : `prc_hicp_minr`, HICP ECOICOP version 2. Le jeu comprend les indices, le taux annuel, le taux mensuel et le taux moyen sur 12 mois. Le code d'unité `RCH_A` correspond au taux annuel de changement dans une sélection officielle consultée.

Le code de la modalité « all items / total » de la dimension `COICOP18` doit encore être extrait de la codelist officielle. L'ancien code candidat `CP00` n'est donc pas considéré comme validé et ne doit pas être utilisé sans vérification. Les indices sont disponibles avec des références communes 2025=100 et 2015=100 ; le millésime et la convention de série doivent être documentés.

Source officielle : https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_minr
Information HICP 2026 : https://ec.europa.eu/eurostat/web/hicp/information-data

## 4. Confiance des consommateurs

Le jeu `ei_bsco_m` reste disponible dans Eurostat et est mis à jour ; la page consultée indique une couverture 1980-01 à 2026-11. Dimensions : fréquence, unité, indicateur, ajustement saisonnier et géographie. La sélection cible est mensuelle, balance (`BAL`), indicateur de confiance des consommateurs (code candidat `BS-CSMCI`) et ajustement saisonnier (`SA`).

Le code exact de l'indicateur et les modalités SA/NSA doivent être confirmés par extraction de la data structure/codelist. Le jeu distinct `ei_bssi_m_r2` est un jeu d'indicateurs de confiance par secteur ; il ne doit pas être confondu avec le jeu consommateurs `ei_bsco_m`.

Sources officielles :
- https://ec.europa.eu/eurostat/databrowser/view/ei_bsco_m/default/table?lang=en
- https://ec.europa.eu/eurostat/databrowser/view/ei_bssi_m_r2/default/table?lang=en

## 5. Décisions de prétraitement à prendre avant le gel

1. Fixer le résultat primaire : variation mensuelle logarithmique du volume de ventes G47, à horizon h=1 ; documenter h=3 comme secondaire.
2. Fixer les séries macro conventionnelles : inflation HICP annuelle all-items, chômage total SA et confiance consommateurs SA, après validation des codes.
3. Télécharger et archiver les data structures/codelists des quatre jeux, avec date de récupération et SHA-256.
4. Extraire les observations et leurs flags séparément ; ne pas transformer les statuts spéciaux en zéros.
5. Comparer la disponibilité par pays et mois avant de choisir un échantillon commun.
6. Vérifier les dates de publication et les vintages. Si les vintages historiques ne sont pas disponibles, qualifier le backtest de pseudo-temps-réel.
7. Appliquer le crosswalk géographique CES–Eurostat : les pages Eurostat consultées affichent également EL pour la Grèce. Le code est donc conservé tel quel dans le crosswalk actuel ; vérifier la cohérence lors du merge de chaque jeu.

## Statut
- Identifiants des quatre jeux : repérés et confirmés dans Eurostat.
- Plusieurs dimensions et modalités : confirmées comme ci-dessus.
- Data structures et codelists téléchargées/archivées : non.
- Observations macro téléchargées : non.
- Panel CES–Eurostat construit : non.
- Backtest prédictif : non.
