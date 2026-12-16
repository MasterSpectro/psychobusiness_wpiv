# Cartographie des construits — Afrobarometer Togo Round 10

**Date de revue documentaire :** 16 décembre 2026  
**Source principale :** questionnaire français Togo R10 révisé le 13 novembre 2024 et codebook Togo R10 préparé en juillet 2025.  
**Statut :** cartographie documentaire des items ; pas d'analyse de microdonnées, pas de validation psychométrique.

## 1. Conclusion centrale

Le questionnaire Togo R10 contient bien une mesure prospective des attentes économiques : **Q6 demande au répondant d'anticiper l'évolution de la situation économique du pays dans les 12 mois à venir**. C'est un item ordinal à cinq modalités substantielles, avec « ne sait pas » et refus.

Cette découverte rend le pilote Afrobarometer plus pertinent pour étudier la formation des anticipations subjectives que ne le laissait penser une simple lecture générale du questionnaire. Elle ne transforme toutefois pas la vague en panel et ne fournit pas une mesure de l'exactitude individuelle des prévisions : aucun suivi du même répondant 12 mois plus tard n'est documenté dans cette source.

**Distinction à préserver :**
- Q6 = attente subjective sur l'économie nationale à horizon 12 mois ;
- Q4A = évaluation de l'économie nationale actuelle ;
- Q5A = évaluation rétrospective de l'évolution économique nationale sur 12 mois ;
- Q4B/Q5B = niveau et évolution des conditions de vie personnelles ;
- aucun de ces items ne constitue directement une mesure des revenus futurs personnels.

## 2. Matrice des variables candidates

| Domaine | Variable(s) | Mesure observée | Usage exploratoire possible | Limite |
|---|---|---|---|---|
| Orientation générale | Q3 | Pays dans la mauvaise ou la bonne direction | Perception générale du contexte national | Item politique global, pas mesure économique pure |
| Évaluation économique actuelle | Q4A | Situation économique actuelle du pays, échelle ordinale 1–5 | Perception économique actuelle | Perception, pas mesure objective du PIB ou du revenu |
| Bien-être personnel actuel | Q4B | Conditions de vie personnelles actuelles, 1–5 | Contraste macro/ménage | Auto-évaluation transversale |
| Perception économique rétrospective | Q5A | Situation économique nationale comparée à 12 mois auparavant, 1–5 | Mémoire/perception de changement | Biais de rappel possible ; pas série objective |
| Évolution du bien-être personnel | Q5B | Conditions de vie personnelles comparées à 12 mois auparavant, 1–5 | Perception de trajectoire personnelle | Rétrospectif, pas panel |
| **Attentes économiques prospectives** | **Q6** | **Économie du pays dans les 12 mois à venir, 1–5** | **Variable dépendante ordinale ou indicateur d'anticipation subjective** | **Attente nationale, pas attente de revenu personnel ; aucune réalisation future individuelle** |
| Privations vécues | Q7A–Q7E | Fréquence du manque de nourriture, eau, soins, combustible et revenus en espèces sur les 12 derniers mois | Indicateurs de contraintes matérielles ; comparaison avec Q6 | Indicateurs rétrospectifs et ordinaux ; attention aux non-réponses |
| Recherche de soutien | Q8A–Q8C | Demande d'aide à la famille, aux amis/voisins, à une organisation religieuse/communautaire | Comportements d'adaptation et de recours au réseau | Ne mesure pas l'ensemble des comportements financiers |
| Confiance institutionnelle | Q37A–Q37M | Confiance envers plusieurs institutions, échelle 0–3 | Antécédents possibles des perceptions et attentes | Confiance institutionnelle spécifique, pas confiance générale ni personnalité |
| Corruption perçue | Q38A–Q38K | Perception de la corruption selon catégories d'acteurs | Contexte institutionnel perçu | Perception, pas mesure administrative de corruption |

## 3. Q6 : définition et distribution publiée

**Libellé du questionnaire :** « Considérant l’avenir, prévoyez-vous que les conditions économiques de ce pays dans une période de 12 mois seront meilleures ou pires ? »

| Code | Modalité | Effectif publié |
|---:|---|---:|
| 1 | Bien pires | 83 |
| 2 | Pires | 269 |
| 3 | Identiques | 183 |
| 4 | Meilleures | 479 |
| 5 | Bien meilleures | 68 |
| 8 | Refuse de répondre | 1 |
| 9 | Ne sait pas | 117 |
| -1 | Valeur manquante | 0 |
|  | **Total** | **1 200** |

Les modalités 1–5 totalisent 1 082 réponses substantielles, soit 90,17 % de l'échantillon. Les 117 « ne sait pas » représentent 9,75 % ; le refus représente 0,08 %. Ces proportions sont des statistiques descriptives du codebook, pas des estimations recalculées à partir des microdonnées et pas des estimations tenant compte ici du plan complexe.

**Codage analytique recommandé :**
- conserver la variable originale ordinale 1–5 ;
- conserver « ne sait pas », refus et manquant comme catégories de non-réponse distinctes dans l'audit ;
- ne pas convertir automatiquement 1–5 en score cardinal à intervalles égaux ;
- si une dichotomisation pessimiste/neutre/optimiste est utilisée, la préspécifier et publier une analyse de sensibilité ;
- ne pas interpréter « ne sait pas » comme une valeur moyenne ou comme un niveau d'incertitude probabiliste.

## 4. Construit de mesure : ce qui est et n'est pas observé

### Mesures directement observées

1. **Attente directionnelle nationale :** Q6 distingue une amélioration, une stabilité ou une dégradation attendue, avec deux degrés de force dans chaque direction.
2. **Évaluation contemporaine :** Q4A donne le jugement actuel sur l'économie nationale.
3. **Évaluation rétrospective :** Q5A donne le jugement de changement sur les 12 mois précédents.
4. **Conditions de vie et privations :** Q4B, Q5B et Q7A–E documentent des dimensions personnelles/matérielles.
5. **Confiance institutionnelle :** Q37A–M mesure la confiance envers des institutions nommées.

### Mesures absentes ou non établies par ces items

- distribution probabiliste subjective (par exemple, chances en pourcentage) ;
- intervalle de confiance personnel, degré de certitude ou intensité probabiliste de Q6 ;
- attente de revenu, d'emploi ou de consommation future propre au répondant ;
- préférence pour le risque ou mesure expérimentale d'aversion au risque ;
- personnalité, traits psychométriques ou mécanismes cognitifs cliniques ;
- comportement financier observé de façon exhaustive ;
- réalisation de l'attente Q6 chez le même répondant 12 mois plus tard.

**Conséquence :** Q6 peut être nommé « attente subjective directionnelle sur l'économie nationale ». Il ne doit pas être renommé « incertitude économique individuelle », « confiance financière personnelle » ou « prévision exacte » sans mesures supplémentaires.

## 5. Hypothèses exploratoires falsifiables

Les hypothèses suivantes peuvent être préspécifiées pour une analyse transversale, à condition d'auditer les microdonnées et le plan :

- **E1 — Cohérence perceptive :** Q6 est associé à Q4A et Q5A ; l'association peut être non linéaire et doit être estimée sans imposer l'égalité des intervalles ordinaux.
- **E2 — Expérience matérielle :** Q6 est associé aux privations Q7A–E et aux conditions de vie Q4B/Q5B, après ajustement descriptif de covariables préspécifiées.
- **E3 — Hétérogénéité institutionnelle :** l'association entre perceptions économiques et Q6 varie selon les niveaux de confiance institutionnelle Q37 ; interaction à tester, pas à présumer.
- **E4 — Non-réponse informative :** les 117 réponses « ne sait pas » à Q6 peuvent différer systématiquement des réponses substantielles ; analyser ce mécanisme séparément plutôt que supprimer silencieusement ces observations.

Ces hypothèses testent des relations de mesure et d'association. La coupe transversale ne permet pas d'établir l'ordre causal entre perceptions, confiance et anticipations.

## 6. Plan d'analyse admissible

1. Audit des valeurs brutes, labels, codes spéciaux, doublons et cohérence questionnaire/codebook.
2. Description des distributions pondérées et non pondérées, avec la bonne variable de pondération selon l'objectif.
3. Analyse ordinale de Q6 (modèle ordinal ou tableaux de contingence) ; comparer à une spécification multinomiale en sensibilité.
4. Étudier les associations de Q6 avec Q4A, Q5A, Q4B, Q5B, Q7A–E et Q37, sans sélectionner les variables sur la base des résultats.
5. Examiner la non-réponse « ne sait pas » et les différences selon les covariables observées.
6. Tenir compte des strates et PSU seulement si les identifiants officiels, poids et méthode de variance sont authentifiés.
7. Présenter les résultats comme exploratoires transversaux ; séparer les analyses pondérées de celles qui ne peuvent pas tenir compte du plan.

**Interdit à ce stade :** utiliser Q6 comme cible observée 12 mois plus tard ; appeler un modèle Q6 une validation de prévision économique ; présenter les associations comme causales ; fabriquer PSU ou strates à partir des noms de localités.

## 7. Échantillonnage : précision des métadonnées

Le questionnaire contient sur sa page de couverture des champs de collecte relatifs aux coordonnées GPS, à l'UPE/ZD, à la région, à la préfecture, au canton, au village et au numéro de ZD. Le codebook confirme que le plan est stratifié par région et milieu urbain-rural, avec tirage de PSU depuis les strates et huit ménages par PSU.

Cependant, la présence d'un champ dans le questionnaire de terrain ne prouve pas que l'identifiant correspondant figure dans le fichier public de microdonnées, ni qu'il est autorisé à l'analyse. Le codebook publié examiné ne fournit pas de variable répondant clairement identifiée comme code PSU/EA ou code de strate. Il faut donc vérifier le fichier officiel ou obtenir confirmation écrite d'Afrobarometer sur :
- le nom et la définition du champ PSU/UPE/ZD conservé dans le fichier ;
- le champ de strate réellement utilisable ;
- les poids disponibles et leur documentation ;
- la méthode de variance ou les poids de réplication, le cas échéant ;
- les règles de confidentialité applicables aux identifiants géographiques et GPS.

Aucun identifiant ne doit être reconstruit à partir de `RESPNo`, de la localité, du village ou des coordonnées approximatives.

## 8. Sources officielles

1. Questionnaire français Togo Round 10, révisé le 13 novembre 2024 : https://www.afrobarometer.org/survey-resource/togo-round-10-questionnaire-2025/
   - Q3–Q8 : pages imprimées 5–6 (PDF pages 5–6).
   - champs UPE/ZD, région, préfecture, canton, village, numéro ZD et GPS : page de couverture.
2. Codebook Togo Round 10, préparé en juillet 2025 : https://www.afrobarometer.org/survey-resource/togo-round-10-codebook-2024/
   - plan d'échantillonnage et poids : page 1–2 ;
   - variables Q3–Q8 et distribution Q6 : pages 30–33 ;
   - variables Q37 et confiance institutionnelle : pages 51–55.
3. Guide d'échantillonnage Afrobarometer : https://www.afrobarometer.org/surveys-and-methods/sampling/

## 9. Statut scientifique

Cette cartographie montre qu'Afrobarometer Togo R10 contient un item directement pertinent pour les anticipations économiques subjectives. Elle autorise un pilote de mesure et d'association. Elle ne valide ni la capacité prédictive du Psychobusiness, ni une théorie causale, ni une échelle psychométrique générale. La validation prédictive exige des résultats réalisés après l'enquête, un horizon temporel défini, des données indépendantes et un protocole hors échantillon ; la validation du plan de sondage exige l'authentification des identifiants et métadonnées officiels.
