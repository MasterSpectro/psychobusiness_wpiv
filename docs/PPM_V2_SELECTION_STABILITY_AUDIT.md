# PPM V2 — audit de stabilité de sélection du group lasso

**Statut :** protocole de stress-test synthétique ; aucune validation empirique ou causale.

## Question

Les groupes de variables retenus par le group lasso multi-sorties restent-ils similaires lorsque changent la graine du DGP et la pénalité ? Une performance prédictive synthétique acceptable ne suffit pas à démontrer que la sélection des variables est stable.

## Protocole implémenté

Le module `research_architecture/predictive_mathematics/selection_stability.py` exécute une grille fixe de quatre DGP :

- `null` : aucun effet psychologique dans les équations de résultats ;
- `shared_signal` : trois indicateurs psychologiques sont des proxys bruités d'un facteur latent commun ;
- `independent_dimensions` : les trois dimensions interviennent dans au moins une équation de résultat ;
- `suppressor` : les trois dimensions interviennent avec des signes mixtes.

Pour chaque scénario, chaque ratio de pénalité et chaque graine, le programme :
1. génère un panel synthétique déterministe ;
2. ajuste le group lasso sur l'échantillon entier uniquement pour mesurer la stabilité des coefficients (pas pour estimer une performance hors échantillon) ;
3. vérifie le statut de convergence et le résidu KKT ;
4. définit un groupe sélectionné par une norme de ligne supérieure au seuil numérique préspécifié ;
5. calcule la fréquence de sélection par variable psychologique, la taille moyenne des ensembles et le Jaccard moyen entre paires de graines ;
6. rapporte le rappel uniquement dans les DGP où les variables psychologiques observées sont des effets directs connus ; dans le DGP nul, il rapporte le taux de faux positifs ; dans le DGP à facteur latent partagé, les variables sont traitées comme des proxys et aucune métrique de rappel de support direct n'est calculée.

La grille de pénalités est fixe et n'est pas choisie après observation des résultats. La configuration complète est sérialisée et son empreinte SHA-256 est incluse dans le rapport. Les résultats agrégés et les listes de groupes sélectionnés sont conservés ; aucune microdonnée réelle n'est utilisée.

## Interprétation correcte

- Le Jaccard mesure le recouvrement entre ensembles de variables sélectionnées dans les simulations considérées ; il ne mesure pas une incertitude de population.
- Les fréquences de sélection dépendent du DGP, du niveau de bruit, de la colinéarité, de la taille d'échantillon, de la pénalité et du seuil numérique.
- Le scénario `shared_signal` représente des proxys corrélés à un facteur latent : leurs fréquences de sélection sont décrites, mais elles ne sont pas transformées en rappel de support direct ni en preuve que les variables observées sont des causes.
- Les métriques de rappel et de faux positifs sont relatives au support explicitement codé dans le DGP ; elles ne définissent pas le support d'un phénomène social réel.
- Une sélection stable ne prouve ni la validité d'un construit psychométrique, ni la validité externe, ni la causalité.

## Limites et suites

Cette première version ne couvre pas encore une gamme continue de niveaux de colinéarité, de rapports signal/bruit, de tailles d'échantillon ou de valeurs manquantes. Elle ne calcule pas d'intervalles de confiance et ne traite pas les graines comme des unités indépendantes pour une inférence statistique. Les prochaines extensions devront préspécifier des plans factoriels, inclure des DGP de transfert négatif et comparer la stabilité à des références concurrentes (ridge, lasso par cible et group lasso).

**Statut de preuve :** expérience synthétique de stabilité de sélection, pas validation empirique du programme Psychobusiness.
