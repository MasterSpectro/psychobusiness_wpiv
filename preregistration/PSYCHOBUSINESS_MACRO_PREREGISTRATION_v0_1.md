# Psychobusiness — protocole macroéconomique préenregistrable

**Version 0.1 — projet de préenregistrement méthodologique**  
**Date de rédaction : 13 décembre 2026**  
**Auteur : Tété Etonam Kondo**  
**Statut : protocole de travail ; non encore enregistré et test confirmatoire non autorisé**

## 1. Objet et portée

Ce protocole teste une proposition limitée : les caractéristiques de la distribution des anticipations d'inflation des ménages — l'incertitude individuelle moyenne et le désaccord entre répondants — apportent-elles une information prédictive sur l'activité économique qui n'est pas contenue dans la moyenne des anticipations, les variables macroéconomiques conventionnelles et les indicateurs de confiance existants ?

Le test porte sur une relation prédictive, non sur un effet causal. Une amélioration de prévision ne démontrera ni un mécanisme psychologique particulier ni la validité d'un indice psychologique général. Le vecteur psychologique est limité, pour ce premier test, à deux composantes : (U_t) et (D_t). La confiance institutionnelle, les connaissances financières, les réseaux sociaux et tout score global sont exclus du test primaire.

## 2. Statut des données et séparation exploratoire/confirmatoire

Les vagues CES jusqu'à la vague 81 ont déjà été explorées dans les travaux WPIV et multivariés. Toute analyse de ces vagues, y compris une nouvelle spécification macroéconomique, sera étiquetée **exploratoire/rétrospective**. Elle ne pourra pas être présentée comme confirmation indépendante.

Le test confirmatoire utilisera exclusivement des vagues CES postérieures à la vague 81 qui n'auront pas été examinées lors du choix des spécifications, ou une nouvelle collecte indépendante. La date de gel du présent protocole, les versions des données, les scripts, les empreintes cryptographiques et les exclusions seront consignés avant l'ouverture des résultats confirmatoires. Le dépôt sous embargo est préférable ; à défaut, publier un horodatage public du protocole sans données confidentielles.

Les onze pays CES ne seront pas considérés comme onze expériences indépendantes : les chocs européens communs et les dépendances temporelles seront explicitement pris en compte. La composition exacte de la cohorte primaire sera déterminée par un audit de comparabilité effectué sans examiner les relations entre prédicteurs psychologiques et résultat. Aucun pays ne sera inclus si les mesures (U_t) et (D_t), les poids ou la période ne sont pas suffisamment comparables.

## 3. Population, unité et fréquence

- **Population cible :** ménages adultes couverts par la CES dans les pays retenus par le contrôle de comparabilité.
- **Unité d'analyse primaire :** pays-mois.
- **Fréquence :** mensuelle.
- **Source des prédicteurs :** microdonnées CES, modules mensuels et variables documentées dans le guide officiel applicable à chaque vague.
- **Source du résultat :** Eurostat, jeu `sts_trtu_m`, volume des ventes du commerce de détail (NACE Rev. 2, G47), mensuel. La sélection primaire visée est l'indice de volume, données corrigées des variations saisonnières et calendaires (`S_ADJ=CA`), unité d'indice (`UNIT=I21` si cette modalité est confirmée dans le dictionnaire de données de la version téléchargée). Les dimensions exactes seront gelées après export de la structure du jeu.
- **Horizon primaire :** un mois ((h=1)).
- **Horizon secondaire :** trois mois ((h=3)); il sera soumis à correction de multiplicité avec le test primaire.

L'indice de volume des ventes au détail est retenu comme résultat d'activité externe à la CES. Il ne mesure pas toute l'activité économique et ne doit pas être décrit comme tel.

## 4. Définitions opérationnelles des prédicteurs

### 4.1 Incertitude individuelle (U_{c,t})

Pour le répondant (i), pays (c), vague (t), soit (p_{i,k,t}) la probabilité déclarée pour la catégorie d'inflation (k), après harmonisation documentée des modalités des instruments successifs.

L'entropie normalisée individuelle est :

[
u_{i,t}=-\frac{1}{\log K}\sum_{k=1}^{K}p_{i,k,t}\log(p_{i,k,t}),
\qquad 0\log 0:=0.
]

La mesure agrégée est la moyenne pondérée par le poids mensuel officiel (w_{i,t}) :

[
U_{c,t}=\frac{\sum_{i\in(c,t)}w_{i,t}u_{i,t}}
{\sum_{i\in(c,t)}w_{i,t}}.
]

La valeur de (K), la table de correspondance des classes, le traitement des réponses invalides et les règles de renormalisation doivent être validés à partir des libellés officiels avant le gel final. Aucune probabilité manquante ne sera imputée par redistribution silencieuse. Les observations dont la distribution ne satisfait pas les règles de validité préétablies seront exclues et comptabilisées.

### 4.2 Désaccord (D_{c,t})

Soit (x_{i,t}) l'anticipation ponctuelle d'inflation du répondant, issue de la variable CES officielle correspondante. Le désaccord est l'écart-type pondéré transversal :

[
\mu_{c,t}=\frac{\sum_iw_{i,t}x_{i,t}}{\sum_iw_{i,t}},
\qquad
D_{c,t}=\sqrt{\frac{\sum_iw_{i,t}(x_{i,t}-\mu_{c,t})^2}
{\sum_iw_{i,t}}}.
]

La moyenne (\mu_{c,t}) est incluse dans les modèles de référence et augmentés. (D_{c,t}) n'est donc pas interprété comme un simple niveau moyen d'anticipation. Une mesure alternative (IQR pondéré) sera réservée à la robustesse et ne remplacera pas la mesure primaire après examen des résultats.

### 4.3 Composition (G_{c,t})

(G_{c,t}) comprend les parts pondérées des catégories de revenu et d'âge documentées et comparables dans chaque vague. Pour chaque variable catégorielle, une modalité de référence est omise afin d'éviter la colinéarité parfaite. Les changements de nomenclature, les non-réponses et les catégories non comparables sont documentés avant estimation.

### 4.4 Variables conventionnelles (X_{c,t})

Le vecteur (X_{c,t}) comprend, selon disponibilité et comparabilité documentées : (i) les retards de `sts_trtu_m` (même série et dimensions que le résultat), (ii) l'IPCH mensuel `prc_hicp_minr` (indice all-items ou taux annuel, choix unique à geler avant analyse), (iii) le taux de chômage mensuel `une_rt_m` (total, deux sexes, total âge, désaisonnalisé), (iv) l'indicateur de confiance des consommateurs dans `ei_bsco_m` (balance, indicateur CCI ; ajustement saisonnier à geler), et (v) la moyenne pondérée des anticipations ponctuelles d'inflation (\\mu_{c,t}).

Les transformations sont fixées avant estimation : croissance mensuelle du commerce de détail en différence logarithmique multipliée par 100 ; inflation et chômage en taux/variation selon leur définition officielle ; confiance dans son échelle publiée. Les variables continues sont standardisées à l'aide des seules moyennes et écarts-types de l'échantillon d'entraînement à chaque origine de prévision. Aucune transformation ne sera choisie en fonction des résultats hors échantillon.

## 5. Résultat et estimand

Soit (R_{c,t}) l'indice du volume du commerce de détail. Le résultat primaire est :

[
Y_{c,t+1}=100\,[\log(R_{c,t+1})-\log(R_{c,t})].
]

Le résultat secondaire à trois mois est :

[
Y_{c,t+3}=100\,[\log(R_{c,t+3})-\log(R_{c,t})].
]

L'estimand principal est le gain de performance prédictive hors échantillon obtenu en ajoutant (U) et (D) au benchmark conventionnel, sur les mêmes pays, dates et observations évaluables. Il ne s'agit pas d'un effet causal de l'incertitude ou du désaccord sur les ventes.

## 6. Hypothèses et modèles

### H1 — Information prédictive conjointe

L'ajout simultané de (U_{c,t}) et (D_{c,t}) au benchmark (M_0) réduit la perte prédictive hors échantillon.

- (M_0) : (Y_{c,t+h}=f(X_{c,t},G_{c,t})+\varepsilon_{c,t+h}).
- (M_1) : (Y_{c,t+h}=f(X_{c,t},G_{c,t},U_{c,t},D_{c,t})+\varepsilon_{c,t+h}).

### H2 — Information distincte

Chacune des deux composantes apporte une information incrémentale conditionnellement à l'autre.

- (M_U) : (M_0+U_{c,t}+D_{c,t}) moins (D_{c,t}), soit (M_0+U_{c,t}).
- (M_D) : (M_0+D_{c,t}).
- Les comparaisons primaires conditionnelles sont (M_0+U) contre (M_0), puis (M_0+U+D) contre (M_0+U) pour le gain propre de (D). Le gain propre de (U) en présence de (D) est aussi rapporté par (M_0+D) contre (M_0+U+D).

H2 est considérée comme soutenue uniquement si les deux composantes démontrent une contribution incrémentale selon les critères préétablis ; un seul succès ne validera pas l'affirmation conjointe.

### H3 — Dégradation conditionnelle de l'information de la moyenne

L'hypothèse exploratoire H3 affirme que la relation prédictive entre la moyenne des anticipations et l'activité dépend du niveau de désaccord. Le modèle ajoute (\mu_{c,t}\times D_{c,t}). Le test portera sur l'amélioration prédictive hors échantillon par rapport au modèle sans interaction. Le coefficient d'interaction sera rapporté avec son intervalle d'incertitude, sans interprétation causale. H3 ne sera pas fusionnée avec H1/H2 dans la décision primaire.

## 7. Protocole temporel hors échantillon

1. Les observations sont ordonnées chronologiquement ; aucun découpage aléatoire n'est autorisé.
2. Une fenêtre initiale d'estimation de 48 mois est conservée comme hypothèse de travail de la note initiale. Sa suffisance sera examinée par simulation de puissance avant le gel définitif ; elle ne sera pas raccourcie après examen des résultats.
3. Les prévisions sont produites par fenêtre croissante (expanding window), à chaque origine mensuelle admissible.
4. Pour chaque origine, seules les données qui auraient effectivement été publiées à cette date sont utilisables. Les dates de terrain CES, de disponibilité des microdonnées, de publication Eurostat et les millésimes/vintages sont archivés.
5. Si les vintages historiques ne sont pas disponibles, l'analyse sera qualifiée de pseudo-temps-réel et non de véritable prévision en temps réel.
6. Les horizons (h=1) et (h=3) sont définis à partir de l'origine de prévision, pas de la date de téléchargement. Les observations dont les prédicteurs n'étaient pas encore publiés à l'origine sont exclues selon une règle identique pour tous les modèles.
7. Tous les modèles comparés utilisent les mêmes dates, pays, observations et informations disponibles.

La date de départ confirmatoire est la première vague postérieure à 81 répondant aux critères de comparabilité et de disponibilité temporelle. La date de fin et le nombre minimal d'origines évaluables seront inscrits dans le registre avant le calcul des pertes hors échantillon.

## 8. Métriques et règles de décision

La métrique primaire est la RMSE hors échantillon. Pour chaque modèle augmenté (M_1), le gain relatif est :

[
Gain_{RMSE}=100\times\frac{RMSE(M_0)-RMSE(M_1)}{RMSE(M_0)}.
]

Un gain positif favorise le modèle augmenté. MAE et une mesure de performance probabiliste ne seront secondaires que si une prévision de densité est spécifiée avant le gel ; elles ne remplaceront pas la métrique primaire.

Pour les modèles emboîtés, le test de Clark–West sera utilisé lorsque ses conditions sont satisfaites. Les erreurs de prévision et les statistiques de comparaison seront corrigées pour la dépendance temporelle et le chevauchement des horizons (HAC approprié). Pour (h=3), le chevauchement est explicitement pris en compte. Les comparaisons multiples confirmatoires seront corrigées par la méthode de Holm à un risque familial de 5 %.

**Décision :**
- **Soutenue :** gain RMSE positif, test corrigé significatif au seuil familial de 5 %, et intervalle d'incertitude compatible avec un gain prédictif non nul.
- **Non soutenue dans le domaine étudié :** absence de gain statistiquement détectable et puissance préalablement jugée suffisante pour l'effet minimal pertinent.
- **Non concluante :** puissance insuffisante, intervalle trop large, trop peu d'origines de prévision, rupture de comparabilité ou disponibilité temporelle inadéquate.
- **Résultat fragile :** résultat qui disparaît dans une sensibilité préspécifiée essentielle (pondération, période, pays, vintage ou traitement des valeurs extrêmes).

Un seuil de gain pratique minimal ne sera pas fixé arbitrairement à 2 %. Il sera choisi avant le test confirmatoire à partir d'une justification substantielle et de la simulation de puissance ; la significativité statistique ne suffira pas à elle seule.

## 9. Simulation de puissance — exigence préalable

Les chiffres de puissance de la note du 13 décembre (4 000 répétitions, processus autorégressif et chocs gaussiens) sont considérés comme **préliminaires**, non comme une preuve de puissance du protocole final. Ils doivent être reproduits à partir d'un script archivé et audité.

La simulation finale devra reproduire : (i) la longueur effective des séries et les dates manquantes, (ii) l'autocorrélation et la corrélation entre (U), (D), la moyenne et (X), (iii) les chocs communs entre pays, (iv) l'hétéroscédasticité et les ruptures plausibles, (v) les retards de publication, (vi) la fenêtre initiale et la procédure d'estimation réellement retenues, et (vii) la correction de Holm. Elle estimera le taux d'erreur de type I sous absence d'effet, la puissance pour plusieurs gains prédéfinis et la couverture des intervalles. Le code, la graine aléatoire, le nombre de réplications et les résultats seront archivés avant le test confirmatoire. Aucune conclusion « non soutenue » ne sera autorisée si la puissance est insuffisante.

## 10. Benchmarks prédictifs obligatoires

Les modèles psychologiques seront comparés à des benchmarks identiques en échantillon et en date :
1. prévision naïve sans changement (référence descriptive) ;
2. modèle autorégressif du seul résultat ;
3. modèle macroéconomique conventionnel (X) ;
4. modèle conventionnel enrichi de la moyenne des anticipations et de la composition (G) (benchmark principal (M_0)) ;
5. modèle augmenté (M_1) avec (U) et (D).

Les variables et retards exacts de chaque benchmark seront listés dans le fichier de spécification machine-readable avant le gel. Aucun benchmark ne sera retiré parce qu'il donne de meilleures performances.

## 11. Robustesses préspécifiées

- pondération CES officielle contre estimation non pondérée ;
- écart-type pondéré primaire contre IQR pondéré alternatif pour (D) ;
- traitement des valeurs extrêmes selon règles fixes (bornes officielles, puis sensibilité winsorisée uniquement si préspécifiée) ;
- période pré-COVID / COVID / post-COVID comme diagnostics descriptifs, sans choisir les ruptures à partir des résultats ;
- estimations par pays et leave-one-country-out, présentées comme diagnostics d'hétérogénéité et non comme onze réplications indépendantes ;
- exclusion successive d'un pays et contrôle de l'influence d'un épisode extrême ;
- spécification avec et sans l'indicateur de confiance de la Commission, afin de mesurer l'information au-delà du sentiment conventionnel ;
- contrôle des révisions statistiques et des millésimes lorsque disponibles.

Toutes les analyses supplémentaires (asymétrie, polarisation, autres indices, autres résultats, autres horizons, interactions non prévues) seront étiquetées exploratoires.

## 12. Audit de comparabilité et critères d'arrêt

Avant tout test, l'équipe doit valider et archiver :
- les libellés officiels, codes, modalités et changements de questionnaire des variables CES ;
- la table de correspondance des classes probabilistes et la valeur de (K) ;
- les poids corrects, identifiants, doublons, valeurs spéciales et taux de réponse ;
- la couverture pays-vague et les tailles d'échantillon effectives ;
- la définition exacte des séries Eurostat, leurs codes, ajustements saisonniers, unités et révisions ;
- les dates de disponibilité des données à chaque origine ;
- la cohérence des calendriers CES/Eurostat.

Le test confirmatoire est suspendu si la comparabilité des mesures (U) ou (D) n'est pas démontrée, si les poids sont absents/incompatibles, si la disponibilité des données ne permet pas une chronologie crédible, ou si le nombre d'origines évaluables ne permet pas la puissance préspécifiée. Les règles d'exclusion sont appliquées sans consulter les résultats des hypothèses.

## 13. Transparence, reproductibilité et confidentialité

Le dépôt contiendra le protocole, les scripts, les configurations, les dictionnaires de variables, les empreintes des fichiers sources, les manifestes de versions, les journaux d'exécution et des résultats agrégés. Aucune microdonnée CES, aucun identifiant de répondant, ni aucun résidu individuel ne sera publié. Les écarts entre le protocole et l'analyse réalisée seront listés et justifiés ; aucune modification postérieure au gel ne sera présentée comme préenregistrée.

## 14. Points à verrouiller avant enregistrement

Le présent document fixe les choix conceptuels et la logique de test, mais les éléments suivants doivent être résolus par audit documentaire et simulation, sans regarder les résultats confirmatoires :

1. confirmer la table exacte d'harmonisation des distributions probabilistes et le nombre (K) ;
2. choisir la cohorte primaire (pays et période commune) à partir de la seule comparabilité des mesures ;
3. confirmer les dimensions Eurostat exactes et les millésimes/vintages disponibles : `sts_trtu_m`, `prc_hicp_minr`, `une_rt_m`, `ei_bsco_m` ;
4. fixer le nombre minimal d'origines hors échantillon et le gain minimal pertinent à partir de la simulation ;
5. reproduire et auditer la simulation de puissance initiale ;
6. écrire et tester le fichier machine-readable des variables, retards, transformations, exclusions et comparaisons ;
7. horodater et déposer la version finale avant l'accès aux vagues confirmatoires.

**Règle de clôture :** jusqu'à validation de ces sept points et dépôt horodaté, ce document est un projet de protocole préenregistrable, pas un préenregistrement accompli. Aucune vague CES déjà explorée jusqu'à 81 ne peut être requalifiée en échantillon confirmatoire.
