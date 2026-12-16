# PPM V1.5 — hypotheses alternatives et falsification

**Branche :** `research/ppm-alternative-hypotheses-v1`  
**Statut :** protocole exploratoire préspécifié et banc synthétique ; aucune validation empirique.  
**Périmètre :** extension indépendante du moteur M0–M3. WPIV/CES confirmatoire n'est pas modifié.

## 1. Pourquoi élargir les hypothèses ?

Les résultats PPM antérieurs montrent que M3 peut gagner sous certains DGP programmés, mais ne gagne pas systématiquement sous le nul ou sous bruit. Il serait scientifiquement incorrect de transformer ces résultats en confirmation générale. La suite doit donc tester plusieurs mécanismes concurrents et permettre à chacun d'être rejeté.

La littérature méthodologique récente rappelle qu'une prévision naïve doit rester un benchmark sérieux lorsque la prévisibilité est faible, que les gains dépendent du régime et de l'horizon, et que les classements peuvent varier selon la fonction de perte. Les scores probabilistes et leurs propriétés doivent être évalués explicitement, notamment sous erreur de mesure. Voir Beck, Dovern & Vogl (2025), Patton (2015), Kleen (2024) et Martin et al. (2022).

## 2. Hypothèses concurrentes à tester

Toutes les variables psychologiques doivent être mesurées avant l'événement cible et leur disponibilité réelle à l'origine de prévision doit être prouvée.

| Code | Hypothèse | Signature prédictive attendue | Condition d'abandon |
|---|---|---|---|
| H0 | Aucune information psychologique incrémentale | M0 macro-économique égale ou meilleure que les extensions | Ne pas rejeter sur un simple résultat non significatif ; rapporter l'incertitude |
| H1 | Effet moyen linéaire | Le niveau moyen des anticipations améliore la prévision | Gain hors échantillon nul, instable ou non transportable |
| H2 | Effet de dispersion | La dispersion des anticipations apporte un signal distinct de leur moyenne | Effet absorbé par M0/H1 ou instable entre sous-populations |
| H3 | Seuil / asymétrie | Réponse différente selon les niveaux élevés et faibles | Seuil non répliqué ou choisi après inspection des résultats |
| H4 | Interaction contextuelle | Le signal psychologique dépend du contexte économique/institutionnel | Interaction non répliquée, trop instable ou sans gain prédictif |
| H5 | Rupture de régime | Les relations changent après un choc ou une rupture préspécifiée | Gain seulement rétrospectif ou détection tardive |
| H6 | Persistance / inertie des états | Les anticipations retardées apportent un signal au-delà de leur niveau courant | Pas de gain face à la persistance de la cible et aux modèles macro |
| H7 | Combinaison robuste | Une combinaison simple de modèles diversifiés réduit le risque de mauvais choix | Ne bat pas une moyenne simple ou le meilleur benchmark dans un protocole de sélection imbriqué |

H1–H6 sont des hypothèses de prévision, pas des mécanismes causaux. Une association prédictive ne prouve pas que les croyances provoquent le comportement.

## 3. Banc V1.5 implémenté

Le module `alternative_hypotheses.py` crée six DGP indépendants :
- nul ;
- effet moyen linéaire ;
- effet à seuil asymétrique ;
- interaction entre contexte macro et indicateur psychologique ;
- effet de dispersion activé après une rupture temporelle ;
- persistance d'un état psychologique retardé.

Il compare, sur des origines glissantes identiques : persistance naïve (dernière valeur observée de la cible), M0 macro, H_MEAN, H_DISPERSION, H_THRESHOLD, H_INTERACTION, H_REGIME, H_LAGGED_STATE et H_COMBINED. Les gains sont calculés par rapport à M0 macro ; la persistance reste un benchmark séparé à examiner avant toute conclusion. Le rapport présente MAE/RMSE, médiane et quantiles des gains appariés contre M0, fréquence descriptive de gain positif par graine et nombre moyen de prévisions rabattues sur M0 lorsque les paramètres d'un candidat ne sont pas identifiables dans la fenêtre d'entraînement.

Les paramètres de génération sont contrôlés ; l'évaluation utilise le même échantillon temporel pour chaque candidat. Le banc est déterministe à graine fixée et inclut obligatoirement le DGP nul.

## 4. Règles d'interprétation et décision

1. Un candidat ne peut être déclaré prometteur que s'il bat M0 et la persistance naïve sur des fenêtres hors échantillon, pas seulement sur l'échantillon d'ajustement.
2. La sélection de variables, des seuils, des hyperparamètres et des poids d'ensemble doit être imbriquée dans la fenêtre d'entraînement. Le test final demeure intact.
3. Rapporter la distribution des gains, les périodes/sous-groupes de dégradation, les intervalles d'incertitude et les résultats nuls.
4. Une hypothèse qui ne gagne que dans un DGP artificiel est considérée comme une vérification logicielle du mécanisme injecté, non comme une découverte sur la population.
5. Une hypothèse qui échoue sur données réelles n'est pas réécrite après coup pour conserver le résultat : elle est rejetée ou redéfinie dans un nouveau protocole, avec nouvelle préinscription et nouveau test.
6. Comparer à des références simples : persistance, moyenne historique, tendance, régression macro et, si le volume temporel le permet, ETS/ARIMA. Les modèles complexes ne bénéficient d'aucune présomption de supériorité.
7. Si la cible est une distribution ou un quantile, utiliser un score propre cohérent avec la cible (CRPS, log score ou score de quantile) et vérifier calibration et couverture ; ne pas choisir le score après avoir vu le gagnant.

## 5. Étapes empiriques indispensables

- Construire un dictionnaire de variables avec source, définition, unité, fréquence, date de publication et date d'accès.
- Distinguer données individuelles, agrégats d'enquête, données macroéconomiques et institutions.
- Respecter poids, strates, grappes, poids répliqués et non-réponse ; les poids de cas seuls ne suffisent pas pour l'inférence de plan complexe.
- Vérifier l'invariance de mesure et la comparabilité des questionnaires dans le temps et entre pays.
- Établir une validation temporelle, puis géographique/pays lorsque la transportabilité est revendiquée.
- Faire répliquer le protocole par une équipe indépendante.

Sans ces éléments, aucune conclusion sur la validité empirique de la Psychobusiness ne sera formulée.

## 6. Références méthodologiques initiales

- Beck, N., Dovern, J., & Vogl, S. (2025). “Mind the naive forecast! A rigorous evaluation of forecasting models for time series with low predictability.” *Applied Intelligence*. https://doi.org/10.1007/s10489-025-06268-w
- Kleen, O. (2024). “Scaling and measurement error sensitivity of scoring rules for distribution forecasts.” *Journal of Applied Econometrics*, 39(5), 833–849. https://doi.org/10.1002/jae.3056
- Martin, G. M., Loaiza-Maya, R., Maneesoonthorn, W., Frazier, D. T., & Ramírez-Hassan, A. (2022). “Optimal probabilistic forecasts: When do they work?” *International Journal of Forecasting*, 38(1), 384–406. https://doi.org/10.1016/j.ijforecast.2021.05.008
- Patton, A. J. (2015). “Evaluating and Comparing Possibly Misspecified Forecasts.” *Journal of Business & Economic Statistics*. https://public.econ.duke.edu/~ap172/Patton_bregman_comparison_27mar15.pdf

Références à examiner en texte intégral avant une revue systématique ; leur présence ici n'implique pas que toutes leurs conclusions ont été auditées.
