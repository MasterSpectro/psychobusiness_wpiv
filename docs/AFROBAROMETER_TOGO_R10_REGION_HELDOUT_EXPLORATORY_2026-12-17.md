# Afrobarometer Togo R10 — benchmark exploratoire hors-région

**Date :** 17 décembre 2026  
**Statut :** exploratoire, non confirmatoire, non design-based  
**Script reproductible :** `analysis/afrobarometer_togo_r10_region_holdout.py`  
**Données brutes :** fournies par l'utilisateur, conservées hors dépôt Git

## 1. Provenance et intégrité

- Fichier : `TOG_R10.Data_11Dec24.wtd_.final_.release_updated.13Feb25-1 (2).csv`
- Taille : 7 716 280 octets
- SHA-256 CSV : `16cf224978035a6efeb47c068e77e39dcb30135374c3164534f107467e91fd15`
- Codebook : Togo Round 10, préparé en juillet 2025
- SHA-256 codebook : `499753917b67a22c5e76bb55901929ef4fb16eef017782a9c165ffcc185ace35`
- Structure : 1 200 répondants × 373 colonnes
- Terrain : 14–30 novembre 2024
- Ressources officielles : https://www.afrobarometer.org/survey-resource/togo-round-10-codebook-2024/ ; https://www.afrobarometer.org/survey-resource/togo-round-10-questionnaire-2025/ ; https://www.afrobarometer.org/data/

Le codebook documente un échantillon national stratifié, en grappes et à plusieurs degrés, stratifié par région et milieu urbain/rural, avec sélection des PSU proportionnelle à la taille et huit ménages par PSU. Il décrit les poids `withinwt_ea` (population de l'aire d'énumération) et `withinwt_hh` (population de l'aire et taille du ménage).

**Limite de plan :** les identifiants PSU/grappe et un identifiant explicite de strate n'ont pas été trouvés dans le CSV audité. Les poids nationaux ne remplacent pas ces identifiants ; les erreurs-types design-based et une validation par PSU ne sont donc pas disponibles.

## 2. Cible et prévention des fuites

Le Lived Poverty Index (LPI) est reconstruit selon la syntaxe officielle Afrobarometer :

- `Jamais` = 0 ; `Juste 1 ou 2 fois` = 1 ; `Quelques fois` = 2 ; `Plusieurs fois` = 3 ; `Toujours` = 4.
- LPI = moyenne arithmétique des cinq items Q7A–Q7E.
- Si au moins un des cinq items est une non-réponse, le LPI est manquant ; aucune moyenne partielle n'est calculée.

Résultat : 1 192 cas complets sur 1 200 ; moyenne non pondérée 1,6755 ; écart-type 0,8246. Huit répondants sont exclus de la cible LPI pour non-réponse à au moins un item.

Les items Q7A–Q7E sont exclus de tous les prédicteurs. Les réponses non substantielles (« Ne sait pas », « Refuse de répondre », « Non demandé ») dans les prédicteurs sont traitées comme catégorie « Missing », jamais comme niveaux ordinaux.

## 3. Protocole prédictif exploratoire

Validation **Leave-One-Region-Out** : six plis, chaque région étant entièrement tenue à l'écart lors de sa prédiction. La région n'est pas utilisée comme prédicteur ; elle sert uniquement de groupe de validation. Cela teste une généralisation géographique grossière, mais ne remplace pas une séparation par PSU.

Modèle Ridge avec variables catégorielles one-hot, âge standardisé, pondération à l'estimation et `alpha=10` pour le tableau principal. Sensibilité `alpha = 0,1; 1; 10; 100`. Deux estimands de pondération sont rapportés séparément.

| Modèle | Variables ajoutées |
|---|---|
M0 est un socle démographique parcimonieux, pas un ajustement socio-économique exhaustif : il n'inclut pas de revenu/consommation ménage ou de statut d'emploi vérifié dans cette spécification. La région est un groupe de validation, jamais un prédicteur.

| M0 | Âge, sexe, instruction, milieu urbain/rural |
| M1 | M0 + direction du pays (Q3), situation économique nationale (Q4A), comparaison sur 12 mois (Q5A), anticipation à 12 mois (Q6) |
| M2 | M1 + confiance institutionnelle Q37A–Q37M |
| M3 | M2 + interactions préspécifiées Q4A×Q6, Q5A×Q6, Q6×milieu |

Q4B et Q5B (évaluations des conditions de vie personnelles) sont exclues des modèles primaires car elles recouvrent conceptuellement le résultat de pauvreté vécue. Elles sont uniquement étudiées dans une analyse de sensibilité concurrente.

## 4. Résultats principaux — alpha 10

Les gains sont définis comme erreur de M0 moins erreur du modèle considéré ; un gain positif signifie une erreur plus faible.

### Pondération `withinwt_ea`

| Modèle | MAE | Gain MAE | RMSE | Gain RMSE | MAE pondérée | RMSE pondérée |
|---|---:|---:|---:|---:|---:|---:|
| M0 | 0,6347 | — | 0,7887 | — | 0,6358 | 0,7903 |
| M1 | 0,6318 | +0,0029 | 0,7837 | +0,0050 | 0,6337 | 0,7863 |
| M2 | 0,6377 | −0,0030 | 0,7904 | −0,0017 | 0,6407 | 0,7932 |
| M3 | 0,6400 | −0,0053 | 0,7962 | −0,0075 | 0,6425 | 0,7988 |

### Pondération `withinwt_hh`

| Modèle | MAE | Gain MAE | RMSE | Gain RMSE | MAE pondérée | RMSE pondérée |
|---|---:|---:|---:|---:|---:|---:|
| M0 | 0,6351 | — | 0,7884 | — | 0,6326 | 0,7802 |
| M1 | 0,6385 | −0,0035 | 0,7900 | −0,0016 | 0,6346 | 0,7832 |
| M2 | 0,6449 | −0,0098 | 0,7962 | −0,0078 | 0,6394 | 0,7873 |
| M3 | 0,6506 | −0,0155 | 0,8057 | −0,0173 | 0,6501 | 0,8035 |

**Lecture principale :** l'ajout des perceptions nationales M1 ne donne qu'un gain très faible sous `withinwt_ea` et dégrade légèrement les erreurs sous `withinwt_hh`. L'ajout de la confiance institutionnelle (M2) et des interactions (M3) dégrade les performances à `alpha=10` avec les deux poids. Il n'y a donc pas de gain prédictif robuste de M1–M3 dans ce test hors-région.

## 5. Hétérogénéité régionale de M1

RMSE pondérée par région, `alpha=10` :

| Région tenue à l'écart | n | `withinwt_ea` M0 | M1 | `withinwt_hh` M0 | M1 |
|---|---:|---:|---:|---:|---:|
| Centrale | 120 | 0,732 | 0,738 | 0,757 | 0,777 |
| Kara | 142 | 0,713 | 0,727 | 0,739 | 0,747 |
| Lomé Commune | 358 | 0,757 | 0,749 | 0,731 | 0,723 |
| Maritime | 200 | 0,858 | 0,863 | 0,826 | 0,834 |
| Plateaux | 229 | 0,727 | 0,691 | 0,735 | 0,714 |
| Savane | 143 | 0,963 | 0,975 | 0,942 | 0,973 |

Les améliorations de M1 dans certaines régions ne se reproduisent pas dans les autres. Les erreurs sont particulièrement élevées dans la région tenue à l'écart Savane. Le faible gain global `withinwt_ea` ne doit donc pas être interprété comme une relation stable sur tout le territoire.

## 6. Sensibilité à la pénalisation

Gain de MAE pondérée (M0 − modèle), alpha variable :

| Alpha | Poids | M1 | M2 | M3 |
|---:|---|---:|---:|---:|
| 0,1 | withinwt_ea | +0,0001 | −0,0198 | −0,0372 |
| 0,1 | withinwt_hh | −0,0050 | −0,0199 | −0,0501 |
| 1 | withinwt_ea | +0,0003 | −0,0133 | −0,0233 |
| 1 | withinwt_hh | −0,0048 | −0,0148 | −0,0368 |
| 10 | withinwt_ea | +0,0022 | −0,0049 | −0,0066 |
| 10 | withinwt_hh | −0,0020 | −0,0068 | −0,0175 |
| 100 | withinwt_ea | +0,0044 | +0,0045 | +0,0043 |
| 100 | withinwt_hh | +0,0009 | +0,0020 | −0,0013 |

Les petits gains qui apparaissent sous forte pénalisation sont proches de zéro et dépendent du poids. La conclusion n'est pas robuste au choix de `alpha` et du poids. Aucun choix de pénalité n'a été optimisé sur un jeu confirmatoire indépendant.

## 7. Sensibilité « perceptions personnelles » — non confirmatoire

L'ajout de Q4B et Q5B améliore nettement les erreurs (par exemple RMSE pondérée M1 personnel : 0,7562 contre 0,7903 sous `withinwt_ea`, et 0,7607 contre 0,7802 sous `withinwt_hh`). Ce résultat est attendu en partie parce que ces items portent sur l'évaluation personnelle des conditions de vie, proche du construit mesuré par le LPI. Il relève d'une association concurrente/convergente, pas d'une preuve que des perceptions indépendantes prédisent un résultat futur. Ces variables restent exclues du modèle principal.

## 8. Décision scientifique

1. Le pilote Afrobarometer permet de reproduire le LPI officiel et d'effectuer un test exploratoire de transfert géographique.
2. Les perceptions économiques nationales (Q3, Q4A, Q5A, Q6) n'apportent pas de gain prédictif robuste au-delà des caractéristiques de base dans cette validation hors-région.
3. La confiance institutionnelle Q37A–Q37M et les interactions testées n'améliorent pas les performances dans les spécifications principales.
4. Les évaluations personnelles Q4B/Q5B améliorent la prédiction, mais leur proximité conceptuelle avec le LPI interdit de les présenter comme preuve indépendante.
5. Les résultats varient selon la région, le poids et la pénalisation.

**Décision :** résultat empirique exploratoire négatif/mixte. Il ne valide pas la thèse générale de Psychobusiness ; il la contraint et doit être conservé comme résultat falsifiant. Aucune causalité, prévision temporelle, précision nationale design-based ou inférence à 95 % n'est revendiquée.

## 9. Limites

- Une seule coupe transversale, recueillie sur 17 jours ; aucune issue future observée.
- Les six régions ne remplacent pas les PSU/strates manquantes ; les plis régionaux ne fournissent pas des erreurs-types de sondage.
- Le modèle est un benchmark exploratoire à pénalisation fixe/sensibilité, pas une sélection confirmatoire pré-enregistrée.
- Les poids `withinwt_ea` et `withinwt_hh` ciblent des pondérations différentes ; aucun ne doit être choisi après observation du meilleur résultat.
- Pas de p-values, d'intervalles de confiance design-based, de causalité ni de preuve d'un mécanisme psychologique général.

**Reproductibilité :** installer `analysis/requirements-afrobarometer.txt`, puis exécuter le script avec le CSV autorisé en entrée. Le JSON produit ne contient que des agrégats et l'empreinte du fichier source.
