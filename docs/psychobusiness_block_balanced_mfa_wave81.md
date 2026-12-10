# Psychobusiness — MFA équilibrée entre Background et probabilités Monthly (vague 81)

**Workflow :** [GitHub Actions run 48593858030](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593858030)  
**Script :** scripts/run_psychobusiness_block_balanced_mfa.py  
**Artefact agrégé :** psychobusiness-block-balanced-mfa-wave81  
**Statut :** pilote exploratoire réussi ; aucune dimension psychologique commune n'est validée.

## 1. Échantillon lié

- Monthly vague 81 : 20 035 répondants.
- Correspondances techniques Background–Monthly : 20 035.
- Cas complets sur les dix variables Background et les six caractéristiques probabilistes : 19 272 (96,19 % du fichier Monthly).
- Onze pays ; les effectifs nationaux complets vont de 918 à 3 211.
- Les trois vecteurs probabilistes sont validés séparément selon les règles somme=100 et composantes comprises entre 0 et 100.

Les six caractéristiques Monthly sont, pour chacune des familles prix, prix immobiliers et revenus : la variation attendue MAM (approximation par milieux de classes) et l'incertitude ERPS ordinale. Les dix variables Background regroupent décisions, planification, risque, confiance généralisée, inégalité perçue, connaissance auto-évaluée et quatre réponses de connaissance objective recodées selon la clé officielle.

## 2. Méthode

Une analyse factorielle multiple exploratoire a été construite sur deux blocs :
- Background : géométrie ACM sur indicateurs catégoriels centrés et pondérés ;
- Monthly probabiliste : six caractéristiques MAM/ERPS centrées-réduites avec WGT.

Chaque bloc est normalisé par sa première valeur singulière pondérée avant concaténation. Cette normalisation limite la domination mécanique du bloc contenant le plus de colonnes. Le calcul est répété en pondération CES et sans pondération.

Le résultat est une décomposition statistique commune. Il ne s'agit ni d'une CFA, ni d'une preuve de facteur latent, ni d'un indice psychologique.

## 3. Résultats pondérés

| Axe | Valeur propre | Inertie expliquée | Variance propre Background | Variance propre Monthly | Covariance interblocs |
|---|---:|---:|---:|---:|---:|
| 1 | 1,1208 | 5,56 % | 29,7 % | 56,5 % | +13,8 % |
| 2 | 0,9645 | 4,79 % | 79,2 % | 21,4 % | −0,6 % |
| 3 | 0,6757 | 3,35 % | 94,4 % | 10,6 % | −5,1 % |
| 4 | 0,5715 | 2,84 % | 98,2 % | 1,4 % | +0,4 % |
| 5 | 0,5451 | 2,70 % | 86,2 % | 18,4 % | −4,6 % |

Les deux parts de variance propre et la covariance interblocs constituent la décomposition de variance de l'axe ; elles peuvent être négatives pour la covariance et totalisent 100 % sous réserve de l'arrondi.

La corrélation entre les scores projetés Background et Monthly est :
- axe 1 : r pondéré = 0,168 ;
- axe 2 : r = −0,007 ;
- axe 3 : r = −0,080 ;
- axe 4 : r = 0,019 ;
- axe 5 : r = −0,058.

Les cinq premiers axes expliquent 19,24 % de l'inertie totale de la matrice combinée.

## 4. Sensibilité non pondérée

Les résultats sont très proches :
- inertie cumulée des cinq axes : 19,24 % ;
- corrélation des scores des deux blocs sur l'axe 1 : r = 0,191 ;
- corrélations sur les axes 2 à 5 : −0,003, −0,109, +0,035 et −0,046.

La conclusion ne dépend donc pas fortement de l'utilisation de WGT dans ce pilote. Cette sensibilité ne remplace pas une variance d'échantillonnage tenant compte du plan CES.

## 5. Décision scientifique

**Aucune dimension commune forte entre le bloc Background et le bloc probabiliste Monthly n'est établie par cette MFA.**

L'axe 1 est le seul à recevoir une contribution non négligeable des deux blocs, mais la corrélation des scores projetés reste faible (0,168 pondéré ; 0,191 non pondéré). Les axes 2 à 5 sont essentiellement dominés par un seul bloc et présentent une covariance interblocs faible ou négative.

Le résultat soutient donc une architecture modulaire plutôt qu'un facteur global unique. Il ne prouve pas l'absence de toute relation entre blocs : les régressions interblocs, le holdout temporel et les tests leave-one-country-out montrent déjà des associations prédictives modestes et dépendantes des issues. La MFA indique seulement que ces relations ne se résument pas à un axe latent partagé dominant dans cette représentation.

## 6. Suite obligatoire

1. Répliquer la structure par split-half et par pays, avec alignement des sous-espaces et prise en compte des catégories rares.
2. Estimer une CCA régularisée entre Background et Monthly, avec choix de la pénalisation dans l'échantillon d'entraînement et corrélations canoniques évaluées sur un test réservé.
3. Tester les corrélations canoniques par permutations intra-pays.
4. Comparer les gains hors échantillon aux modèles pays/contexte seul et à chaque bloc isolé.
5. Répéter sur d'autres vagues communes lorsque les instruments et les univers de réponse sont identiques.

Une dimension partagée ne sera retenue que si elle survit à ces validations. Aucun score global, profil de ménage ou facteur psychologique général n'est autorisé à ce stade.

## 7. Confidentialité

Seuls les diagnostics agrégés sont exportés. Aucun identifiant, score individuel, coordonnée factorielle ou prédiction individuelle n'est conservé dans l'artefact.
