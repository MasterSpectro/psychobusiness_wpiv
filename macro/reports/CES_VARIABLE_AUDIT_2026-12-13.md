# Audit documentaire des variables CES — 13 décembre 2026

## Sources et périmètre
Source primaire : BCE, *ECB Consumer Expectations Survey — Microdata guide, 2026, version 9*, notamment sections 2, 4 et pages variables 57–71.
URL : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf

## Définitions confirmées

| Champ | Définition officielle | Conséquence pour le pipeline |
|---|---|---|
| A0020 | Pays, code ISO alpha-2 à deux caractères | Conserver les codes CES ; prévoir une table de correspondance Eurostat, notamment EL (CES) reste EL dans le code géographique Eurostat consulté |
| A0030 | Numéro séquentiel de vague, débutant à 4 pour avril 2020 | Ne pas supposer que la numérotation commence à 1 |
| WGT | Poids mensuel transversal calibré | Pondérer les agrégats pays-vague par WGT |
| C1120 | Anticipation ponctuelle de l'évolution des prix généraux à 12 mois ; numérique, plage valide -100 à 100 | Exclure les codes manquants et valeurs hors plage avant calcul de D |
| C1150_1–8 | Allocation probabiliste de 100 points sur huit intervalles, utilisée jusqu'à la vague 30 (juin 2022) | Utiliser l'instrument historique jusqu'à la vague 30 |
| C1152_1–10 | Allocation probabiliste de 100 points sur dix intervalles, remplace C1150 à partir de la vague 31 (juillet 2022) | Utiliser le nouvel instrument à partir de la vague 31 |

La BCE indique que les fichiers mensuels contiennent les données de la vague 4 (avril 2020) et des vagues suivantes. Les six pays initiaux sont BE, DE, ES, FR, IT et NL ; cinq pays supplémentaires ont été ajoutés en 2022 : IE, EL, AT, PT et FI.

## Harmonisation des allocations probabilistes

Les modalités officielles sont ordonnées de l'inflation la plus élevée à la déflation la plus forte. Pour construire six classes communes, les deux classes extrêmes de chaque côté sont regroupées :

- C1150 : `[bin 7 + bin 8, bin 6, bin 5, bin 4, bin 3, bin 1 + bin 2]`
- C1152 : `[bin 8 + bin 9 + bin 10, bin 7, bin 6, bin 5, bin 4, bin 1 + bin 2 + bin 3]`

Cette harmonisation conserve six classes ordonnées et agrège les queues extrêmes au seuil de ±4 %. Elle est une transformation analytique du chercheur, non un indicateur publié tel quel par la BCE. Elle doit être accompagnée d'une robustesse utilisant les 8/10 catégories natives ou une autre harmonisation justifiée.

Les allocations doivent être comprises entre 0 et 100 et leur somme doit être proche de 100. Le code accepte actuellement une tolérance de 1 point de pourcentage : ce seuil est un choix informatique provisoire et doit être justifié par les règles de qualité des microdonnées.

## Calendrier
A0030 est un index séquentiel. Le mapping mensuel utilisé par le pipeline — vague 4 = avril 2020, puis incrément d'un mois par vague — est cohérent avec cette définition. Il ne remplace toutefois pas les dates réelles de collecte, qui peuvent chevaucher deux mois calendaires ; pour les analyses prédictives, la convention de datation doit être fixée explicitement.

## Couverture réellement présente dans le dépôt
À la date de cet audit, `data/raw/` contient les fichiers mensuels 2022, 2023, 2024, 2025 et 2026, ainsi que le fichier de fond, le fichier trimestriel 2026, les métadonnées CES et un fichier HICP France. Les fichiers mensuels 2020 et 2021 ne sont pas présents dans ce répertoire. Le pipeline local ne peut donc pas prétendre couvrir avril 2020 à décembre 2021 tant que ces fichiers ne sont pas récupérés et contrôlés.

Le dépôt contient également les classeurs de métadonnées CES (variables, catégories/libellés, nombre d'observations). Leur inspection automatisée sur le runner demeure à exécuter.

## Corrections intégrées au code
- Rejet des vagues antérieures à 4 dans l'harmonisation.
- Exclusion de C1120 hors de la plage officielle [-100, 100].
- Ajout du décompte des observations C1120 invalides/manquantes par pays-vague.
- Ajout d'un test de rejet de la vague 3.

## Limites non résolues
1. Les fichiers CES bruts présents dans le dépôt n'ont pas été exécutés dans cet environnement ; aucun agrégat observé n'est présenté ici.
2. Les taux de validité, tailles effectives d'échantillon et couvertures pays-vagues restent à calculer.
3. Les versions historiques des fichiers peuvent avoir été révisées par la BCE ; il faut archiver date de téléchargement, version, taille et empreinte SHA-256.
4. La correspondance exacte des dates de collecte, vagues et mois des séries macro doit être vérifiée avant le backtest.
5. L'harmonisation six classes est défendable mais non unique ; son choix doit être figé avant confirmation et testé en robustesse.

## Référence à citer
European Central Bank, *ECB Consumer Expectations Survey — Microdata guide*, 2026, version 9, sections 2.1–2.2 et variables A0020, A0030, WGT, C1120, C1150 et C1152.
