# PPM — scoring multi-horizons et incertitude appariée

**Statut :** moteur logiciel de scores descriptifs et bootstrap exploratoire ; aucune validation empirique n'est revendiquée.

## Scores calculés séparément par horizon

Pour chaque horizon et sur les cas communs audités, le module calcule :
- MAE : erreur absolue moyenne ;
- RMSE : racine de l'erreur quadratique moyenne ;
- biais : erreur moyenne signée ;
- score de compétence par rapport à chaque référence : (1 - E_{modèle}/E_{référence}).

Le score de compétence positif indique une erreur plus faible que la référence. Si l'erreur de référence est nulle, le score est non défini et renvoyé comme tel. Les comparaisons sont appariées : les prédictions portent sur les mêmes cas et les mêmes valeurs observées.

## Différences et incertitude

La différence rapportée est « métrique du candidat moins métrique de la référence » ; une valeur négative favorise le candidat. Un bootstrap circulaire par blocs mobiles peut fournir un intervalle percentile à 95 % en rééchantillonnant des blocs d'origines ordonnées et en conservant ensemble les cas d'une même origine.

Le calcul est refusé pour moins de dix origines distinctes ; les scores ponctuels restent disponibles, mais l'intervalle est explicitement déclaré indisponible. La longueur de bloc par défaut est la racine carrée du nombre d'origines, arrondie vers le bas avec minimum deux. La longueur peut être imposée. Les réplications sont au minimum 200 et la graine est enregistrée.

## Limites d'interprétation

Le bootstrap circulaire suppose une structure d'origines ordonnées et une dépendance suffisamment locale ; il peut être inadéquat pour des origines irrégulières, des ruptures structurelles, des dépendances longues ou un faible nombre d'origines. La seule présence d'un intervalle ne prouve pas que ces hypothèses sont satisfaites. Les résultats restent descriptifs/exploratoires jusqu'à justification de la stratégie d'inférence, analyse de sensibilité à la longueur des blocs et validation externe.

Aucune causalité n'est estimée. Un meilleur score prédictif ne démontre pas qu'une variable psychologique cause le résultat. Aucun microfichier n'est ajouté au dépôt.
