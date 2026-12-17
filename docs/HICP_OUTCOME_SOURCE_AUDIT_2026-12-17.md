# WP IV — audit de la source HICP primaire

**Date de vérification :** 17 décembre 2026  
**Périmètre :** issue macroéconomique primaire de WP IV (France, HICP all-items, horizon 12 mois).  
**Statut :** changement de source identifié et inscrit dans la configuration ; extraction de la nouvelle série et validation de l'alignement restent à exécuter.

## 1. Constat sur le fichier HICP déjà présent

Le fichier `data/raw/fr_hicp_annual_rate.csv` est un extrait de la série ECB « Indices of Consumer Prices - ICP ». Son en-tête identifie la fréquence mensuelle, la France, l'indicateur de taux annuel de variation et l'agent source Eurostat. L'extrait disponible va de 1997-01 à 2025-12. Il contient une note de rupture/méthodologie à partir de 2026 et ne contient aucune observation de 2026.

Ce fichier est conservé comme archive de provenance et de contrôle. Il ne doit pas être considéré comme une source actuelle suffisante pour les prévisions dont les issues cibles sont postérieures à décembre 2025.

## 2. Changement officiel de source et de nomenclature

Le portail ECB indique qu'à compter du 4 février 2026, le jeu « Indices of Consumer Prices - ICP » a été arrêté et remplacé par un nouveau jeu HICP pour refléter les changements méthodologiques annoncés par Eurostat.

Eurostat indique que l'ancien jeu mensuel de taux annuel `prc_hicp_manr` est arrêté et remplacé par `prc_hicp_minr`. Le nouveau jeu combine les indices et plusieurs taux de variation mensuels dans une table mensuelle unique, avec sélection par dimension « Unit of measure ». Il est compilé selon ECOICOP version 2 et propose les bases d'indice 2015=100 et 2025=100.

Au 17 décembre 2026, la fiche officielle Eurostat consultée indique :
- code : `prc_hicp_minr` ;
- dernière mise à jour : 1 décembre 2026 ;
- couverture : 1996-01 à 2026-11 ;
- géographie France disponible ;
- taux annuel de variation disponible comme unité distincte.

## 3. Spécification de la série cible

La configuration retient les dimensions suivantes :
- `freq = M` : mensuel ;
- `geo = FR` : France ;
- `coicop18 = TOTAL` : ensemble des postes / all-items ;
- `unit = RCH_A` : taux annuel de variation.

La définition statistique de l'issue est le taux annuel de variation HICP du mois cible (t+12), qui compare l'indice de ce mois à celui du même mois un an auparavant. Pour une origine CES en mois (t), cette valeur mesure donc la variation du niveau des prix entre (t) et (t+12), sous réserve d'une correspondance correcte entre la période de terrain CES et le mois HICP de référence.

Ne pas confondre cet indicateur avec :
- le taux mensuel de variation ;
- la moyenne mobile sur douze mois ;
- le taux annuel moyen calendaire ;
- une valeur HICP publiée après la date d'évaluation sans conserver sa date de publication.

## 4. Règles de collecte et de reproductibilité

La nouvelle extraction doit être stockée séparément du fichier historique, avec :
1. URL ou requête API exacte et dimensions sélectionnées ;
2. date et heure UTC de téléchargement ;
3. date de mise à jour déclarée par Eurostat ;
4. SHA-256 du fichier brut ;
5. nombre de lignes, période minimale et maximale, doublons de clé et valeurs manquantes ;
6. indicateurs de statut/qualité des observations, notamment les valeurs estimées et les ruptures ;
7. version de la structure et note méthodologique ECOICOP version 2.

Le fichier brut ne doit pas être écrasé lors d'une mise à jour. Chaque nouvelle extraction constitue un millésime archivé. Pour l'analyse principale, figer explicitement le millésime utilisé. Une analyse de sensibilité avec les premières publications peut être ajoutée lorsque la série correspondante et ses dates de publication sont disponibles.

## 5. Ruptures et comparabilité

La nouvelle nomenclature ECOICOP version 2 et les modifications méthodologiques 2026 imposent de vérifier les notes de rupture, les révisions rétrospectives et la comparabilité du back-series. Il ne faut pas concaténer mécaniquement l'ancien fichier ECB ICP et le nouveau fichier Eurostat. Si Eurostat fournit une série rétropolée cohérente, elle doit être utilisée comme série homogène et son statut de révision doit être documenté. Sinon, la rupture doit être modélisée ou l'échantillon restreint selon une règle préétablie.

## 6. Blocages restants

- Le fichier Eurostat `prc_hicp_minr` filtré sur les dimensions ci-dessus n'a pas encore été ajouté à `data/raw`.
- La correspondance exacte entre chaque vague CES, son intervalle de terrain, son mois de référence et le mois HICP cible reste à matérialiser dans une table versionnée.
- Les dates de première publication et les millésimes historiques doivent être distingués des dates de référence.
- Aucun modèle M0-M3 ni aucun gain prédictif n'est estimé dans cet audit.

## 7. Sources officielles

- Eurostat, `prc_hicp_minr`, fiche officielle : https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_minr
- Eurostat, informations et révisions HICP : https://ec.europa.eu/eurostat/web/hicp/information-data
- ECB Data Portal, information sur le jeu ICP arrêté et son remplacement : https://data.ecb.europa.eu/data/datasets/ICP/data-information


## 8. Correspondance mensuelle CES A0030 → mois HICP cible

Le guide ECB 2026 version 9 distingue explicitement le champ A0030 du **module mensuel** (section 4, p. 57) de celui du module trimestriel (section 5, p. 151). Pour le module mensuel, A0030 est un numéro de vague commençant à 4 pour avril 2020 ; le tableau donne notamment la vague 31 du 7 juillet au 3 août 2022 et la vague 69 du 4 septembre au 1er octobre 2025. Chaque vague mensuelle est séquentielle. Le FAQ ECB précise que chaque vague commence normalement le premier jeudi du mois et se termine avant l'ouverture de la vague suivante.

La correspondance de mois de référence est donc calculable pour le **module mensuel uniquement** :
- A0030 = 4 → 2020-04 ;
- A0030 = 31 → 2022-07 ;
- A0030 = 71 → 2025-11 ;
- A0030 = 79 → 2026-07.

Le module `wpiv/hicp.py` implémente cette correspondance et calcule le mois cible HICP en ajoutant douze mois calendaires. Il ne convertit pas A0030 en date de publication. La fonction n'est pas applicable aux fichiers trimestriels ou aux modules thématiques.

Avec la couverture Eurostat actuelle jusqu'à 2026-11, les vagues mensuelles 31 à 71 incluses représentent au maximum 41 origines potentielles dont le mois HICP cible est couvert (2023-07 à 2026-11). Ce nombre est une borne de calendrier, pas le nombre d'observations effectivement valides : celui-ci dépendra des valeurs françaises non manquantes, des dates de publication et de la complétude C1152 par vague.

## 9. Distinction indispensable entre mois de vague et date de disponibilité

Le mois A0030 est le mois de référence de la vague, mais ne constitue pas la date à laquelle le chercheur dispose effectivement du fichier microdonnées. Le guide ECB indique que les microdonnées CES sont publiées trimestriellement ; les fichiers mensuels de l'année courante sont remplacés à chaque nouvelle livraison et les fichiers plus anciens peuvent aussi être révisés. Les résultats agrégés mensuels du CES ont un calendrier de publication distinct.

Par conséquent, le fait que l'issue HICP soit observée douze mois après le mois de vague ne signifie pas automatiquement que l'exercice est une prévision opérationnelle à douze mois. Pour une évaluation en temps réel, la date d'origine de prévision doit être la date documentée de publication de la version microdonnées effectivement utilisée. Le délai réel entre cette date et la publication de l'issue HICP cible doit être calculé pour chaque origine. Si les versions historiques trimestrielles ne sont pas archivées, les résultats doivent être décrits comme une évaluation rétrospective à millésime courant, et non comme une preuve de performance en temps réel.

Les règles de gel et de révision doivent aussi s'appliquer aux microdonnées CES : enregistrer la date de téléchargement de chaque fichier, le numéro de livraison, les empreintes SHA-256 et les éventuelles révisions. La disponibilité d'une valeur à la date de collecte ne prouve pas sa disponibilité publique à cette date.
