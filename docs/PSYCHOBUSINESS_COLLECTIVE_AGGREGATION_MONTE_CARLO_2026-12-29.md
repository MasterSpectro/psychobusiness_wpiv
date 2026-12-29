# Stress-test Monte-Carlo de l'agrégation collective

**Date :** 29 décembre 2026  
**Statut :** nouvelle implémentation synthétique ; tests locaux déterministes réussis ; aucune validation empirique.  
**Branche :** \`research/collective-aggregation-monte-carlo-2026-12-29\`  
**Base :** branche de la PR #6 (\`research/ppm-v2-multivariate-core\`).

## 1. Question traitée

La PR #81 formalise les identités de variance sous corrélation équicorrélée et facteur commun, mais son document identifie encore comme travaux futurs les scénarios adversariaux multi-graines, la dépendance hétérogène et les ruptures. Le moteur PPM V2 existant simule des séries temporelles agrégées et des innovations corrélées entre cibles ; il ne représente pas explicitement une population d'individus agrégés à chaque période.

Le présent module comble ce manque de portée : il génère des individus synthétiques, applique des chocs individuels, de groupe ou de population, puis compare la variance empirique de la moyenne collective aux identités analytiques.

## 2. Modèle générateur

Pour l'individu \(i\) et la période \(t\), le modèle de base est :

\[
Y_{it} = \beta_i F_t + U_{g(i),t} + \varepsilon_{it},
\]

où certains termes sont absents selon le scénario :
- \(F_t\) : facteur commun à toute la population ;
- \(\beta_i\) : chargement individuel, éventuellement hétérogène mais fixe dans une simulation ;
- \(U_{g(i),t}\) : choc partagé par les membres du groupe \(g(i)\) ;
- \(\varepsilon_{it}\) : bruit idiosyncratique indépendant.

La moyenne collective est \(\bar Y_t=N^{-1}\sum_iY_{it}\).

### Cas analytiques couverts

**Bruit idiosyncratique seul**

\[
\operatorname{Var}(\bar Y_t)=\frac{\sigma_\varepsilon^2}{N}.
\]

**Facteur commun de population**

\[
\operatorname{Var}(\bar Y_t)=\sigma_F^2+\frac{\sigma_\varepsilon^2}{N}.
\]

**Chocs de groupe**, avec \(G\) groupes de même taille et chocs indépendants de variance \(\sigma_U^2\) :

\[
\operatorname{Var}(\bar Y_t)=\frac{\sigma_U^2}{G}+\frac{\sigma_\varepsilon^2}{N}.
\]

**Chargements hétérogènes**, avec chargements fixes \(\beta_i\) et facteur commun :

\[
\operatorname{Var}(\bar Y_t)=\sigma_F^2\bar\beta^2+\frac{\sigma_\varepsilon^2}{N},
\qquad
\bar\beta=N^{-1}\sum_i\beta_i.
\]

**Rupture de variance du facteur commun** : la variance de \(F_t\) change entre deux régimes. Le module rapporte les variances avant et après rupture séparément ; il ne résume pas ces régimes par une variance stationnaire unique.

## 3. Scénarios implémentés

| Scénario | Mécanisme | Résultat à vérifier |
|---|---|---|
| \`idiosyncratic_only\` | Bruit individuel indépendant | La variance agrégée décroît comme \(1/N\). |
| \`population_common_shock\` | Choc identique pour tous | Une borne de variance persiste quand \(N\) augmente. |
| \`cluster_common_shocks\` | Choc partagé au sein de groupes | Le nombre de groupes, et non le seul nombre d'individus, gouverne la réduction du terme commun. |
| \`heterogeneous_loadings\` | Réponses différentes à un facteur commun | La variance dépend du chargement moyen de la population. |
| \`common_shock_variance_break\` | Hausse de la variance du facteur commun | La stabilité de l'agrégat se dégrade après rupture. |

Le moteur conserve les résultats par graine. La grille est déterministe : les graines sont dérivées des indices de scénario, de taille de population et de réplication.

## 4. Contrôles exécutés localement

- Compilation syntaxique du module et du test : succès.
- Neuf tests unitaires : **9/9 réussis**.
- Reproductibilité à graine fixe.
- Comparaison des variances théoriques et empiriques sous bruit individuel, choc commun, choc de groupe et chargements hétérogènes.
- Détection d'une rupture de variance.
- Conservation des résultats par graine dans une grille Monte-Carlo.
- Contrôle d'une demande de partition en groupes non divisible : le moteur choisit le plus grand nombre de groupes admissible ne dépassant pas la demande.

Ces tests vérifient le comportement logiciel sur des DGP déclarés. Ils ne constituent pas une estimation de performance sur données réelles. Le run GitHub Actions sur la nouvelle PR devra être observé avant de revendiquer une réussite CI.

## 5. Limites et garde-fous

1. Les individus simulés ne sont pas des répondants CES ou Afrobarometer.
2. Le modèle ne représente ni poids d'enquête, ni strates, ni PSU, ni corrections de population finie, ni non-réponse.
3. Les chocs communs, groupes et chargements sont choisis par le développeur ; les résultats dépendent de ces choix.
4. Le scénario de groupes suppose des groupes de même taille et des chocs indépendants entre groupes.
5. Le scénario de chargements hétérogènes garde les chargements fixes au cours d'une simulation.
6. Le module étudie la variance descriptive de la moyenne, pas la calibration ou la précision d'une prévision économique future.
7. Aucune analyse confirmatoire WPIV/CES n'est modifiée et aucune microdonnée n'est utilisée.

## 6. Interprétation scientifique

Ce stress-test donne des contre-exemples contrôlés à l'affirmation inconditionnelle selon laquelle une population plus grande rendrait nécessairement un agrégat plus stable. L'augmentation de \(N\) réduit le bruit idiosyncratique, mais ne supprime pas les facteurs communs. Avec des chocs de groupe, le nombre de groupes indépendants devient déterminant. Avec des chargements hétérogènes, la composition de la population influe sur l'exposition au facteur commun.

Le résultat ne démontre pas que le modèle collectif Psychobusiness prévoit mieux l'économie réelle. Il établit uniquement que la stabilité d'un agrégat dépend de la structure de dépendance et de la composition, dans les mécanismes synthétiques spécifiés.

## 7. Prochaine étape

Exécuter le workflow GitHub Actions sur cette branche, puis étendre les scénarios seulement si une lacune précise subsiste. La comparaison prédictive devra rester un chantier distinct, sur données temporelles admissibles et contre des références naïves et économiques identiques.
