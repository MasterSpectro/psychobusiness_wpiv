# Protocole de comparaison équitable — Psychobusiness et modèles de référence

Date : 17 décembre 2026  
Version : 0.1 — spécification préalable ; protocole non exécuté.

## Question centrale

Pour un résultat économique défini, les variables psychologiques et sociales apportent-elles une information supplémentaire aux conditions économiques, démographiques et institutionnelles observées ? La réponse peut être négative. Le protocole ne présume aucune supériorité de Psychobusiness.

## Trois questions distinctes

1. **Association transversale :** X est-il associé à Y conditionnellement aux covariables spécifiées ? Aucune temporalité ni causalité n'en découle.
2. **Contribution explicative incrémentale :** le bloc PBM améliore-t-il l'ajustement par rapport au benchmark, sur les mêmes observations ? Un meilleur ajustement ne démontre pas une prédiction hors échantillon.
3. **Prédiction prospective :** les variables mesurées avant un résultat ultérieur améliorent-elles la prédiction de ce résultat, hors échantillon et après validation temporelle/externe ?

## Architecture de comparaison

| Modèle | Contenu | Fonction |
|---|---|---|
| B0 | Référence naïve ou modèle nul adapté | Niveau minimal |
| B1 | Benchmark économique, démographique, géographique et institutionnel défendable | Référence principale |
| P1 | B1 + premier construit psychosocial préspécifié | Apport isolé |
| P2 | B1 + second construit psychosocial préspécifié | Apport distinct |
| P3 | B1 + blocs psychosociaux préspécifiés | Apport conjoint |
| S1… | Sensibilités définies avant résultats | Robustesse |

B1 ne doit pas être artificiellement faible. Ses variables doivent être justifiées par la question, la littérature et les données disponibles. Les analyses exploratoires sont étiquetées et leur multiplicité documentée.

## Contrat de comparabilité

Les modèles comparés doivent partager :
- population cible, unité d'analyse, outcome, codage et fenêtre temporelle ;
- mêmes observations pour comparer l'ajustement ;
- mêmes informations disponibles à la date de prédiction ;
- même politique de pondération et d'incertitude, justifiée par le plan d'échantillonnage ;
- même protocole de validation, mêmes partitions et graines lorsque pertinent.

Si l'ajout d'un bloc PBM réduit l'échantillon à cause des valeurs manquantes, comparer d'abord les modèles sur l'intersection des échantillons. Toute comparaison sur des échantillons différents doit être signalée comme non directement comparable.

Pour la prédiction, imputation, standardisation, sélection de variables et réglage doivent être confinés aux plis d'entraînement. Les unités répétées ou regroupées doivent rester ensemble lorsque nécessaire pour éviter les fuites. Le holdout final ne sert pas à choisir le modèle.

## Mesures et diagnostics

- **Ordinal/catégoriel :** log-vraisemblance, critères d'information sur échantillons identiques, probabilités prédites, effets marginaux ; pour prédiction, score logarithmique/Brier adapté et calibration. Vérifier notamment l'hypothèse des proportional odds.
- **Continu :** MAE, RMSE, calibration/résidus et unités interprétables ; R² hors échantillon défini explicitement.
- **Comptage/événement rare :** métriques adaptées au déséquilibre, calibration et comparaison à la prévalence/référence naïve ; ne pas utiliser l'accuracy seule.
- **Tous :** incertitude, tailles d'effet, stabilité, sensibilité au codage et aux données manquantes. Ne pas déclarer substantiel un faible gain ponctuel sans seuil défini préalablement.

## Application Togo Afrobarometer R10

Pour Q6 comme outcome ordinal, les analyses concernent l'anticipation subjective du répondant sur l'économie nationale au cours des 12 prochains mois. Q6 n'est pas une observation de la performance économique nationale effectivement réalisée dans 12 mois.

Pour H01–H04, les comparaisons transversales peuvent évaluer associations conditionnelles et contribution à l'ajustement. Elles ne valident pas H05, qui exige un outcome comportemental futur mesuré après les prédicteurs. Les items Q37 et Q47 restent distincts tant que la validité de toute échelle commune n'est pas établie. Le LPI doit être reproduit selon les règles officielles. PSU, strates, pondérations et variance doivent être authentifiés avant inférence tenant compte du plan complexe.

## Règles de conclusion

Un bloc PBM peut :
- être associé sans gain explicatif ;
- améliorer l'ajustement sans améliorer la prédiction externe ;
- améliorer la prédiction interne et échouer en validation externe ;
- améliorer de façon robuste la prédiction d'une cible et d'un horizon précis ;
- n'apporter aucune information ou dégrader le modèle.

« Prédictif » exige un outcome ultérieur, validation hors échantillon, calibration et benchmark crédible. « Causal » exige une stratégie d'identification distincte ; un gain prédictif ne démontre aucun mécanisme causal.

## Seuils préalables et rapport

Avant analyse, fixer la différence minimale substantiellement pertinente, la précision souhaitée, les méthodes d'incertitude, la multiplicité et les critères de stabilité/calibration. Si aucun seuil défendable n'existe, publier estimations et incertitude sans succès binaire.

Le rapport reproductible contient : estimand/population, provenance, flux d'échantillon, données manquantes, spécifications, diagnostics, comparaison sur échantillon commun, sensibilités, résultats négatifs, scripts/environnement/graines/empreintes, limites et niveau de preuve autorisé.

## Critère de passage

« Contribution incrémentale soutenue » exige un gain cohérent avec l'estimand, robuste aux sensibilités préspécifiées et estimé sur une base comparable. « Contribution prédictive » exige en plus une cible future, validation hors échantillon et idéalement réplication externe. Ces statuts restent séparés.
