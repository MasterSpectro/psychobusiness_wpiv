# Audit de faisabilité du chaînage inter-édition EHCVM Togo 2018/19–2021/22

**Version :** 1.0  
**Date :** 17 décembre 2026  
**Statut :** audit des dictionnaires publics uniquement. Aucun fichier microdonnées n'a été téléchargé, apparié ou analysé.

## 1. Question et distinction indispensable

L'objectif est de déterminer si les éditions EHCVM 2018/19 et 2021/22 permettent de construire un sous-échantillon de ménages suivis entre éditions. Il faut distinguer :

1. **Les deux passages saisonniers au sein d'une édition** : ils couvrent deux moitiés différentes de l'échantillon, donc ne constituent pas un panel saisonnier des mêmes ménages.
2. **Le lien entre éditions 2018/19 et 2021/22** : il existe des champs documentés dans le fichier de couverture 2021/22 qui rendent un appariement inter-édition plausible, mais la qualité et la portée du panel restent à vérifier sur les fichiers réels.

La documentation 2021/22 indique que les mêmes grappes d'énumération ont été utilisées que pour l'édition 2018/19. Le catalogue précise aussi que les 6 462 ménages 2021/22 ont été répartis aléatoirement en deux groupes saisonniers : 3 236 dans le premier passage et 3 226 dans le second. Le catalogue 2018/19 décrit 6 171 ménages et deux vagues couvrant chacune la moitié de l'échantillon. Ces vagues saisonnières ne doivent pas être interprétées comme des répétitions intra-annuelles des mêmes ménages.

## 2. Clés documentées dans les dictionnaires

### 2.1. Édition 2018/19

Le fichier `s00_me_tgo2018` (6 171 observations) expose notamment :
- `grappe` : identifiant de grappe ;
- `menage` : identifiant du ménage ;
- `vague` : vague saisonnière ;
- des informations géographiques et les dates de visite.

Les fichiers d'agrégats ménage et individu exposent également `hhid`, `grappe`, `menage`, `vague` et, pour les individus, `numind`. La structure confirme que `grappe` + `menage` est une clé candidate au sein de l'édition, à vérifier avec `vague` et `hhid` avant fusion.

### 2.2. Édition 2021/22

Le fichier `s00_me_tgo2021` (6 462 observations) expose :
- `grappe`, `menage`, `vague` ;
- `PanelHH`, libellé « panel » ;
- `s00q07d` : le ménage a-t-il été interviewé lors de l'enquête ménage en 2018/19 ?
- `s00q07e` : le ménage occupait-il le même logement lors de l'enquête de 2018/19 ?
- `s00q07f1` : numéro de grappe en 2018/19 ;
- `s00q07f2` : numéro de ménage en 2018/19.

Les fichiers agrégés 2021/22 contiennent également des identifiants de ménage et de vague. Le dictionnaire public ne suffit pas à déterminer la signification de chaque code de `PanelHH`, ni à confirmer que les identifiants anciens désignent sans ambiguïté une unité ménage stable.



### 2.3. Nouvelle vérification des modalités et incohérence à résoudre

La page de détail de la version 02 du dictionnaire World Bank donne pour `PanelHH` :
- valeur 0 : « Ménage non-panel », 2 085 observations ;
- valeur 1 : « Ménage panel », 4 377 observations.

Ces nombres décrivent les cas présents dans le fichier public (6 462) ; le dépositaire avertit explicitement qu'ils ne constituent pas des estimations de population. Ils constituent une classification explicite du fichier, mais ne démontrent pas à eux seuls l'exactitude du chaînage avec 2018/19.

Une vérification séparée de la page variable `s00q07e` (version 01 du dictionnaire) affiche seulement 2 077 valeurs valides : 1 941 « Oui » et 136 « Non », avec 4 385 valeurs manquantes. La variable `s00q07f1` affiche également 1 941 valeurs valides, tandis que `s00q07f2` affiche 1 941 valeurs valides. Ces effectifs ne coïncident pas avec les 4 377 cas classés `PanelHH=1`.

Cette divergence ne doit pas être corrigée par hypothèse. Elle peut relever d'une différence de définition, de version de métadonnées, de disponibilité conditionnelle des réponses ou d'un problème dans la documentation publique. Il faut la résoudre sur les fichiers autorisés et les questionnaires/notes techniques avant de définir l'échantillon longitudinal. En particulier, ne pas assimiler automatiquement `PanelHH=1` à `s00q07d=1`, ni à la présence d'un identifiant ancien.

**Conséquence :** le statut du panel est désormais « classification panel explicitement documentée, chaînage effectif non audité et divergence de comptage à résoudre ». Le nombre 4 377 ne doit pas être présenté comme le nombre de ménages appariés avec succès.

## 3. Schéma de chaînage candidat — non encore autorisé pour analyse

La stratégie à tester sur les fichiers autorisés est :

1. Dans 2021/22, identifier les ménages déclarant avoir été interviewés en 2018/19 via `s00q07d`.
2. Extraire `s00q07f1` et `s00q07f2` comme ancienne grappe et ancien numéro de ménage.
3. Dans 2018/19, rechercher les correspondances avec `grappe` et `menage`, en conservant `vague` et `hhid` pour vérifier les doublons et la cohérence.
4. Vérifier l'unicité de la correspondance dans les deux directions.
5. Comparer `s00q07e` (même logement) à l'identité du ménage, sans assimiler continuité du logement et continuité de l'unité économique.
6. Documenter les ménages non retrouvés, les déclarations incohérentes, les identifiants manquants, les ménages scindés/recomposés et les éventuels remplacements.
7. Vérifier le plan de sondage, les poids et les ajustements d'attrition avant toute inférence longitudinale.

**Ne pas** construire une clé composite de secours ou un appariement probabiliste sans protocole séparé, justification et analyse d'erreur. Une correspondance unique par identifiant déclaré doit être distinguée d'une validation de l'identité économique du ménage.

## 4. Contrôles à exécuter dès que les fichiers sont disponibles

| Contrôle | Test minimal | Condition de réussite |
|---|---|---|
| Unicité édition 2018/19 | doublons sur `grappe`, `menage`, `vague` et `hhid` | règles d'unicité expliquées et sans doublons non résolus |
| Unicité édition 2021/22 | mêmes tests dans le fichier de couverture | identifiants cohérents avec l'unité ménage-vague |
| Codes de suivi | fréquences et libellés de `PanelHH`, `s00q07d`, `s00q07e` | modalités interprétées à partir du dictionnaire complet |
| Liaison exacte | 2021/22 ancien `grappe`/`menage` vers 2018/19 | taux de correspondance et non-correspondances documentés |
| Multiplicité | nombre de correspondances par ménage 2021/22 et 2018/19 | doublons et correspondances multiples explicitement traités |
| Concordance déclarative | `s00q07d` versus existence d'une correspondance | écarts quantifiés, non supprimés silencieusement |
| Continuité résidentielle | `s00q07e` | analysée séparément de l'identité ménage |
| Attrition | ménages de 2018/19 retrouvés/non retrouvés | dénominateur, taux et profils de sortie documentés |
| Poids | poids transversaux et éventuel poids longitudinal | documentation officielle, ajustement et population cible identifiés |
| Plan d'échantillonnage | strates, PSU, vagues, probabilités | variance et bootstrap compatibles avec le dessin |

## 5. Risques d'inférence

- Le fait que les mêmes grappes soient utilisées ne signifie pas que tous les ménages sont suivis.
- Le fait qu'un ménage déclare avoir été interrogé en 2018/19 ne garantit pas une correspondance exacte.
- Le fait d'occuper le même logement ne prouve pas la continuité du ménage.
- Les scissions, recompositions, migrations et changements de répondant peuvent rompre la comparabilité.
- Les poids transversaux ne sont pas automatiquement des poids de panel.
- Une attrition sélective peut rendre le sous-échantillon suivi non représentatif.
- Une mesure subjective recueillie auprès d'un répondant différent entre les éditions ne doit pas être traitée comme une variation psychologique intra-individuelle.

## 6. Décision scientifique provisoire

**Statut actuel : `PANEL_CLASSIFICATION_DOCUMENTED — LINKAGE_NOT_VALIDATED`.**

Le chaînage 2018/19–2021/22 mérite un audit sur microdonnées, mais aucune analyse de transition ne doit être lancée avant les contrôles du tableau ci-dessus. En cas de chaînage valide, l'étude devra distinguer :
- transitions au niveau du ménage ;
- changements de composition et de répondant ;
- changements des indicateurs objectifs ;
- changements des perceptions, uniquement lorsque l'identité et la comparabilité du répondant sont défendables.

Même si le chaînage fonctionne, deux éditions seulement ne suffisent pas à établir une dynamique psychologique générale ni une prévision de long terme. Elles peuvent soutenir une analyse de transition inter-édition, avec limites explicites.

## 7. Sources officielles

- [EHCVM Togo 2021/22 — catalogue World Bank](https://microdata.worldbank.org/catalog/6279).
- [Dictionnaire 2021/22 du fichier de couverture `s00_me_tgo2021`](https://microdata.worldbank.org/catalog/6279/data-dictionary/F1).
- [EHCVM Togo 2018/19 — catalogue World Bank](https://microdata.worldbank.org/catalog/4298).
- [Dictionnaire 2018/19 du fichier de couverture `s00_me_tgo2018`](https://microdata.worldbank.org/catalog/4298/data-dictionary/F1).
- [Dictionnaire 2018/19 des agrégats de bien-être](https://microdata.worldbank.org/catalog/4298/data-dictionary/F66).

## 8. Conclusion

Le dictionnaire version 02 classe 4 377 ménages comme panel, mais les variables de suivi consultées dans le dictionnaire version 01 n'ont que 1 941 identifiants anciens renseignés et 2 077 réponses sur la continuité du logement. Cette divergence doit être résolue avant de quantifier le sous-échantillon apparié. Les champs de liaison rendent un panel inter-édition plausible, sans valider l'appariement. Le passage saisonnier reste, lui, un partage de l'échantillon en deux sous-groupes. Le prochain pas scientifique est un audit de chaînage sur les microdonnées légalement accessibles, et non une estimation prématurée des transitions.
