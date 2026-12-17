# Audit documentaire — Afrobarometer Togo Round 10

**Audit documentaire :** 16 décembre 2026  
**Données individuelles :** CSV officiel fourni par l'utilisateur et audité localement ; aucune microdonnée stockée dans GitHub.  
**Statut :** le codebook technique officiel confirme les dimensions de stratification, la sélection des PSU et les poids ; les identifiants opérationnels PSU/strates restent absents des exports CSV/SAV audités.

## 1. Métadonnées vérifiées

- Population : citoyens togolais âgés de 18 ans et plus.
- Taille d'échantillon : 1 200 répondants.
- Terrain : du 14 au 30 novembre 2024.
- Plan : échantillon probabiliste national, stratifié et à plusieurs degrés ; stratification annoncée par région et milieu urbain/rural ; PSU sélectionnées avec probabilité proportionnelle à la taille ; huit ménages par PSU.
- Pondérations nationales documentées : `withinwt_ea` et `withinwt_hh`. Le codebook précise que les deux corrigent le sur/sous-échantillonnage national ; `withinwt_ea` tient compte de la taille de la population de l'aire d'énumération, tandis que `withinwt_hh` tient compte de cette population et de la taille du ménage. Pour un estimand au niveau du répondant individuel, `withinwt_hh` est le candidat principal et `withinwt_ea` une analyse de sensibilité, sous réserve de vérifier la correspondance CSV/SAV.
- Date d'entretien présente dans le codebook sous `DATEINTR`.
- Cadre d'échantillonnage : 5e Recensement général de la population et de l'habitat (RGPH5), novembre 2022.
- Taux de réponse publié : 56,34 % ; taux de contact : 80,33 % ; taux de coopération : 70,13 % ; taux de refus : 12,07 %.
- Taux de substitution des aires d'énumération : 0,6 %.
- Sélection des répondants : quota de genre alterné, liste des personnes du genre requis, puis sélection aléatoire par ordinateur.
- Sélection des ménages : points de départ aléatoires et parcours avec intervalle 5/10.
- Le codebook signale les codes spéciaux : refus, ne sait pas, non applicable, non demandé et valeurs manquantes. Ils ne doivent jamais être traités comme des réponses numériques ordinaires.

Sources officielles :
- Questionnaire français : https://www.afrobarometer.org/survey-resource/togo-round-10-questionnaire-2025/
- Codebook Togo R10 : https://www.afrobarometer.org/survey-resource/togo-round-10-codebook-2024/
- Données et politique d'accès : https://www.afrobarometer.org/data/

## 2. Variables candidates confirmées dans le codebook

| Variable | Libellé / contenu | Rôle candidat | Précaution |
|---|---|---|---|
| `DATEINTR` | Date d'entretien | Horodatage d'observation | Terrain concentré sur 17 jours ; ce n'est pas une série temporelle. |
| `Q3` | Direction du pays | Perception/contexte | Opinion générale, pas résultat économique objectif. |
| `Q4A` | Situation économique actuelle du pays | Perception économique | Mesurée au même entretien. |
| `Q4B` | Conditions de vie personnelles actuelles | Perception individuelle | À ne pas utiliser si elle recouvre le résultat choisi. |
| `Q5A`, `Q5B` | Comparaison économique/personnelle avec 12 mois auparavant | Perception rétrospective | Même fenêtre de rappel que certains résultats. |
| `Q6` | Conditions économiques du pays attendues dans les 12 mois à venir | Anticipation | Prévision déclarée, non réalisation future. |
| `Q7A`–`Q7E` | Fréquence de privation de nourriture, eau, soins, combustible de cuisson et revenu en espèces | Composantes de la pauvreté vécue | Les cinq composantes ne doivent pas être simultanément prédicteurs et cible. |
| `Q37A`–`Q37M` | Confiance envers institutions et acteurs (président, assemblée, commission électorale, conseil communal, police, défense, tribunaux, santé, chefs traditionnels, leaders religieux, société civile, etc.) | Bloc institutionnel/psychologique multidimensionnel | Garder les items distincts au départ ; ne pas imposer un facteur général. |
| `Q8A`–`Q8C` | Sollicitation d'aide financière auprès de la famille, des amis/voisins ou d'organisations religieuses/communautaires | Comportement économique/social déclaré | Mesure rétrospective ; vérifier la période exacte et les filtres dans le questionnaire. |

Le guide Afrobarometer décrit l'indice de pauvreté vécue comme la moyenne des cinq privations Q7A–Q7E et une version catégorielle. Pour le pilote, l'indice peut être la cible principale **uniquement si** les règles officielles de calcul et de traitement des non-réponses sont reproduites exactement. Les items Q7A–Q7E sont alors exclus de tous les prédicteurs.

## 3. Ce que ce jeu permet réellement de tester

### Test initial admissible : généralisation transversale

Question : les perceptions/anticipations et la confiance institutionnelle améliorent-elles la prédiction de la pauvreté vécue déclarée, au-delà des caractéristiques socio-démographiques et territoriales, sur des répondants et des grappes laissés de côté ?

- Cible candidate : indice officiel de pauvreté vécue dérivé de Q7A–Q7E ; analyse secondaire ordinale sur Q7E (privation de revenu en espèces).
- Référence M0 : âge, sexe, éducation, emploi, milieu, région et variables socio-économiques autorisées par le questionnaire.
- M1 : M0 + Q3, Q4A, Q5A et Q6, en conservant les variables distinctes.
- M2 : M1 + items Q37A–Q37M, sans somme arbitraire ; tester les dimensions séparément, puis des réductions de dimension uniquement dans les plis d'entraînement.
- M3 : M2 + interactions préspécifiées et indicateurs agrégés de distribution calculés sur les seules grappes d'entraînement.
- Validation : séparation par PSU/zone de dénombrement, si l'identifiant exact est confirmé dans le fichier brut ; sinon le protocole doit être bloqué plutôt que de simuler un split géographique.
- Scores : MAE/RMSE pour une cible continue, scores ordonnés ou log-loss/Brier après définition d'une cible catégorielle ; calibration et intervalles d'incertitude.

### Limite décisive : ce n'est pas encore une prévision du futur

Le résultat Q7 décrit des privations vécues au cours d'une période antérieure à l'entretien, tandis que Q6 est une anticipation déclarée pour les 12 mois à venir et que Q4/Q5 sont recueillies lors du même entretien. Cette structure autorise une prédiction transversale hors échantillon, mais **ne prouve pas qu'une information psychologique mesurée à t prévoit un résultat économique réalisé à t+h**.

Pour une vraie prévision temporelle, il faudra relier les réponses datées à un résultat ultérieur observé (ou à un panel de répondants suivi), et entraîner sur plusieurs origines historiques. Une seule enquête R10 au Togo, sur 17 jours, ne suffit pas pour estimer une dynamique temporelle nationale.

## 4. Garde-fous avant importation

1. Obtenir le fichier officiel et vérifier la version, l'empreinte, les droits et les conditions de citation.
2. Confirmer les noms exacts de `withinwt_ea`, `withinwt_hh`, de la PSU, de la strate et de la zone dans le fichier brut ; le codebook décrit le plan, mais le pipeline ne doit pas inventer les identifiants.
3. Vérifier la date de collecte par répondant, les filtres, univers, modalités et valeurs manquantes de chaque variable.
4. Reproduire le calcul officiel de l'indice de pauvreté vécue ; comparer le résultat reconstruit à la variable fournie, si elle existe.
5. Séparer les items de cible des prédicteurs ; rechercher toute fuite par construction, période de rappel ou variable dérivée.
6. Préspécifier l'estimand : performance nationale pondérée, performance sur grappes nouvelles ou performance sur individus nouveaux. Ces estimands ne sont pas interchangeables.
7. Conserver une séparation stricte entre analyse exploratoire et confirmation ; ne pas toucher aux analyses confirmatoires WPIV/CES.

## 5. Décision de l'audit

**Feu vert conditionnel** pour un benchmark transversal exploratoire et une étude de mesure des perceptions, sous réserve de validation des identifiants de plan et des règles de score.  
**Feu rouge** pour toute revendication de prévision temporelle future à partir de R10 seul.  
**Aucune microdonnée n'a été téléchargée, modifiée ou commitée.**


## 6. Résultat de l'audit du CSV reçu le 16 décembre 2026

Le contrôle du fichier local confirme 1 200 lignes, 373 colonnes, 1 200 identifiants répondants distincts, aucune cellule CSV vide et des dates valides du 14 au 30 novembre 2024. Les non-réponses sont toutefois représentées par des modalités textuelles (par exemple « Ne sait pas » et « Refuse de répondre »), donc le taux de cellules vides ne mesure pas le taux de non-réponse.

Les champs `REGION`, `URBRUR`, `LOCATION.LEVEL.1`, `DATEINTR`, `withinwt_ea` et `withinwt_hh` sont présents. Aucun champ PSU/cluster/strate explicite n'a été identifié. `RESPNO` est un identifiant individuel unique et ne doit pas être détourné en PSU ; `LOCATION.LEVEL.1` ne doit pas être assimilé à une grappe. Le split PSU annoncé dans le protocole n'est donc pas réalisable avec ce CSV seul.

Les modalités des items Q6, Q7A–Q7E et Q37A–Q37M sont des libellés textuels. Il faut une table de correspondance exacte et le traitement officiel des non-réponses avant toute conversion numérique. Q6 mesure l'anticipation déclarée des conditions économiques nationales à 12 mois ; Q7A–Q7E sont les cinq items rétrospectifs de pauvreté vécue. Aucun LPI n'a été calculé à ce stade.

Le rapport détaillé, contenant uniquement des statistiques agrégées et l'empreinte SHA-256 du fichier, est dans `docs/PPM_AFROBAROMETER_TOGO_R10_FILE_AUDIT_2026-12-16.md`. Le CSV individuel n'est pas versionné.


## 7. Vérification du fichier SPSS reçu

Le dictionnaire SPSS annonce 1 200 cas et 376 variables. Il comprend `WITHINWT` (« Facteur de pondération nationale ») et `V373_A` (« Facteur de pondération nationale (nouveau) »), mais l'en-tête indique un index de pondération actif égal à zéro. Le CSV audité auparavant comporte 373 colonnes et les noms `withinwt_ea` et `withinwt_hh`. L'équivalence des poids et l'identité stricte des deux exports ne sont pas démontrées. Aucun champ PSU/cluster/strate explicite n'a été trouvé dans le dictionnaire SPSS non plus. Voir le rapport de fichier détaillé pour les contrôles et limites.


## 11. Complément de lecture du codebook technique officiel — 16 décembre 2026

Le PDF officiel préparé en juillet 2025 précise :
- échantillon national probabiliste, stratifié, en grappes et à plusieurs degrés ;
- stratification par région et milieu urbain/rural ;
- PSU sélectionnées avec probabilité proportionnelle à la taille ;
- huit ménages par PSU ; sélection individuelle par quota de genre puis tirage aléatoire parmi les personnes éligibles ;
- poids `withinwt_ea` et `withinwt_hh`, qui corrigent le sur/sous-échantillonnage ; le second intègre également la taille du ménage ;
- marge d'erreur publiée de ±3 points à 95 %, qui ne remplace pas les informations de variance nécessaires à une estimation personnalisée ;
- code de non-réponse standardisé : manquant -1 ; ne sait pas 9/99/999/9999 ; refus 8/98/9998 ; non applicable 7/97/997/9997 ; pas de réponse supplémentaire 96/996/9996 ; non posé dans le pays 9994 ;
- syntaxe officielle LPI : recoder Q7A–Q7E en 0–4, toute autre valeur en manquant système, calculer la moyenne des cinq items et appliquer les seuils catégoriels publiés.

Le codebook confirme les dimensions de stratification, mais ne fournit pas dans les exports audités les identifiants opérationnels des PSU ni un identifiant de strate. Les variables `REGION` et `URBRUR` sont disponibles, mais leur produit cartésien ne sera pas transformé en champ de strate sans confirmation explicite du nombre et de la définition des strates. Le codebook ne fournit pas non plus de méthode de variance détaillée ou de poids de réplication.

**Conséquence :** les métadonnées de plan sont désormais mieux documentées, mais le blocage reste réel : sans clé PSU dans les 1 200 lignes, ni identifiant de strate confirmé, la validation groupée par PSU et les erreurs-types design-based ne sont pas calculables. La seule mention « 8 ménages par PSU » ne permet jamais de reconstruire les PSU à partir de l'ordre des lignes.
