# WP IV — statut post-vague 31

## Réalisé

- récupéré les fichiers mensuels CES 2022–2026 ;
- retenu uniquement C1152 à partir de la vague 31 ;
- construit les mesures pondérées par vague pour 51 vagues et la France ;
- séparé entropie moyenne de la distribution, incertitude individuelle moyenne et désaccord Jensen–Shannon ;
- joint HICP France(t+12) pour 30 vagues disponibles ;
- produit une vérification bivariée exploratoire, explicitement non confirmatoire.

## Résultat provisoire

La mesure `extreme_mass` présente une corrélation exploratoire de 0,61 avec HICP(t+12), mais ce résultat repose sur 30 observations agrégées, sans contrôles, et ne valide pas H_P2. Le désaccord Jensen–Shannon a une corrélation exploratoire de 0,11.

## Blocage scientifique restant

Un premier M0–M3 hors période a été estimé sur 23 vagues d’apprentissage et 7 vagues de test. M3 obtient un RMSE de 0,5949 contre 0,6076 pour M2, mais un MAE moins bon (0,5722 contre 0,4906). Le test est trop court pour soutenir H_P2.

La prochaine étape confirmatoire doit utiliser davantage d’issues t+12 publiées, ajouter les contrôles économiques pré-spécifiés et estimer les erreurs robustes. Aucune conclusion causale ne peut être tirée de la sortie actuelle.
