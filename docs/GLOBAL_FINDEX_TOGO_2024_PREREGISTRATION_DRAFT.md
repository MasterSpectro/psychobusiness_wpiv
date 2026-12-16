# Pré-enregistrement de travail — Global Findex Togo 2024

**Statut :** protocole exploratoire à finaliser avant accès et analyse du microfichier. Aucune microdonnée Global Findex n'a été téléchargée ou analysée.

## 1. Question

Les préoccupations financières et la résilience subjective apportent-elles une information prédictive supplémentaire sur l'inclusion financière des adultes togolais, au-delà des caractéristiques socio-économiques observables ?

Ce test concerne un sous-domaine précis de Psychobusiness : inquiétude financière, résilience face à un choc et inclusion financière. Il ne valide ni un trait psychologique général ni une théorie causale.

## 2. Mesures candidates

Prédicteurs subjectifs :
- `fin45` : principale préoccupation financière. Variable nominale à une seule réponse, pas une échelle psychométrique.
- `fin24a` : difficulté à réunir un montant d'urgence dans les 30 jours. Codes substantifs 1–3 ; ne sait pas 4 ; refus 5 ; 59 valeurs invalides/manquantes dans le dictionnaire.
- `fin24b` : durée de couverture des dépenses après perte de la principale source de revenu. Codes substantifs 1–4 ; ne sait pas 5 ; refus 6.

Covariables de référence :
- âge, sexe, éducation, quintile de revenu, emploi, urbanicity ;
- les codes exacts sont conservés selon le dictionnaire (female, emp_in et urbanicity codés 1/2 ; inc_q 1–5).

Outcomes candidats :
- `account` et `dig_account` : indicateurs d'accès financier ;
- `saved` et `borrowed` : indicateurs dérivés d'épargne et d'emprunt ;
- `fin24b` peut aussi être un résultat secondaire de résilience, mais ne sera pas utilisé comme prédicteur de lui-même.

Les indicateurs dérivés saved/borrowed et account/dig_account codent 0 comme « non / ne sait pas / refus » selon le dictionnaire. La modalité 0 sera interprétée comme **absence de réponse affirmative**, pas comme un « non » pur. Les variables brutes ayant des filtres et des non-réponses, leur analyse secondaire devra respecter les règles de saut.

## 3. Hypothèses

- **H1 :** l'ajout de fin45, fin24a et fin24b améliore la prédiction de account et/ou dig_account par rapport à un modèle socio-économique seul.
- **H2 :** l'apport prédictif subjectif reste observable pour saved et borrowed, sous réserve de la modalité composite 0.
- **H3 :** la résilience subjective fin24b et la préoccupation fin45 sont associées, mais cette association ne sera pas interprétée comme causale.

## 4. Modèles

- M0 : prévalence pondérée de l'outcome dans l'échantillon d'apprentissage.
- M1 : régression logistique pondérée avec covariables socio-économiques.
- M2 : M1 + fin45, fin24a, fin24b, codés en catégories explicites ; « ne sait pas » et « refus » sont conservés distinctement.
- M3 : sensibilité parcimonieuse avec régularisation, hyperparamètres réglés uniquement dans les données d'apprentissage.

Les variables d'outcome ou leurs composantes ne seront pas réintroduites comme prédicteurs. Les traitements de données manquantes, l'encodage et la régularisation seront ajustés dans chaque pli d'apprentissage.

## 5. Validation et métriques

Le dictionnaire public ne fournit ni identifiant PSU/EA ni champ de strate. Un split individuel stratifié répété peut être utilisé comme **validation interne exploratoire** de la prédiction pour des répondants issus de la même enquête ; il ne constitue pas un test hors grappes ni une validation de transport vers de nouvelles PSU.

Métriques :
- Brier score pondéré et log-loss pondérée ;
- calibration (intercept, pente, courbe) ;
- AUC secondaire ;
- comparaison de M2 à M1 sur les mêmes observations de test.

Le poids final `wgt` est utilisé dans l'entraînement et l'évaluation selon l'estimand. Les résultats pondérés et non pondérés sont distingués. Aucun intervalle de confiance design-based ni test de significativité de sondage ne sera calculé sans PSU, strates et méthode de variance.

## 6. Couverture et qualité

- Le rapport pays publie un effet de plan de 2,10 et une marge d'erreur de 4,5 points.
- Les PSU de moins de 100 habitants, représentant environ 7 % de la population, sont exclues ; cette limite doit figurer dans toute interprétation.
- fin24a comporte 59 valeurs invalides/manquantes sur 1 000 ; le mécanisme de non-réponse doit être décrit avant l'estimation.
- Les indicateurs dérivés 0 = No/DK/Ref ne permettent pas de séparer les refus et « ne sait pas » des réponses négatives.
- Les cas du dictionnaire ne sont pas des estimations pondérées de population.

## 7. Règles de conclusion

- H1/H2 ne sont considérées comme soutenues que si l'amélioration de M2 sur M1 est reproductible, correctement calibrée et non portée par un seul découpage.
- En l'absence de PSU, les résultats sont décrits comme une validation interne exploratoire, pas comme une généralisation à de nouvelles grappes.
- Aucune relation n'est interprétée causalement.
- fin45 reste une variable nominale d'inquiétude principale, pas une échelle psychométrique validée.
- Les résultats négatifs et les limites de couverture/non-réponse sont conservés.

## 8. Conditions préalables

- accès autorisé au microfichier et respect des conditions de citation de la Banque mondiale ;
- vérification des codes et de la correspondance exacte des variables dans le fichier téléchargé ;
- clarification, si possible auprès du producteur, des identifiants PSU/strates pseudonymisés et de la méthode de variance ;
- gel de ce protocole avant examen des performances.

**Aucun résultat empirique Global Findex n'est disponible à ce stade.**
