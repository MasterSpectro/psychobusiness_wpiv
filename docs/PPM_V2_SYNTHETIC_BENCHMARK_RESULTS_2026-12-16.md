# PPM V2 — résultats du banc synthétique multivarié (exécution CI)

**Exécution :** GitHub Actions run 49790722749, succès.  
**Artifact :** `ppm-v2-multivariate-synthetic`, ID 16994944224.  
**SHA-256 :** `9df158ba9fd13513a1afa5827392dfe9438ebf476d0cb8bfaa0d70f5f879ada4`.  
**Plan :** 10 mécanismes × 5 graines = 50 cellules ; n = 180 observations par cellule ; fenêtre croissante avec six origines de prévision (min_train = 60, step = 20).  
**Nature :** test logiciel sur données synthétiques, pas une étude empirique.

## 1. Ce qui a été exécuté

Le banc compare :
- M0 économique/institutionnel/structurel ;
- M1 vecteur psychométrique conservé dimension par dimension ;
- M2 termes non linéaires et variables distributionnelles ;
- M3 retards et interactions contextuelles ;
- ridge multi-sortie indépendante par cible ;
- group lasso multi-tâches, qui partage la sélection des variables entre cibles ;
- PSYCH_ONLY et ablations univariées ;
- persistance comme référence naïve.

Les deux cibles sont notées séparément. Le group lasso est également évalué par une perte conjointe normalisée.

## 2. Résultats indicatifs — gains de MAE de M1/M2/M3 sur M0

Un gain positif signifie une MAE plus faible que M0. Les nombres ci-dessous sont les médianes sur cinq graines ; ils ne constituent pas des estimations de performance réelle.

| DGP | Cible économique : meilleur résultat médian parmi M1/M2/M3 | Cible financière : meilleur résultat médian parmi M1/M2/M3 |
|---|---:|---:|
| Dimensions indépendantes | M1/M3 : +0,155 ; 5/5 graines | M1 : +0,104 ; 3/5 |
| Suppression | M1 : +0,183 ; 5/5 | M2 : +0,194 ; 5/5 |
| Interaction | M3 : +0,157 ; 5/5 | M1 : +0,007 ; 3/5 |
| Cross-lag | M3 : +0,060 ; 4/5 | M3 : +0,062 ; 5/5 |
| Non-linéarité | M3 : +0,072 ; 4/5 | M1 : +0,026 ; 4/5 |
| Proxy de polarisation | M2 : +0,061 ; 4/5 | M2 : +0,007 ; 3/5 |
| Nul | M1 : +0,063 ; 4/5 | aucun gain médian ; extensions instables |
| Hétérogénéité | M2 : +0,041 ; 4/5 | aucun gain médian robuste |
| Innovations corrélées | gains faibles et variables | gains faibles et variables |

Le résultat important n'est pas que « M3 gagne ». C'est que les gains dépendent du mécanisme, de la cible et de la spécification. Les extensions peuvent échouer, notamment lorsque la structure réelle diffère des interactions codées dans le modèle.

## 3. Le group lasso multi-tâches : pas de supériorité universelle

Comparé à la ridge M1 indépendante par cible, le group lasso :
- améliore la cible économique dans plusieurs mécanismes, mais ne gagne que 1/5 graines dans le DGP nul ;
- améliore la cible financière dans les DGP dimensions indépendantes, interaction et polarisation ;
- dégrade la cible financière dans les DGP innovations corrélées, cross-lag, hétérogénéité et signal partagé ;
- n'améliore pas systématiquement le score conjoint : gains médians surtout dans interaction (+0,024), non-linéarité (+0,015) et proxy de polarisation (+0,015), mais pertes médianes dans plusieurs autres DGP.

**Conclusion technique :** le partage de sélection entre cibles mérite d'être conservé comme candidat, mais il ne doit pas remplacer automatiquement les modèles indépendants. Il faut choisir entre modèles multi-tâches et modèles séparés par validation hors échantillon, cible par cible, avec un score conjoint préspécifié lorsque plusieurs résultats sont réellement visés.

## 4. Ce que ce test ne démontre pas

- Les mécanismes ont été définis par le programmeur ; leur récupération vérifie la cohérence du code, pas la vérité de Psychobusiness.
- Cinq graines par DGP et six origines par graine restent une couverture de banc logiciel, pas une puissance statistique suffisante pour conclure sur les propriétés générales des estimateurs.
- Le DGP de polarisation injecte directement un proxy synthétique ; il ne prouve pas que les données réelles contiennent une polarisation mesurable.
- Les scores n'incluent pas encore les poids complexes de sondage dans le moteur chronologique.
- Aucun microjeu réel n'a été analysé.

## 5. Décision

Conserver M0 comme référence obligatoire, M1 comme extension multivariée parcimonieuse, M2/M3 comme candidats conditionnels et le group lasso multi-tâches comme modèle concurrent — jamais comme modèle gagnant par définition.

La prochaine validation empirique devra comparer ces familles sur des données réelles, avec cible et horodatage admissibles, séparation indépendante et plan de sondage respecté. Pour Afrobarometer R10, le moteur groupé transversal est approprié ; le moteur chronologique devra attendre un résultat futur effectivement observé ou un panel longitudinal.
