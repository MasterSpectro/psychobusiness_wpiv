# Audit des données BCS agrégées UE — distributions de réponses et variables macroéconomiques

**Date :** 17 décembre 2026  
**Statut :** extraction et audit initial de couverture réussis ; aucune estimation prédictive ou causale réalisée.  
**Workflow d'extraction :** run [#50014509819](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/50014509819), succès. **Workflow de panel aligné :** run [#50017427432](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/50017427432), succès.  
**Artefact :** `european-bcs-empirical-inputs-50014509819` (artifact ID `17097137057`).

## 1. Résultat de l'acquisition automatisée

Le workflow archive les fichiers officiels, les données Eurostat, les structures SDMX et les métadonnées, puis produit des caractéristiques distributionnelles avec provenance SHA-256.

Fichiers dérivés :
- `bcs_consumer_distributional_features.csv` : 2 012 lignes (2 questions × 2 agrégats × 503 mois).
- `bcs_consumer_response_shares_long.csv` : 12 072 lignes (2 questions × 2 agrégats × 503 mois × 6 catégories).
- `bcs_consumer_uncertainty_balance.csv` : 184 lignes (92 mois × 2 agrégats).
- `bcs_consumer_distributional_manifest.json` : provenance, couverture, contrôles et limites.

L'extraction automatique a été exécutée avec succès sur les classeurs officiels. Les tests couvrent les distributions uniformes, les vecteurs invalides, la tolérance d'arrondi, l'import des deux questions, l'extraction du solde d'incertitude et l'intégration des sorties.

## 2. Parts de réponses : Q2 et Q9

Les deux questions sont disponibles dans les agrégats UE et zone euro uniquement. Le classeur officiel ne fournit pas les séries détaillées Q2/Q9 au niveau pays.

| Question | Objet | Agrégat | Début | Fin | Observations |
|---|---|---|---:|---:|---:|
| Q2 | Situation financière attendue du ménage à 12 mois | UE | 1985-01 | 2026-11 | 503 |
| Q2 | Situation financière attendue du ménage à 12 mois | EA | 1985-01 | 2026-11 | 503 |
| Q9 | Intentions d'achats importants à 12 mois | UE | 1985-01 | 2026-11 | 503 |
| Q9 | Intentions d'achats importants à 12 mois | EA | 1985-01 | 2026-11 | 503 |

Les six catégories officielles sont `PP`, `P`, `E`, `M`, `MM` et `N` (« ne sait pas »). Les sommes mensuelles observées avant normalisation sont :

| Agrégat | Question | Minimum | Maximum | Moyenne |
|---|---:|---:|---:|---:|
| UE | Q2 | 99,4 % | 100,2 % | 99,994 % |
| EA | Q2 | 99,4 % | 100,2 % | 99,992 % |
| UE | Q9 | 99,8 % | 100,2 % | 100,007 % |
| EA | Q9 | 99,8 % | 100,2 % | 100,005 % |

L'écart maximal à 100 est de 0,6 point de pourcentage. Les valeurs sont normalisées par mois après contrôle de la tolérance d'arrondi. Aucune observation manquante ou non numérique n'a été rencontrée dans les six catégories extraites.

### 2.1 Résumés descriptifs de la distribution UE

Les valeurs ci-dessous sont des moyennes temporelles non pondérées des caractéristiques mensuelles de l'agrégat UE sur 503 mois. Elles ne sont pas des statistiques calculées sur des microdonnées individuelles.

| Caractéristique mensuelle | Q2 | Q9 |
|---|---:|---:|
| Solde positif moins négatif (points) | −3,069 | −20,442 |
| Entropie normalisée, six catégories | 0,659 | 0,793 |
| Entropie normalisée, cinq catégories substantielles | 0,653 | 0,769 |
| Part « ne sait pas » | 4,23 % | 9,26 % |
| Part des réponses extrêmes PP + MM | 5,97 % | 18,87 % |
| Variance du score ordinal à espacement égal | 0,535 | 0,930 |

Ces statistiques sont descriptives. Elles ne démontrent ni association avec le commerce de détail, ni gain prédictif, ni causalité. L'entropie décrit la diversité de la distribution agrégée des réponses ; elle ne mesure pas l'incertitude subjective d'un individu. La variance ordinale dépend de l'hypothèse secondaire d'espacement égal entre catégories.

Les séries EA donnent des valeurs proches et ne constituent pas une réplication indépendante de l'UE.

## 3. Indicateur officiel d'incertitude des consommateurs

Le classeur `uncertainty_total_nsa` fournit le solde officiel `CONS_UNC` :
- UE : 92 observations, 2019-04 à 2026-11 ;
- EA : 92 observations, 2019-04 à 2026-11.

La série commence pendant une phase de test en avril 2019 ; la question est devenue obligatoire dans le programme en mai 2021. Le solde source est conservé sans inversion de signe. Il s'agit d'un benchmark officiel de l'incertitude perçue, pas de la distribution complète des réponses. Son utilisation sera secondaire, avec une analyse spécifique de la phase de test et de la période obligatoire.

## 4. Variables macroéconomiques Eurostat — EU27_2020

L'acquisition Eurostat utilise `sinceTimePeriod=1995-01`, conserve onze pays pour les autres analyses et ajoute l'agrégat `EU27_2020`. Les structures SDMX, codelists, fichiers JSON, CSV et manifestes sont archivés dans l'artefact.

| Série | Définition opérationnelle | Début | Fin | N |
|---|---|---:|---:|---:|
| `sts_trtu_m` | Volume des ventes de détail, NACE G47, SCA, indice 2021=100 | 2000-01 | 2026-10 | 322 |
| `prc_hicp_minr` | HICP, taux annuel d'inflation | 2000-12 | 2026-10 | 311 |
| `une_rt_m` | Chômage mensuel, désaisonnalisé | 2000-01 | 2026-10 | 322 |
| `ei_bsco_m` | Consumer Confidence Indicator | 1995-01 | 2026-11 | 383 |

Pour EU27_2020, les quatre séries ne présentent aucune valeur manquante, aucun doublon mensuel et aucun drapeau d'observation dans les fenêtres indiquées. La fenêtre commune initiale entre cible, HICP, chômage et CCI est **2000-12 à 2026-10, soit 311 mois**, avant l'application des retards de publication et de prévision.

Le volume de détail G47 n'est pas la consommation totale des ménages ni le PIB. Le HICP est un taux annuel de variation, et non un indice de prix brut. Le CCI a connu une refonte en janvier 2019 ; sa comparabilité temporelle doit être traitée séparément.

### 4.1. Panel mensuel aligné et garde-fous de rupture

Le workflow de données a ensuite produit un panel aligné par mois entre les distributions BCS UE et les séries Eurostat EU27_2020.

- **Workflow :** run #50017427432, succès ; artefact `european-bcs-empirical-inputs-50017427432`, ID `17097184959`.
- Panel complet : 503 mois, janvier 1985–novembre 2026.
- Échantillon complet pour les variables cœur (retail, HICP, chômage, CCI, soldes Q2/Q9, entropies Q2/Q9) : **311 mois**, décembre 2000–octobre 2026.
- Sous-échantillon incluant le solde officiel CONS_UNC : **91 mois**, avril 2019–octobre 2026.
- Les fichiers de panel conservent les indicateurs de rupture par mois, les mises à jour annuelles de pondération à partir de janvier 2007 et le statut `exploratory_only_pending_break_resolution`.
- Le manifeste indique explicitement `confirmatory_distributional_model_admissible = false`.

Le panel sert à l'audit et aux analyses descriptives contrôlées. Il ne contient ni retards de prévision calculés, ni variable cible transformée, ni estimation M0–M2. Les ruptures documentées ne sont pas « corrigées » par les marqueurs : elles sont signalées pour empêcher une interprétation confirmatoire prématurée.

## 5. Provenance et reproductibilité

- Archive BCS réponse-share SHA-256 : `dc897a42aad2e42b176cc2b1dd3115a3bc51f2ebf35a5c3093f85452457203ba`.
- Classeur réponse-share SHA-256 : `2b9e818e19ed1b4d99491851a728c435abbe7e57134c2017d99d9193854fb520`.
- Archive incertitude SHA-256 : `9ee4673bcba5cbb5550f97b9c5e12e0611d1967ffad9bc3b693226f5f23f00f9`.
- Classeur incertitude SHA-256 : `d7ff6cced8d367ea0b91ef77decc3bc783d609dc28ef0c1c50c388caddbc0b74`.
- L'artefact contient les données Eurostat, les structures SDMX et les métadonnées nécessaires à la reproduction de l'extraction.
- Les fichiers bruts ne sont pas ajoutés au dépôt ; ils sont archivés dans l'artefact GitHub Actions et peuvent être régénérés par le workflow.

## 6. Ruptures documentées et admissibilité scientifique

L'extraction des 503 mois est techniquement complète, mais la feuille INFO du package détaillé et celle du package Consumer Total signalent des ruptures qui touchent directement la comparabilité des distributions de réponses. Le registre détaillé est conservé dans [BCS_EU_Q2_Q9_BREAK_REGISTER_2026-12-17.md](BCS_EU_Q2_Q9_BREAK_REGISTER_2026-12-17.md).

Les avertissements les plus critiques sont :
- **Mai 2019 — Allemagne et Finlande :** les soldes agrégés ont été corrigés, mais les parts détaillées n'ont pas été révisées ; rupture potentielle dans l'UE/EA.
- **Avril 2020 — COVID-19 :** plusieurs instituts ont changé le mode de collecte (CATI, CAWI ou modes mixtes).
- **Novembre 2020 — Suède :** les soldes totaux ont été corrigés, mais les données désagrégées et les parts de réponses n'ont pas été révisées ; rupture potentielle dans l'UE.
- **Janvier 2018 — Pologne :** le nouveau prestataire a conduit à un ajustement des soldes historiques, mais pas des parts sous-jacentes ; rupture potentielle des parts depuis janvier 2018.
- **Avril 2024 — Roumanie :** les soldes ont été restaurés, mais les catégories et parts détaillées n'ont pas été restaurées de manière cohérente.
- **Mai 2025 — Espagne :** les soldes ont été reconstruits, mais les distributions détaillées n'ont pas été restaurées de manière cohérente ; rupture signalée.
- **Mai 2026 — Estonie :** à la reprise des enquêtes, les résultats détaillés par catégorie n'ont pas été restaurés de manière cohérente ; rupture potentielle.
- **Mai 2026 — Croatie :** les parts détaillées ont été ajustées historiquement ; la correction doit être vérifiée.

Les changements de composition de l'agrégat UE en février 2020 ont fait l'objet d'une révision historique ; les mises à jour annuelles de pondérations peuvent également réviser les valeurs passées. Le CCI a été redessiné en janvier 2019. Ces changements doivent être distingués des ruptures de collecte non corrigées au niveau des parts.

**Point méthodologique :** l'absence de valeurs manquantes, de doublons et d'écarts de somme ne garantit pas la comparabilité de mesure. Les changements de collecte et les restaurations incomplètes peuvent modifier précisément l'entropie, la dispersion et les parts extrêmes que le test souhaite mesurer. Une simple indicatrice de rupture ne corrige pas nécessairement un changement de distribution.

## 7. Décision et prochaine porte scientifique

**Porte franchie :** acquisition, archivage, extraction Q2/Q9, extraction du benchmark CONS_UNC, contrôle initial des sommes, couverture et empreintes SHA-256.

**Porte non franchie : comparabilité des distributions Q2/Q9.** En l'état, le test prédictif confirmatoire sur l'ensemble 2000–2026 est bloqué. Il ne faut pas estimer M0–M2 comme si la série était homogène.

Les analyses descriptives avec marqueurs de rupture restent possibles. En revanche, un backtest confirmatoire exige de résoudre les changements documentés ou d'obtenir les séries originales pré-restauration, les parts corrigées et les périodes de chevauchement signalées par la Commission.

La Commission indique que certaines données originales et périodes de chevauchement sont disponibles sur demande à ECFIN-BCS-MAIL@ec.europa.eu. Aucune demande n'a été envoyée ; une approbation de l'auteur est nécessaire avant toute communication externe en son nom.

**Aucun modèle M0–M2 n'a été estimé.** Ce blocage concerne cette source et cette application agrégée ; il ne réfute pas Psychobusiness. Les autres travaux CES et les analyses multivariées restent des pistes distinctes à consolider.