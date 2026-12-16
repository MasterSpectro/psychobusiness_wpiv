# Audit critique du protocole EHCVM Togo 2018/19 → 2021/22

**Date :** 16 décembre 2026  
**Statut :** audit documentaire et du code de contrat uniquement. Les microdonnées des deux éditions n'ont pas été téléchargées, inspectées ou analysées.

## 1. Décision actuelle

Les deux éditions sont des candidates pertinentes pour tester une question limitée : l'information prédictive incrémentale des perceptions de pauvreté/niveau de vie sur des mesures matérielles de bien-être. Elles ne fournissent pas, à elles seules, une mesure générale de psychologie économique ni une validation globale de Psychobusiness.

**Décision : admissibilité documentaire conditionnelle ; aucune analyse microdonnée autorisée ou réalisée.** Le protocole doit rester un brouillon tant que les points bloquants ci-dessous ne sont pas résolus.

## 2. Points méthodologiques correctement encadrés

- Le protocole distingue apprentissage intra-édition, transfert temporel global et transfert temporel hors grappes.
- La validation interne est groupée par grappe, plutôt que par ligne ménage aléatoire.
- Il prévoit d'exclure du noyau primaire le montant subjectif s20q06/s20aq06, dont les unités, prix et valeurs extrêmes ne sont pas encore harmonisés.
- « Ne sait pas » et « Non-concerné » sont conservés comme modalités non ordinales.
- Il interdit les inférences design-based sans strate officielle et documentation de variance.
- Il distingue les poids au niveau ménage et au niveau grappe pour EHCVM1 et ne diffuse pas les identifiants ménage.
- Il distingue la prédiction de la causalité et conserve les résultats négatifs.

## 3. Points bloquants avant le gel du protocole

### 3.1 Crosswalk des questionnaires à vérifier, pas seulement des codes

Le module ehcvm_subjective_harmonization.py applique des libellés canoniques aux mêmes codes numériques des deux éditions. Les dictionnaires officiels montrent déjà une différence de libellé sur le répondant : en 2018/19, s20q00 est décrit comme un code ID du répondant ; en 2021/22, s20q00 demande qui est le répondant choisi aléatoirement. La procédure de sélection du répondant peut donc différer et doit être auditée avant de comparer les réponses. Les tests synthétiques ne démontrent pas l'équivalence des formulations, consignes, filtres et modalités.

Action obligatoire : comparer question par question les questionnaires 2018/19 et 2021/22, y compris les instructions enquêteur, période de référence, unité répondante et modalités « ne sait pas » / « non concerné ». Si un seul item diffère matériellement, le retirer du noyau commun ou traiter les éditions séparément. Aucun score ordinal/composite ne doit être produit avant cet audit.

### 3.2 Unités d'observation et clés

Le contrat EHCVM1 utilise la clé (grappe, menage, vague) pour les fichiers subjectif et bien-être, alors que le contrat EHCVM2 utilise (grappe, menage). Ce n'est pas nécessairement une erreur, mais il faut justifier l'écart par les dictionnaires et le plan de collecte.

Action obligatoire : établir une matrice fichier × unité × clé × période × répondant ; vérifier les doublons, ménages revisités, changements de vague, remplacements, attrition et changements de répondant. Ne jamais apparier EHCVM1 et EHCVM2 sur le seul identifiant menage ni présumer que le même numéro désigne la même unité.

### 3.3 Plan de sondage et poids

EHCVM2 documente grappe et poids dans le fichier de pondérations ; la fiche mentionne 540 grappes, environ 6 100 ménages et 6 462 enregistrements dans le fichier de poids. Ces nombres décrivent des objets différents et doivent être réconciliés avec les rapports officiels avant analyse.

EHCVM1 distingue un poids ménage dans le fichier de bien-être et un poids grappe dans le fichier de pondérations. Le poids grappe ne doit jamais être diffusé aux ménages par simple jointure. La strate ménage officielle et les paramètres de variance restent à vérifier.

Action obligatoire : produire un tableau de provenance des poids (niveau, population cible, normalisation, non-réponse, calage, unité de jointure) et obtenir le plan de sondage officiel, les strates et la méthode de variance. Ne pas construire une strate à partir de région × milieu.

### 3.4 Estimand de réplication temporelle

Le protocole distingue à juste titre transfert temporel global et hors grappes. Mais une séparation par grappe ne suffit pas si la correspondance des grappes entre éditions est imparfaite, si les codes ont changé ou si les ménages/PSU ont été rééchantillonnés.

Action obligatoire : vérifier la table de correspondance des grappes entre éditions à partir des identifiants officiels et du plan d'échantillonnage. Définir explicitement le transfert à une nouvelle période, le transfert vers de nouvelles grappes, le transfert vers de nouveaux ménages et l'éventuel suivi longitudinal du même ménage. Ces estimands ne doivent pas être fusionnés.

### 3.5 Résultat matériel et comparabilité

pcexp et zref sont des candidats, mais leur définition, prix de référence, déflateurs, traitement de la saison et construction de l'agrégat doivent être comparés. Le logarithme de pcexp n'est admissible que si les valeurs non positives, unités, déflateurs et populations de référence sont documentés. Éviter le statut de pauvreté si ses déterminants mécaniques sont déjà dans les prédicteurs.

Action obligatoire : établir une note de comparabilité des agrégats de consommation et seuils avant la modélisation.

## 4. Limites du code actuel

- Le contrat de schéma teste des fixtures synthétiques, pas les microdonnées ni les questionnaires.
- Le module d'harmonisation valide les codes autorisés, mais ne vérifie pas lui-même l'équivalence sémantique inter-édition.
- La fonction EHCVM2 accepte poids ou hhweight ; si les deux champs existent simultanément, une nouvelle règle bloque désormais l'analyse lorsque leurs valeurs diffèrent (tolérance numérique stricte). Deux tests couvrent les cas identiques et contradictoires. Cette garde n'établit toutefois pas que les deux noms sont des alias légitimes : leur provenance doit toujours être vérifiée dans les dictionnaires.
- Le contrat EHCVM1 conserve des rôles distincts pour poids ménage et poids grappe, ce qui est une bonne protection, mais la signification et l'échelle de chacun doivent être confirmées.
- Les tests de validation groupée sont contractuels ; il faudra encore vérifier l'absence de fuite dans le pipeline complet, notamment normalisation, imputation, sélection et tuning.
- Le bootstrap par grappe pour la variabilité de performance ne remplace pas automatiquement la variance du plan de sondage.

## 5. Plan de travail avant analyse

1. Comparaison exhaustive des questionnaires et dictionnaires EHCVM1/2.
2. Matrice de provenance des fichiers, unités, clés, répondants, poids et périodes.
3. Vérification officielle des grappes communes et de leurs identifiants.
4. Confirmation du plan de sondage, des strates ménage et des méthodes de variance.
5. Comparabilité de pcexp, dtot, zref, déflateurs, saison et seuils.
6. Audit de non-réponse, valeurs spéciales, attrition et répondants.
7. Gel du crosswalk et du protocole avant accès aux performances.
8. Exécution sécurisée après autorisation ; aucun microfichier dans GitHub ou CI.
9. Rapport des résultats négatifs, de la calibration, des métriques pondérées et non pondérées et des limites.

## 6. Conclusion scientifique

EHCVM peut fournir un test externe particulièrement pertinent de la relation entre perceptions économiques subjectives et bien-être matériel. Mais la comparabilité des questionnaires, des agrégats, des unités, des grappes et des poids est une condition préalable, pas un détail technique. À ce stade, les travaux réalisés sont au niveau T0/T2 (protocole et contrats logiciels) ; aucune preuve prédictive T5 n'existe.

**Aucune validation de Psychobusiness n'est revendiquée.**


## 7. Vérification complémentaire des dictionnaires officiels

La comparaison des dictionnaires a apporté deux précisions :
- EHCVM2, fichier s20a_me_tgo2021 : 6 462 cas et variables grappe, menage, vague, s20q00 et s20aq01–s20aq06. s20q00 est décrit comme le répondant de la section choisi aléatoirement. Le fichier de pondérations comporte 6 462 cas, grappe, menage et poids ; le libellé de poids est « PS poids de sondage lissé pop_2022 ».
- EHCVM1, fichier s20_me_tgo2018 : 6 153 cas ; grappe, menage, vague et s20q00, décrit comme « CODE ID du répondant à cette section ». Le questionnaire EHCVM1 contient aussi des questions additionnelles s20q07–s20q11 qui ne figurent pas dans le noyau subjectif commun.

Conséquence : le noyau commun doit être limité aux questions dont la formulation et la procédure de sélection du répondant sont réellement comparables. Le fait que les variables portent les mêmes codes numériques ne suffit pas. L'identifiant vague doit être contrôlé dans les fichiers concernés ; le contrat de jointure doit être justifié au regard des unités et de la couverture des fichiers, pas déduit du nom des colonnes.

Sources de vérification :
- EHCVM2 dictionnaire section 20A : https://microdata.worldbank.org/catalog/6279/data-dictionary/F38
- EHCVM2 dictionnaire pondérations : https://microdata.worldbank.org/catalog/6279/data-dictionary/F55?file_name=ehcvm_ponderations_tgo2021
- EHCVM1 dictionnaire section 20 : https://catalog.ihsn.org/catalog/10304/data-dictionary/F49?file_name=s20_me_tgo2018
