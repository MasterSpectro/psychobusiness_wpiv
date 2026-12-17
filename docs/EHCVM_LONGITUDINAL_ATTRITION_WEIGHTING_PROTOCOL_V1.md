# Protocole EHCVM de chaînage, attrition et pondération longitudinale — V1

**Date :** 17 décembre 2026  
**Population :** ménages EHCVM Togo 2018/19 et 2021/22  
**Statut :** protocole pré-analytique ; aucune pondération longitudinale calculée et aucun panel empirique validé.

## 1. Estimand et population cible

L'estimand primaire doit être choisi avant le calcul des poids :
- **transition parmi les ménages effectivement réinterrogés et appariés** : description conditionnelle au suivi réussi ;
- **transition dans la population cible des ménages éligibles de 2018/19** : nécessite correction de la sélection au suivi et hypothèses de non-réponse ;
- **variation de distribution entre deux coupes nationales** : utiliser les poids transversaux de chaque édition ; ce n'est pas un estimand de panel.

Ces trois résultats ne sont pas interchangeables. Le protocole longitudinal ne doit pas être appliqué à l'ensemble des 6 462 ménages de 2021/22 sans preuve d'une correspondance avec l'édition précédente.

## 2. Définition des états de suivi

Chaque ménage de la base initiale 2018/19 doit recevoir un statut exclusif et auditable :
1. retrouvé avec clé ancienne unique et cohérente ;
2. déclaré suivi mais clé ancienne absente ;
3. clé ancienne présente mais aucune correspondance dans la base initiale ;
4. correspondance multiple/ambiguë ;
5. ménage scindé, recomposé ou fusionné ;
6. ménage remplacé/non éligible selon règle officielle ;
7. refus/non-réponse/absence/échec d'interview ;
8. statut indéterminé.

La classification administrative `PanelHH` est une variable explicative du suivi, pas la preuve d'un appariement réussi. La continuité du logement (`s00q07e`) est distincte de l'identité du ménage et de l'identité du répondant.

## 3. Chaînage

1. Vérifier dans chaque édition l'unicité de `(grappe, menage, vague)`, puis la relation avec `hhid`.
2. Utiliser les anciens identifiants déclarés `s00q07f1/f2` comme candidat de liaison uniquement après validation des modalités de `s00q07d` et du questionnaire.
3. Vérifier correspondance exacte dans les deux directions et les collisions ; une relation 1:n ou n:1 doit être qualifiée, pas arbitrairement résolue.
4. Comparer la clé rappelée avec la couverture 2018/19, puis contrôler cohérence géographique et informations de composition, sans utiliser les coordonnées GPS pour créer une clé de substitution.
5. Distinguer continuité du ménage, continuité résidentielle, continuité de répondant et continuité des individus.
6. Geler la table de correspondance locale avec empreinte ; aucun identifiant ni microfichier n'est publié dans Git.

Aucun fuzzy matching n'est prévu dans l'analyse principale. Une éventuelle analyse probabiliste ferait l'objet d'un protocole séparé, avec vérité terrain, taux d'erreur et analyse de sensibilité.

## 4. Mesurer l'attrition

Construire le dénominateur à partir de tous les ménages éligibles 2018/19 définis par les règles officielles, et non à partir du nombre de ménages classés panel en 2021/22.

Rapporter :
- taux de suivi global et par vague saisonnière ;
- taux de correspondance exacte parmi les ménages éligibles ;
- taux de non-réponse et de non-localisation ;
- proportions de ménages scindés/recomposés/remplacés ;
- profils pondérés et non pondérés des suivis et non-suivis ;
- différences standardisées et distributions des variables initiales ;
- attrition par région, milieu, taille du ménage, caractéristiques du chef et niveau initial de bien-être.

Le mécanisme d'attrition est décrit comme MCAR, MAR conditionnellement aux covariables observées, ou potentiellement MNAR. La qualification ne doit pas être déduite d'un test statistique unique. Les raisons de sortie et les diagnostics de sélection doivent être discutés.

## 5. Pondération longitudinale : séquence proposée

Soit (w_{i0}) le poids transversal officiel de 2018/19 et (R_i=1) si le ménage initial est retrouvé et exploitable en 2021/22.

1. **Poids de base :** utiliser uniquement le poids officiel 2018/19 adapté à l'unité et à l'estimand.
2. **Modèle de réponse au suivi :** estimer (p_i=P(R_i=1mid X_{i0})) avec variables préexistantes au suivi, choisies a priori et documentées. Le modèle peut être logit pénalisé ou modèle flexible régularisé, mais son réglage doit être imbriqué.
3. **Poids ajusté :** (w_i^{L}=w_{i0}/hat p_i), uniquement si l'estimand et les hypothèses MAR conditionnelles sont défendables.
4. **Stabilisation :** (w_i^{S}=w_{i0}	imes Pr(R=1)/hat p_i), avec définition exacte de la probabilité marginale documentée.
5. **Calibration éventuelle :** caler sur des totaux de population fiables de la population longitudinale cible, jamais sur des marges non compatibles avec la population suivie.
6. **Troncature :** préspécifier seuils/quantiles et comparer non tronqué, tronqué et stabilisé ; rapporter poids extrêmes, coefficient de variation et Kish (n_{eff}=(sum w)^2/sum w^2).
7. **Sensibilité MNAR :** scénarios de décalage (delta adjustment), bornes ou modèles de sélection ; la pondération inverse seule ne corrige pas un MNAR non ignorable.
8. **Variance :** tenir compte des strates et PSU d'origine et des éventuelles dépendances de suivi. Les poids longitudinaux ne créent pas à eux seuls les variables de plan manquantes.

Ne pas multiplier deux poids déjà ajustés sans établir leur décomposition. Ne pas utiliser `PanelHH` ou le champ `panel` du fichier de poids comme multiplicateur. Ne pas prendre le poids 2021/22 transversal pour poids de panel sans documentation officielle.

## 6. Diagnostics obligatoires

- positivité : distributions de (hat p_i), support commun, cellules sans suivis ;
- équilibre : différences standardisées avant/après ajustement ;
- extrêmes : min, max, quantiles, coefficient de variation, Kish ;
- robustesse : poids de base, inverse-probabilité stabilisé, troncature alternative ;
- modèle : calibration des probabilités de suivi et validation hors échantillon ;
- sensibilité : MNAR et spécifications alternatives ;
- résultats : comparaison des estimations pondérées et non pondérées, avec limites d'interprétation.

## 7. Limites et critères d'arrêt

Arrêter l'estimation longitudinale si :
- la règle officielle d'éligibilité et de suivi est inconnue ;
- l'identité de l'unité ménage n'est pas défendable ;
- les poids transversaux d'origine ne sont pas clairement définis ;
- les strates/PSU ne peuvent pas être reliés à la population cible et à la variance ;
- la positivité est gravement violée ;
- la taille effective devient insuffisante ;
- les différences entre répondants empêchent d'interpréter des changements psychologiques individuels.

Avec deux éditions espacées d'environ trois ans, l'étude peut porter sur une transition inter-édition. Elle ne permet pas de prétendre à une série temporelle annuelle ni à une prévision individuelle à 12, 24, 36 ou 60 mois.

## 8. Livrables attendus après accès aux microdonnées

- manifeste de provenance et empreintes ;
- rapport agrégé de qualité/identifiants ;
- table de suivi locale non publiée ;
- rapport d'attrition et profils de sélection ;
- poids longitudinaux documentés et analyses de sensibilité ;
- rapport de variance conforme au plan ;
- pré-enregistrement amendé avant l'analyse des résultats.

**Statut :** protocole prêt à être appliqué ; exécution bloquée par l'absence de microdonnées et de documentation technique complète.
