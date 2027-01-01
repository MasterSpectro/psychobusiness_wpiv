# Research Studio — module CES-01 à CES-08

**Version :** prototype 0.1.0 — 1 janvier 2027  
**Statut :** implémentation descriptive testée sur données synthétiques ; aucune validation empirique.

## Entrées attendues

Le fichier CSV est chargé localement dans le navigateur. L'utilisateur associe explicitement les colonnes :
- C6120 : réponse numérique, attendue dans [-100, 100] selon la documentation CES auditée ;
- C6110 : réponse qualitative, avec trois modalités distinctes hausse / inchangé / baisse sélectionnées par l'utilisateur ;
- poids : colonne de poids de la version et de l'unité d'analyse, dont le choix reste à confirmer dans la documentation officielle ;
- variable de groupe facultative.

Le prototype ne présume pas que les noms de colonnes sont identiques entre les versions. La détection de noms C6120/C6110/poids est une aide d'interface, pas une vérification du schéma.

## Calculs

- **CES-01** : moyenne pondérée des réponses C6120 valides.
- **CES-02** : médiane pondérée par inverse de la CDF empirique pondérée.
- **CES-03** : quantiles pondérés q10, q90 et différence q90−q10, même convention.
- **CES-04** : solde pondéré 100 × (part hausse − part baisse) parmi les trois modalités reconnues.
- **CES-05** : part pondérée inchangée parmi les trois modalités reconnues.
- **CES-06** : effectifs bruts et parts brutes de C6120 manquants / hors domaine, de C6110 manquants / non reconnus et de poids invalides ; sommes de poids concernés et parts pondérées rapportées à la somme des poids strictement positifs des lignes importées. Ce dénominateur n'est pas la population éligible officielle.
- **CES-07** : effectif efficace (somme des poids)² / somme des poids² pour les réponses C6120 valides.
- **CES-08** : moyenne, médiane et effectif efficace descriptifs par groupe, plus contrastes exploratoires par paires (groupe A − groupe B) des moyennes et médianes ; aucune inférence ou correction de multiplicité.

## Garde-fous et limites

1. C6120 hors [-100, 100] est exclu ; un code comme -999 est donc invalide, pas une observation.
2. Les poids nuls, négatifs, manquants ou non numériques sont exclus et diagnostiqués.
3. Les modalités C6110 sont choisies explicitement ; toute modalité non reconnue est exclue du solde et de la part inchangée et comptée comme manquante / non reconnue.
4. Les diagnostics donnent les effectifs et parts bruts sur les lignes importées ; les parts pondérées utilisent la somme des poids strictement positifs disponibles. Ni l'un ni l'autre ne constitue le dénominateur d'une population éligible certifiée.
5. Les calculs n'utilisent pas les strates, PSU, poids de réplication ou corrections de non-réponse ; aucune variance design-based n'est calculée.
6. Les résumés et contrastes par groupe sont descriptifs ; ils ne sont pas des tests d'hypothèse et ne contrôlent pas la multiplicité ou la précision d'échantillonnage.
7. La présence d'un poids dans le fichier ne démontre pas qu'il est le poids officiel approprié pour cet estimand.
8. La correspondance de C6110, les filtres, le codage, le poids et la comparabilité doivent être audités pour chaque vague.
9. Les données ne quittent pas le navigateur dans cette version ; l'utilisateur reste responsable de ne pas importer de données personnelles identifiantes ou de fichiers dont les conditions ne permettent pas l'analyse locale.
10. Les sorties agrégées peuvent encore divulguer des informations dans de petits groupes ; aucune règle complète de suppression de cellules n'est implémentée dans ce prototype.

## Tests

Les tests synthétiques contrôlent moyenne pondérée, quantile, effectif efficace, bornes C6120, catégories, import CSV et rendu. Ils ne démontrent aucune validité de construit, exactitude sur CES réel, conformité juridique, robustesse au plan de sondage ou pouvoir prédictif.

## Prochaine porte

Avant toute utilisation sur données réelles : confirmer les conditions de la version CES et les droits de l'environnement d'analyse ; vérifier guide, dictionnaire, noms et codes ; confirmer poids et filtres ; effectuer l'analyse dans un environnement autorisé ; conserver les microdonnées hors Git ; comparer des agrégats aux statistiques BCE publiées lorsque les estimands sont réellement identiques ; faire auditer la confidentialité des sorties.
