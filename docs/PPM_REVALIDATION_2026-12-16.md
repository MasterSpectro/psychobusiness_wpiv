# PPM — journal de continuité MasterSpectro, 16 décembre 2026

## Portée

Travail limité à la branche `research/ppm-survey-weights-prototype` et au programme de mathématiques prédictives PPM. Les spécifications confirmatoires WPIV/CES n'ont pas été modifiées et aucune PR n'a été fusionnée.

## État antérieur confirmé

Le workflow PPM run `49595433908` est terminé avec succès dans MasterSpectro :
- tests de contrats et de validation : succès ;
- smoke tests des scénarios synthétiques : succès ;
- moteur prévisionnel M0–M3 : succès ;
- benchmark Monte Carlo à 100 graines : succès ;
- artifact agrégé `ppm-monte-carlo-results`, ID `16908135001`, SHA-256 `73a1d6b59e440c73ed6489a71824f57edfda18390720e5e1ab8496e8f5e67a82`.

Sous le DGP nul, M3 améliore M0 en MAE dans 49 % des graines à n=200 et 50 % à n=350. Sous mesure bruitée, M3 améliore M0 dans 43 % et 45 % des graines, respectivement. Le modèle enrichi n'a donc pas d'avantage systématique en l'absence de signal ou lorsque les mesures sont bruitées.

## V1.1 — implémentation et CI

- Paramètres indépendants pour l'intensité de l'effet structurel et le bruit de mesure.
- Grille de sensibilité : six scénarios, deux tailles (200 et 350), quatre intensités d'effet pour les scénarios à signal, quatre niveaux de bruit, 50 graines par cellule.
- 72 cellules par taille, soit 144 cellules et 7 200 panels synthétiques.
- Origines temporelles densifiées à un pas de 10 observations, contre 40 dans le pilote.
- Holdout chronologique final de 20 % : 12 cellules (six scénarios × deux tailles), 50 graines par cellule, soit 600 panels. Les coefficients sont ajustés une seule fois sur les 80 % initiaux.
- Comparaison de la persistance naïve et des modèles M0, M1, M2 et M3.
- OLS et WLS non régularisés par défaut ; la pénalité ridge doit être explicitement demandée.
- Tests logiciels : succès, y compris les tests d'identité DGP à effet/bruit nuls, de séparation temporelle, de pondération et de régularisation explicite.

Workflows V1.1 :
- run `49744160050` : terminé avec succès ;
- run `49744284767` : terminé avec succès, relance documentaire identique.
Le benchmark de référence à 100 graines, la suite de tests, la grille effet/bruit et le holdout final ont tous réussi dans les deux exécutions. Les trois fichiers JSON des deux artifacts sont strictement identiques.

Artifacts agrégés :
- run `49744160050`, ID `16973553992`, SHA-256 `e9158aa3c062db91d83ce674356245cd073e36aedabb735ad895a7486ac24c14` ;
- run `49744284767`, ID `16973802818`, SHA-256 `d9e5c1e8f7a723548ef4aaef3884359144ee12b2f6f2f22689d9557da4592fe0`.
Les deux artifacts expirent en janvier 2027. Chacun contient `ppm_monte_carlo_baseline_v3.json`, `ppm_sensitivity_grid_v1.json` et `ppm_final_holdout_v1.json`.

La reproduction du benchmark à 100 graines après suppression de la régularisation implicite est numériquement identique aux résumés antérieurs à la précision affichée : l'écart maximal observé sur les statistiques comparées est inférieur à 2 × 10⁻¹⁰.

## Résultats de la grille effet/bruit

Les gains sont définis comme l'erreur du modèle de base moins celle du modèle augmenté. Un gain MAE positif signifie donc que M3 fait mieux que M0. Les fréquences ci-dessous sont descriptives sur 50 graines par cellule.

### DGP à effet unitaire, sans bruit de mesure ajouté

| Scénario | n | Médiane du gain MAE M3−M0 | Fréquence de gain MAE positif |
|---|---:|---:|---:|
| Effet sur la moyenne | 200 | +0,0490 | 74 % |
| Effet sur la moyenne | 350 | +0,0607 | 90 % |
| Effet sur la dispersion | 200 | +0,1393 | 90 % |
| Effet sur la dispersion | 350 | +0,1419 | 94 % |
| Effet non linéaire | 200 | +0,0398 | 76 % |
| Effet non linéaire | 350 | +0,0460 | 80 % |
| Dérive temporelle | 200 | +0,0425 | 84 % |
| Dérive temporelle | 350 | +0,0508 | 86 % |

### Contrôles sans signal structurel

| Scénario | n | Médiane du gain MAE M3−M0 | Fréquence de gain MAE positif |
|---|---:|---:|---:|
| Nul | 200 | −0,0053 | 42 % |
| Nul | 350 | −0,0054 | 38 % |
| Mesure bruitée | 200 | −0,0082 | 38 % |
| Mesure bruitée | 350 | −0,0090 | 34 % |

L'augmentation du bruit atténue les gains. Par exemple, pour le DGP non linéaire à n=350 et effet unitaire, la médiane du gain MAE passe de +0,046 à −0,011 lorsque le niveau de bruit passe de 0 à 1,5 ; la fréquence de gains positifs passe de 80 % à 40 %.

## Résultats du holdout chronologique final

Le dernier cinquième de chaque panel n'est pas utilisé pour ajuster les coefficients. Fréquence de gains MAE positifs de M3 par rapport à M0 :

| Scénario | n=200 | n=350 |
|---|---:|---:|
| Nul | 34 % | 40 % |
| Effet sur la moyenne | 86 % | 100 % |
| Effet sur la dispersion | 98 % | 100 % |
| Effet non linéaire | 82 % | 92 % |
| Dérive temporelle | 96 % | 100 % |
| Mesure bruitée | 42 % | 48 % |

Le holdout indépendant confirme le comportement attendu sous les DGP programmés : M3 gagne lorsque le signal qu'il est conçu pour représenter est présent et mesuré avec suffisamment de précision ; il ne gagne pas systématiquement sous le nul ou sous bruit de mesure.

## Interprétation scientifique

Ces résultats démontrent une propriété du banc logiciel sous les mécanismes synthétiques déclarés, pas une supériorité empirique de M3 sur des données réelles. Les fréquences d'amélioration ne sont ni des p-values, ni des taux de rejet, ni une puissance statistique. Les DGP sont conçus par le développeur et ne valident pas la réalité des mécanismes psychologiques supposés.

Le résultat utile est méthodologique : le benchmark détecte les effets qu'il a été conçu pour détecter, tout en montrant qu'un modèle plus riche peut dégrader les performances en l'absence de signal ou lorsque les indicateurs sont bruités. Cela plaide contre toute règle générale selon laquelle M3 serait toujours préférable à M0.

## Pondérations d'enquête et limites restantes

Le prototype WLS applique des poids de cas et rapporte la taille effective de Kish. Il ne prend pas encore en charge l'inférence fondée sur un plan complexe : strates, unités primaires, poids répliqués, corrections de population finie et non-réponse. Aucune erreur-type ou aucun intervalle de confiance d'enquête réelle ne doit être publié à partir de ce prototype.

## V1.2 — interface de variance par poids répliqués

L'interface est maintenant implémentée dans `research_architecture/survey_design/replicate_variance.py`. Elle calcule une covariance générique à partir des estimations répliquées, mais exige que le plan fournisse explicitement le facteur global, les facteurs par réplication, la convention de centrage et le nom du schéma. Elle ne devine pas les facteurs BRR, Fay-BRR, jackknife ou bootstrap.

- Workflow ciblé : run `49745545137`, terminé avec succès.
- Tests de la formule de covariance, des deux conventions de centrage, de la validation des métadonnées et de l'intégration WLS : succès.
- Test de régression du WLS par poids de cas : succès.

Cette interface ne produit pas encore de degrés de liberté, de valeurs critiques, de p-values ou d'intervalles de confiance. Elle n'a pas été branchée à des poids répliqués officiels ; elle valide uniquement le contrat logiciel.

Les prochaines étapes sont l'intégration de métadonnées de plan réelles, la propagation de l'incertitude psychométrique, les intervalles prédictifs, la calibration et la validation sur données réelles.

La PR de travail reste non fusionnée ; aucun merge n'a été effectué.

La CI de contrats de la PR, run `49745552000`, a également terminé avec succès après l'ajout de V1.2.

## V1.3 — propagation de l'incertitude psychométrique (prototype ajouté)

Le module `research_architecture/predictive_mathematics/measurement_uncertainty.py` propage des matrices de covariance 3×3 par vague pour `psych_mean`, `psych_sd` et `psych_skew` dans les scores M0–M3. Il recalcule les variables dérivées à chaque tirage et rapporte les distributions Monte Carlo des MAE/RMSE et du gain MAE M0 − M3, pour les origines glissantes et le holdout final.

Le protocole est documenté dans `docs/PPM_MEASUREMENT_UNCERTAINTY_V1.md`. Les matrices peuvent être obtenues à partir des poids répliqués officiels et des facteurs propres au plan. Le prototype suppose toutefois l'indépendance des erreurs entre vagues ; pour un panel longitudinal ou des échantillons chevauchants, il faudra préserver la covariance intertemporelle via des réplications alignées. La normale multivariée, l'incertitude des seules mesures psychométriques et la borne minimale de l'écart-type sont des hypothèses explicites.

Tests ajoutés dans `research_architecture/predictive_mathematics/tests/test_measurement_uncertainty.py`. CI dédiée : run `49764206278`, terminée avec succès. Les six tests du module et les quatorze tests de régression du moteur PPM ont réussi.

Le benchmark synthétique a exécuté 30 cellules (six DGP × cinq multiplicateurs de variance) et 900 tirages Monte Carlo. L'artifact `ppm-measurement-uncertainty-v1` est disponible sous l'ID `16982511640`, avec le SHA-256 `ca8eb823fa96a1025e76ac239b0d5b272694863e77a448b82ee8bbe87196d08f`. Il expire le 16 mars 2027.

Cette réussite valide l'exécution reproductible du pipeline sur des données synthétiques, pas la qualité de matrices de covariance empiriques. Aucun jeu de données réel n'est branché et aucune performance empirique n'est revendiquée.

## V1.4 — covariance psychométrique conjointe (CI réussie)

La V1.3 supposait l'indépendance des erreurs de mesure entre vagues. V1.4 ajoute une covariance conjointe de dimension 3T×3T pour préserver les dépendances intertemporelles, notamment lorsque les mêmes répondants sont suivis ou que les réplications du plan sont alignées entre vagues.

Le module pré-calcule les facteurs de Cholesky et les réutilise pour les tirages. Les tests ajoutés contrôlent la préservation d'une corrélation intertemporelle connue, le contrat de dimension, le chemin de propagation sur holdout et l'exclusivité des contrats de covariance. Le protocole est documenté dans `docs/PPM_JOINT_TEMPORAL_MEASUREMENT_UNCERTAINTY_V1.md`.

- Workflow V1.4 : run `49765063130`, terminé avec succès.
- Les six tests du module de mesure, les quatorze tests de régression du moteur et le benchmark synthétique 30 cellules / 900 tirages ont réussi.
- Artifact `16983375465`, SHA-256 `8a06edc022fe13b1bb3fb0d00de0a7f2ce7accc526d8605af860d50f364438df`, expiration le 16 mars 2027.

Cette extension est un développement logiciel. La covariance conjointe doit être estimée à partir de réplications officielles alignées et des facteurs documentés du plan ; aucun plan réel n'est encore connecté.

Une nouvelle exécution de bout en bout V1.1 a également terminé avec succès : run `49764178491`. Son artifact `ppm-sensitivity-and-final-holdout` (ID `16982848205`) contient les sorties agrégées du benchmark, de la grille effet/bruit et du holdout final. SHA-256 : `646e685fb8852bb90d79afc4ab60b99f9e918833667394fbf5af6302ca1fe6e7`. Expiration : 15 janvier 2027.
