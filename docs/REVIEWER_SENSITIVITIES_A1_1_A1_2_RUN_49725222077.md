# Psychobusiness — rapport des sensibilités empiriques A1.1 et A1.2

**Date de vérification :** 17 décembre 2026  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Branche :** `research/psychobusiness-multivariate-validation`  
**Exécution :** [GitHub Actions 49725222077](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49725222077)  
**Artefact :** `psychobusiness-pending-reviewer-sensitivities` (16968856810)

## 1. Exclusion de la France dans les cohortes internationales

Les estimations sont des régressions groupées pondérées WGT, avec effets fixes pays × vague et erreurs-types clusterisées par répondant. Elles excluent la France au niveau des données avant estimation.

| Cohorte d'origine | Pays effectivement inclus | Observations H1 | U_it en M2 | p | U_it en M3 | p | D_loo en M3 | p |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Six pays | BE, DE, ES, IT, NL | 571 085 | −0,4037 | 0,000105 | −0,3947 | 0,000155 | −0,00549 | 0,7112 |
| Onze pays | AT, BE, DE, EL, ES, FI, IE, IT, NL, PT | 592 784 | −0,2228 | 0,04346 | −0,2241 | 0,04953 | −0,00594 | 0,6668 |

Le signal négatif de U_it subsiste après exclusion de la France, mais sa taille et sa significativité varient selon la cohorte. D_loo n'est pas significatif dans les deux cohortes. La cohorte « six pays » devient une cohorte de cinq pays et celle de onze pays une cohorte de dix pays après exclusion.

## 2. Sensibilité aux valeurs extrêmes de C1120

La sensibilité retire les valeurs exactement égales à −100 ou +100 de la construction des régressions et des statistiques de groupe, sans supprimer les lignes du panel source.

| Modèle | N | β(U_it) | SE | p | β(D_loo) | SE | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Référence | 140 352 | −0,25491 | 0,17864 | 0,1536 | +0,00750 | 0,02988 | 0,8019 |
| Bornes exclues | 140 287 | −0,22579 | 0,17717 | 0,2025 | +0,01309 | 0,03633 | 0,7186 |

Le contrôle de reproduction retrouve exactement l'effectif et le coefficient H1 du modèle de référence. La sensibilité ne change pas la conclusion : H1 et H2 ne sont pas confirmées au seuil de 5 %.

## 3. Portée scientifique

Ces résultats ferment deux objections de robustesse, pas la démonstration générale de Psychobusiness. Ils renforcent la transparence sur la dépendance des résultats à la composition des cohortes et au traitement des valeurs extrêmes.

Ils ne prouvent ni une causalité, ni l'existence d'un construit psychologique général. Les coefficients internationaux restent exploratoires ; les erreurs-types clusterisées par répondant ne constituent pas une inférence complète fondée sur l'ensemble du plan d'enquête.

## 4. Portes encore ouvertes

1. A2.1 : compléter les comparaisons de performance hors échantillon sur toute la grille de pénalisation CCA.
2. A2.2 : exécuter et vérifier le bootstrap des scores SCE, notamment l'erreur-type et l'intervalle du score total exploratoire.
3. Examiner les diagnostics d'identification économique sur l'échantillon français M3 commun aux modèles M0–M3.
4. Conserver la distinction entre association prédictive, validité de mesure et identification causale.
5. Maintenir les manuscrits au statut de drafts empiriques jusqu'à la fermeture des contrôles et des conditions de diffusion des données CES.

**Confidentialité :** ce rapport ne contient que des statistiques agrégées. Aucun identifiant de répondant ni aucune microdonnée individuelle n'est reproduit.
