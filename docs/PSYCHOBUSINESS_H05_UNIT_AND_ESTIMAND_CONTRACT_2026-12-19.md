# Psychobusiness — contrat d'unité d'analyse et d'estimand pour le test H05

**Date :** 19 décembre 2026  
**Statut :** spécification empirique préalable ; aucun accès aux microdonnées, aucune estimation et aucune validation empirique.  
**Base :** PR #63, audit d'originalité du PPM V2.  
**Objet :** résoudre le blocage G0 avant toute adaptation logicielle ou analyse H05.

## 1. Décision de périmètre

Le programme ne doit pas utiliser un seul moteur pour des estimands différents. Il faut distinguer :

- **Forecasting agrégé temporel :** une série ordonnée d'agrégats par période. Le moteur PPM V2 actuellement inspecté peut rester un prototype de cette classe, sous réserve de validation.
- **Prévision d'un comportement individuel ou rapporté au ménage :** plusieurs unités observées à plusieurs dates, avec identifiant d'unité, dépendance intra-unité, calendrier, attrition et plan d'enquête. Le moteur actuel ne prend pas en charge cette structure.
- **Prévision de nouveaux groupes ou contextes :** généralisation à des ménages, régions, pays ou vagues non vus. Cela exige une partition groupée ou externe distincte de la validation temporelle.

Ces problèmes ne sont pas interchangeables. Les scores obtenus sur une série synthétique agrégée ne répondent pas à la question H05 au niveau des ménages/répondants.

**Périmètre prioritaire proposé :** tester H05 comme prévision d'une demande de crédit autodéclarée ultérieure dans le Consumer Expectations Survey (CES), seulement si la documentation, l'accès légal et la structure longitudinale sont vérifiés. Cette priorité suit l'audit de faisabilité déjà documenté ; elle n'autorise pas encore l'analyse des données.

## 2. Unité d'analyse : formulation prudente

La documentation CES auditée décrit un identifiant stable de répondant (`A0010`) et un résultat `Q4011_1-11` portant sur les demandes de crédit du ménage au cours des trois mois précédents.

L'unité d'analyse proposée est donc **l'unité de répondant CES à laquelle est rattachée une déclaration de comportement du ménage**. Il ne faut pas la renommer automatiquement « panel de ménages » : la documentation doit confirmer si l'identifiant suit le répondant, le ménage, ou un répondant substitué au sein du ménage au fil des vagues.

Avant toute jointure, vérifier officiellement :
1. la sémantique exacte et la stabilité de `A0010` entre modules et vagues ;
2. si le même répondant répond au nom du même ménage ;
3. les règles de remplacement, déménagement, scission/fusion de ménage et non-réponse ;
4. le calendrier d'interview et les périodes exactes couvertes par `Q4011` ;
5. les poids applicables à la cible prospective et l'existence éventuelle de poids longitudinaux.

Si l'unité n'est pas stable, l'estimand longitudinal individuel/ménage est **non admissible**. Une analyse de coupes répétées peut être étudiée séparément, mais elle ne doit pas être présentée comme prédiction des transitions des mêmes unités.

## 3. Cible candidate et estimand

### 3.1 Cible

Cible candidate : indicateur binaire de demande de crédit déclarée pendant la période de référence de la vague trimestrielle suivante. La variable source et son codage exact doivent être confirmés à partir du guide de la version téléchargée ; aucune modalité ne doit être supposée à partir du seul nom de variable.

### 3.2 Estimand candidat

Parmi les unités suivies et admissibles à la vague (t), estimer :

[
P(Y_{i,t+1}=1 mid X_{i,leq t},,Y_{i,t}=0,,S_{i,t}=1)
]

où :
- (i) est l'identifiant longitudinal officiellement confirmé ;
- (Y_{i,t+1}) est une demande de crédit déclarée sur la période de référence de la vague suivante ;
- (X_{i,leq t}) est l'information réellement disponible au plus tard à la date de prévision ;
- (Y_{i,t}=0) définit provisoirement un ensemble à risque sans demande récente ;
- (S_{i,t}=1) indique que l'unité est admissible et observable à l'origine.

Cet estimand est une prévision conditionnelle de déclaration de demande, pas un effet causal, une probabilité d'obtention de prêt, une mesure de solvabilité ou un indicateur de bien-être.

### 3.3 Conditions temporelles bloquantes

- Démontrer que la période de référence de (t+1) commence après l'origine de prévision de (t).
- Vérifier les dates exactes d'entretien et les chevauchements éventuels des fenêtres « trois derniers mois ».
- Écarter toute variable de (t+1), toute information publiée après l'origine et toute variable rétrospective qui fuit la cible.
- Fixer l'horizon (une vague trimestrielle) et le protocole d'actualisation avant estimation.
- Ne pas assimiler des réponses répétées de coupe transversale à des transitions longitudinales.

Si ces conditions ne peuvent pas être établies, H05 n'est pas testable selon cet estimand dans la version CES concernée.

## 4. Modèles de référence adaptés à une cible binaire

Le moteur PPM V2 actuellement audité minimise une perte quadratique pour des cibles continues et n'est pas directement le moteur adéquat pour une cible binaire. Le group lasso multi-sorties n'est pas requis pour une seule cible.

Le comparateur empirique devra être un moteur distinct et adapté au résultat :

| Niveau | Modèle | Fonction |
|---|---|---|
| B0 | Prévalence historique / prévalence au train | Référence nulle probabiliste |
| B1 | Régression logistique avec covariables économiques et démographiques | Benchmark de base |
| B1R | Logistique régularisée (Ridge ou Elastic Net) | Contrôle du surajustement |
| B2 | B1 augmenté des items psychosociaux préspécifiés | Test de valeur ajoutée |
| B3 | Interactions préspécifiées seulement si mécanisme justifié | Test secondaire |
| B4 | Benchmark externe adapté, par exemple modèle de durée ou approche de survie si les dates et événements le permettent | Comparaison conditionnelle à la structure des données |

ARIMA/ETS ne sont pas des comparateurs naturels pour un événement binaire individuel ; ils ne seront pertinents que pour une cible agrégée temporelle construite séparément et avec un estimand différent. Le group lasso multi-sorties actuel ne sera pas imposé à ce test.

## 5. Prédicteurs : séparation stricte

### 5.1 Benchmark économique/démographique

À sélectionner uniquement parmi les variables présentes et disponibles à l'origine de prévision : demandes antérieures, revenu/ressources, emploi, dette/liquidité, statut résidentiel, âge, éducation, composition du ménage, accès au crédit, pays et vague. La disponibilité et la fréquence de chaque variable doivent être vérifiées.

### 5.2 Bloc psychosocial candidat

L'audit documentaire a identifié notamment :
- `B4050` : item de choix face au risque ;
- `B4020` : horizon de planification déclaré ;
- `B4100` : confiance généralisée.

Ils doivent rester des items observés séparés. Aucun score latent, trait stable, facteur général ou indice « Psychobusiness » n'est présumé valide. La formulation, l'échelle, le répondant, la fréquence, les valeurs manquantes et la stabilité inter-vagues doivent être audités.

### 5.3 Disponibilité temporelle

Chaque prédicteur doit être accompagné d'une date de collecte et d'une date de disponibilité. Un item de fond recueilli seulement à l'entrée du panel peut être utilisé comme caractéristique initiale si le contrat le prévoit ; il ne doit pas être artificiellement répliqué comme mesure trimestrielle actualisée.

## 6. Validation et métriques

La validation doit imiter l'usage futur :

1. Origines temporelles externes ordonnées, entraînement sur le passé uniquement.
2. Réglage des hyperparamètres à l'intérieur du train externe.
3. Comparaison B1/B1R/B2 sur exactement les mêmes unités et origines admissibles.
4. Groupement par identifiant pour empêcher qu'une unité soit répartie entre entraînement et test d'une même validation destinée à de nouvelles unités.
5. Si la cible et l'estimand visent les mêmes unités suivies, autoriser les historiques antérieurs de l'unité uniquement lorsqu'ils seraient réellement disponibles à l'origine.
6. Une période ou un échantillon externe non consulté pour la validation finale, si les effectifs et la structure le permettent.

Métriques principales à préspécifier :
- log loss ;
- score de Brier ;
- calibration globale et par groupes pertinents ;
- discrimination (AUC) comme mesure secondaire ;
- PR-AUC si la classe positive est rare ;
- différences appariées de perte entre B1 et B2, avec incertitude adaptée aux unités et au plan d'enquête.

Ne pas utiliser l'accuracy brute comme critère principal en cas de déséquilibre de classes. Rapporter la prévalence, la couverture, l'attrition, les exclusions, les effectifs effectifs et les performances par vague. Les poids ne doivent être utilisés que selon leur documentation et l'estimand visé ; ne pas inventer de poids longitudinaux.

## 7. Attrition, sélection et transportabilité

L'échantillon de répondants présents à (t) et (t+1) peut différer de la population initiale. Documenter :
- taux de réapparition par vague ;
- profils des répondants perdus et conservés ;
- raisons connues de non-réponse ;
- changements de répondant et de ménage ;
- éventuelle correction d'attrition, seulement si elle est justifiée et estimable ;
- sensibilité aux cas complets et aux pondérations autorisées.

Une performance sur le sous-échantillon apparié ne doit pas être généralisée automatiquement à l'ensemble de la population CES, ni à Togo ou à d'autres pays.

## 8. Architecture logicielle requise — sans implémentation prématurée

Si l'admissibilité est confirmée, créer un module séparé, par exemple `research_architecture/predictive_mathematics/panel_binary_forecast.py`, avec :
- clé d'unité opaque et date/vague, sans identité directe ;
- validation des doublons unité-vague et de l'ordre temporel ;
- contrat explicite de période de référence et d'origine ;
- séparation des plis temporels et des groupes ;
- prétraitement ajusté dans les plis d'entraînement ;
- modèles logistiques B0–B3 et métriques probabilistes ;
- contrôles de fuite, attrition, données manquantes et poids ;
- sorties agrégées et manifestes de reproductibilité sans microdonnées.

Ne pas modifier `multivariate_engine.py` pour lui faire artificiellement jouer le rôle d'un moteur de panel binaire. Ne pas modifier les analyses confirmatoires WPIV/CES. Ne pas écrire de tests qui supposent des résultats empiriques : les tests synthétiques devront porter sur les contrats, les fuites, les plis, les métriques et les cas limites uniquement.

## 9. Portée des données et autorisations

L'audit CES déjà versionné indique une restriction d'usage scientifique/non commercial. Avant d'obtenir ou de traiter les microdonnées pour des résultats destinés à un livre, logiciel ou produit payant, demander une clarification écrite à la BCE sur l'utilisation des résultats dérivés et les conditions de diffusion. L'absence de réponse ne vaut pas autorisation.

Aucune microdonnée, donnée personnelle, clé, secret ou identifiant individuel ne doit être téléversé dans GitHub ou dans un espace non autorisé. L'analyse ne commence qu'après vérification des droits, du stockage et de l'accès.

Afrobarometer Togo R10 reste transversal et exploratoire ; il ne permet pas ce test prospectif. Aucune PSU/strate ne sera simulée. EHCVM reste une source de réplication possible seulement après authentification officielle de l'unité suivie, des identifiants et du plan de sondage.

## 10. Portes de décision (gates)

| Gate | Preuve exigée | Si échec |
|---|---|---|
| G0.1 Unité | Sémantique officielle et stabilité de l'identifiant | Pas de panel longitudinal ; revoir l'estimand |
| G0.2 Temps | Origine et fenêtre de cible non chevauchantes | Pas de prévision t vers t+1 |
| G0.3 Cible | Codage, répondant, période et transitions vérifiés | Cible non admissible |
| G0.4 Accès | Autorisation d'usage, stockage et diffusion clarifiés | Pas d'accès ni d'analyse |
| G0.5 Échantillon | Attrition, effectifs et poids documentés | Restreindre la population ou abandonner |
| G0.6 Mesure | Items et disponibilité temporelle vérifiés | Retirer ou reclasser le prédicteur |
| G0.7 Modèle | Benchmarks binaires, plis et métriques préspécifiés | Pas d'estimation confirmatoire |

Le passage des gates G0 ne valide pas H05. Il autorise seulement la construction d'un protocole d'analyse admissible.

## 11. Conclusion

Le test prioritaire de valeur ajoutée doit être formulé comme une prévision prospective d'un comportement rapporté au niveau du ménage, rattaché à une unité CES stable seulement si cette stabilité est officiellement confirmée. Le moteur temporel actuel ne peut pas exécuter ce test tel quel. Une architecture binaire longitudinale distincte sera nécessaire si les portes d'admissibilité sont franchies.

Cette spécification est un contrat préalable, non un résultat empirique, une preuve de validité des items ou une revendication d'originalité. Si le CES ne satisfait pas les gates, le résultat à conserver sera « H05 non testable dans cette source sous cet estimand », et non une substitution opportuniste par des données transversales.

Aucune microdonnée, donnée personnelle, secret ou identifiant individuel n'est inclus. Aucun code PPM ni aucune analyse confirmatoire WPIV/CES n'a été modifié.
