# Vérification du dictionnaire ECB CES — C1152

**Référence documentaire :** ECB Consumer Expectations Survey — Microdata Guide 2026, version 9, 23 octobre 2026.  
**Date de vérification du projet :** 17 décembre 2026.

## Définition instrumentale

Le guide ECB décrit C1152 comme les anticipations probabilistes individuelles de variation des prix en général au cours des douze prochains mois. Le module est mensuel, comporte dix classes ordonnées et demande à chaque répondant de répartir 100 points entre ces classes.

Les dix classes sont, dans l'ordre sémantique :
1. hausse d'au moins 12 % ;
2. hausse d'au moins 8 % et inférieure à 12 % ;
3. hausse d'au moins 4 % et inférieure à 8 % ;
4. hausse d'au moins 2 % et inférieure à 4 % ;
5. hausse d'au moins 0 % et inférieure à 2 % ;
6. baisse de plus de 0 % et inférieure à 2 % ;
7. baisse d'au moins 2 % et inférieure à 4 % ;
8. baisse d'au moins 4 % et inférieure à 8 % ;
9. baisse d'au moins 8 % et inférieure à 12 % ;
10. baisse d'au moins 12 %.

Le domaine numérique valide de chaque réponse est [0,100]. La somme des dix valeurs doit totaliser 100 points, sous réserve d'une tolérance numérique explicitement documentée par le pipeline.

## Rupture instrumentale

Le guide précise que C1152 remplace C1150 à partir de la vague 31 (juillet 2022). C1150 et C1152 ne doivent donc pas être fusionnés directement ni traités comme s'ils avaient les mêmes classes. Le périmètre courant de l'ingestion C1152 commence à la vague 31.

## Règle de traitement des valeurs

Le guide identifie le domaine valide de C1152 comme 0 à 100. En l'absence d'un code spécial explicitement documenté pour ce module dans la documentation vérifiée, le pipeline :
- ne présume pas que les codes génériques observés dans d'autres variables CES s'appliquent à C1152 ;
- traite une cellule vide ou non numérique comme manquante/non numérique ;
- rejette toute valeur numérique inférieure à 0 ou supérieure à 100 ;
- ne transforme jamais une valeur manquante ou invalide en zéro.

Toute exception future doit être justifiée par le dictionnaire spécifique à la variable et ajoutée explicitement à la configuration, avec test correspondant.

## Conséquences pour WP IV

- Les dix colonnes doivent être ordonnées explicitement de 1 à 10, indépendamment de l'ordre alphabétique du CSV.
- Les poids mensuels ne sont pas interchangeables avec les poids trimestriels.
- La vague A0030 doit être traitée comme identifiant de vague et rapprochée d'un calendrier documenté.
- La date de la vague ou de collecte ne suffit pas à établir la date de disponibilité publique d'une variable pour une prévision historique.
- Les métriques distributionnelles ne démontrent pas à elles seules la validité psychométrique du construit ni un gain prédictif.
- Aucun résultat empirique n'est produit par cette note.

## Source officielle

European Central Bank, *ECB Consumer Expectations Survey — Microdata Guide 2026, version 9*, 23 October 2026, entrée C1152_1–10.

Page officielle des données et informations méthodologiques :  
https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html

Guide officiel (PDF) :  
https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf

Les microdonnées CES sont destinées à des usages scientifiques conformément aux conditions d'utilisation de l'ECB. Toute publication fondée sur ces données doit citer « ECB Consumer Expectations Survey », inclure l'acknowledgement prescrit et être transmise à l'équipe CES selon les modalités officielles.
