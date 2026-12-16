# Fiche d'admissibilité — Global Findex Togo 2024

**Statut :** candidat de réplication externe ciblée ; métadonnées et dictionnaire publics examinés ; microdonnées non téléchargées et non analysées.

## 1. Identification

- Producteur : Development Research Group, Finance and Private Sector Development Unit, Banque mondiale ; collecte réalisée par Gallup dans le cadre du Gallup World Poll.
- Étude : *The Global Findex Database 2025: Connectivity and Financial Inclusion in the Digital Economy* — Togo, 2024.
- Référence : `TGO_2024_FINDEX_v02_M`.
- DOI : https://doi.org/10.48529/qqrt-tv52
- Fichier public documenté : `Findex_Microdata_2025_updateTogo`, 1 000 observations, 199 variables.
- Population cible générale : adultes de 15 ans et plus ; couverture nationale, avec exclusions de certaines PSU de petite taille.

## 2. Pertinence scientifique pour Psychobusiness

Cette enquête permet d'étudier un sous-domaine distinct de l'EHCVM et d'Afrobarometer : **préoccupations financières, résilience subjective face à un choc de revenu et comportements d'épargne/emprunt**.

Mesures subjectives pertinentes :
- `fin24a` — difficulté à réunir dans les 30 jours un montant égal à 1/20 du RNB par habitant local ;
- `fin24b` — durée pendant laquelle le ménage pourrait couvrir ses dépenses après la perte de sa principale source de revenu ;
- `fin45` — principale préoccupation financière : vieillesse, activité économique, frais médicaux, dépenses courantes, frais scolaires, autre, ne sait pas, refus.

Comportements et caractéristiques :
- `saved` — indicateur dérivé d'épargne, 1 000 observations valides ;
- `borrowed` — indicateur dérivé d'emprunt, 1 000 observations valides ;
- `account`, `account_mob`, `dig_account` — accès aux comptes ;
- `female`, `age`, `educ`, `inc_q`, `emp_in`, `urbanicity` — caractéristiques socio-économiques documentées ;
- `wgt` — poids final documenté.

Le questionnaire et les variables ne constituent pas une échelle générale de personnalité ou de psychologie. `fin45` est une préoccupation principale unique ; `fin24a` et `fin24b` sont des évaluations subjectives de résilience. Ils peuvent être étudiés comme mesures perceptives, sans leur attribuer le statut de traits latents validés.

## 3. Éléments du plan d'échantillonnage confirmés

Les métadonnées World Bank décrivent, pour les enquêtes face-à-face en pays à revenu faible ou intermédiaire :
- plan par aires, identification des unités primaires (PSU), stratification selon la taille de population, la géographie ou les deux, et sélection en grappes à un ou plusieurs degrés ;
- sélection des PSU par probabilité proportionnelle à la taille lorsque les données de population sont disponibles, sinon par tirage aléatoire simple ;
- parcours aléatoire des ménages et sélection aléatoire d'un adulte éligible de 15 ans ou plus dans le ménage ;
- jusqu'à trois tentatives de contact ;
- pondération finale composée d'un poids de base corrigeant les probabilités inégales de sélection selon la taille du ménage et d'un poids de post-stratification corrigeant l'échantillonnage et la non-réponse, à partir des marges de population (âge, sexe et, si disponibles, éducation/statut socio-économique).

Détails spécifiques au Togo publiés dans le tableau méthodologique du rapport 2025 :
- collecte du 21 septembre au 15 octobre 2024 ;
- 1 000 entretiens, en face-à-face, langues Ewe et français ;
- effet de plan publié : 2,10 ;
- marge d'erreur publiée : 4,5 points ;
- exclusion des PSU de moins de 100 habitants, représentant environ 7 % de la population.

Le dictionnaire documente le poids final `wgt` (1 000 valeurs, plage observée 0,2455–4,1738).

## 4. Limites du fichier de diffusion

Le dictionnaire public du fichier de 199 variables ne liste aucun champ d'identification PSU/EA ni aucun champ de strate. Il liste un identifiant Gallup `wpid_random`, mais celui-ci est un identifiant de répondant et ne doit jamais être assimilé à une PSU. Les variables `REGION` ou `URBRUR` ne figurent pas dans la liste du fichier ; seule une variable `urbanicity` (rural/urbain) est documentée.

Conséquences :
- les pondérations nationales permettent des estimations pondérées selon la documentation, mais elles ne suffisent pas à reconstruire les PSU et strates ;
- aucun split groupé par PSU n'est possible avec les variables publiques documentées ;
- aucun écart-type, intervalle de confiance ou test design-based personnalisé ne doit être calculé sans les identifiants PSU/strates et la méthode de variance ;
- l'effet de plan 2,10 et la marge d'erreur 4,5 points sont des résumés nationaux publiés ; ils ne remplacent pas les informations du plan pour chaque modèle ou sous-groupe ;
- l'exclusion des PSU de moins de 100 habitants (environ 7 % de la population) limite la couverture et doit être rappelée dans toute conclusion.

## 5. Dictionnaire de réponses et qualité des mesures

- `fin24a` : 941 réponses valides, 59 valeurs invalides/manquantes ; modalités : très difficile, assez difficile, pas difficile du tout, ne sait pas, refus. Ne pas coder « ne sait pas » ou « refus » comme des rangs.
- `fin24b` : 1 000 réponses valides ; durée de couverture des dépenses : moins de deux semaines, environ un mois, environ deux mois, plus de deux mois, ne sait pas, refus.
- `fin45` : 1 000 réponses valides ; une seule préoccupation financière principale, catégories vieillesse, activité, santé, dépenses courantes, scolarité, autre, ne sait pas, refus.
- `saved` et `borrowed` sont des indicateurs dérivés à 1 000 observations ; la modalité 0 regroupe « non / ne sait pas / refus » selon le dictionnaire. Ils ne permettent donc pas de séparer directement le refus du non.
- Les variables brutes `fin18` et certaines variables de modules sont soumises à des filtres ; leurs valeurs manquantes ne doivent pas être assimilées automatiquement à « non ».

Les effectifs et pourcentages affichés par le dictionnaire sont des nombres de cas du fichier, pas des estimations représentatives de la population.

Les codes des covariables documentées sont : female (1 femme, 2 homme), emp_in (1 dans la population active, 2 hors population active), urbanicity (1 rural, 2 urbain), inc_q (quintiles 1–5). Ces variables ne sont donc pas toutes codées 0/1. Les indicateurs account_fin et dig_account sont codés 0/1, avec 0 regroupant No/DK/Ref dans le dictionnaire.

## 6. Protocole empirique candidat

Question : les préoccupations financières (`fin45`) et la résilience subjective (`fin24a`, `fin24b`) apportent-elles une information prédictive supplémentaire sur les comportements d'épargne et d'emprunt, au-delà des caractéristiques socio-économiques ?

Modèles candidats :
1. M0 : référence naïve ;
2. M1 : âge, sexe, éducation, quintile de revenu, emploi, urbanicity ;
3. M2 : M1 + préoccupation financière et résilience subjective ;
4. M3 : sensibilité parcimonieuse avec régularisation.

Outcomes possibles :
- `saved` (indicateur dérivé d'épargne) ;
- `borrowed` (indicateur dérivé d'emprunt) ;
- `account` ou `dig_account` (accès financier).

Métriques : Brier score, log-loss, calibration, AUC secondaire. Le poids `wgt` doit être appliqué conformément à l'estimand ; les métriques pondérées et non pondérées seront distinguées.

Ce protocole reste exploratoire tant que les identifiants PSU/strates et les détails de variance ne sont pas fournis. L'absence de PSU interdit une validation groupée ; un split aléatoire individuel ne sera pas présenté comme une validation indépendante de grappes. Aucune interprétation causale n'est autorisée.

## 7. Accès et gouvernance

Le catalogue World Bank propose un accès aux microdonnées et exige une citation complète du jeu téléchargé. Aucun microfichier n'a été téléchargé, aucun accord n'a été accepté au nom de l'utilisateur, et aucune donnée n'est versée dans GitHub. Après accès autorisé, seuls les résultats agrégés non identifiants pourront être versionnés.

## 8. Sources

- Catalogue officiel : https://microdata.worldbank.org/catalog/7986
- Dictionnaire des variables : https://microdata.worldbank.org/catalog/7986/data-dictionary/F1?file_name=Findex_Microdata_2025_updateTogo
- Variable `wgt` : https://microdata.worldbank.org/catalog/7986/variable/F1/V7?name=wgt
- Variable `fin24a` : https://microdata.worldbank.org/catalog/7986/variable/F1/V83?name=fin24a
- Variable `fin24b` : https://microdata.worldbank.org/catalog/7986/variable/F1/V84?name=fin24b
- Variable `fin45` : https://microdata.worldbank.org/catalog/7986/variable/F1/V130?name=fin45
- Rapport méthodologique, tableau A.1 : https://thedocs.worldbank.org/en/doc/be6615202d1f08a25855c8ac2d615122-0050012025/related/Survey-methodology.pdf#page=25

**Date de consultation :** 16 décembre 2026.

## 9. Décision d'admissibilité

**Admissible comme candidat de validation externe exploratoire** pour la relation entre préoccupations financières, résilience subjective et comportements d'inclusion financière. Le poids final `wgt`, l'effet de plan et la marge d'erreur sont documentés. Cependant, le fichier public ne fournit pas les identifiants PSU/strates ; les analyses pondérées peuvent être exploratoires, mais la validation groupée et l'inférence design-based restent bloquées. Aucun résultat empirique n'a été calculé à partir des microdonnées.
