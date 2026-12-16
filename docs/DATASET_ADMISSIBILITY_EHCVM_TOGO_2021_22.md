# Fiche d'admissibilité — EHCVM Togo 2021–2022

**Statut :** jeu de données candidat pour une validation empirique externe, documentation examinée ; microdonnées non téléchargées, non inspectées et non analysées.

**Référence officielle :** INSEED, *Enquête harmonisée sur les conditions de vie des ménages, édition 2, Togo, 2021–2022* (TGO EHCVM-2 2021–2022), référence World Bank Microdata `TGO_2021_EHCVM-2_v02_M`. Version 02, anonymisée pour diffusion publique. Producteurs et partenaires : INSEED, Commission de l'UEMOA et Banque mondiale.

## 1. Pourquoi ce jeu de données est pertinent

L'EHCVM fournit une combinaison utile de perceptions subjectives du niveau de vie et de résultats socio-économiques observés au niveau des ménages. Le questionnaire comprend une section dédiée à la pauvreté subjective et des modules relatifs à l'épargne/crédit, la consommation, la sécurité alimentaire, l'emploi, les actifs, les chocs et les stratégies de survie.

Le jeu permettrait d'évaluer un objet empirique précis : **dans quelle mesure les évaluations subjectives de la situation économique sont-elles associées à des indicateurs matériels de bien-être, et apportent-elles une information prédictive hors échantillon au-delà des variables socio-économiques de base ?**

Ce test ne validerait pas à lui seul l'ensemble du programme Psychobusiness, ni des construits psychologiques généraux absents du questionnaire.

## 1.1. Édition précédente : possibilité de réplication temporelle

Le catalogue World Bank documente également l'EHCVM Togo 2018–2019 (référence `TGO_2018_EHCVM_v03_M`, DOI `10.48529/wqex-1082`). Son fichier `s20_me_tgo2018` contient 6 153 observations et les six mesures subjectives de pauvreté/niveau de vie :
`s20q01` à `s20q06`. Les libellés publics montrent une correspondance directe avec les variables 2021–2022 `s20aq01` à `s20aq06) : perception du pays pauvre, niveau de vie compte tenu du revenu, comparaison aux voisins, comparaison à la capitale, rang subjectif et montant minimum pour une vie décente.


**Alerte sur les fichiers de pondération entre éditions :** dans le catalogue 2018–2019, `ehcvm_ponderations_tgo2018` contient 540 lignes et seulement `grappe` + `hhweight` (poids au niveau grappe), tandis que `ehcvm_welfare_tgo2018` contient 6 171 lignes et un `hhweight` explicitement libellé « pondération ménage ». Dans l'édition 2021–2022, le fichier `ehcvm_ponderations_tgo2021` comporte 6 462 lignes et le champ `poids`, alors que le fichier welfare possède aussi un champ `hhweight`. Les champs de même nom ne sont donc pas automatiquement interchangeables d'un fichier ou d'une édition à l'autre. L'unité d'observation et la définition du poids doivent être vérifiées dans chaque fichier avant jointure ou pondération. Le contrat logiciel PR #19 ne couvre que le schéma ménage EHCVM2 v02, pas le fichier de pondérations EHCVM1 au niveau grappe.

Les deux éditions partagent donc un noyau de questions qui rend possible une **réplication temporelle**. Toutefois, il ne faut pas qualifier les deux échantillons d'indépendants au sens strict : l'édition 2021–2022 revisite les mêmes grappes et cherche à réinterroger les ménages de 2018–2019 lorsqu'ils sont retrouvés, avec complément des ménages manquants. Le statut de panel doit être établi à partir des identifiants `grappe`, `menage`, `panel` et `vague` dans les fichiers autorisés.
 
**Alerte de comparabilité sur `s20q06/s20aq06` :** le dictionnaire 2018–2019 affiche une étendue de 50 à 1 000 000 000 FCFA, tandis que le dictionnaire 2021–2022 affiche 2 500 à 6 000 000 FCFA. Ces plages documentaires ne prouvent pas à elles seules une erreur, mais signalent un risque majeur d'unités, de valeurs extrêmes ou de règles de saisie/nettoyage différentes. Ne jamais comparer directement les montants bruts sans vérifier les questionnaires, unités, prix de référence, déflateurs et distributions des microdonnées autorisées. La règle de traitement des valeurs extrêmes doit être fixée avant analyse.


## 2. Fichiers et variables documentés

Les dictionnaires publics recensent les fichiers ci-dessous. Les noms sont ceux du catalogue ; ils devront être vérifiés dans les fichiers autorisés avant toute analyse.

| Fichier | Variables documentées | Usage possible |
|---|---|---|
| `s20a_me_tgo2021` | `s20aq01` pays perçu comme pauvre ; `s20aq02` niveau de vie compte tenu du revenu ; `s20aq03` comparaison aux voisins ; `s20aq04` comparaison aux habitants de la capitale ; `s20aq05` rang sur l'échelle de bien-être ; `s20aq06` montant mensuel minimal pour une vie décente | Mesures de pauvreté subjective et de position économique perçue |
| `ehcvm_welfare_tgo2021` | `hhweight`, `hhsize`, `dali`, `dnal`, `dtot`, `pcexp`, `zref`, déflateurs, `dollars` | Bien-être et consommation par ménage/personne, seuil de pauvreté et ajustements |
| `ehcvm_ponderations_tgo2021` | `grappe`, `menage`, `poids`, `s00q01` région, `s00q02` préfecture/arrondissement, `s00q04` milieu, `panel` | Identifiants et poids de sondage documentés |
| `ehcvm_menage_tgo2021` | `grappe`, `menage`, `vague`, actifs du ménage, accès aux services, indicateurs de chocs | Covariables matérielles, actifs et chocs |
| `s20b_1_me_tgo2021` | Variables de perception et d'évaluation de la gouvernance, corruption, représentation et participation | Bloc institutionnel exploratoire, distinct de la pauvreté subjective |

Les fichiers de consommation, d'épargne/crédit, de sécurité alimentaire et les questionnaires des deux vagues devront être examinés avant de figer les variables et les hypothèses. Les variables de niveau ménage et les réponses d'un répondant individuel ne doivent pas être fusionnées sans vérifier l'unité d'observation et les règles de réponse.

## 3.1. Codage documenté des variables subjectives

Les pages de dictionnaire documentent les modalités suivantes (les effectifs affichés par le catalogue sont des nombres de cas du fichier, pas des estimations représentatives de la population) :

- `s20aq01` : perception du pays comme pauvre — Oui / Non / Ne sait pas.
- `s20aq02` : niveau de vie compte tenu du revenu — Bien / Assez bien / Passablement / Difficilement / Ne sait pas.
- `s20aq03` : comparaison aux voisins — Nettement mieux / Un peu mieux / Pareillement / Moins bien / Ne sait pas.
- `s20aq04` : comparaison aux habitants de la capitale — mêmes catégories de comparaison, avec une modalité Non-concerné.
- `s20aq05` : rang subjectif — Riche / Moyen / Pauvre / Très pauvre / Ne sait pas.
- `s20aq06` : montant minimum mensuel nécessaire pour une vie décente — variable continue en FCFA selon le dictionnaire.

Les modalités « Ne sait pas », « Non-concerné » et les valeurs manquantes doivent être traitées comme modalités non ordinales/non-réponses, jamais comme des rangs numériques. Les sens des échelles doivent être documentés explicitement avant tout score. Le montant `s20aq06` appelle une analyse de distribution et une règle préspécifiée pour les valeurs extrêmes ; aucun seuil de winsorisation ou transformation ne doit être choisi après observation des résultats.

## 3. Plan de sondage : éléments confirmés et informations manquantes

Les métadonnées du catalogue indiquent :
- enquête nationale, environ 6 100 ménages ; fichier de pondérations documenté avec 6 462 enregistrements ;
- plan à deux degrés : 540 zones de dénombrement/grappes au premier degré, puis 12 ménages par grappe au second degré ;
- deux vagues de collecte : octobre 2021–janvier 2022 et avril–juillet 2022 ;
- réutilisation des grappes de l'enquête 2018/19 et répartition de l'échantillon en deux groupes de vague ;
- identifiant de grappe `grappe` et poids `poids` documentés dans le fichier de pondérations.

**Nombre de strates : 11 (métadonnée UEMOA confirmée) ; champ de strate ménage : non identifié dans le dictionnaire public du fichier de pondérations.** Le catalogue central UEMOA indique explicitement 11 strates pour l'EHCVM2 Togo. Une copie du document d'information de base de l'EHCVM2 décrit le plan comme stratifié à deux degrés et indique que la strate est la combinaison région/milieu ; elle décrit aussi les 540 grappes, les 12 ménages par grappe et la revisite des mêmes grappes en 2021/22. Cependant, la variable de strate ménage n'apparaît pas dans le dictionnaire World Bank v02 du fichier `ehcvm_ponderations_tgo2021`, qui liste `grappe`, `menage`, `poids`, région, préfecture, milieu et panel. Le champ `s00q06` « numéro de strate » apparaît dans le dictionnaire du fichier NSU/prix ; il ne doit pas être réutilisé comme strate ménage.

Le nombre de strates et la définition documentaire sont donc connus, mais **la variable opérationnelle à appliquer aux observations ménage doit encore être rapprochée de la version exacte du document officiel et des microdonnées autorisées**. Ne pas reconstruire la strate tant que cette correspondance n'est pas confirmée. La documentation de base décrit le poids comme `hhweight`, alors que le dictionnaire World Bank v02 nomme la variable de pondération `poids` ; le choix et l'équivalence des champs doivent également être vérifiés sur la version téléchargée.

En conséquence :
- aucun écart-type, intervalle de confiance ou test de significativité de type sondage complexe ne sera publié tant que les strates et les détails de variance n'auront pas été confirmés ;
- `grappe` et `poids` ne suffisent pas, seuls, à déclarer une inférence design-based complète ;
- les vagues, identifiants panel, unités d'observation et règles de suivi des ménages doivent être vérifiés avant toute analyse longitudinale ;
- aucun identifiant de ménage ou de répondant ne sera publié dans le dépôt.

### Sources complémentaires sur le plan de sondage

Le catalogue central UEMOA indique 11 strates pour l'EHCVM2 Togo (6462 ménages, 28815 individus). La copie consultée du document d'information de base de l'EHCVM2 (septembre 2023) décrit la strate comme la combinaison région/milieu et le plan de panel par grappes. Cette copie est hébergée par Scribd et doit être remplacée ou authentifiée par une copie institutionnelle INSEED/UEMOA avant de l'utiliser comme preuve opérationnelle. Références :
- Catalogue central UEMOA : https://phmecv.uemoa.int/nada/index.php/catalog/
- Fiche EHCVM2 Togo : https://phmecv.uemoa.int/nada/index.php/catalog/66
- Copie documentaire à authentifier : https://fr.scribd.com/document/829694838/qsdf

### Crosswalk provisoire des mesures subjectives

| Domaine | EHCVM 2018–2019 | EHCVM 2021–2022 | Règle provisoire |
|---|---|---|---|
| Pays perçu comme pauvre | `s20q01` | `s20aq01` | Oui / Non / Ne sait pas ; comparer les codes après vérification du questionnaire |
| Niveau de vie compte tenu du revenu | `s20q02` | `s20aq02` | Bien / Assez bien / Passablement / Difficilement / Ne sait pas |
| Comparaison aux voisins | `s20q03` | `s20aq03` | Nettement mieux / Un peu mieux / Pareillement / Moins bien / Ne sait pas |
| Comparaison à la capitale | `s20q04` | `s20aq04` | Même échelle, avec Non-concerné ; ne pas assimiler cette modalité à Ne sait pas |
| Rang subjectif | `s20q05` | `s20aq05` | Riche / Moyen / Pauvre / Très pauvre / Ne sait pas |
| Minimum mensuel pour une vie décente | `s20q06` | `s20aq06` | Variable continue ; comparabilité non acquise, vérifier unités, prix, valeurs extrêmes |

Les autres items de section 20 ne sont pas automatiquement harmonisables : en 2018–2019, `s20q07–s20q13` portent notamment sur les difficultés à payer certaines dépenses et les causes de la pauvreté ; en 2021–2022, `s20aq07` porte sur la composition des charges couvertes par le montant jugé nécessaire. Ces variables doivent rester hors du noyau comparatif tant qu'une correspondance substantielle n'est pas démontrée.

### Réplication temporelle EHCVM1 → EHCVM2

Un plan de réplication possible, à pré-enregistrer après accès :
1. harmoniser le noyau de questions `s20q01–s20q06` (2018–2019) avec `s20aq01–s20aq06` (2021–2022) ;
2. documenter les catégories, non-réponses, changements de formulation et éventuelles différences de répondant ;
3. harmoniser `pcexp`, `dtot`, `zref`, les déflateurs, les unités monétaires et la période de prix ;
4. entraîner les modèles de référence et augmentés sur l'édition 2018–2019, puis tester sur l'édition 2021–2022 ;
5. faire les séparations au niveau des grappes pour empêcher le partage d'une même unité primaire entre apprentissage et test ;
6. distinguer les effets de période, de vague/saison et de changement de composition du panel.

Cette validation est une réplication temporelle au sein d'un même programme d'enquête national, pas une validation externe totalement indépendante. Toute comparaison longitudinale au niveau ménage exige un appariement vérifié des identifiants et une analyse de l'attrition/du renouvellement de l'échantillon.

## 4. Protocole empirique proposé — à pré-enregistrer après accès

### Question primaire

Les mesures de pauvreté subjective améliorent-elles la prédiction d'indicateurs matériels de bien-être par rapport à un modèle de référence fondé uniquement sur des covariables socio-économiques observables ?

### Modèles comparés

1. **Référence matérielle :** composition du ménage, éducation, emploi, actifs, région/milieu et autres covariables préspécifiées.
2. **Référence + perception :** mêmes variables, plus les réponses de la section 20A.
3. **Ablations :** chaque indicateur subjectif séparément, puis blocs de comparaison locale, nationale et seuil minimal décent.

### Résultats primaires possibles

- consommation totale par personne `pcexp` ou agrégats correspondants, après vérification de la définition, des unités, des déflateurs et de la comparabilité ;
- pauvreté monétaire selon `zref`, après vérification des règles de calcul ;
- résultats secondaires : sécurité alimentaire, épargne/crédit, emploi, chocs et stratégies de survie.

Les résultats subjectifs ne doivent pas être utilisés pour construire un outcome qui les réintroduit mécaniquement comme prédicteurs. Éviter la circularité entre pauvreté subjective et indicateurs composites de pauvreté subjective.

### Validation

- séparation train/test par grappes (`grappe`) pour éviter qu'un même PSU apparaisse dans les deux ensembles ;
- comparaison de performances hors échantillon, calibration et erreur par résultat ;
- évaluation de l'apport incrémental des perceptions par rapport à la référence matérielle ;
- analyses de sensibilité par vague et milieu uniquement après vérification du plan, des unités et de la comparabilité ;
- conservation des résultats négatifs et des performances nulles ou inférieures à la référence ;
- aucune interprétation causale sans stratégie d'identification distincte.

## 5. Accès, confidentialité et gouvernance

Le catalogue indique qu'un accord de confidentialité doit être accepté avant l'accès aux fichiers. L'utilisateur s'engage notamment à ne pas tenter de réidentifier les personnes ou unités de sondage et à respecter les restrictions de copie et de diffusion.

Aucun accord ne sera accepté au nom de l'utilisateur. Aucun microfichier ne sera téléchargé, ajouté à Git, intégré à un artefact CI ou partagé dans une PR. Après autorisation explicite et obtention légitime des fichiers, l'analyse devra être exécutée dans un environnement contrôlé ; seuls des résultats agrégés et non identifiants pourront être versionnés, après audit de divulgation.

## 6. Sources documentaires examinées

- World Bank Microdata, catalogue EHCVM Togo 2021–2022 : https://microdata.worldbank.org/catalog/6279
- World Bank Microdata, catalogue EHCVM Togo 2018–2019 : https://microdata.worldbank.org/catalog/4298
- Dictionnaire section 20, pauvreté relative 2018–2019 : https://microdata.worldbank.org/catalog/4298/data-dictionary/F49
- Dictionnaire section 20A, pauvreté subjective : https://microdata.worldbank.org/catalog/6279/data-dictionary/F38?file_name=s20a_me_tgo2021
- Dictionnaire du fichier de pondérations : https://microdata.worldbank.org/catalog/6279/data-dictionary/F55?file_name=ehcvm_ponderations_tgo2021
- Dictionnaire des indicateurs de bien-être : https://microdata.worldbank.org/catalog/6279/data-dictionary/F57?file_name=ehcvm_welfare_tgo2021
- Dictionnaire des agrégats ménage : https://microdata.worldbank.org/catalog/6279/data-dictionary/F53?file_name=ehcvm_menage_tgo2021
- Portail UEMOA/PHMECV, documentation des questionnaires : https://phmecv.uemoa.int/nada/index.php/catalog/66/related-materials

**Date de consultation documentaire :** 16 décembre 2026.

## 7. Décision d'admissibilité

**Admissible comme candidat de validation externe ciblée**, sous réserve d'accès autorisé, de contrôle des variables et de clarification du plan de sondage ménage. Il s'agit d'un jeu de données indépendant d'Afrobarometer, mais les mesures subjectives sont principalement des perceptions de pauvreté et de niveau de vie ; elles ne constituent pas une batterie générale de traits psychologiques.

**Aucun résultat empirique n'a été calculé à partir des microdonnées.**
