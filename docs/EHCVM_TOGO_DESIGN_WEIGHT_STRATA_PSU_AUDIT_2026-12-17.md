# Audit du plan de sondage EHCVM Togo — pondérations, strates et PSU

**Date :** 17 décembre 2026  
**Éditions :** EHCVM 2018/19 et 2021/22  
**Statut :** audit documentaire des métadonnées publiques ; aucune microdonnée analysée.  
**Décision :** le poids ménage et le PSU sont partiellement documentés ; la variable officielle de strate et les éléments nécessaires à une variance complète restent à authentifier dans les documents techniques et fichiers autorisés.

## 1. Résumé décisionnel

| Dimension | 2018/19 | 2021/22 | Décision |
|---|---|---|---|
| PSU / grappe | `grappe` documentée dans la couverture et les fichiers ménage/individu | `grappe` documentée dans la couverture et les fichiers ménage/individu | candidat PSU explicite ; vérifier unicité et portée par édition |
| Poids ménage | `hhweight` dans les fichiers individuels et agrégats ; fichier `ehcvm_ponderations_tgo2018` décrit avec 540 lignes et `grappe, hhweight` | `poids` dans `ehcvm_ponderations_tgo2021`, libellé « PS poids de sondage lissé pop_2022 » ; `hhweight` dans les fichiers individuels | poids de chaque fichier et définition exacte à contrôler ; ne pas multiplier ou substituer sans documentation |
| Strate | le catalogue décrit une stratification au premier degré, mais la variable de strate ménage exacte n'est pas identifiée dans les métadonnées consultées | le catalogue décrit le plan à deux degrés et la réutilisation des grappes ; aucune variable de strate ménage confirmée dans le fichier de pondérations consulté | bloqué pour variance design-based tant que l'identifiant officiel et son document ne sont pas obtenus |
| FPC / probabilités | non établies dans les métadonnées consultées | non établies dans les métadonnées consultées | ne pas inventer de correction de population finie |
| Vague saisonnière | `vague` | `vague` | variable de calendrier/échantillonnage ; ne pas l'assimiler à une strate sans documentation |
| Domaine | région, milieu disponibles | région, préfecture, milieu disponibles | domaines d'estimation possibles sous réserve de tailles effectives et plan |

## 2. Sources et constats vérifiés

### 2.1. EHCVM 2018/19

Le catalogue décrit un sondage à deux degrés, avec sélection de 540 zones de dénombrement/grappes au premier degré et sélection aléatoire de 12 ménages par grappe au second degré. Un rapport analytique secondaire consacré au Togo décrit ce plan comme stratifié au premier degré ; cette indication ne fournit toutefois pas, à elle seule, le champ officiel de strate à appliquer dans les fichiers microdonnées. La page de couverture `s00_me_tgo2018` (6 171 cas) expose `vague`, `grappe`, `menage`, région et milieu. Le dictionnaire des caractéristiques individuelles expose `hhid`, `vague`, `grappe`, `menage`, `numind` et `hhweight`.

Le fichier `ehcvm_ponderations_tgo2018` est documenté avec 540 cas et deux variables : `grappe` et `hhweight`. Le fichier individuel comporte aussi un champ `hhweight`. Ces objets ne doivent pas être confondus : le rôle, l'échelle et la règle de rattachement du poids du fichier à 540 grappes doivent être établis à partir du manuel de pondération avant usage. Le poids de grappe ne doit jamais être diffusé mécaniquement aux ménages comme s'il s'agissait d'un poids individuel.

### 2.2. EHCVM 2021/22

Le fichier `ehcvm_ponderations_tgo2021` est documenté avec 6 462 cas et huit variables : `grappe`, `menage`, `poids`, `s00q00`, `s00q01`, `s00q02`, `s00q04`, `panel`. Le libellé de `poids` est « PS poids de sondage lissé pop_2022 ». Les fichiers individuels documentent `hhid`, `vague`, `grappe`, `menage`, `numind` et `hhweight`.

La description du plan indique une sélection à deux degrés et précise que les grappes de 2018/19 sont réutilisées en 2021/22. Les deux passages saisonniers sont des groupes distincts de ménages (3 236 et 3 226 dans la description de l'édition 2021/22), et non deux observations temporelles des mêmes unités.

**Attention :** le champ `s00q06` repéré dans le fichier de conversion des prix de marché `ehcvm_nsu_tgo2021` ne peut pas être promu en strate du plan ménage. Le fichier concerné porte sur les observations de prix/marchés et ne constitue pas le fichier de pondération des ménages.

## 3. Strates : conclusion provisoire

Pour 2018/19, un rapport analytique secondaire décrit une stratification au premier degré ; pour 2021/22, la description publique consultée établit le plan à deux degrés et la réutilisation des grappes. Dans les deux cas, les pages de dictionnaire consultées ne fournissent pas de champ explicitement attesté comme identifiant de strate pour le plan ménage. Les combinaisons `region × milieu`, `region × prefecture`, `vague` ou toute variable géographique ne seront donc pas transformées en strates par déduction.

À demander/extraire des documents techniques INSEED/World Bank :
- définition formelle des strates de tirage par édition ;
- nom du champ et dictionnaire des codes dans chaque fichier ;
- éventuelles strates implicites ou identifiants composites officiels ;
- probabilités de sélection aux deux degrés et ajustements de non-réponse ;
- éventuels facteurs de correction de population finie ;
- consignes d'estimation des erreurs-types, poids répliqués ou méthode de variance recommandée.

## 4. Protocole de contrôle lorsque les fichiers autorisés seront disponibles

1. Enregistrer version exacte, URL/catalogue, date d'accès, licence, format, taille et SHA-256 de chaque fichier.
2. Pour chaque fichier ménage, vérifier que `grappe`, `menage`, `vague`, `hhid` et les poids attendus existent réellement.
3. Contrôler l'unicité de `(grappe, menage, vague)`, puis la relation avec `hhid`. Ne pas imposer l'unicité de `(grappe, menage)` sans vérifier la structure saisonnière.
4. Vérifier si le poids est constant au sein d'un ménage et cohérent entre fichiers dérivés ; ne pas fusionner des poids de sources différentes sans justification.
5. Contrôler poids nuls, négatifs, manquants, extrêmes, sommes pondérées et taille effective de Kish, par édition, vague et domaine.
6. Vérifier les correspondances entre le fichier de pondération et les fichiers ménage/individu ; produire uniquement des diagnostics agrégés.
7. Attester la variable de strate depuis le document technique officiel et vérifier sa présence/complétude.
8. Une fois PSU, strate, poids et règles de variance confirmés, comparer estimateurs, erreurs-types et intervalles sous le plan officiel ; documenter les degrés de liberté.
9. Conserver une analyse de sensibilité non pondérée comme diagnostic, jamais comme substitut à l'estimation représentative.

## 5. Conséquences pour PBM-TOGO-001

- Une pondération par `poids`/ `hhweight` ne suffit pas à elle seule pour calculer une variance tenant compte du plan.
- Les validations hors échantillon ne doivent pas répartir des ménages d'une même PSU entre train et test si l'objectif est de tester la généralisation à de nouvelles grappes.
- Si la strate officielle n'est pas obtenue, les résultats peuvent être décrits comme pondérés sous réserve du poids validé, mais les intervalles design-based et affirmations de représentativité précise restent bloqués.
- Le fichier 2018/19 à 540 lignes n'est pas un fichier de poids ménage substituable au poids individuel/ménage.
- Aucun résultat d'estimation n'est produit par cet audit documentaire.

## 6. Sources officielles

- [EHCVM Togo 2018/19 — description du plan et couverture](https://microdata.worldbank.org/catalog/4298/study-description)
- [EHCVM Togo 2018/19 — couverture `s00_me_tgo2018`](https://microdata.worldbank.org/catalog/4298/data-dictionary/F1)
- [EHCVM Togo 2018/19 — caractéristiques individuelles `ehcvm_individu_tgo2018`](https://microdata.worldbank.org/catalog/4298/data-dictionary/F62)
- [EHCVM Togo 2018/19 — agrégats de consommation et poids](https://microdata.worldbank.org/catalog/4298/data-dictionary/F65)
- [EHCVM Togo 2021/22 — description du plan](https://microdata.worldbank.org/catalog/6279)
- [EHCVM Togo 2021/22 — couverture `s00_me_tgo2021`](https://microdata.worldbank.org/catalog/6279/data-dictionary/F1)
- [EHCVM Togo 2021/22 — fichier de pondérations](https://microdata.worldbank.org/catalog/6279/data-dictionary/F55)\n- [Rapport analytique secondaire — description du plan EHCVM 2018 au Togo](https://bsdd-creg.org/wp-content/uploads/2025/08/RAPPORT-ANALYTIQUE-TDNR-TOGO-2021.pdf)
- [EHCVM Togo 2021/22 — caractéristiques individuelles](https://microdata.worldbank.org/catalog/6279/data-dictionary/F52)

**Statut final de cet audit :** PSU candidat documenté (`grappe`), poids ménage documentés mais rôles précis à harmoniser par fichier, strates et méthode de variance non encore authentifiées. Pas d'estimation design-based autorisée à ce stade.
