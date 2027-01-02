# Spécification opérationnelle M0–M3 de Psychobusiness PPM V2

**Statut :** spécification de travail, non gelée.  
**Exécution empirique :** bloquée.  
**Configuration machine :** `config/ppm_v2_model_ladder_v1.json`

## 1. Logique de comparaison

La comparaison doit mesurer l'apport incrémental des informations psychologiques, et non seulement comparer quatre noms de modèles. Les modèles forment une échelle emboîtée :

- M0 : histoire de la cible ;
- M1 : M0 + informations économiques conventionnelles ;
- M2 : M1 + moyenne des attentes psychologiques ;
- M3 : M2 + caractéristiques de la distribution des attentes.

Ainsi, M1 contre M0 teste l'apport des variables économiques ; M2 contre M1 teste l'apport de la moyenne psychologique ; M3 contre M2 teste l'apport de l'hétérogénéité/distribution au-delà de la moyenne. Le résultat décisif pour l'ambition spécifique de Psychobusiness est l'amélioration robuste de M3 par rapport à M2 et aux meilleurs benchmarks, sur des origines strictement hors échantillon.

## 2. Définition des modèles

Soit (Y_{t+h}) la cible observée à l'horizon (h), (H_t) l'information historique de la cible disponible à l'origine, (E_t) les covariables économiques disponibles à cette origine, (P_t) les distributions de probabilités déclarées par les répondants et (D_t) les caractéristiques distributionnelles construites à partir de (P_t).

[
egin{aligned}
M0 &: widehat{Y}_{t+h}=f_0(H_t)\
M1 &: widehat{Y}_{t+h}=f_1(H_t,E_t)\
M2 &: widehat{Y}_{t+h}=f_2(H_t,E_t,overline{P}_t)\
M3 &: widehat{Y}_{t+h}=f_3(H_t,E_t,overline{P}_t,D_t)
end{aligned}
]

Les fonctions (f_j) ne sont pas encore verrouillées. Une régression linéaire régularisée directe est une famille candidate, pas une décision finale. Les hyperparamètres et transformations devront être choisis exclusivement dans des validations chronologiques imbriquées du segment de développement.

## 3. Ce qui entre dans les variables psychologiques

### M2 : niveau moyen

Le candidat est l'espérance moyenne pondérée des répondants, construite à partir des probabilités affectées aux classes de réponse. Elle exige une table officielle de représentants de classes, notamment pour les classes ouvertes. Sans table authentifiée et analyse de sensibilité aux queues de distribution, cette espérance ne peut pas être calculée de façon défendable.

### M3 : structure de la distribution

Le petit ensemble candidat comprend :

- variance pondérée entre répondants de l'espérance individuelle ;
- entropie moyenne intra-individuelle ;
- entropie de la distribution moyenne de la population ;
- écart de désaccord de Jensen–Shannon, défini comme entropie agrégée moins entropie individuelle moyenne pondérée.

Attention aux interprétations : l'écart de Jensen–Shannon mesure une forme de désaccord informationnel entre distributions individuelles et distribution agrégée. Il ne mesure pas automatiquement la polarisation. L'effectif efficace de Kish est un contrôle de qualité d'échantillonnage, pas une caractéristique psychologique. La concentration d'influence n'est pas incluse faute de mesure validée.

## 4. Pourquoi cette progression est testable

La progression emboîtée permet de répondre à trois questions distinctes :

1. Les variables économiques améliorent-elles la prévision au-delà de l'inertie de la cible ?
2. Les attentes moyennes des individus apportent-elles une information supplémentaire ?
3. La forme de la distribution des attentes apporte-t-elle une information supplémentaire au-delà de leur moyenne ?

Une association de M3 avec la cible ne suffit pas. Il faut que le gain soit observé sur des origines futures, qu'il soit comparé sur les mêmes origines et qu'il résiste aux benchmarks, aux choix raisonnables de fenêtres et aux périodes atypiques.

## 5. Prudence sur le nombre d'origines

Les 51 vagues mensuelles calendaires précédemment inventoriées ne représentent pas 51 origines certifiées. Les six dates de diffusion candidates ne sont pas encore six origines empiriques certifiées. Après exclusions, fenêtres d'entraînement minimales et réserve finale chronologique, le nombre d'origines disponibles pourrait être très faible.

Il serait donc scientifiquement dangereux d'ajouter de nombreux prédicteurs ou d'utiliser un grand nombre d'hyperparamètres. La complexité doit rester proportionnée au nombre effectif d'origines indépendantes. Les horizons qui se chevauchent créent une dépendance temporelle supplémentaire.

## 6. Deux cibles comportementales à ne pas confondre

Le protocole comparatif distingue le HICP France à douze mois et C6120 à la vague suivante. Le fichier de configuration des résultats secondaires identifie toutefois C1120, l'attente individuelle ouverte concernant les prix. Ces variables ne sont pas interchangeables :

- C6120 : attente de dépenses des ménages ;
- C1120 : attente individuelle ouverte concernant les prix.

Aucune ne doit être substituée à l'autre par commodité. La cible comportementale doit être décidée et justifiée avant le gel du protocole. Les analyses HICP et CES comportementales resteront des pistes séparées.

## 7. Conditions avant gel

La spécification ne sera considérée comme gelée qu'après :

1. choix formel des cibles et résolution C6120/C1120 ;
2. authentification des vintages CES et des dates de diffusion ;
3. vérification du dictionnaire, de la formulation, des poids et des règles de recodage ;
4. définition et gel des représentants de classes et des tests de sensibilité ;
5. liste des variables économiques avec leurs dates de disponibilité ;
6. audit de la taille effective de l'échantillon temporel ;
7. choix de l'estimateur, de la grille de réglage, de la fenêtre minimale et du seuil de gain pratique ;
8. gel et archivage du protocole avant accès au holdout final.

**Conclusion méthodologique :** M0–M3 sont désormais définis comme une architecture comparative cohérente. Ils ne constituent pas encore quatre modèles empiriques prêts à être estimés. La démonstration de Psychobusiness dépendra de la capacité de M2 et surtout M3 à apporter un gain prédictif incrémental, stable et reproductible, sans fuite temporelle.
