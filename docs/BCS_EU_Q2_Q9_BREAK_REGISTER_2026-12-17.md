# Registre des ruptures — distributions BCS Q2/Q9 agrégées UE

**Date de l'audit :** 17 décembre 2026  
**Source principale :** classeur INFO du package officiel `consumer_answer_shares_nsa` ; contrôle croisé avec le classeur INFO `consumer_total_sa`.  
**Périmètre :** parts de réponses agrégées UE pour Q2 (situation financière attendue) et Q9 (intentions d'achats importants).  
**Décision :** série techniquement extraite, mais **non admissible pour une validation prédictive confirmatoire sur l'ensemble 2000–2026 tant que les ruptures ci-dessous ne sont pas résolues ou bornées**.

## 1. Ruptures directement pertinentes pour les parts détaillées

| Date / période | Pays ou changement | Note officielle et conséquence pour Q2/Q9 | Gravité pour l'étude |
|---|---|---|---|
| Janvier 2018 | Pologne — nouveau prestataire introduit en mai 2026 | Les soldes historiques antérieurs à 2018 ont été ajustés, mais les parts sous-jacentes n'ont pas été décalées ; le fournisseur indique un possible saut dans les parts en janvier 2018. Les données originales Jan. 2018–Avr. 2026 sont disponibles sur demande. | **Élevée** — rupture potentielle au cœur de l'échantillon. |
| Mai 2019 | Allemagne et Finlande — changement de collecte | Les soldes agrégés ont été corrigés, mais les données désagrégées et les parts de réponses n'ont pas été révisées ; rupture possible dans les agrégats UE/EA. Une période de chevauchement de trois mois est disponible sur demande. | **Élevée** — les distributions Q2/Q9 sont directement concernées. |
| Avril 2020 | Plusieurs pays — changement de mode lié au COVID-19 | Passage du face-à-face vers CATI, CAWI ou modes mixtes dans plusieurs pays, dont la Croatie, la Lettonie, la Slovaquie, la Hongrie, la Pologne, la Bulgarie et la Lituanie. | **Moyenne à élevée** — effet de mode potentiel sur les réponses. |
| Novembre 2020 | Suède — changement structurel de collecte | Les soldes « Total Consumer » ont été corrigés, mais les données désagrégées et les parts de réponses n'ont pas été révisées ; rupture possible en novembre 2020 dans la série UE. Un chevauchement de trois mois est disponible sur demande. | **Élevée** — les parts Q2/Q9 ne sont pas corrigées. |
| Avril 2024 | Roumanie — reprise de la publication consommateurs | Les soldes ont été restaurés, mais les catégories consommateurs et les parts de réponses n'ont pas été restaurées de façon cohérente. La réintégration affecte les agrégats UE. Les données originales sont disponibles sur demande. | **Élevée** — réintégration non harmonisée au niveau distributionnel. |
| Mai 2025 | Espagne — reprise de la publication consommateurs en décembre 2025 | Les soldes ont été reconstruits, mais les catégories consommateurs et les parts détaillées n'ont pas été restaurées de façon cohérente ; une rupture est signalée en mai 2025. | **Élevée** — rupture explicite dans les parts de réponses. |
| Mai 2026 | Estonie — suspension puis reprise en novembre 2026 | À la reprise, les résultats désagrégés et les données détaillées par catégorie de réponse n'ont pas été restaurés de façon cohérente ; une rupture potentielle est signalée en mai 2026. | **Élevée** — rupture récente dans l'agrégat UE. |
| Mai 2026 | Croatie — changement structurel de collecte | Les valeurs historiques avant mai 2026 ont été révisées et les corrections ont été appliquées aux parts de réponses désagrégées sous-jacentes. La cohérence résiduelle doit être vérifiée. | **À vérifier** — correction annoncée, mais validation indépendante nécessaire. |

## 2. Changements de composition et de pondération

| Date | Changement | Conséquence |
|---|---|---|
| Février 2020 | Les agrégats UE sont recalculés sur la base de 27 États membres, Royaume-Uni exclu ; les valeurs historiques sont révisées. | Rupture de composition documentée, avec révision historique annoncée. |
| Janvier 2021 | Révision de la pondération de l'enquête consommateurs italienne ; séries historiques italiennes recalculées. | Peut modifier les distributions agrégées UE. |
| Chaque janvier depuis 2007 | Révision des pondérations utilisées pour les agrégats UE/EA ; de légères révisions historiques sont possibles. | Révisions récurrentes à tracer dans les millésimes. |
| Janvier 2023 | Croatie intégrée à l'agrégat zone euro ; valeurs historiques EA révisées. | Affecte l'analyse EA de sensibilité, pas l'agrégat UE primaire. |
| Janvier 2026 | Bulgarie intégrée à l'agrégat zone euro ; valeurs historiques EA révisées. | Affecte l'analyse EA de sensibilité, pas l'agrégat UE primaire. |
| Janvier 2019 | Composition du Consumer Confidence Indicator révisée. | Rupture du benchmark CCI ; le CCI doit être traité séparément avant/après 2019. |

Le changement de composition de l'UE en février 2020 est révisé historiquement selon la note officielle. Cela ne résout pas les ruptures de collecte pour lesquelles les parts détaillées n'ont pas été corrigées.

## 3. Conséquence statistique

Les 503 observations mensuelles de Q2/Q9 sont complètes au sens informatique : dates, colonnes et six catégories sont présentes, et les parts somment à environ 100 %. Cela ne garantit pas la comparabilité de mesure.

Une rupture dans le processus d'échantillonnage, le mode de collecte, le prestataire ou la restauration des séries peut modifier :
- le niveau des parts de réponse ;
- la dispersion entre catégories ;
- l'entropie de Shannon ;
- la part des réponses extrêmes ;
- la modalité « ne sait pas ».

Ces changements peuvent donc créer artificiellement un signal dans les variables distributionnelles précisément utilisées par Psychobusiness. Une simple variable muette de rupture ne garantit pas la correction d'un changement de distribution, particulièrement lorsque les parts détaillées ne sont pas restaurées.

## 4. Décision d'admissibilité

**Décision actuelle : blocage de l'estimation prédictive confirmatoire sur la série complète.**

Les analyses suivantes restent autorisées :
- audit descriptif des séries avec marqueurs de rupture ;
- comparaison des soldes moyens avec les distributions, en signalant les périodes non comparables ;
- analyses exploratoires de sous-périodes, sans revendiquer de validation prédictive générale.

Les analyses suivantes ne sont pas autorisées à ce stade :
- backtest confirmatoire 2000–2026 sur les entropies Q2/Q9 ;
- interprétation d'un saut d'entropie comme changement psychologique réel sans correction de mesure ;
- comparaison de performances M0–M2 qui traiterait toutes les observations comme homogènes.

## 5. Données et documents à demander à la Commission

La Commission indique que certaines données originales pré-restauration et les périodes de chevauchement sont disponibles sur demande à **ECFIN-BCS-MAIL@ec.europa.eu**.

La demande scientifique devrait solliciter :
1. les séries originales de parts de réponses Q2 et Q9 avant corrections/restaurations pour l'UE et la zone euro ;
2. les séries de parts corrigées et les méthodes de correction pour l'Allemagne/Finlande (mai 2019), la Suède (novembre 2020), la Roumanie (avril 2024), l'Espagne (mai 2025), la Pologne (janvier 2018) et l'Estonie (mai 2026) ;
3. les données des périodes de chevauchement de trois mois mentionnées pour l'Allemagne/Finlande et la Suède ;
4. la documentation des pondérations et de la composition des agrégats à chaque millésime ;
5. une confirmation explicite des périodes durant lesquelles les parts Q2/Q9 peuvent être considérées comparables après les changements.

Aucune demande externe n'a été envoyée. L'envoi d'une demande au nom de l'auteur nécessite son approbation.

## 6. Source et traçabilité

Les avertissements sont consignés dans les feuilles INFO des classeurs officiels contenus dans le workflow artifact `european-bcs-empirical-inputs-50014509819` (run #50014509819, artifact ID `17097137057`). Le fichier `bcs_inventory.json` conserve les notes extraites ; les archives brutes et leurs SHA-256 sont dans le même artefact.

