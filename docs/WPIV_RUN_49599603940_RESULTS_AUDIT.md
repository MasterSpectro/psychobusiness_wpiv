# WPIV — audit indépendant des résultats du run 49599603940

**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Branche analysée :** `research/psychobusiness-multivariate-validation`  
**Commit exécuté :** `23add674dc3f086c21295d3c391522c721fb4f79`  
**Run :** [49599603940](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49599603940)  
**Conclusion CI :** success — 15 décembre 2026  
**Artefact :** `wpiv-audit-reports`, ID 16912188780, SHA-256 `f8d9dfa7b47dbb08f6bc6d3c1ae66e66cf0544f231a9d7beb0250c84025234ec`.

## 1. Conclusion exécutive

Le pipeline WPIV a été exécuté jusqu'au bout : téléchargements CES, tests logiciels, audit et construction des variables, diagnostics d'identification exploratoires, audit de comparabilité des pays, estimations nationales et groupées, puis dépôt des rapports agrégés. Toutes les étapes du job `audit-and-describe` sont terminées avec succès.

Ce succès établit la reproductibilité opérationnelle de cette exécution, pas la vérité des hypothèses. Le résultat confirmatoire français reste négatif au sens statistique : ni H1 ni H2 ne sont soutenues dans la spécification pondérée gelée. Le test prédictif temporel n'établit pas de gain matériel de M3 sur M0. Les estimations internationales montrent une association négative de l'entropie dans les modèles groupés, mais les résultats nationaux sont hétérogènes dans leur amplitude et souvent imprécis ; ils restent exploratoires. Le désaccord collectif n'est pas soutenu dans les modèles groupés.

**Décision :** conserver les résultats français nuls, présenter les résultats internationaux comme exploratoires, et ne pas revendiquer à ce stade une capacité prédictive, causale ou une loi générale de Psychobusiness.

## 2. Exécution et provenance

Le run a terminé avec succès les étapes suivantes :
1. téléchargement des microdonnées mensuelles CES 2020–2021 ;
2. téléchargement des microdonnées trimestrielles CES 2020–2025 ;
3. installation de l'environnement et tests scientifiques ;
4. audit des données, construction de (U_{it}), (D_{gt}) et descriptifs ;
5. diagnostics économiques exploratoires sur l'échantillon français M3 gelé ;
6. audit de couverture et comparabilité internationale ;
7. estimations pays par pays et groupées ;
8. téléversement des seuls rapports agrégés.

Le manifeste de l'analyse française indique Python 3.12.16, spécification déclarée `frozen`, 190 473 lignes individu-vague dans le panel construit, 15 110 répondants uniques, 162 387 liens consécutifs (t\rightarrow t+1), et 140 352 observations complètes dans les modèles M0–M3 (13 475 répondants, vagues 4 à 80).

Audit français des données :
- 231 240 lignes France chargées sur les fichiers mensuels audités ;
- 0 doublon répondant-vague détecté ;
- 218 540 distributions probabilistes valides et 12 700 invalides selon les règles documentées ;
- six catégories communes construites selon le protocole v0.2, instrument C1150 jusqu'à la vague 30 et C1152 à partir de la vague 31 ;
- seuil d'effectif effectif de 100 appliqué aux cellules quintile de revenu × vague utilisées pour construire les statistiques de groupe ;
- aucun identifiant ni micro-enregistrement individuel exporté dans l'artefact.

Les empreintes SHA-256 des fichiers d'entrée sont incluses dans les rapports. L'harmonisation C1150/C1152 doit toutefois rester qualifiée de transformation définie par le protocole : la réussite du pipeline ne constitue pas une validation psychométrique indépendante de l'équivalence des instruments.

## 3. Résultats confirmatoires français — WPIV

Même échantillon complet pondéré pour M0–M3 : (N=140\,352).

| Hypothèse / modèle | Estimation | Erreur-type | p | Lecture |
|---|---:|---:|---:|---|
| H1 : entropie (U_{it}), M2 | −0,2549 | 0,1786 | 0,1536 | Non soutenue |
| H1 : entropie (U_{it}), M3 | −0,2548 | 0,1784 | 0,1533 | Non soutenue |
| H2 : désaccord (D_{gt}), M3 | +0,00750 | 0,02988 | 0,8019 | Non soutenue |
| Moyenne de groupe (mu_{g,t}^{(-i)}), M3 | −0,00205 | 0,11105 | 0,9853 | Non soutenue |

Test conjoint de (U_{it}) et (D_{gt}) : (chi^2(2)=2,096), (p=0,3507). Il ne rejette pas l'hypothèse nulle conjointe.

Le (R^2) within passe de 0,02472 (M0) à 0,02516 (M3), soit une hausse d'environ 0,00044. L'ajout de (U_{it}) à M1 apporte environ 0,000059 de (R^2) within ; l'ajout des statistiques de groupe à M2 apporte environ 0,0000075. Ces écarts sont très faibles et ne constituent pas une démonstration d'utilité substantielle.

### Sensibilités d'inférence

Les diagnostics exploratoires sur le même échantillon donnent :
- test incrémental de (U_{it}) après M1 : (p=0,1536) ;
- test conjoint de la moyenne et du désaccord de groupe après M2 : (p=0,9604) ;
- covariance à double regroupement répondant × cellule quintile-vague : (p=0,1611) pour (U_{it}), (p=0,7855) pour (D_{gt}).

La sensibilité non pondérée antérieure donne un résultat H1 plus significatif, mais elle n'est pas une réplication indépendante et ne remplace pas l'estimation pondérée principale. Elle doit être décrite comme une dépendance aux choix de pondération.

## 4. Valeur prédictive hors échantillon

Le holdout temporel utilise 12 825 observations de test, avec coupure à la vague 69.

| Modèle | MAE | RMSE |
|---|---:|---:|
| M0 | 3,3105 | 7,5733 |
| M1 | 3,3085 | 7,5803 |
| M2 | 3,3114 | 7,5813 |
| M3 | 3,3071 | 7,5808 |

M3 réduit le MAE d'environ 0,0034 par rapport à M0 (environ 0,10 %), mais augmente le RMSE d'environ 0,0075. Ce compromis est minime et ne montre pas d'amélioration prédictive robuste. Il ne faut pas écrire que Psychobusiness « prédit mieux » sur la base de ce test.

## 5. Résultats internationaux exploratoires

### 5.1 Couverture

L'audit a trouvé les 6 pays demandés (BE, DE, ES, FR, IT, NL) sur les 78 vagues attendues de 4 à 81, sans trou de couverture selon le manifeste de fichiers audités. Il a trouvé les 11 pays demandés (AT, BE, DE, EL, ES, FI, FR, IE, IT, NL, PT) sur les 54 vagues attendues de 28 à 81, sans trou. Les modèles (t\rightarrow t+1) utilisent jusqu'à la vague 80.

Aucun doublon pays-répondant-vague n'a été détecté. Les sorties sont agrégées.

### 5.2 Estimations groupées

| Cohorte | (U_{it}), β | Erreur-type | p | (D_{gt}), β | Erreur-type | p |
|---|---:|---:|---:|---:|---:|---:|
| 6 pays, M3 groupé | −0,3642 | 0,0909 | 0,000062 | −0,00399 | 0,01328 | 0,7639 |
| 11 pays, M3 groupé | −0,2404 | 0,1019 | 0,0183 | −0,00334 | 0,01265 | 0,7920 |

L'association négative de (U_{it}) est statistiquement détectable dans ces deux modèles groupés. Elle n'établit ni causalité, ni validité universelle, ni stabilité dans chaque pays. Les tests de dispersion des coefficients nationaux ne rejettent pas l'égalité des coefficients : Cochran (Q), p=0,498 pour les six pays et p=0,276 pour les onze pays. Ces tests ne prouvent pas l'homogénéité ; ils indiquent simplement que l'échantillon et la précision disponibles ne permettent pas de détecter une hétérogénéité statistiquement nette.

Dans la cohorte six pays, l'estimation H1 nationale est clairement détectable pour l'Allemagne (β≈−0,571 ; p≈0,00075), mais pas pour les cinq autres pays pris séparément au seuil de 5 %. Dans la cohorte onze pays, les estimations sont elles aussi variables et parfois très imprécises. Les coefficients nationaux ne doivent pas être transformés en classement ou en typologie psychologique.

### 5.3 Sensibilité stricte de l'effectif M3

Le seuil d'effectif effectif (n_{eff}\geq100) est appliqué à la construction initiale des cellules de groupe. Après sélection des observations complètes du modèle M3, certaines cellules passent sous le seuil. Le rapport fournit donc une sensibilité qui recalcule (n_{eff}) dans l'échantillon M3 exact :

- Six pays : 311 cellules exclues sur 2 287 ; 659 711 observations retenues. (U_{it}) : β=−0,3678, p=0,000078 ; (D_{gt}) : β=−0,00715, p=0,604.
- Onze pays : 638 cellules exclues sur 2 520 ; 568 239 observations retenues. (U_{it}) : β=−0,2285, p=0,0354 ; (D_{gt}) : β=−0,01184, p=0,4145.

La sensibilité stricte conserve l'association négative groupée de (U_{it}) et ne soutient pas (D_{gt}). Pour les prochains manuscrits, cette estimation stricte doit être rapportée à côté du modèle principal et peut être privilégiée comme sensibilité de qualité de support. Elle ne constitue pas une réplication indépendante.

## 6. Analyse trimestrielle de l'emploi

L'analyse trimestrielle française a été estimée sur 75 227 lignes. 75 197 observations ont été reliées à la base mensuelle par appariement exact A0010 × A0030, soit un taux de 99,960 %. Aucun appariement par vague voisine ni imputation n'a été effectué.

Les variables Q2302 et Q2352 sont des probabilités subjectives à trois mois de trouver un emploi ou de perdre son emploi, dans des populations éligibles distinctes. Elles ne sont pas des transitions d'emploi observées et ne remplacent pas les statistiques officielles du chômage. Le rapport les qualifie correctement d'associations non causales.

## 7. Limites et décisions

1. **H1 française non soutenue** dans la spécification confirmatoire pondérée gelée.
2. **H2 non soutenue** en France et dans les deux cohortes internationales groupées.
3. **Pas de gain prédictif matériel démontré** par le holdout temporel M0–M3.
4. **Signal international exploratoire** : association négative de (U_{it}) dans les modèles groupés, mais résultats nationaux imprécis et validation externe indépendante encore nécessaire.
5. **Pas de causalité établie.** Les modèles à effets fixes et les sensibilités de covariance ne suffisent pas à identifier un effet causal.
6. **Pas de construit latent global ni d'indice Psychobusiness validé.**
7. **Pas d'inférence complète de plan d'enquête complexe** fournie par le prototype WLS. Les poids sont utilisés dans des régressions pondérées, mais les sorties ne documentent pas un calcul complet tenant compte de strates, PSU et poids répliqués.

### Travaux nécessaires avant une conclusion forte

- Répliquer l'association internationale sur une période ou source indépendante et avec protocole préenregistré.
- Exécuter les analyses leave-one-country-out et les sensibilités de spécification prévues, puis vérifier les rapports agrégés.
- Examiner les diagnostics de panel dynamique sans les présenter comme preuve causale.
- Valider l'équivalence de mesure C1150/C1152 à partir des métadonnées et du questionnaire officiel.
- Développer un test prédictif rolling-origin avec benchmarks forts, séparation stricte et métriques préspécifiées.
- Construire une validation externe des variables et de leurs relations avec des résultats effectivement observés.
- Préserver la distinction entre perception, croyance, anticipation, comportement déclaré et comportement réalisé.

## 8. Formulation scientifique recommandée

> Dans les données CES examinées, l'entropie des distributions probabilistes individuelles est négativement associée aux anticipations de dépenses ultérieures dans les modèles groupés internationaux, tandis que cette association n'est pas statistiquement soutenue dans l'estimation confirmatoire française gelée. Le désaccord collectif n'apporte pas d'information incrémentale détectable dans les modèles étudiés. Les tests hors échantillon disponibles ne montrent pas d'amélioration prédictive matérielle. Ces résultats justifient de poursuivre l'étude des dimensions subjectives des anticipations économiques, mais ne démontrent ni une théorie générale unifiée, ni une relation causale, ni la validité d'un indice Psychobusiness global.

## 9. Fichiers sources de l'artefact

- `run_manifest.json`
- `data_audit.json`
- `panel_models.json`
- `temporal_holdout.json`
- `two_way_cluster_sensitivity.json`
- `unweighted_sensitivity.json`
- `robust_alternative_models.json`
- `economic_identification_diagnostics.json`
- `cross_country_comparability.json`
- `cross_country_estimation.json`
- `quarterly_employment_analysis.json`
- `secondary_analyses.json`
- `wave_descriptives.csv`


## 10. Descriptifs du même échantillon M3 — run 49724866190

Un workflow dédié aux descriptifs du même échantillon M3 a terminé avec succès (run [49724866190](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49724866190)). Il confirme (N=140\,352), 13 475 répondants et 77 vagues (4–80). Le nombre moyen de vagues observées par répondant est 10,42 ; la médiane est 8, avec un minimum de 1 et un maximum de 43.

| Variable | Moyenne pondérée WGT | Écart-type pondéré | Médiane pondérée |
|---|---:|---:|---:|
| C6120 à t+1 | 2,301 | 7,933 | 0,0 |
| C6120 à t | 2,369 | 8,113 | 0,0 |
| C1120, anticipation ponctuelle des prix | 3,969 | 6,238 | 2,5 |
| U_it, entropie normalisée | 0,293 | 0,285 | 0,279 |
| Moyenne leave-one-out du groupe | 3,867 | 1,152 | 3,652 |
| D_gt, écart-type pondéré leave-one-out | 6,720 | 1,964 | 6,393 |
| C3010, situation financière passée | 2,655 | 0,845 | 3,0 |
| C3110, situation financière attendue | 2,714 | 0,848 | 3,0 |

La composition pondérée par âge est : 21,20 % (18–34 ans), 32,08 % (35–49), 27,41 % (50–70) et 19,31 % (71+). La composition pondérée par quintile de revenu va de 18,34 % pour le premier quintile à 20,89 % pour le cinquième.

Ces descriptifs sont conditionnels à l'échantillon complet M3. Les poids sont utilisés pour les moyennes et écarts-types descriptifs ; ces écarts-types ne sont pas des erreurs-types tenant compte du plan de sondage.
