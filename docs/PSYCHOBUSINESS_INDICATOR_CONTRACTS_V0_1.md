# Psychobusiness — contrats opérationnels des indicateurs CES-01 à CES-08

**Version :** 0.1.0 — 1er janvier 2027  
**Statut :** contrat logiciel proposé ; pas une validation statistique ou empirique.  
**Portée :** statistiques descriptives de distributions d'anticipations CES.  
**Protection :** aucun microjeu, identifiant individuel, secret ou fichier de données n'est ajouté.

## 1. But du contrat

Le catalogue décrit des indicateurs candidats. Le présent contrat transforme les exigences minimales en champs contrôlables par logiciel. Un contrat valide signifie uniquement que la spécification est suffisamment renseignée pour envisager un calcul. Il ne certifie ni l'admissibilité juridique du fichier, ni l'exactitude du schéma de la vague, ni la validité d'un construit, ni un gain prédictif.

Le schéma machine-readable est `schemas/psychobusiness-indicator-contract.schema.json` (JSON Schema 2020-12).

## 2. Contrats statistiques minimaux

Soit une population d'analyse définie pour une vague, des observations valides (y_i), et des poids positifs (w_i). Tous les calculs sont effectués après application des filtres et codes de réponse officiels de la version source.

| ID | Estimand | Règle d'implémentation |
|---|---|---|
| CES-01 | Moyenne pondérée de C6120 | μ = Σ(wᵢyᵢ)/Σwᵢ sur réponses valides ; afficher le dénominateur pondéré et n brut. |
| CES-02 | Médiane pondérée de C6120 | q₀.₅ selon une méthode de quantile pondéré explicitement nommée et testée ; ne pas laisser la bibliothèque choisir implicitement. |
| CES-03 | Dispersion de C6120 | IQR = q₀.₉ − q₀.₁ avec la même convention de quantile que CES-02 ; écart-type pondéré uniquement comme diagnostic secondaire. |
| CES-04 | Solde qualitatif C6110 | 100 × (part pondérée « hausse » − part pondérée « baisse »), uniquement après vérification du dictionnaire/modalités de la version. |
| CES-05 | Part « inchangé » C6110 | 100 × part pondérée de la modalité officielle « inchangé » ; ne pas inférer la modalité à partir de C6120=0. |
| CES-06 | Non-réponse / invalide | Par variable, rapporter séparément n brut, part brute, somme des poids concernés et part pondérée ; dénominateur = population éligible documentée. |
| CES-07 | Effectif efficace des poids | n_eff = (Σwᵢ)² / Σ(wᵢ²), sur le même ensemble d'observations valides que l'estimateur auquel il se rapporte. Ce n'est pas une variance design-based. |
| CES-08 | Contrastes entre groupes | Contrastes préspécifiés de médianes ou quantiles entre groupes ; publier n et n_eff par groupe, règles de regroupement et avertissements de précision. |

### Règles communes

1. Les poids doivent être explicitement reliés à la version et à l'unité d'analyse ; aucun poids implicite ou poids d'une autre vague.
2. Les poids utilisés pour une estimation descriptive ne remplacent pas les strates, PSU ou poids de réplication pour l'inférence de plan.
3. Les valeurs manquantes, codes « ne sait pas », refus, filtres et valeurs hors domaine sont distingués. Aucun code sentinelle ne doit être traité comme une observation numérique.
4. Les modalités C6110 doivent être lues depuis le dictionnaire de la vague. Les codes ne sont pas codés en dur avant audit.
5. Les calculs par sous-groupe sont bloqués si la définition du groupe, l'éligibilité ou le dénominateur ne sont pas documentés.
6. Les quantiles pondérés doivent préciser l'algorithme. Les résultats peuvent différer selon les conventions d'interpolation.
7. Un effectif efficace calculé à partir des poids seuls ne capture pas l'effet de grappe, la stratification ou la non-réponse.
8. Les sorties par groupe rares ou susceptibles de divulguer une personne doivent être supprimées selon une règle de divulgation documentée.

## 3. Contrôle de disponibilité temporelle

Chaque variable candidate doit porter une date de référence et une date de disponibilité réelle (publication ou accès). Pour une origine de prévision (o), seuls les champs disponibles au plus tard à (o) peuvent être utilisés. La date de collecte ne remplace pas la date de publication. Les révisions rétrospectives doivent être enregistrées comme versions distinctes.

Tests obligatoires :
- aucun prédicteur avec date de disponibilité postérieure à l'origine ;
- aucune agrégation qui incorpore des observations de la période cible ;
- aucun mélange de version finale et de version provisoire sans règle de vintage ;
- séparation chronologique stricte des fenêtres d'entraînement, validation et test ;
- transformation, imputation et sélection de variables ajustées exclusivement dans la fenêtre d'entraînement.

## 4. Portes d'admissibilité et blocages

| Condition | Comportement du moteur |
|---|---|
| Droits ou conditions de diffusion non vérifiés | Bloquer l'import / l'analyse de cette source. |
| Schéma ou version de dictionnaire non confirmé | Bloquer l'indicateur concerné. |
| Poids requis absents ou non vérifiés | Bloquer les indicateurs pondérés ; ne pas basculer silencieusement en non pondéré. |
| Plan de sondage incomplet | Autoriser seulement un descriptif explicitement étiqueté ; interdire les erreurs-types design-based et intervalles présentés comme tels. |
| Date de disponibilité absente | Exclure la variable des modèles prédictifs. |
| Modalités qualitatives inconnues | Bloquer CES-04 et CES-05. |
| Variables de groupe ou petits effectifs non documentés | Bloquer CES-08 ou appliquer la suppression prévue. |
| Source CES utilisée à des fins commerciales sans autorisation explicite | Interdire le traitement dans le produit commercial. |

## 5. Statut de preuve

- **M0 / specification_only** : définition et documentation présentes.
- **M1 / synthetic_tested** : code et propriétés vérifiés sur données synthétiques ; aucune preuve empirique.
- **M2 / exploratory_empirical** : calcul sur données réelles admissibles avec limites et incertitudes explicites.
- **M3** : comparabilité et stabilité étudiées sur plusieurs vagues/populations.
- **M4** : gain prédictif incrémental répliqué hors échantillon dans le domaine revendiqué.

Les tests synthétiques vérifient le logiciel, pas la réalité du phénomène. Une validation empirique doit être documentée séparément avec versions, droits, empreintes, période, protocole, résultats agrégés et limites.

## 6. Tests adversariaux à exiger avant le calcul

- poids tous nuls, négatifs, infinis, NaN ou somme nulle ;
- observations toutes manquantes, codes sentinelles, valeurs hors domaine ;
- quantiles avec valeurs répétées et poids extrêmes ;
- groupe vide, groupe à une observation et petits groupes ;
- modalité qualitative inattendue ou absente ;
- date d'information après origine, fuite par fenêtre chevauchante et révision tardive ;
- fichier / version non autorisés, métadonnées incomplètes ;
- tentative d'export de lignes individuelles ou d'identifiants ;
- incohérence entre n brut, dénominateur et poids.

## 7. Critère de clôture du contrat

Le lot logiciel est acceptable uniquement lorsque le schéma est validé automatiquement, que des contrats d'exemple CES-01 à CES-08 passent les contrôles de cohérence, que les tests unitaires et adversariaux passent, que les cas bloqués sont effectivement refusés et que les sorties sont agrégées, reproductibles et exemptes de données individuelles.

**Aucun contrat d'exemple n'est présenté ici comme rempli pour une vague réelle.** Les versions, variables et droits doivent être instanciés après audit de la source admissible.
