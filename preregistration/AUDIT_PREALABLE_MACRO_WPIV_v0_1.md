# Audit préalable — passage du WPIV micro au protocole macro Psychobusiness

**Version : 0.1 — 13 décembre 2026**  
**Périmètre :** inspection documentaire du dépôt `psychobusiness_wpiv`, branche `research/psychobusiness-multivariate-validation`.  
**Nature :** audit de cohérence et de disponibilité ; aucune nouvelle estimation empirique n'a été exécutée.

## 1. Conclusion exécutive

Le dépôt consulté est un projet d'analyse microéconomique CES/WPIV, principalement centré sur la France et l'anticipation de dépenses des ménages. Il ne constitue pas encore un pipeline macroéconomique pays-mois CES–Eurostat. Le protocole macro v0.1 a été ajouté dans le dossier `preregistration/`, mais les sources et scripts nécessaires au test macro ne sont pas établis par les fichiers examinés.

**Décision :** ne pas lancer de test confirmatoire ni annoncer une simulation de puissance finale. La prochaine livraison doit créer un espace macro distinct, réutiliser uniquement les définitions CES qui ont été auditées, et documenter les séries macro externes avant tout calcul.

## 2. Éléments vérifiés dans le dépôt

| Élément | Constat documentaire | Conséquence |
|---|---|---|
| Population WPIV | Répondants CES français | Ne pas confondre avec le panel macro multi-pays |
| Unité WPIV | Individu-vague | Le protocole macro exige pays-mois |
| Résultat WPIV | C6120 à t+1, anticipation de dépenses | Ce n'est pas une consommation réalisée |
| Instruments probabilistes | C1150 jusqu'à vague 30 ; C1152 dès vague 31 | Harmonisation à six catégories à documenter et vérifier |
| Incertitude individuelle | Entropie de Shannon normalisée | Formule implémentée dans `scripts/run_wpiv.py` |
| Désaccord WPIV | Écart-type pondéré leave-one-out par quintile de revenu × vague | Différent du désaccord national agrégé (D_{c,t}) proposé au niveau macro |
| Pondération | WGT mensuel | Ne pas substituer les poids des modules trimestriels |
| Données temporelles | Le README décrit les vagues 4–81, tandis que `config/study.yml` indique que le dépôt contient les fichiers mensuels à partir de 2022 et que 2020–2021 doivent être obtenus ou explicitement exclus | Réconcilier les déclarations de couverture avec les fichiers effectivement disponibles |
| Comparaison prédictive WPIV | Holdout temporel de 12 vagues | Ne vaut pas validation du modèle macro |
| Macro Eurostat | Aucun code de série, fichier de données ou script macro n'a été établi dans les fichiers examinés | Audit des sources externes obligatoire |

## 3. Harmonisation CES : ce que le code fait réellement

La fonction `six_bins(df, wave)` de `scripts/run_wpiv.py` applique la règle suivante :

- vagues ≤ 30 : lit `C1150_1…C1150_8`, divise les valeurs par 100 et agrège les classes extrêmes selon l'ordre codé dans le script ;
- vagues ≥ 31 : lit `C1152_1…C1152_10`, divise par 100 et agrège les classes extrêmes selon une autre table ;
- calcule ensuite l'entropie normalisée sur six classes avec `-Σ p log(p) / log(6)`.

Cette description est un constat du code, pas une validation indépendante de la sémantique des intervalles. Avant de réutiliser (U_{c,t}), il faut confronter chaque indice de colonne aux libellés du guide CES officiel pour chaque version du questionnaire, vérifier l'ordre des intervalles, les bornes, les valeurs spéciales, les sommes de probabilités et les éventuelles modifications de libellés. La table de correspondance devra être versionnée comme artefact autonome et approuvée avant calcul macro.

## 4. Distinction impérative entre deux mesures de désaccord

Le (D_{g,t}) du WPIV micro est calculé dans une cellule France × vague × quintile de revenu, en leave-one-out pour chaque répondant.

Le (D_{c,t}) du protocole macro est défini comme l'écart-type pondéré des anticipations ponctuelles de tous les répondants du pays (c) à la vague (t).

Ces mesures n'ont ni la même population, ni la même granularité, ni la même interprétation. Le code WPIV ne fournit donc pas directement le (D_{c,t}) macro. Le pipeline macro devra calculer les statistiques nationales depuis les microdonnées, après audit des poids, de la variable de point d'anticipation, des règles d'exclusion et du seuil minimal d'effectif efficace.

## 5. Incohérences à résoudre avant de réutiliser les résultats WPIV

1. `config/study.yml` indique une couverture locale 2022+ et demande d'obtenir ou d'exclure explicitement 2020–2021, tandis que le README et le manuscrit décrivent une couverture 2020–2026 obtenue en partie à l'exécution. Le manifeste de run doit trancher et indiquer les fichiers effectivement téléchargés, leurs dates, empreintes et versions.
2. Le protocole WPIV gèle un échantillon français et un résultat C6120. Il ne préspécifie pas le résultat macro Eurostat.
3. Le désaccord leave-one-out du WPIV n'est pas la dispersion nationale (D_{c,t}).
4. Les analyses CES jusqu'à la vague 81 ont été explorées. Elles ne peuvent pas être requalifiées comme données confirmatoires pour le protocole macro.
5. Le protocole macro v0.1 ne fixe pas encore les codes Eurostat, les dates de publication/vintages, le seuil d'effectif efficace national, le gain RMSE minimal pertinent ni le nombre minimal d'origines de prévision.

## 6. Conditions minimales du prochain jalon

### A. Dictionnaire CES
- code et libellé officiel de la variable de distribution probabiliste ;
- code et libellé de l'anticipation ponctuelle ;
- table de correspondance de chaque instrument vers six intervalles communs ;
- règle de traitement des valeurs manquantes/spéciales ;
- poids officiel par vague ;
- pays-vagues admissibles, taux de réponse et effectif efficace.

### B. Dictionnaire Eurostat et autres benchmarks
- code exact de la série du volume du commerce de détail ;
- unité, base, ajustement saisonnier et calendrier ;
- disponibilité historique et politique de révision ;
- codes exacts IPCH, chômage et confiance des consommateurs ;
- date de publication et millésime accessible à chaque origine de prévision.

### C. Simulation
La simulation doit être conduite sur des panels synthétiques dont les dimensions et dépendances reproduisent les données auditées. Elle doit inclure un scénario nul, des effets faibles/modérés/forts, l'autocorrélation, les chocs communs pays-mois, les valeurs manquantes et les révisions éventuelles. Les graines, paramètres, code, taux d'erreur de type I, puissance et couverture seront publiés. Tant que les séries et le nombre d'origines réelles ne sont pas établis, les chiffres de puissance ne seront pas qualifiés de puissance du test final.

### D. Architecture logicielle
Créer un dossier distinct `macro/` ou un dépôt dédié, avec :
- `config/macro_study.yml` ;
- `config/ces_harmonization.yml` ;
- `config/eurostat_series.yml` ;
- `scripts/build_country_month_panel.py` ;
- `scripts/run_macro_backtest.py` ;
- `scripts/simulate_macro_power.py` ;
- tests unitaires et rapport d'audit agrégé.

Aucune microdonnée répondant-identifiable ne sera exportée.

## 7. Règle de décision

Le jalon macro reste **bloqué** tant que les dictionnaires CES/Eurostat, les vintages temporels, la comparabilité des pays et la simulation calibrée ne sont pas validés. Les analyses rétrospectives sur les vagues déjà consultées peuvent aider à construire et déboguer le pipeline, mais doivent rester exploratoires.

**Conclusion :** les fondations conceptuelles sont suffisamment précises pour organiser le travail, mais les éléments actuellement vérifiés dans ce dépôt ne permettent pas encore une démonstration macroéconomique. Cette distinction protège la crédibilité scientifique de Psychobusiness.


## 8. Repérage initial des jeux Eurostat (recherche documentaire du 13 décembre 2026)

Les identifiants suivants ont été repérés dans les pages officielles Eurostat/Commission. Ils sont des candidats documentés, pas encore des séries extraites et validées :

| Usage | Jeu | Sélection à confirmer | État |
|---|---|---|---|
| Résultat : volume des ventes au détail | `sts_trtu_m` | fréquence M ; indicateur VOL_SLS ; NACE G47 ; ajustement CA ; unité d'indice à confirmer | Jeu repéré ; la page officielle indique une couverture jusqu'à 2026-10 dans la diffusion consultée |
| Inflation | `prc_hicp_minr` | COICOP all-items ; unité indice ou taux annuel à choisir | Jeu courant repéré ; le jeu historique `prc_hicp_midx` est indiqué comme discontinué et remplacé par `prc_hicp_minr` |
| Chômage | `une_rt_m` | fréquence M ; total âge ; total sexe ; désaisonnalisé ; taux en % | Jeu repéré |
| Confiance des consommateurs | `ei_bsco_m` | indicateur Consumer confidence indicator ; balance ; ajustement saisonnier à confirmer | Jeu repéré ; source ECFIN de la Commission |

Pages officielles consultées :
- `sts_trtu_m`: https://ec.europa.eu/eurostat/databrowser/view/sts_trtu_m/
- `prc_hicp_minr`: https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_minr
- `une_rt_m`: https://ec.europa.eu/eurostat/databrowser/product/page/UNE_RT_M
- `ei_bsco_m`: https://ec.europa.eu/eurostat/databrowser/view/EI_BSCO_M/default/table?lang=en

**Point d'attention :** les pages Data Browser donnent l'état courant des jeux, pas les vintages historiquement disponibles à chaque origine de prévision. Il faut donc éviter de traiter le téléchargement courant comme une archive temps réel. Les dimensions, unités, flags, ruptures de série et dates de publication doivent être exportés et figés dans un dictionnaire de séries versionné avant le backtest.
