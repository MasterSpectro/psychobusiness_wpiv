# Psychobusiness — registre des preuves et historique des work packages

**Version :** 1.0 — 17 décembre 2026  
**Statut :** synthèse de traçabilité ; résultats historiques à revérifier sur les artefacts et données archivés avant toute publication confirmatoire.

## 1. Objet

Ce document sépare intentions scientifiques, prototypes, simulations, analyses exploratoires, résultats empiriques et validations indépendantes. Il évite qu'un résultat préliminaire soit présenté comme une démonstration générale.

Chaque résultat futur doit être accompagné d'un identifiant d'étude, d'un commit, d'une version de données, d'un protocole, d'un script reproductible et d'un statut de preuve.

## 2. Architecture de programme

| Work package | Rôle historique et scientifique | Statut prudent |
|---|---|---|
| WP I | Fondements conceptuels et positionnement du programme | Cadre conceptuel à consolider et référencer |
| WP II | Formalisation des états psychologiques collectifs et de leurs distributions | Programme de formalisation ; construits et mesures à valider |
| WP III | Validation empirique initiale sur indicateurs de confiance / enquêtes disponibles | Résultats exploratoires suggestifs, non définitifs |
| WP IV | Distribution des probabilités individuelles, dispersion, asymétrie, entropie et désaccord ; pipeline reproductible et extensions temporelles / multicountry | Développement logiciel et audit de données en cours ; aucune validation générale acquise |

Les work packages ne sont pas une succession automatique de preuves. Les conclusions d'un lot ne sont transférables au suivant que si variables, populations, instruments et hypothèses sont comparables.

## 3. WP III — résultats historiques à conserver avec leurs limites

Les notes de recherche antérieures rapportent une analyse de six soldes d'enquête Camme/INSEE. Les résultats consignés sont :
- MAE combinée rapportée : 0,201 ;
- test de Clark–West : p = 0,017 sur l'échantillon complet et p = 0,0006 en excluant 2020–2021 ;
- placebo rapporté : p = 0,008 ;
- test de Diebold–Mariano face à la persistance : p = 0,34 ;
- réplication Allemagne non confirmée ;
- le benchmark de persistance reste supérieur au benchmark macroéconomique dans les résultats consignés.

Ces nombres sont repris comme résultats historiques rapportés dans les notes du projet, et non comme résultats nouvellement recalculés ou audités dans cette PR. Ils doivent être reliés aux fichiers exacts, au code, aux versions des séries, aux périodes, aux transformations et aux sorties de tests avant toute publication.

### Interprétation permise
Ces résultats peuvent motiver une investigation supplémentaire sur la valeur prédictive de variables psychologiques ou de confiance et soulignent l'importance de comparer plusieurs baselines.

### Interprétation interdite sans audit supplémentaire
Ils ne démontrent pas que Psychobusiness surpasse les modèles économiques, que le phénomène est causal, que le résultat se généralise au Togo, ni que les indicateurs psychologiques distributionnels ajoutent une information indépendante.

### Limites déjà identifiées
- protocole initial élaboré après observation de résultats ;
- données macroéconomiques révisées ou versions historiques non nécessairement disponibles à l'origine ;
- absence de distribution individuelle complète pour certaines analyses ;
- validation indépendante non obtenue ;
- réplication Allemagne non confirmée ;
- besoin de baselines plus fortes : persistance, moyenne historique, AR / ARIMA / ETS selon la série ;
- préenregistrement et validation temporelle à renforcer.

La reprise de WP III doit commencer par un audit de provenance et de reproductibilité, pas par une reformulation promotionnelle des résultats.

## 4. PPM — simulations et prototype préliminaire

Les notes antérieures indiquent qu'un prototype local a comparé des benchmarks naïfs et des modèles OLS M0–M3 sur des données synthétiques. Les simulations suggéraient que des caractéristiques de moyenne, de dispersion ou des effets non linéaires pouvaient être détectés dans certains mécanismes programmés. Dans les scénarios sans effet psychologique ou avec bruit de mesure, le modèle économique plus simple pouvait être meilleur.

Un lot local de huit tests était rapporté comme réussi. Ce nombre doit être revérifié depuis le commit et l'environnement exacts avant d'être cité comme état actuel. Il ne constitue pas une preuve de performance sur une population réelle.

Éléments restant à développer ou vérifier dans les notes historiques :
- validation avec pondérations et plan d'enquête complet ;
- propagation de l'incertitude psychométrique et d'échantillonnage ;
- intervalles de prévision et calibration ;
- baselines ETS/ARIMA et comparateurs temporels pertinents ;
- validation géographique et données réelles ;
- preuve de réussite des workflows CI distants.

Les simulations doivent toujours être étiquetées comme simulations. Les scénarios nuls doivent être conservés : ils vérifient que la procédure n'attribue pas systématiquement un gain aux variables psychologiques.

## 5. Données et niveau de preuve

| Source / corpus | Usage possible | État / limite à respecter |
|---|---|---|
| Afrobarometer Togo R10 | Perceptions, confiance, attitudes et contexte social | Questionnaire et codebook identifiés ; accès et variables de plan opérationnelles à confirmer ; fichiers examinés antérieurement sans PSU/EA ou strate exploitable selon l'audit rapporté |
| EHCVM Togo 2018/19 et 2021/22 | Conditions de vie, consommation, revenus, pauvreté subjective, épargne, chocs | Métadonnées identifiées ; microdonnées non déclarées comme téléchargées et analysées dans les travaux récents ; clés, panel, pondérations, strates et grappes à auditer |
| Global Findex | Inclusion financière, épargne, emprunt, résilience financière | Éditions répétées en coupes transversales, pas panel individuel ; variables de plan public limitées selon l'audit |
| BCEAO EDEN | Séries macroéconomiques et financières Togo/UEMOA | Dictionnaire et portail identifiés ; séries candidates non considérées comme données acquises tant que les exports ne sont pas archivés |
| Banque mondiale / INSEED / autres sources officielles | Variables de contexte, séries macro et benchmarks | Vérifier fréquence, définitions, révisions, géographie et dates de publication |

Ne jamais confondre métadonnées d'un catalogue et microdonnées téléchargées. Ne jamais transformer un rapport agrégé en observations individuelles. Ne jamais traiter des éditions d'enquête transversales comme un panel individuel.

## 6. Échelle de preuve obligatoire

| Niveau | Type de preuve | Ce qu'il permet d'affirmer |
|---|---|---|
| E0 | Proposition théorique ou hypothèse | Question à tester |
| E1 | Simulation synthétique | Comportement de la méthode sous mécanismes simulés |
| E2 | Analyse exploratoire sur données observées | Association ou signal exploratoire dans l'échantillon |
| E3 | Validation temporelle hors échantillon | Performance prédictive pour la population, la cible et la période testées |
| E4 | Réplication indépendante / externe | Robustesse dans une nouvelle période, source ou population comparable |
| E5 | Accumulation de validations et réplications préspécifiées | Base plus solide pour une généralisation délimitée |

Une preuve E3 ne démontre pas la causalité. Une preuve E4 n'autorise pas une généralisation universelle. Une preuve E1 ne devient pas E2 par sophistication du simulateur.

## 7. Règles de mise à jour

Pour chaque résultat ajouté : identifiant d'expérience et date ; commit de code ; source, version, licence et empreinte ; cible, population, fréquence et horizon ; protocole préspécifié ou statut exploratoire ; séparation temporelle ; métriques et incertitudes ; tests de robustesse, placebos et résultats négatifs ; artefacts reproductibles ; niveau E0–E5 et justification.

Toute correction doit préserver l'ancien résultat et indiquer pourquoi il a été remplacé. Les valeurs non réconciliées restent marquées « à vérifier ».
