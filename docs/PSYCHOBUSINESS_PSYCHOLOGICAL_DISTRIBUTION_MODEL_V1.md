# Psychobusiness — formalisation des distributions psychologiques collectives

**Version :** 1.0 — 17 décembre 2026  
**Statut :** programme méthodologique exploratoire ; constructions et pouvoir prédictif non validés de manière générale.

## 1. Question scientifique

Le programme de formalisation des distributions psychologiques (PPM, appellation de travail) examine si la structure de la distribution des anticipations, perceptions ou croyances au sein d'une population apporte une information utile au-delà de sa seule moyenne pour comprendre ou prévoir des résultats économiques agrégés.

La proposition ne suppose pas que les états psychologiques collectifs exercent un effet causal, ni qu'une mesure de distribution soit automatiquement un construit latent valide. Elle pose des hypothèses comparables et réfutables.

Cible prédictive générique :

P(Y[t+h] | X[t], M[t], Psi[t])

où Y[t+h] est la cible économique ou sociale à l'horizon h ; X[t] désigne les variables économiques et institutionnelles disponibles à l'origine t ; M[t] les statistiques centrales et descriptives des réponses psychologiques ; Psi[t] les caractéristiques distributionnelles supplémentaires définies à partir des réponses individuelles. Cette expression décrit une cible prédictive conditionnelle, pas une équation causale.

## 2. De la réponse individuelle à la distribution collective

Pour une question d'enquête ayant un support S, noter p(i,t,s) la distribution probabiliste déclarée par le répondant i, lorsque l'instrument recueille des probabilités subjectives. Pour des réponses catégorielles ou ordinales, utiliser une représentation adaptée au support et ne pas leur attribuer artificiellement une distribution de probabilités subjectives.

La distribution de population pondérée à la vague t peut être estimée par :

D(t,s) = somme_i [w(i,t) * p(i,t,s)] / somme_i [w(i,t)]

où w(i,t) est le poids approprié à l'unité et au plan d'enquête. L'estimateur et sa variance doivent tenir compte du plan de sondage lorsque les informations nécessaires sont disponibles.

Caractéristiques candidates : moyenne ou centre de la distribution agrégée ; dispersion interindividuelle ; asymétrie et concentration ; entropie ; désaccord entre distributions individuelles ; polarisation uniquement avec une définition adaptée au construit.

Une représentation compacte candidate est Z(t) = (mu, sigma, P, H). Les composantes doivent être définies opérationnellement pour chaque instrument. Cette notation est un schéma de caractéristiques, pas une échelle psychologique déjà validée.

## 3. Moyenne et hétérogénéité : hypothèses distinctes

La question centrale est de savoir si deux populations présentant une moyenne comparable, mais des distributions différentes, peuvent différer dans leurs comportements ou trajectoires économiques ultérieures.

- H-D1 — information de dispersion : les mesures de dispersion apportent une information prédictive hors échantillon au-delà des variables économiques et de la moyenne psychologique.
- H-D2 — information de forme : asymétrie, concentration ou autres caractéristiques apportent une information additionnelle reproductible.
- H-D3 — désaccord : une mesure de désaccord entre distributions individuelles est associée à une cible ou améliore sa prévision selon un protocole préspécifié.
- H-D0 — absence d'information supplémentaire : les caractéristiques distributionnelles n'améliorent pas la prévision au-delà des baselines et de la moyenne. Cette hypothèse nulle doit rester une issue recevable.

Les caractéristiques doivent être ajoutées par blocs successifs afin d'identifier ce qui apporte effectivement de l'information. Une amélioration sur les données d'entraînement ne constitue pas une preuve.

## 4. Entropie, divergence et désaccord

Pour une distribution discrète p=(p1,...,pK), l'entropie de Shannon est H(p) = - somme_k p(k) log p(k). Une version normalisée peut être définie par H(p)/log(K) pour K>1. L'entropie décrit l'incertitude ou la dispersion de masse sur les catégories ; elle ne mesure pas automatiquement la polarisation, l'anxiété ou l'intensité d'un sentiment.

L'écart de Jensen-Shannon utilisé dans le prototype est :

J(t) = H(somme_i w_norm(i) p(i,t)) - somme_i w_norm(i) H(p(i,t))

avec w_norm(i)=w(i)/somme_j w(j). Il mesure un écart entre l'entropie de la distribution moyenne et l'entropie moyenne individuelle. Son interprétation dépend de l'instrument, de la pondération, du nombre de catégories et du traitement des valeurs manquantes. Il ne doit pas être nommé « polarisation » sans validation théorique et empirique supplémentaire.

L'entropie de la distribution collective, l'entropie moyenne des réponses probabilistes individuelles et le désaccord entre individus sont trois objets différents. Leurs noms, formules et interprétations doivent rester séparés dans le code et les rapports.

Une mesure de polarisation de type distance moyenne entre répondants, telle que E|S_i-S_j|, n'est admissible que si le support est métrique ou si une distance ordinale/catégorielle explicitement justifiée est définie. Les réponses ordinales ne doivent pas être traitées comme des distances cardinales sans justification.

## 5. Limites des enquêtes et inférence collective

Les enquêtes transversales répétées permettent d'estimer des distributions de population à plusieurs dates si populations, questionnaires, méthodes et pondérations sont suffisamment comparables. Elles ne révèlent pas automatiquement les trajectoires individuelles.

Les enquêtes usuelles ne permettent pas, à elles seules, de reconstruire un réseau d'influence individuel A(i,j), des interactions dyadiques ou une contagion psychologique. Toute affirmation sur les influences interpersonnelles exige des données relationnelles ou un dispositif d'identification approprié.

Distinguer l'hétérogénéité réelle entre individus, l'incertitude de mesure individuelle, l'erreur d'échantillonnage, les changements de composition et les changements de formulation, de mode ou de contexte. Si le plan de sondage est incomplet, les limites de variance et de validation groupée doivent être déclarées ; une erreur-type naïve ne doit pas être présentée comme conforme au plan.

## 6. Architecture comparative PPM

Pour ne pas confondre la notation scientifique générale M0–M2 et les anciennes variantes du prototype PPM, utiliser les blocs suivants :

| Code | Contenu |
|---|---|
| D0 | Baseline économique seule |
| D1 | D0 + moyenne / statistiques centrales psychologiques |
| D2 | D1 + caractéristiques de dispersion et de forme |
| D3 | D2 + caractéristiques distributionnelles supplémentaires préspécifiées |

D0–D3 sont des blocs de prédicteurs pour une expérience PPM précise ; ils ne remplacent pas les modèles comparatifs généraux P0–P2 du chapitre méthodologique. Toute étude doit préciser les deux nomenclatures utilisées.

Ajouter au moins une baseline naïve adaptée à la cible : persistance, moyenne historique, naïf saisonnier ou autre référence crédible. Comparer les mêmes observations, origines, horizons, informations disponibles et budgets de réglage.

## 7. Validation prédictive et simulations

Pour les séries temporelles, privilégier une validation à origine glissante (rolling-origin) ou des fenêtres d'entraînement croissantes. À chaque origine, reconstruire uniquement les caractéristiques et versions de données réellement disponibles à cette date.

Mesures possibles : MAE et RMSE pour les cibles continues ; Brier score et log-loss pour les probabilités ; calibration, couverture des intervalles et scores probabilistes appropriés ; différences de performance avec intervalles d'incertitude et analyses de stabilité entre origines.

Tester explicitement les scénarios synthétiques suivants :
1. aucun effet psychologique additionnel ;
2. effet de moyenne seulement ;
3. effet de dispersion à moyenne constante ;
4. effet non linéaire ou de seuil ;
5. bruit de mesure ou changement de composition ;
6. rupture structurelle ou dérive.

Les simulations vérifient le comportement des méthodes sous des mécanismes programmés. Elles ne démontrent pas que ces mécanismes existent dans une population réelle. Les scénarios nuls sont indispensables pour détecter les gains artificiels.

## 8. Programme de validation et critères de réfutation

- A — Faisabilité : instrument, support, fréquence, taille effective, plan de sondage, comparabilité et accès.
- B — Validité des caractéristiques : stabilité, sensibilité aux poids, incertitude de mesure, robustesse aux choix de regroupement.
- C — Valeur prédictive : comparaison D0–D3 contre les baselines sur des origines futures tenues à l'écart.
- D — Réplication : nouvelle période, source ou pays lorsque instruments et cibles sont comparables.
- E — Interprétation : seulement après validation, examiner les mécanismes explicatifs et implications.

Le programme échoue pour une cible donnée si les caractéristiques ne peuvent être mesurées de façon comparable, si le gain disparaît hors échantillon, si les résultats sont dominés par la fuite ou les choix analytiques, ou si une réplication indépendante ne confirme pas le signal. Cet échec local ne tranche pas toutes les questions du programme.

## 9. État du prototype logiciel

Le module wpiv/scientific.py contient déjà des fonctions pour calculer une taille effective simplifiée à partir des poids, valider et filtrer des vecteurs de probabilités, calculer une entropie normalisée, une distribution agrégée pondérée, l'entropie individuelle moyenne pondérée, l'écart de Jensen-Shannon, MAE/RMSE et ajuster un OLS de faible dimension.

Ces fonctions sont des briques exploratoires. La taille effective (somme w)^2 / somme(w^2) ne remplace pas une estimation complète de l'effet de plan. L'OLS par équations normales n'est pas un estimateur robuste pour des problèmes mal conditionnés, de grande dimension ou des inférences complexes. Le module ne constitue pas encore un pipeline prédictif complet : validation temporelle, intervalles, calibration, incertitude d'enquête, pondérations avancées, baselines de séries temporelles et données externes restent à développer.

## 10. Règles de communication scientifique

Ne pas utiliser « sentiment collectif », « polarisation », « influence sociale », « psychologie de masse » ou « indice Psychobusiness » comme raccourcis non définis. Nommer la statistique réellement calculée et l'instrument dont elle provient. Rapporter les résultats nuls et négatifs. Toute affirmation doit indiquer si elle relève d'une simulation, d'une analyse exploratoire, d'une validation temporelle ou d'une réplication indépendante.
