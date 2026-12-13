# Finalisation éditoriale et audit scientifique — 13 décembre 2026

**Dépôt :** `Spectro-Etonam01/psychobusiness_wpiv`  
**Branche de rédaction :** `drafts/final-articles-2026-12-13`  
**Branche scientifique de référence :** `research/psychobusiness-multivariate-validation`  
**Règle opérationnelle :** aucun workflow GitHub Actions n'a été déclenché pour cette révision ; aucun résultat n'a été estimé à partir de données individuelles indisponibles dans l'environnement local.

## 1. Livrables éditoriaux

- `working_papers/WPIV_Working_Paper_v1.2_2026-12-13.md` : article complet en anglais, version révisée.
- `working_papers/Psychobusiness_Working_Paper_v1.2_2026-12-13.md` : article complet en français, version révisée.
- Les manuscrits de référence et les scripts analytiques de la branche scientifique n'ont pas été modifiés.

Ces versions sont des working papers complets, pas des versions finales de soumission. Les déclarer « prêts à publier » serait prématuré tant que les portes empiriques et de reproductibilité ci-dessous ne sont pas fermées.

## 2. WPIV — conclusions défendables

### Référence française

La spécification pondérée française demeure la référence confirmatoire : H1 M2, β = −0,2549, p = 0,154 ; H1 M3, β = −0,2548, p = 0,153 ; H2 M3, β = +0,0075, p = 0,802. L'analyse non pondérée sur le même échantillon donne β = −0,3483, SE cluster répondant = 0,1575, IC Wald 95 % [−0,6570 ; −0,0396], p = 0,0270. Cette sensibilité montre une dépendance au choix de pondération, pas une réplication indépendante. Les résultats ne soutiennent pas robustement H1 ou H2 dans la spécification française principale.

### Extension internationale et atténuation temporelle

Dans la cohorte stricte M3 de six pays, les régressions séparées donnent β(U_it) = −0,5399 pour les vagues 4–46 (N = 330 793 ; SE = 0,1266 ; p < 0,001) et −0,1866 pour les vagues 47–80 (N = 328 918 ; SE = 0,1382 ; p = 0,177). Le modèle groupé avec interaction estime une pente précoce de −0,5904 et une différence tardive-précoce de +0,5504 (SE = 0,1402 ; p = 0,000087), soit une pente tardive implicite de −0,0400.

Ces deux paramétrisations ne sont pas identiques : les régressions séparées réestiment tous les coefficients par période ; le modèle groupé ne fait varier que la pente de U_it, maintenant les autres pentes communes. Le résultat de l'interaction est donc conditionnel à cette restriction. La sensibilité aux coupures est déterminante : dans les six pays, la différence est significative aux coupures 40 et 46, mais pas à 55 et 65. Dans les onze pays, elle n'est significative à aucune des quatre coupures. Au point médian de la cohorte à six pays (vague 46), le différentiel reste positif après exclusion successive de chaque pays, mais le cas de l'Allemagne est limite (p = 0,0496). Conclusion permise : hétérogénéité temporelle exploratoire dans la cohorte à six pays autour des coupures 40/46 ; pas de date de rupture identifiée, pas de généralisation à onze pays, pas de causalité.

## 3. Psychobusiness — conclusions défendables

Les résultats soutiennent une architecture multidimensionnelle et relationnelle, pas une échelle réflexive unidimensionnelle. L'ACM Background présente une stabilité split-half élevée ; les ponts canoniques Background–Monthly sont modestes mais reproduits aux vagues 73, 76 et 81, dans les partitions hors échantillon et dans les analyses LOCO. La CFA ordinale de confiance institutionnelle n'est pas acceptée ; les items restent distincts. La validation SCE apporte un soutien conceptuel partiel au pont connaissances–dispersion, mais ne réplique ni les mesures CES exactes ni la CCA complète.

La sensibilité ridge disponible agrège les scores de validation interne de six pénalités sur trois partitions. Les pénalités sélectionnées varient entre partitions et l'artefact ne contient pas les scores de test pour chaque pénalité candidate : A2.1 demeure partiellement documentée. Le bootstrap de 999 réplications des moyennes SCE est ajouté au script mais non exécuté ; aucune erreur-type ou IC des moyennes n'est rapporté. Les 499 réplications déjà exécutées concernent les corrélations Spearman.

## 4. Portes empiriques encore ouvertes

| Analyse / contrôle | État au 13-12-2026 | Conséquence |
|---|---|---|
| A1.1 — régression internationale poolée exacte sans France | Script préparé, non exécuté | Ne pas remplacer par la méta-analyse pays ; estimation poolée requise |
| A1.2 — exclusion des valeurs C1120 exactement −100/+100 en France | Script préparé, non exécuté | Sensibilité endpoint à calculer |
| A1.3 — H1 non pondéré sur le même panel | Vérifiée | Déjà rapportée comme sensibilité de pondération |
| A2.1 — grille ridge CCA | Partielle | Scores de test pour chaque λ manquants |
| A2.2 — IC/SE des moyennes SCE | Code ajouté, non exécuté | Ne pas rapporter de précision de moyenne |
| Audit métadonnées CES | Préliminaire | Vérifier libellés, univers, modalités, versions, vagues et pays |
| ESS11 confiance | Non exécuté | Ne pas le présenter comme validation acquise |
| Reproductibilité publique | Incomplète | Dépôt privé ; archive publique versionnée nécessaire avant soumission |

## 5. État des workflows

Le dernier pipeline WPIV complet réussi demeure le run [48654085370](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48654085370). Le run ultérieur [48984282875](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48984282875), déclenché par un push antérieur sur les scripts, s'est terminé en échec avant l'exécution de toute étape et n'a produit aucun artefact analytique. Il ne remplace donc pas le dernier artefact complet réussi. Aucun workflow n'a été déclenché pour cette révision éditoriale.

## 6. Décision éditoriale

Les deux articles disposent désormais d'un texte complet, de résultats rapportés avec des limites explicites et d'une interprétation cohérente avec les preuves disponibles. Ils sont prêts pour une revue scientifique approfondie et pour la fermeture des analyses listées, mais **pas encore pour une soumission à une revue**.

La prochaine étape empirique prioritaire est d'exécuter A1.1, A1.2 et A2.2 dans un environnement ayant accès aux microdonnées officielles ; en parallèle, il faut finaliser l'audit de métadonnées et compléter la comparaison hors échantillon de la grille ridge. Ensuite seulement, geler les résultats, régénérer les tableaux/figures et préparer les versions DOCX/PDF conformes à une revue cible.
