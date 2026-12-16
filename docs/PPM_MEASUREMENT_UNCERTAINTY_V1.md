# PPM V1.3 — propagation de l'incertitude des indicateurs psychométriques

## Objet

V1.3 ajoute une analyse de sensibilité Monte Carlo qui propage l'incertitude des trois indicateurs psychométriques utilisés par le moteur PPM : moyenne, écart-type et asymétrie. Elle mesure comment cette incertitude peut modifier les scores prévisionnels de M0 à M3, en validation à origine glissante et sur le holdout chronologique final.

Il s'agit d'une propagation conditionnelle à des matrices de covariance fournies par l'analyste. Le module ne prétend pas estimer lui-même un modèle psychométrique latent ni reconstituer un plan d'enquête absent.

## Contrat d'entrée

Pour chaque origine temporelle t, fournir une matrice de covariance 3 × 3 des estimations psychométriques dans l'ordre :

1. `psych_mean`
2. `psych_sd`
3. `psych_skew`

Les matrices doivent être finies, symétriques et semi-définies positives. Elles peuvent être obtenues à partir des poids répliqués documentés de l'enquête : à chaque vague, calculer les trois indicateurs sur l'échantillon complet et sur chaque réplication, puis appliquer les facteurs et la convention de centrage officiels avec `survey_design/replicate_variance.py`.

Les facteurs de variance, le schéma de réplication et la convention de centrage ne doivent jamais être devinés. Si ces métadonnées ne sont pas disponibles, l'analyse reste une simulation de sensibilité et ne doit pas être présentée comme inférence d'enquête.

## Méthode

Pour chaque vague t, un vecteur perturbé est tiré selon une approximation normale multivariée :

`z_t^(b) = m_t + L_t epsilon_t^(b)`

où `m_t` est le vecteur des trois estimations observées, `L_t L_t^T = Sigma_t`, et `epsilon_t^(b)` suit une loi normale standard indépendante à trois dimensions.

Les caractéristiques dérivées sont recalculées après chaque tirage :
- le retard de la moyenne psychométrique ;
- la variation de l'écart-type ;
- le carré centré de l'écart-type.

L'écart-type psychométrique tiré est borné à 0,05 pour éviter une valeur impossible. Cette troncature doit être conservée dans les rapports et examinée en sensibilité si elle affecte fréquemment les tirages.

Pour chaque tirage, le pipeline recalcule les performances de la persistance naïve et de M0–M3, à origine glissante, puis sur le holdout final. Le gain MAE est défini comme MAE(M0) − MAE(M3) : une valeur positive favorise M3.

## Sorties

Le module `measurement_uncertainty.py` retourne, pour chaque modèle et métrique, la moyenne, médiane, quantiles 5 % et 95 %, ainsi que le nombre de tirages. Il rapporte également la distribution du gain MAE M0 − M3 et la fréquence descriptive de gains positifs.

Ces quantiles décrivent la variabilité Monte Carlo conditionnelle aux matrices fournies. Ils ne sont pas des intervalles de confiance fréquentistes, des intervalles crédibles bayésiens ou des garanties de performance.

## Hypothèses et limites

- Les erreurs de mesure des trois indicateurs sont corrélées au sein d'une vague via la matrice 3 × 3.
- Les erreurs de mesure sont supposées indépendantes entre vagues. Cette hypothèse est inadéquate si les mêmes répondants sont suivis dans le temps ou si les estimateurs de vagues partagent des unités ; dans ce cas, il faut préserver la covariance intertemporelle à partir des réplications alignées.
- L'approximation normale peut être inadéquate pour des estimateurs bornés, très asymétriques ou issus de petits échantillons.
- L'incertitude des covariables économiques, des cibles, des paramètres de modèle et des choix de spécification n'est pas incluse.
- La troncature de l'écart-type à 0,05 peut induire un biais lorsque l'incertitude est élevée.
- Aucune conclusion sur la validité des construits psychométriques ne découle de cette propagation.

## Critères d'acceptation

Les tests vérifient l'identité lorsque les covariances sont nulles, le recalcul des caractéristiques dérivées, la validation des matrices, la reproductibilité à graine fixée, le contrat de sortie et la compatibilité avec le moteur PPM. Une CI dédiée exécute ces tests et la régression du moteur.

La validation scientifique réelle nécessitera des matrices de covariance calculées à partir de poids répliqués officiels, la prise en compte de la dépendance temporelle lorsque nécessaire et une évaluation sur données autorisées indépendantes.

**Statut :** prototype logiciel V1.3. Aucun jeu de données réel n'a été branché et aucun gain empirique n'est revendiqué.
