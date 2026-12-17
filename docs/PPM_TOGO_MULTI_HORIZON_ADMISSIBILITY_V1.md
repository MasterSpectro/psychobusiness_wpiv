# Togo pilot — admissibilité des données et validation multi-horizons

**Version :** 1.0  
**Date :** 17 décembre 2026  
**Statut :** protocole de faisabilité et de préenregistrement ; aucune prévision réelle n'est validée par ce document.  
**Dépôt :** MasterSpectro/psychobusiness_wpiv

## 1. Décision méthodologique

Les horizons de 12, 24, 36 et 60 mois deviennent des horizons candidats explicites du programme. Leur disponibilité scientifique n'est cependant pas identique selon les sources. Il faut distinguer :

1. prédiction transversale sur des répondants tenus à l'écart ;
2. généralisation d'une vague d'enquête vers une vague ultérieure ;
3. prévision d'un résultat réellement futur à partir d'informations disponibles à une origine donnée ;
4. analyse longitudinale des mêmes unités, uniquement si le suivi et les identifiants sont vérifiés ;
5. projection conditionnelle et prospective par scénarios.

Ces exercices ne sont pas interchangeables. Les données décrites ci-dessous n'autorisent pas encore un benchmark togolais confirmatoire à 12/24/36/60 mois.

## 2. Matrice d'admissibilité par source

| Source | Structure documentée | Analyse actuellement défendable | Statut pour prévision 12/24/36/60 mois |
|---|---|---|---|
| Afrobarometer Togo R10 | Coupe transversale de 1 200 répondants ; terrain 14–30 novembre 2024 ; date d'entretien DATEINTR ; diffusion indiquée le 27 février 2026 | Mesure et prédiction transversale hors échantillon, sous réserve des contrôles de plan | Non admissible seule comme série de prévision future. Une comparaison R9→R10 peut être étudiée après harmonisation, mais n'est pas un suivi des mêmes individus. |
| EHCVM Togo 2018/19 et 2021/22 | Deux éditions ; EHCVM2 a deux vagues saisonnières sur des échantillons distincts ; le DDI documente un sous-ensemble de ménages réinterrogés | Analyse transversale et, si les clés sont confirmées, analyse de transition sur le sous-panel | Potentiel d'une transition d'environ trois ans ; insuffisant pour une validation rolling-origin distincte à 12, 24, 36 et 60 mois. Identifiants, attrition, harmonisation et poids panel à vérifier. |
| Global Findex Togo | Vagues 2011, 2014, 2017, 2021 et 2024 ; coupes transversales répétées | Comparaison inter-vagues et validation de transport entre éditions comparables | Les intervalles sont irréguliers ; pas de série annuelle ni de panel individuel. Cinq vagues agrégées ne suffisent pas à établir une capacité prédictive nationale multi-horizons. |
| BCEAO / INSEED / séries macro officielles | Séries potentielles à fréquence mensuelle, trimestrielle ou annuelle, selon l'indicateur | Prévision de certaines cibles macro si calendrier, profondeur et vintages sont documentés | Potentiellement admissible par indicateur et par horizon, après audit de fréquence, historique, publication, révisions et origine. N'apporte pas à lui seul une mesure psychologique. |
| Sources psychologiques d'enquête liées aux séries macro | Observations irrégulières, selon les vagues et éditions | Enrichissement de modèles à des dates où les mesures sont réellement observées et disponibles | Ne pas interpoler artificiellement des perceptions annuelles/mensuelles. L'effet prédictif additionnel des variables psychologiques demeure à tester. |

**Important :** une date de terrain n'est pas une date de disponibilité publique. Par exemple, une réponse recueillie en novembre 2024 mais diffusée en février 2026 ne peut pas être utilisée dans une simulation de prévision prétendument produite en décembre 2024.

## 3. Hypothèses de recherche par horizon

Les hypothèses suivantes sont à préenregistrer séparément. Elles ne sont pas des résultats acquis.

### H12 — Horizon de 12 mois
Les perceptions économiques et les anticipations observées à l'origine améliorent-elles la prévision d'un résultat mesuré dans la fenêtre cible des douze mois suivants, au-delà des références économiques et comportementales ?

### H24 — Horizon de 24 mois
Le gain éventuel à 12 mois persiste-t-il à 24 mois, ou la relation se dégrade-t-elle avec l'accumulation des chocs et changements de régime ?

### H36 — Horizon de 36 mois
Les indicateurs psychologiques contribuent-ils à prévoir une trajectoire à trois ans, ou leur information est-elle principalement conjoncturelle ?

### H60 — Horizon de 60 mois
Les mesures psychologiques améliorent-elles la prévision à cinq ans, ou l'incertitude structurelle rend-elle préférable une projection conditionnelle par scénarios ?

Chaque hypothèse doit fixer : cible, population, unité, origine, période de référence de la cible, prédicteurs, date de disponibilité, comparateurs, métrique primaire, validation, incertitude et critères d'abandon.

## 4. Cibles candidates et niveaux d'inférence

### Niveau individuel / ménage
Cibles possibles : épargne effective, recours au crédit, sécurité alimentaire, consommation réelle, vulnérabilité, résilience financière et transitions de bien-être. Elles exigent des données individuelles ou ménage à l'origine et à la période cible. Le suivi longitudinal doit être prouvé ; les coupes transversales répétées ne deviennent pas un panel par simple appariement géographique.

### Niveau agrégé / national
Cibles possibles : inflation, activité, emploi, crédit, dépôts, inclusion financière et confiance/perceptions agrégées lorsque des mesures répétées comparables existent. Les agrégats macro et enquêtes ne peuvent être joints qu'à des périodes et populations compatibles. Les analyses écologiques doivent rester au niveau agrégé et ne pas être interprétées comme des effets individuels.

### Niveau entreprise
Cibles possibles : ventes, emploi, investissement, trésorerie et survie d'entreprise. Ce niveau exige une base d'entreprises longitudinales ou des données de gestion horodatées. Les enquêtes ménages seules ne permettent pas de valider directement les prévisions de performance d'entreprise.

## 5. Références et comparateurs

Pour chaque cible et horizon, comparer sur les mêmes origines et mêmes observations :

- B0 : référence naïve adaptée (persistance, fréquence de base, moyenne historique ou référence saisonnière) ;
- B1 : référence économique / démographique sans mesures psychologiques ;
- P1 : B1 + mesures psychologiques de niveau moyen ;
- P2 : P1 + dispersion, quantiles ou asymétrie préspécifiés ;
- P3 : modèle non linéaire ou interactions justifiées, avec sélection entièrement imbriquée.

L'ajout des variables psychologiques n'est utile que s'il améliore de façon reproductible les scores hors échantillon. Les modèles doivent partager les mêmes plis et les mêmes cas complets ; les transformations sont estimées uniquement dans l'entraînement. Rapporter MAE/RMSE pour les cibles continues, Brier/log-loss et calibration pour les probabilités, et scores adaptés aux cibles ordinales.

Ne pas utiliser une sélection de variables, un réglage ou un seuil optimisé sur le holdout final. Conserver un test final temporel intact.

## 6. Règles temporelles impératives

À chaque origine o :

- une caractéristique n'est admissible que si sa période de référence est terminée au plus tard à o ;
- la valeur et le millésime exact doivent être publiquement accessibles au plus tard à o ;
- une version révisée publiée après o ne peut pas remplacer la version historique ;
- les imputations, transformations, sélections, normalisations et réglages sont ajustés dans le seul entraînement ;
- la période cible doit commencer strictement après l'origine et ne pas dépasser l'horizon déclaré ;
- les périodes de rappel qui se chevauchent avec la cible doivent être analysées comme risque de fuite ;
- une prévision non encore vérifiable doit être étiquetée « en attente d'observation », jamais « réussie ».

Quand les vintages historiques ne sont pas récupérables, classer le test comme rétrospectif sur données révisées ou pseudo-temps réel, et non comme véritable backtest temps réel.

## 7. Implémentation logicielle ajoutée

Le module research_architecture/predictive_mathematics/temporal_admissibility.py fournit un contrôle fail-closed de métadonnées :

- date d'origine et horizon calendaire ;
- période de référence de chaque prédicteur ;
- date de disponibilité de la valeur ;
- millésime si fourni ;
- qualité de datation ;
- période cible strictement future ;
- prévention de l'inclusion de la cible parmi les prédicteurs.

Il ne réalise ni jointure, ni reconstruction de vintage, ni estimation, ni prévision. Son statut « admissible » signifie uniquement que les champs déclarés passent ces contrôles élémentaires. Il ne prouve pas que les métadonnées fournies sont authentiques.

## 8. Critères de passage à un vrai backtest multi-horizons

Un horizon ne sera déclaré empiriquement évalué que si :

1. la cible est observée après chaque origine ;
2. plusieurs origines temporelles utilisables existent, avec une couverture suffisante pour l'horizon considéré ;
3. les dates de publication et millésimes historiques sont documentés ;
4. les variables psychologiques sont réellement mesurées à l'origine, sans interpolation future ;
5. les modèles de référence et enrichis utilisent les mêmes cas et origines ;
6. la sélection est imbriquée dans le passé de chaque origine ;
7. les incertitudes, ruptures, dépendances et éventuels chevauchements des fenêtres sont traités ;
8. le résultat peut être reproduit depuis un manifeste de données et un protocole versionné.

Le nombre d'origines et la profondeur d'historique requis doivent être justifiés selon la fréquence, la dépendance et la cible ; ne pas imposer un seuil universel arbitraire. Un seul intervalle entre deux vagues peut démontrer une transition observée, pas une capacité robuste de prévision multi-horizons.

## 9. Décisions d'arrêt

- Si l'information psychologique n'est pas disponible à l'origine : retirer le prédicteur de ce backtest.
- Si la cible est mesurée au même entretien et décrit une période passée : classer comme prédiction transversale, pas comme prévision future.
- Si les dates de publication/vintage manquent : interdire la revendication temps réel.
- Si les identifiants panel ne sont pas validés : ne pas apparier les répondants/ménages.
- Si la performance n'améliore pas la référence : rapporter le résultat nul et privilégier la référence.
- Si la relation change selon les régimes : publier les performances par régime et envisager des scénarios plutôt qu'une extrapolation unique.

## 10. Conclusion opérationnelle

Les horizons de 12, 24, 36 et 60 mois constituent désormais une grille de recherche, non une promesse de performance. Les enquêtes togolaises identifiées sont d'abord des sources de mesure et de validation transversale ou inter-vagues. Les séries macro peuvent ouvrir une voie de prévision temporelle, mais le lien incrémental avec les mesures psychologiques exige des observations répétées, horodatées et disponibles à chaque origine.

**État scientifique :** protocole défini ; contrôles logiciels élémentaires implémentés ; données microéconomiques non acquises dans ce chantier ; prévisions togolaises à 12/24/36/60 mois non validées.
