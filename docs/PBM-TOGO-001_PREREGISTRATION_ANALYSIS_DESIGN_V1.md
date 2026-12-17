# PBM-TOGO-001 — Spécification pré-analytique et règles de décision

**Version :** 1.0  
**Date :** 17 décembre 2026  
**Statut :** spécification méthodologique complémentaire ; microdonnées non acquises, aucune estimation réalisée.  
**Dépendance :** protocole PBM-TOGO-001 et audits documentaires EHCVM Togo 2021/22.

## 1. Objet et portée

Cette note transforme le protocole PBM-TOGO-001 en règles d'analyse auditables. L'étude est une prédiction transversale hors échantillon de différences de bien-être observées, et non une prévision temporelle de résultats futurs. Elle ne permet pas, à elle seule, d'identifier un effet causal des perceptions.

La question primaire est : l'ajout d'informations subjectives préspécifiées améliore-t-il la prédiction de la mesure de bien-être EHCVM par rapport à un modèle contenant uniquement des caractéristiques démographiques, contextuelles et économiques admissibles ?

L'étude ne teste ni toute la psychologie ni une loi universelle. Elle teste un cas précis, dans une population, une enquête, une cible et un protocole définis.

## 2. Unité, population et cible

- **Unité analytique cible :** ménage EHCVM 2021/22, sous réserve que le fichier subjectif, le fichier welfare et le fichier de pondérations puissent être reliés sans ambiguïté.
- **Répondant subjectif :** la personne sélectionnée pour le module (s20q00) ; ne pas la confondre avec le chef de ménage ni lui attribuer les caractéristiques de ce dernier sans correspondance individuelle vérifiée.
- **Cible candidate :** pcexp dans ehcvm_welfare_tgo2021.
- **Gel de la cible :** interdit avant vérification de sa formule, unité, échelle d'équivalence, base de prix et ordre des déflateurs dans la documentation technique de l'édition. Les agrégats de consommation ou déflateurs utilisés pour construire la cible sont des variables d'audit et non des prédicteurs admissibles.
- **Population d'inférence :** ménages couverts par le plan de l'édition et représentés par le poids ménage officiellement validé. Si le plan complet (strates, PSU, méthode de variance) reste incomplet, toute conclusion d'incertitude est qualifiée de partielle et aucune précision design-based n'est revendiquée.

Les vagues saisonnières sont des sous-échantillons distincts, pas des mesures répétées des mêmes ménages. La présente étude ne les traite donc pas comme un panel.

## 3. Estimands à rapporter séparément

### E1 — Association conditionnelle

Décrire les associations entre chaque item subjectif admissible et la cible, conditionnellement aux contrôles préspécifiés. Rapporter les contrastes/coefficients, intervalles, forme fonctionnelle, catégories de référence et stabilité. L'interprétation reste associative en raison de la mesure simultanée, de la causalité inverse possible et des facteurs non observés.

### E2 — Contribution prédictive incrémentale

Pour chaque modèle augmenté, calculer sur les mêmes ménages tenus à l'écart :
- différence appariée de MAE pondérée par rapport à B1 (critère primaire) ;
- différence appariée de RMSE pondérée (critère secondaire) ;
- calibration et erreurs par domaines seulement si les effectifs effectifs sont suffisants ;
- gain relatif de MAE : (MAE_B1 - MAE_augmente) / MAE_B1.

Une valeur positive indique une amélioration du score, pas un mécanisme causal.

### E3 — Validité de mesure et interprétation

Examiner séparément la signification, l'échelle, les modalités et la structure des items. Aucun facteur latent ni score global n'est présumé. Une interprétation psychologique exige une théorie du mécanisme, une validité de contenu et des tests discriminants propres ; elle ne découle pas d'un gain de MAE.

## 4. Construction des blocs de variables

| Bloc | Contenu admissible | Exclusions et précautions |
|---|---|---|
| B0 | Composition du ménage, âge/genre/éducation du chef, région, milieu, zone agroécologique, vague/mois si documentés | Modalités et périodes de référence à vérifier ; identifiants exclus |
| B1 | B0 + emploi, revenus admissibles, actifs/logement, chocs et conditions économiques documentés | Exclure toutes les composantes directes ou quasi-directes de construction de pcexp, notamment dali, dnal, dtot, zref et les déflateurs |
| P1 | B1 + s20aq01 et s20aq02 | Codes, non-réponses et direction des échelles à vérifier dans le questionnaire/codebook |
| P2 | P1 + s20aq03, s20aq04, s20aq05 | Comparaison sociale et rang subjectif conservés comme dimensions distinctes |
| P2-S | P2 + s20aq06 dans une analyse séparée | Montant minimum mensuel : unité, période, devise, valeurs extrêmes et comparabilité à vérifier ; ne pas l'intégrer au noyau P2 avant audit |
| P3 | Interactions et non-linéarités annoncées avant analyse | Exploration secondaire ; réglage imbriqué dans les plis d'entraînement uniquement |

P2-S est une extension de sensibilité, pas le modèle subjectif principal. Les modalités « ne sait pas », refus et non-applicables ne sont jamais converties en rangs numériques. Les items ordinaux ne sont pas traités comme continus sans justification et analyse de sensibilité.

## 5. Algorithmes et équité de comparaison

1. Tous les blocs sont évalués sur les mêmes lignes, mêmes plis, même cible et mêmes poids d'évaluation.
2. Le modèle de référence principal est une régression régularisée de type Ridge, avec codage catégoriel, standardisation et traitement des valeurs manquantes ajustés exclusivement sur le pli d'entraînement.
3. Un modèle linéaire non régularisé ou une régression adaptée aux modalités ordinales peut être rapporté en analyse explicative, sous réserve des conditions de validité.
4. Une famille non linéaire (par exemple gradient boosting) est secondaire et ne peut devenir le résultat principal après inspection des scores. Ses hyperparamètres sont choisis par validation imbriquée.
5. Le même algorithme et la même procédure de réglage s'appliquent à B1, P1, P2 et P2-S. Le budget de recherche d'hyperparamètres est identique.
6. Les transformations, imputations, encodages, sélections et réglages sont appris dans les données d'entraînement seulement. Aucun calcul global préalable aux plis n'est autorisé.

L'ajustement pondéré et non pondéré doit être distingué de l'évaluation pondérée. L'analyse principale utilise le poids ménage validé pour les métriques de population ; l'utilisation de ce poids comme poids de perte dans l'ajustement est comparée à un ajustement non pondéré en sensibilité, car ces deux choix ne sont pas interchangeables. Aucune pondération d'individu ou de grappe n'est substituée au poids ménage sans documentation.

## 6. Validation hors échantillon et incertitude

- **Partition principale :** validation croisée groupée par PSU (grappe), afin qu'une grappe ne soit jamais présente simultanément dans entraînement et test.
- **Nombre de plis :** cinq plis groupés si le nombre de PSU admissibles, la distribution des domaines et les tailles effectives le permettent ; sinon, réduire le nombre de plis et documenter la règle avant de calculer les scores.
- **Équilibrage :** rechercher un équilibre des plis selon région, milieu et vague sans fragmenter les PSU. Les variables utilisées pour l'équilibrage ne doivent pas être des résultats ou des informations indisponibles.
- **Répétitions :** graines fixées et publiées ; les répétitions ne sont pas des observations indépendantes.
- **Réglage :** validation imbriquée groupée par PSU ; aucune sélection sur le pli externe.
- **Incertitude des écarts de score :** bootstrap apparié par PSU sur les prédictions hors pli, avec le même rééchantillonnage pour B1 et les modèles augmentés. Si les strates officielles restent inconnues, ce bootstrap est qualifié de bootstrap par grappes, non d'estimateur complet de variance du plan.
- **Limite :** l'absence d'identifiant de strate et de documentation de variance interdit de présenter les intervalles comme pleinement design-based. La validation groupée teste la généralisation à des grappes tenues à l'écart ; elle ne remplace pas la documentation du plan.

Aucun partage aléatoire ligne par ligne n'est accepté comme validation principale, car il pourrait placer des ménages d'une même grappe dans les deux ensembles.

## 7. Cible, transformations et métriques

La définition technique de pcexp doit être auditée avant de choisir une transformation. La règle est :
1. rapporter l'unité et l'échelle exactes de la cible ;
2. utiliser la cible originale comme échelle de référence si son interprétation et sa distribution le permettent ;
3. envisager log(pcexp) uniquement si toutes les valeurs analytiques sont strictement positives et si la transformation est justifiée avant l'examen comparatif des résultats ;
4. si le logarithme est utilisé, rapporter aussi des prédictions retransférées sur l'échelle originale avec une méthode de correction documentée ; ne pas comparer une MAE logarithmique à une MAE sur l'échelle originale ;
5. documenter les observations exclues, winsorisées ou transformées ; aucune exclusion motivée par le fait qu'elle améliore le score n'est permise.

Le critère primaire est la différence appariée de MAE pondérée. RMSE, calibration, erreurs par domaine et échelle alternative sont secondaires. Les résultats doivent toujours inclure les scores absolus de B1 et des modèles augmentés, les effectifs bruts et effectifs pondérés/effectifs de Kish.

## 8. Importance pratique et décision

Aucun seuil numérique arbitraire de « gain suffisant » n'est fixé dans cette note. Avant l'analyse, un seuil minimal d'intérêt pratique (SESOI) devra être justifié par l'usage visé de la prédiction et le coût relatif des erreurs. Si aucun usage décisionnel ni coût d'erreur ne peut être spécifié, les gains seront rapportés comme grandeurs continues avec leurs intervalles, sans verdict binaire de pertinence pratique.

Les conclusions possibles sont :
- contribution prédictive incrémentale robuste ;
- contribution faible ou instable ;
- absence d'amélioration détectable dans le protocole ;
- résultat indéterminé en raison de la puissance, de la qualité des données ou de l'incertitude.

Une absence de gain ne réfute que l'hypothèse précise et les mesures testées, pas toute la discipline Psychobusiness.

## 9. Analyses de sensibilité obligatoires

1. Ajustement pondéré vs non pondéré, sans changer l'échantillon d'évaluation.
2. Cible originale vs logarithme, uniquement si le logarithme est admissible.
3. Exclusion séparée de chaque item subjectif pour identifier la source d'un éventuel gain.
4. P2 vs P2-S afin d'isoler l'effet du montant minimum subjectif.
5. Algorithme linéaire régularisé vs famille non linéaire secondaire.
6. Résultats par vague saisonnière et par domaines géographiques, si les tailles effectives le permettent.
7. Sensibilité aux modalités manquantes/refus et aux choix d'imputation.
8. Sensibilité à la définition de B1 et à l'exclusion de tout prédicteur présentant un recouvrement mécanique avec la cible.

Les sensibilités ne remplacent pas le modèle primaire et ne doivent pas être utilisées pour sélectionner après coup le résultat le plus favorable.

## 10. Portes d'arrêt avant analyse

L'analyse confirmatoire est bloquée tant que les éléments suivants ne sont pas résolus :
- accès autorisé aux fichiers et empreintes SHA-256 archivées hors dépôt ;
- correspondance exacte et cardinalités des jointures entre fichiers subjectif, welfare, ménage et pondérations ;
- définition, unité et formule technique de pcexp vérifiées ;
- poids ménage exact et rôle de poids vs hhweight établis ;
- PSU confirmé et variable de strate officielle recherchée dans les documents techniques ;
- codebook et questionnaire utilisés pour valider les modalités des items ;
- inventaire des périodes de référence et disponibilité de chaque prédicteur ;
- liste B1 gelée et audit de fuite mécanique effectué ;
- partition groupée, métriques, transformation cible et règles d'imputation préspécifiées ;
- seuil d'intérêt pratique justifié ou renoncement explicite au verdict binaire.

En cas d'échec d'une porte, le résultat est « analyse non autorisée / indéterminée », jamais une substitution silencieuse par une variable ou un code supposé.

## 11. Traçabilité et livrables attendus

Le dossier de réplication devra contenir : version/catalogue des fichiers, date d'acquisition, conditions d'accès, empreintes, dictionnaires, codebook, manifeste de jointure, rapport qualité agrégé, matrice des variables avec statut de disponibilité, graine et définition des plis, configuration des modèles, prédictions hors pli agrégées, scores, intervalles, sensibilités et journal des écarts au protocole.

Aucune microdonnée, clé de ménage, coordonnée ou sortie individuelle ne doit être publiée dans GitHub. Les résultats publics sont agrégés et soumis aux règles de confidentialité du dépositaire.

## 12. Statut

**Statut : PREANALYSIS_SPECIFIED — MICRODATA_AND_DESIGN_VALIDATION_PENDING.**

Cette note précise comment tester PBM-TOGO-001 ; elle ne constitue pas un résultat empirique, une validation du PPM, ni une preuve de la discipline Psychobusiness. La progression scientifique dépend maintenant de la résolution des portes d'accès, de construction de la cible, de pondération et de plan de sondage.
