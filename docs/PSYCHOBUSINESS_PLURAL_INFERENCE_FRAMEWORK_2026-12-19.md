# Cadre pluraliste d'inférence statistique pour Psychobusiness

Date : 19 décembre 2026  
Statut : proposition méthodologique à examiner ; non validée empiriquement.

## 1. Décision générale

Psychobusiness ne doit pas adopter une méthode d'inférence unique pour toutes ses questions. La méthode doit découler de l'objet estimé, du plan de données, de la temporalité, du mécanisme d'assignation et des hypothèses d'identification. L'inférence paramétrique fréquentiste demeure une option, non un standard exclusif. Les tailles d'effet et leurs intervalles d'incertitude restent au premier plan conformément au standard de reporting associé.

Il faut distinguer trois familles qui ne sont pas interchangeables :

1. **Inférence sur les paramètres ou quantités descriptives** : incertitude autour d'une moyenne, d'une association, d'un contraste ou d'un paramètre de modèle.
2. **Inférence causale** : estimation d'un effet causal sous un dispositif expérimental ou des hypothèses d'identification explicites.
3. **Inférence prédictive** : incertitude sur la performance future ou sur une prédiction individuelle/agrégée, évaluée sur des données non utilisées pour ajuster le modèle.

Une bonne performance prédictive ne démontre pas un mécanisme causal. Une association robuste n'établit pas à elle seule une capacité prédictive prospective.

## 2. Méthodes et domaines d'emploi

### 2.1 Approche fréquentiste fondée sur les estimations et IC

À employer lorsque l'estimand, le plan d'échantillonnage et les hypothèses du modèle sont suffisamment définis. Rapporter l'effet dans une échelle interprétable et son IC, avec une méthode cohérente avec le plan : erreurs-types robustes, regroupées, correction de petit échantillon ou variance de sondage si cela est justifié.

La valeur p peut être complémentaire, mais ne doit pas servir de filtre binaire entre « vrai » et « faux ».

### 2.2 Inférence bayésienne

À envisager lorsque l'incertitude sur les paramètres et les prédictions doit être décrite par une distribution postérieure, lorsque des connaissances antérieures peuvent être explicitées et justifiées, ou lorsque la structure hiérarchique est substantielle.

Exigences :
- justifier les distributions a priori et montrer leur influence ;
- examiner convergence, mélange et identifiabilité ;
- effectuer des contrôles prédictifs a posteriori ;
- rapporter distributions postérieures, intervalles de crédibilité et probabilités d'effets substantiellement pertinents ;
- tester la sensibilité aux choix de prior.

Un intervalle de crédibilité n'est pas un IC fréquentiste : leur interprétation diffère. Le bayésien ne corrige pas automatiquement une mauvaise mesure, un biais de sélection ou un modèle mal spécifié.

### 2.3 Bootstrap et méthodes de rééchantillonnage

À utiliser pour approximer l'incertitude d'une statistique ou d'une différence de performance lorsque la distribution analytique est difficile à obtenir.

Le schéma de rééchantillonnage doit respecter la structure des données :
- bootstrap par grappes pour des unités regroupées ;
- bootstrap par blocs ou schémas adaptés pour séries dépendantes ;
- rééchantillonnage respectant les strates et grappes d'un plan de sondage ;
- bootstrap apparié pour comparer deux modèles sur les mêmes unités ou origines de prévision.

Le bootstrap iid naïf n'est pas acceptable par défaut pour des données temporelles, en grappes ou issues d'un sondage complexe. Il ne supprime pas le biais de sélection, la confusion ou l'erreur de mesure.

### 2.4 Tests de permutation et inférence par randomisation

Les tests de permutation peuvent évaluer une hypothèse nulle lorsque l'échangeabilité requise par le schéma de permutation est défendable. Les permutations doivent respecter les blocs, grappes, strates, paires ou restrictions temporelles pertinentes.

L'inférence par randomisation est particulièrement appropriée lorsque le traitement a réellement été assigné aléatoirement et que le mécanisme d'assignation est connu. Elle ne doit pas être invoquée pour des données observationnelles comme si celles-ci provenaient d'une expérience randomisée.

Ces méthodes fournissent des tests ou distributions de référence ; elles ne remplacent pas le rapport de la taille d'effet et de son incertitude.

### 2.5 Inférence robuste et analyse de sensibilité

Pour toute conclusion importante, examiner si elle dépend de choix plausibles : spécification, observations influentes, données manquantes, pondérations, définition du résultat, codage des items, sous-groupes, hypothèses de dépendance et facteurs de confusion non mesurés.

Les analyses de sensibilité doivent être définies avant de voir les résultats lorsque cela est possible. Elles ne constituent pas une preuve que les biais non observés ont disparu. Les résultats contradictoires doivent être conservés et interprétés.

### 2.6 Inférence causale

Les méthodes possibles incluent essais randomisés, variables instrumentales, différences-de-différences, régression sur discontinuité, appariement/pondération, g-computation et méthodes doublement robustes. Le choix dépend du mécanisme d'assignation et des hypothèses propres au dessin d'étude.

Aucune méthode causale ne doit être sélectionnée uniquement parce qu'elle est disponible dans un logiciel. Il faut préciser :
- traitement/exposition et résultat ;
- population, unité et période ;
- estimand causal ;
- graphe ou raisonnement d'identification ;
- hypothèses de cohérence, positivité, échangeabilité ou tendances parallèles selon le cas ;
- diagnostics, tests placebo et analyses de sensibilité pertinents.

En l'absence d'identification défendable, Psychobusiness doit limiter ses formulations à la description, l'association ou la prédiction.

### 2.7 Inférence prédictive et calibration

Pour les prédictions, l'incertitude doit être évaluée sur des données hors échantillon selon un protocole temporel ou groupé qui empêche la fuite d'information. Les métriques doivent correspondre à la cible : log loss, Brier et calibration pour probabilités binaires ; MAE/RMSE et intervalles de prévision pour résultats continus, avec métriques complémentaires selon le contexte.

Les intervalles de prédiction individuels et les intervalles de prévision agrégés ne sont pas des intervalles de confiance sur un coefficient. Les méthodes conformes (conformal prediction) peuvent produire des ensembles ou intervalles prédictifs avec garanties de couverture sous leurs hypothèses ; elles ne sont pas une méthode d'inférence causale ni une preuve de validité des construits. En présence de dépendance temporelle, de dérive ou de changement de distribution, les garanties usuelles peuvent ne plus s'appliquer.

## 3. Matrice de décision

| Question scientifique | Méthode(s) candidates | Sortie principale | Condition critique |
|---|---|---|---|
| Décrire une population ou une association | Estimation fréquentiste, bayésienne, variance de sondage | Estimation, taille d'effet, IC ou intervalle crédible | Unité, échantillon et plan correctement documentés |
| Quantifier l'incertitude d'une statistique complexe | Bootstrap adapté, méthode analytique | Distribution de rééchantillonnage et intervalle | Rééchantillonnage respectant la dépendance |
| Tester une hypothèse sous échangeabilité | Permutation | Statistique observée et distribution de référence | Schéma de permutation justifié |
| Évaluer un effet d'une intervention | Randomisation ou méthode quasi expérimentale | Estimand causal et incertitude | Identification causale crédible |
| Comparer des modèles prédictifs | Validation hors échantillon, bootstrap apparié/bloc, tests adaptés | Différences de scores et IC | Mêmes observations et origines, absence de fuite |
| Fournir une prédiction individuelle | Modèle probabiliste, conformal, calibration | Intervalle ou ensemble prédictif | Hypothèses de couverture et stabilité examinées |

## 4. Application à H05

H05 demande si des items psychosociaux observés améliorent la prédiction d'une demande de crédit autodéclarée future au-delà d'un benchmark économique et démographique. C'est d'abord une question prédictive incrémentale, pas une question causale.

Ordre recommandé, uniquement après validation des portes G0.1–G0.7 et autorisation d'accès :
1. définir l'unité longitudinale, les dates et l'estimand ;
2. établir un benchmark économique/démographique et un modèle augmenté sur les mêmes observations ;
3. utiliser une validation temporelle et groupée empêchant la fuite entre vagues ou répondants ;
4. rapporter les différences appariées de log loss et Brier, la calibration et leurs intervalles d'incertitude ;
5. tester la stabilité par période et sous-groupe, avec procédures respectant la dépendance ;
6. analyser la sensibilité aux attritions, pondérations, données manquantes et spécifications ;
7. répéter l'évaluation dans une source indépendante avant toute revendication de généralité.

Le bootstrap par blocs ou répondants peut être envisagé selon l'unité confirmée et le mécanisme d'échantillonnage. Une approche bayésienne peut être une analyse secondaire si les priors et le modèle sont justifiés. Une permutation ne sera utilisée que si un schéma d'échangeabilité pertinent est défendable. Les méthodes causales ne répondent pas directement à la question H05 telle qu'elle est formulée.

## 5. Architecture d'inférence proposée

Pour chaque étude, enregistrer dans une fiche préanalyse :
- question et famille d'inférence (descriptive, paramétrique, causale, prédictive) ;
- unité, population, période, cible et estimand ;
- source, plan d'échantillonnage, dépendances et qualité de mesure ;
- modèle de référence et modèle augmenté ;
- méthode principale d'estimation et méthode d'incertitude ;
- hypothèses nécessaires et diagnostics ;
- analyses de sensibilité et multiplicité ;
- critères de pertinence substantielle ;
- protocole de validation et règle de décision ;
- limites et statut de preuve.

Une méthode principale doit être désignée pour chaque estimand. Les autres méthodes sont des analyses de robustesse ou des analyses secondaires, pas une recherche opportuniste de résultat favorable. Toute divergence entre méthodes doit être expliquée et documentée.

## 6. Garde-fous spécifiques à Psychobusiness

- Ne pas choisir la méthode selon la significativité ou le résultat souhaité.
- Ne pas présenter la diversité des méthodes comme une innovation en soi.
- Ne pas confondre intervalle crédible, intervalle de confiance, intervalle de prédiction et intervalle de prévision.
- Ne pas appliquer des permutations ou un bootstrap iid en ignorant la structure des données.
- Ne pas déduire la causalité de la prédiction ou de l'ajout de variables psychosociales.
- Ne pas transformer des items isolés en traits latents sans validation psychométrique.
- Ne pas traiter les simulations comme validation empirique.
- Ne pas revendiquer une couverture prédictive lorsque les hypothèses de stabilité/échangeabilité ne sont pas satisfaites.
- Conserver les résultats nuls, négatifs, instables et les échecs de réplication.

## 7. Conclusion opérationnelle

Le cadre recommandé est pluraliste mais non éclectique : une méthode est retenue parce qu'elle correspond à une question et à un dessin d'étude précis. Pour le test H05, la priorité reste la comparaison prédictive prospective et équitable ; les approches bayésiennes, bootstrap et de sensibilité peuvent renforcer la quantification de l'incertitude, tandis que l'inférence causale reste distincte et conditionnelle à une identification appropriée.

Ce document est une spécification de méthode. Il ne démontre ni la validité empirique de Psychobusiness, ni une amélioration du PPM, ni l'originalité d'une nouvelle méthode statistique.
