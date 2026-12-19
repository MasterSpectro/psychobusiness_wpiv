# Psychobusiness — cadre historique, socio-économique et culturel des comportements économiques

**Date :** 19 décembre 2026  
**Branche de travail :** `research/historical-cultural-dynamics-2026-12-19`  
**Statut :** extension théorique et méthodologique proposée ; aucune hypothèse nouvelle validée et aucun résultat empirique nouveau.  
**Dépendance :** clôture documentaire H01–H05 et audit de faisabilité H05 du 18 décembre 2026.

## 1. Décision de cadrage

Psychobusiness doit traiter les comportements économiques comme des phénomènes situés dans des trajectoires historiques et des environnements sociaux et culturels évolutifs. Une photographie transversale des attitudes et des ressources ne suffit pas à représenter les processus de formation, de transmission, de transformation et de rupture de ces comportements.

Cette extension ne constitue pas une découverte théorique originale : l'histoire économique, l'économie culturelle, la sociologie économique, l'anthropologie et l'économie institutionnelle étudient déjà ces mécanismes. La contribution éventuelle de Psychobusiness devra être démontrée par une opérationnalisation explicite, une comparaison équitable avec les références et un gain reproductible dans un domaine défini.

Il s'agit d'un **cadre d'organisation des mécanismes et des données**, pas d'une nouvelle hypothèse fondamentale ajoutée au registre H01–H05.

## 2. Objet et niveaux d'analyse

Le cadre distingue cinq niveaux interdépendants :

1. **Trajectoires historiques :** événements, politiques, institutions, transformations productives, migrations, conflits, innovations et héritages.
2. **Environnements socio-économiques :** ressources, prix, emploi, inégalités, structure des ménages, éducation, accès aux marchés et contraintes matérielles.
3. **Normes et pratiques culturelles :** valeurs, croyances, conventions, obligations, pratiques de solidarité, rapport à l'épargne, à la dette, au risque et à l'entrepreneuriat.
4. **Mécanismes psychologiques individuels :** attentes, perceptions, confiance, apprentissage, mémoire, préférences déclarées et révisions de croyances.
5. **Comportements et résultats :** décisions observées, transactions ou actions autodéclarées, résultats économiques et transformations collectives.

Les niveaux ne forment pas une chaîne causale universelle. Les relations peuvent être réciproques, médiées, modérées ou confondues. Une corrélation entre une caractéristique culturelle et un résultat économique ne suffit pas à établir un mécanisme causal.

## 3. Mécanismes à distinguer

### 3.1 Persistance et transmission

Les normes et pratiques peuvent se transmettre verticalement (parents-enfants), horizontalement (pairs) ou obliquement (enseignants, institutions, autorités, médias et autres adultes). La transmission n'implique ni reproduction parfaite ni adhésion uniforme. Il faut distinguer exposition, adoption, intériorisation, conformité publique et pratique effective.

### 3.2 Adaptation et évolution

Les normes peuvent évoluer lorsque les environnements, les incitations, les technologies, les institutions ou les interactions changent. La vitesse de changement peut varier selon le domaine culturel et le groupe. Une pratique persistante peut être réinterprétée ou transformée plutôt que simplement conservée.

### 3.3 Dépendance au sentier et rétroaction institutionnelle

Les choix passés peuvent influencer les possibilités présentes, mais ne déterminent pas mécaniquement l'avenir. Les institutions, les croyances et les comportements peuvent se renforcer mutuellement ; ils peuvent aussi se désaligner ou évoluer à des vitesses différentes.

### 3.4 Chocs, événements rares et ruptures

Un choc historique ou contemporain peut modifier les ressources, les contraintes, les attentes ou la légitimité d'une norme. Il faut distinguer :
- choc temporaire sans changement durable des paramètres ;
- changement de niveau ou de tendance ;
- changement de relation entre variables ;
- transition de régime durable ;
- diffusion d'une innovation ou d'une pratique nouvelle.

La détection statistique d'une rupture ne démontre pas à elle seule son interprétation historique ou culturelle. Celle-ci exige une chronologie documentée et des explications concurrentes.

### 3.5 Hétérogénéité et pouvoir d'influence

Les groupes et les individus ne sont pas interchangeables. Une moyenne peut masquer des sous-populations, des positions de réseau ou des trajectoires divergentes. Un comportement atypique n'est pas automatiquement influent ; son influence dépend notamment de sa portée relationnelle, de sa visibilité, des ressources et des institutions.

## 4. Formalisation conceptuelle prudente

On peut représenter l'état individuel latent ou partiellement observé par :

\[
x_{i,t}=g(x_{i,t-1},e_{i,t},s_{i,t},c_{i,t},p_{i,t},n_{i,t})+u_{i,t},
\]

où :
- \(e_{i,t}\) désigne les conditions économiques et matérielles ;
- \(s_{i,t}\) les structures et positions sociales ;
- \(c_{i,t}\) l'exposition aux normes et pratiques culturelles ;
- \(p_{i,t}\) les perceptions et mécanismes psychologiques ;
- \(n_{i,t}\) les interactions et environnements institutionnels/réticulaires ;
- \(u_{i,t}\) les facteurs non observés.

Le comportement observé peut être représenté séparément :

\[
y_{i,t}=h(x_{i,t},e_{i,t},s_{i,t},n_{i,t},a_{i,t})+\varepsilon_{i,t},
\]

où \(a_{i,t}\) représente les possibilités et contraintes d'action. Ces expressions sont des **schémas conceptuels**, non des modèles estimés, identifiés ou validés. Les variables ne sont pas nécessairement mesurables directement, et leur inclusion ne garantit pas l'identification des effets.

À l'échelle collective, la distribution des comportements importe autant que leur moyenne :

\[
F_t(y)=\frac{1}{N_t}\sum_{i=1}^{N_t}\mathbf{1}(y_{i,t}\leq y).
\]

Cette écriture rappelle qu'une moyenne stable peut coexister avec une polarisation, une recomposition des groupes ou des changements dans les queues de distribution. Elle ne constitue pas une méthode d'estimation proposée à elle seule.

## 5. Architecture de recherche à intégrer au PPM

Le PPM devrait être évalué par blocs emboîtés et comparaisons préspécifiées, sans supposer que chaque bloc améliore la prévision :

- **B0 — référence naïve :** fréquence, persistance ou prédiction simple adaptée à la cible.
- **B1 — référence économique et démographique :** ressources, prix, emploi, dette, caractéristiques du ménage, institutions et contexte disponibles à la date de prédiction.
- **B2 — bloc psychologique/social :** perceptions, attentes, confiance, expériences et relations sociales mesurées avant la cible.
- **B3 — bloc historique/culturel :** indicateurs documentés de trajectoire, exposition, normes et contexte historique, seulement si leur mesure et leur comparabilité sont défendables.
- **B4 — dynamique/rupture :** effets temporels, changements de régime, interactions ou hétérogénéité, ajoutés selon un protocole préspécifié et un effectif suffisant.

La comparaison doit conserver la même population cible, le même horizon, les mêmes dates d'information, les mêmes observations de test et un traitement des données manquantes équitable. Les variables historiques ou culturelles ne doivent pas bénéficier d'informations indisponibles au moment où la prédiction aurait été produite.

Les critères d'évaluation doivent être adaptés à la cible : calibration et scores probabilistes pour les probabilités, pertes adaptées pour les variables continues, performance par sous-groupe et robustesse temporelle. Une amélioration moyenne peut masquer une dégradation substantielle pour certains groupes ; les deux doivent être rapportées.

## 6. Précautions d'identification et de mesure

### 6.1 Âge, période et cohorte

L'âge, l'année d'observation et l'année de naissance sont liés exactement : âge = période − cohorte. Leurs effets linéaires ne peuvent pas être séparés sans hypothèses supplémentaires. Toute analyse générationnelle doit expliciter les restrictions d'identification et présenter des analyses de sensibilité. Un écart entre générations ne prouve pas, à lui seul, une évolution culturelle.

### 6.2 Invariance et changement de sens des mesures

Un item peut changer de signification selon la langue, la période, le pays, la génération ou les conditions d'administration. Avant de comparer des scores dans le temps ou entre groupes, il faut examiner la traduction, les modalités, les biais de réponse, l'invariance de mesure et les changements de questionnaire. En cas d'invariance non défendable, conserver les items séparés ou limiter la comparaison.

### 6.3 Écologie et niveaux d'observation

Un indicateur national historique ne permet pas d'attribuer une croyance ou un comportement à chaque individu. Il faut éviter l'erreur écologique, l'erreur atomistique et les inférences individuelles à partir de moyennes de groupe. Les modèles multiniveaux exigent des données et une structure d'échantillonnage appropriées.

### 6.4 Endogénéité et causalité inverse

Les normes peuvent influencer les institutions et les résultats économiques, mais les institutions et les conditions économiques peuvent aussi transformer les normes. Les modèles prédictifs peuvent inclure des variables utiles sans identifier leurs effets causaux. Toute revendication causale exige un estimand, un mécanisme d'identification et des tests de robustesse propres.

### 6.5 Biais de survivance et documentation historique

Les archives et enquêtes historiques ne couvrent pas uniformément les populations. Les personnes, groupes, pratiques et événements les moins documentés risquent d'être absents. La disponibilité d'une archive n'est pas une preuve de représentativité. Les sources historiques doivent être triangulées et leur provenance, leur sélection et leurs lacunes consignées.

## 7. Stratégie empirique et admissibilité des sources

| Source / type de données | Apport possible | Limite à traiter |
|---|---|---|
| Enquêtes répétées (Afrobarometer, EVS/WVS, Eurobaromètre) | Évolution des distributions d'attitudes, normes et perceptions | Les vagues transversales répétées ne suivent pas nécessairement les mêmes individus ; harmonisation et invariance requises |
| Panels individuels/ménages (CES, panels nationaux) | Révisions individuelles, séquences et comportements ultérieurs | Attrition, pondérations longitudinales, fenêtres de référence, accès et restrictions d'utilisation |
| EHCVM Togo | Conditions matérielles, ménages, comparaisons entre éditions | Ne pas présumer le suivi des mêmes ménages entre éditions ; authentifier les identifiants, le plan et les poids |
| Archives et séries historiques | Chronologie des institutions, politiques, prix, crises et transformations | Ruptures de définition, couverture inégale, comparabilité et données manquantes |
| Sources ethnographiques et qualitatives | Signification des pratiques, transmission et mécanismes locaux | Ne pas convertir automatiquement des observations qualitatives en prévalences quantitatives |
| Données de réseau et d'interaction | Diffusion, imitation, coordination et positions influentes | Couverture, confidentialité, sélection des liens et temporalité |

Conséquences immédiates pour les travaux existants :
- Afrobarometer Togo R10 demeure un pilote transversal exploratoire ; il ne permet pas d'estimer des trajectoires individuelles ni des effets historiques longitudinaux.
- Les vagues répétées peuvent décrire des changements agrégés seulement après audit de comparabilité ; elles ne constituent pas automatiquement un panel.
- L'EHCVM ne devient un panel interédition qu'après authentification de l'identité des unités suivies et du protocole de pondération.
- Le CES reste candidat à H05 pour une prédiction prospective à horizon limité ; il ne suffit pas, à lui seul, à mesurer des transformations culturelles intergénérationnelles de longue durée. Ses restrictions d'usage scientifique/non commercial restent applicables.
- Aucune microdonnée, archive sous licence ou donnée personnelle ne doit être ajoutée au dépôt sans autorisation et contrôle de confidentialité.

## 8. Programme de tests falsifiables (sans création d'hypothèses fondatrices nouvelles)

Les éléments ci-dessous sont des **questions de conception de tests**, pas des hypothèses déclarées confirmées :

1. **Valeur incrémentale :** un bloc historique/culturel préspécifié améliore-t-il les prédictions hors échantillon au-delà du benchmark économique, démographique et institutionnel ?
2. **Stabilité temporelle :** le gain se maintient-il sur des périodes ultérieures, ou disparaît-il après un changement de contexte ?
3. **Hétérogénéité :** le gain varie-t-il entre groupes définis avant l'analyse, avec puissance et correction de multiplicité appropriées ?
4. **Rupture :** les procédures de détection identifient-elles les changements dans des données simulées adversariales, puis dans des séries réelles datées, sans taux d'alerte excessif ?
5. **Transmission :** les données permettent-elles de distinguer transmission familiale, influence des pairs et exposition institutionnelle, plutôt que de les confondre dans un indicateur culturel général ?
6. **Robustesse historique :** les résultats résistent-ils à des dates alternatives, à des définitions concurrentes des chocs, aux périodes placebo et aux sources historiques alternatives ?

Chaque test devra préciser l'unité, la population, l'horizon, les variables disponibles à la date d'origine, l'estimand, le benchmark, le plan de validation, les critères de succès/échec et les explications concurrentes. Si les données ne permettent pas de distinguer les mécanismes, la conclusion doit rester descriptive ou être déclarée non testable.

## 9. Ordre de travail recommandé

1. Faire l'inventaire des concepts, variables et travaux déjà présents dans le dépôt afin d'éviter les doublons.
2. Construire une matrice bibliographique structurée : mécanisme, discipline, résultats établis, controverses, mesures, limites et DOI/source.
3. Définir un dictionnaire de variables historiques, sociales et culturelles avec provenance, échelle, période de validité et niveau d'observation.
4. Auditer la comparabilité temporelle et interpopulationnelle avant toute fusion.
5. Ajouter au PPM les diagnostics de stabilité, d'hétérogénéité et de rupture seulement après spécification mathématique, tests unitaires et benchmarks adversariaux.
6. Tester d'abord sur données synthétiques pour vérifier le comportement logiciel, puis sur données réelles licites pour évaluer les performances empiriques.
7. Répliquer les résultats sur une source/population indépendante et documenter les résultats nuls.
8. Mettre à jour le manuscrit seulement à partir des niveaux de preuve réellement obtenus.

## 10. Littérature initiale vérifiée

Cette liste constitue un point de départ, non une revue systématique exhaustive.

- Nunn, N. (2009). “The Importance of History for Economic Development.” *Annual Review of Economics*, 1, 65–92. https://doi.org/10.1146/annurev.economics.050708.143336
- Nunn, N. (2012). “Culture and the Historical Process.” *Economic History of Developing Regions*, 27(S1), 108–126. https://doi.org/10.1080/20780389.2012.657958
- Spolaore, E. & Wacziarg, R. (2013). “How Deep Are the Roots of Economic Development?” *Journal of Economic Literature*, 51(2), 325–369. https://doi.org/10.1257/jel.51.2.325
- Bisin, A. & Verdier, T. (2023). “Advances in the Economic Theory of Cultural Transmission.” *Annual Review of Economics*, 15, 63–89. https://doi.org/10.1146/annurev-economics-090622-100258
- Giuliano, P. & Nunn, N. (2021). “Understanding Cultural Persistence and Change.” *Review of Economic Studies*, 88(4), 1541–1581. https://doi.org/10.1093/restud/rdaa074
- Acemoglu, D., Egorov, G. & Sonin, K. (2020). “Institutional Change and Institutional Persistence.” NBER Working Paper 27852. https://doi.org/10.3386/w27852
- Bell, A. (2020). “Age period cohort analysis: a review of what we should and shouldn’t do.” *Annals of Human Biology*, 47(2), 208–217. https://doi.org/10.1080/03014460.2019.1707872
- Rohrer, J. M. (2025). “Thinking Clearly About Age, Period, and Cohort Effects.” *Advances in Methods and Practices in Psychological Science*. https://doi.org/10.1177/25152459251342750

La littérature indique que l'histoire, les institutions, les normes et la transmission culturelle sont déjà des domaines de recherche établis. Elle justifie leur examen dans Psychobusiness, mais ne prouve ni l'originalité ni la validité du PPM.

## 11. Décisions et limites à conserver

- Ne pas créer une variable « culture » agrégée sans théorie de mesure et validation.
- Ne pas interpréter automatiquement une différence générationnelle comme un effet de cohorte ou un changement culturel.
- Ne pas inférer les croyances individuelles à partir d'indicateurs nationaux.
- Ne pas confondre persistance, inertie, dépendance au sentier et causalité historique.
- Ne pas traiter un choc daté comme une rupture comportementale sans mesure avant/après et explications concurrentes.
- Ne pas présenter les simulations adversariales comme une validation empirique.
- Ne pas revendiquer de supériorité du PPM avant une comparaison indépendante, temporelle et répliquée.

**Conclusion :** la dimension historique, socio-économique et culturelle doit être intégrée comme un axe structurant de recherche et de mesure. Elle élargit les conditions de validité à examiner ; elle n'autorise pas à élargir indéfiniment le modèle ni à revendiquer une nouvelle théorie avant tests.