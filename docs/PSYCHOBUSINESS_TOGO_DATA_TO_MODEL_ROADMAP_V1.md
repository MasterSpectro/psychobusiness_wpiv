# Psychobusiness — feuille de route données, variables et modèles pour le Togo

**Version :** 1.0 — 17 décembre 2026  
**Statut :** plan de recherche et d'ingénierie ; disponibilité effective des données à vérifier source par source.

## 1. Principe directeur

Le terrain pilote est le Togo, avec une ambition d'extension comparative UEMOA / multicountry lorsque comparabilité des mesures et sources est établie. Le programme initial vise explication et prédiction, mais ne doit pas fabriquer une fréquence annuelle ou mensuelle lorsque les observations n'existent pas.

Les enquêtes et séries macroéconomiques ne sont pas automatiquement synchrones. Une variable d'enquête disponible une fois tous les deux ans ne doit pas être interpolée pour créer une mesure comportementale annuelle sans modèle de mesure et hypothèses explicites.

## 2. Ontologie initiale des variables

### 2.1 Variables psychologiques et comportementales candidates
- perception de la situation économique personnelle ;
- perception de la situation économique nationale ;
- anticipation de l'évolution économique ;
- confiance et satisfaction économiques ;
- attentes d'inflation et de revenus, lorsqu'elles sont directement mesurées ;
- attitude et comportement d'épargne ;
- recours au crédit et capacité de remboursement ;
- pression financière ressentie ;
- stratégies d'adaptation face aux chocs ;
- résilience financière déclarée et comportements observés.

Ne pas appeler « sentiment » une variable proxy sans validation. Conserver formulation, modalités, période de référence, mode de collecte et échelle d'origine.

### 2.2 Variables économiques et sociodémographiques candidates
- revenu et sources de revenu ;
- emploi, chômage, sous-emploi et informalité selon définitions disponibles ;
- dépenses et consommation ;
- inflation et prix ;
- pauvreté monétaire et multidimensionnelle ;
- éducation, âge, sexe si légalement et scientifiquement approprié, composition du ménage ;
- accès et usage des services financiers ;
- transferts, crédit, actifs et épargne ;
- chocs économiques, agricoles, sanitaires et climatiques ;
- contexte macroéconomique, fiscal, monétaire et institutionnel.

Chaque variable doit avoir un dictionnaire : définition, unité, codage, population, source, période de référence, fréquence, date de publication, transformations, valeurs manquantes, pondération et niveau de preuve.

## 3. Rôle des sources : ne pas fusionner leurs unités

### EHCVM / INSEED
Prioritaire pour conditions de vie, consommation, revenus, pauvreté subjective, emploi, épargne/crédit, chocs et coping. Les éditions 2018/19 et 2021/22 peuvent offrir une piste de cohorte pour les ménages panel, mais seulement après audit des clés, attrition, pondérations de panel, définitions harmonisées et plan de sondage. Les deux vagues saisonnières d'une édition ne doivent pas être supposées être deux entretiens du même ménage. Les effectifs divergents dans les métadonnées doivent être résolus sur les fichiers réellement acquis.

### Afrobarometer
Utile pour perceptions nationales, confiance, attitudes et contexte social. Les vagues sont des coupes transversales répétées, sauf preuve de suivi individuel. Le plan de sondage et les poids doivent être compris. Si les identifiants PSU/EA ou les strates sont absents des fichiers accessibles, les erreurs-types conformes au plan et la validation groupée par PSU ne peuvent pas être revendiquées sans documentation complémentaire.

### Global Findex
Utile pour inclusion financière, détention de compte, mobile money, paiements, épargne, emprunt et résilience financière. Les éditions sont des coupes transversales répétées, pas un panel individuel. Distinguer indicateurs comportementaux observés des perceptions et inquiétudes subjectives.

### BCEAO EDEN
Source potentielle pour séries macroéconomiques et financières du Togo et de l'UEMOA. Chaque série doit être extraite avec code, libellé, unité, fréquence, ajustement saisonnier, couverture, période de référence, date de mise à jour et date d'extraction. Les révisions et changements de définition doivent être suivis.

### Banque mondiale et autres sources officielles
Utiles pour indicateurs de contexte, séries comparatives et métadonnées. Les séries doivent être rapprochées des sources nationales et régionales, sans mélanger définitions ou fréquences.

## 4. Architecture des données

Adopter trois couches distinctes :

1. RAW : fichiers originaux immuables, documentation, DDI, questionnaires, dictionnaires, exports officiels, empreintes et manifeste d'acquisition. Les microdonnées restreintes restent hors du dépôt Git sauf autorisation explicite.
2. HARMONIZED : variables recodées avec crosswalk documenté, unités cohérentes, périodes de référence, identifiants d'unité, poids et indicateurs de qualité. Chaque transformation est versionnée et réversible.
3. ANALYTICAL : tables d'analyse dérivées, cibles, caractéristiques, agrégats et matrices de modélisation construites selon un protocole déterminé.

Ne jamais écraser RAW. Chaque table conserve source, version, date, transformation, unité statistique, niveau géographique, fréquence et statut de confidentialité.

## 5. Contrôles obligatoires avant analyse

- provenance, licence, accès et intégrité des fichiers ;
- cohérence du dictionnaire, types, modalités et unités ;
- unicité et cardinalité des clés de jointure ;
- couverture, doublons, valeurs manquantes et valeurs impossibles ;
- poids, strates, grappes, unités et non-réponse ;
- comparabilité des questionnaires et changements d'instrument ;
- périodes de référence, dates de collecte, publication et disponibilité ;
- révisions historiques et millésimes des données ;
- compatibilité des fréquences et géographies ;
- fuite temporelle et disponibilité réelle des prédicteurs à l'origine ;
- adéquation entre cible, population et plan d'échantillonnage.

Les contrôles bloquants empêchent la génération d'un jeu analytique non conforme ; les avertissements restent visibles dans le rapport.

## 6. Cadre temporel et fréquence

Le plan initial Togo peut viser des analyses annuelles lorsque fréquence et dates de publication le permettent. Cela ne signifie pas que chaque source doit être annualisée.

Pour chaque variable, distinguer période de référence, date de collecte, date de publication, date à laquelle l'information était accessible au public, date d'extraction et date éventuelle de révision.

Les séries macro peuvent être mensuelles, trimestrielles ou annuelles ; les enquêtes ont leurs propres dates de terrain. Les agrégations doivent être explicites et respecter le calendrier économique et l'information disponible. Une valeur publiée après la date de prévision n'est pas un prédicteur admissible à cette origine, même si sa période de référence est antérieure.

## 7. Plan empirique par questions

| Question | Sources candidates | Méthodes initiales | Limites critiques |
|---|---|---|---|
| Comment évoluent perceptions et confiance ? | Afrobarometer, enquêtes nationales | Descriptif pondéré, comparabilité inter-vagues | Couverture, questionnaire, plan |
| Quels facteurs sont associés à l'épargne ? | EHCVM, Findex | Logit / multinomial, modèles adaptés au plan | Association ≠ causalité |
| La perception subjective est-elle liée au bien-être matériel ? | EHCVM, INSEED | Régressions, analyses de robustesse | Mesure subjective, endogénéité |
| Les facteurs comportementaux ajoutent-ils une information prédictive ? | Enquêtes + macro séries synchronisables | P0/P1/P2 et baselines, validation temporelle | Faible nombre d'origines, disponibilité réelle |
| Comment les chocs peuvent-ils modifier les trajectoires ? | EHCVM, macro, sources contextuelles | Scénarios conditionnels, sensibilité | Hypothèses de transmission et incertitude |

## 8. Architecture de validation et de modélisation

Commencer par statistiques descriptives et baselines simples. N'introduire des modèles plus complexes que si taille effective, couverture temporelle, structure d'échantillonnage et quantité d'information les justifient.

Pour chaque expérience : cible et population définies avant estimation ; prédicteurs classés P0/P1/P2 ; comparateurs naïfs et statistiques ; origine et horizon explicites ; séparation chronologique ; prétraitement sur entraînement uniquement ; métriques adaptées ; calibration, intervalles et incertitude ; analyses de sensibilité ; validation externe dès que possible.

Si le nombre de vagues ou d'origines est insuffisant, déclarer l'analyse descriptive ou exploratoire et ne pas présenter le résultat comme validation prédictive solide.

## 9. Priorités de développement logiciel

1. Contrats de données : dictionnaires, manifestes, contrôles de jointure, pondération, confidentialité, disponibilité temporelle et comparabilité.
2. Couche descriptive : agrégats pondérés, profils, distributions, intervalles et comparaisons.
3. Couche explicative : modèles adaptés, prise en compte du plan d'enquête, diagnostics et registre d'hypothèses.
4. Couche prédictive : baselines, validation à origine glissante, scores, calibration, intervalles, dérive et comparaison P0/P1/P2.
5. Couche prospective : scénarios, sensibilités, simulations avec hypothèses explicites et séparation observé / estimé / projeté / simulé.

Aucune priorité ne doit être déclarée achevée sans tests, preuves de provenance, artefacts reproductibles et critères d'acceptation documentés.

## 10. Décisions non négociables

1. Ne pas fabriquer des données ni une fréquence artificielle.
2. Ne pas fusionner des unités statistiques différentes sans clé et cardinalité vérifiées.
3. Ne pas confondre panel, coupes transversales répétées et vagues saisonnières.
4. Ne pas confondre indicateur, construit psychologique et indice composite.
5. Ne pas confondre prédiction, association et causalité.
6. Ne pas présenter une simulation comme un résultat empirique.
7. Ne pas revendiquer une supériorité sans validation hors échantillon et réplication.
8. Ne pas publier de microdonnées ou d'informations permettant une réidentification.
