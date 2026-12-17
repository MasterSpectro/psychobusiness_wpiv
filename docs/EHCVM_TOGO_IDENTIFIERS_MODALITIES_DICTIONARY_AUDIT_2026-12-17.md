# Audit des identifiants et modalités EHCVM Togo — deux éditions

**Date :** 17 décembre 2026  
**Statut :** vérification des dictionnaires publics (DDI) ; aucune valeur de microdonnées observée. Les libellés et noms de variables sont documentés ; les fréquences, codes numériques et valeurs manquantes doivent encore être confrontés aux fichiers effectivement obtenus.

## 1. Identifiants : schéma à conserver

| Niveau | 2018/19 | 2021/22 | Règle |
|---|---|---|---|
| Ménage / couverture | `grappe`, `menage`, `vague` | `grappe`, `menage`, `vague` | clé candidate de contrôle `(grappe, menage, vague)` |
| Identifiant ménage dérivé | `hhid` dans fichiers agrégés/individuels | `hhid` dans fichiers agrégés/individuels | conserver la valeur source et vérifier la relation avec la clé composée |
| Individu | `numind` dans `ehcvm_individu_tgo2018` | `numind` dans `ehcvm_individu_tgo2021` | clé individuelle candidate `(hhid, numind)`, sous réserve d'unicité et de stabilité |
| Répondant section subjective | `s20q00` | `s20q00` | code de personne répondante ; ne pas le confondre avec `numind` sans vérifier les modalités et la correspondance |
| Rappel inter-édition | champs de couverture propres à 2018/19 | `s00q07d/e/f1/f2` | ancien identifiant déclaré, distinct de la clé courante |

Le chaînage analytique doit être explicite : `(grappe, menage, vague) → hhid → (hhid, numind)`. Il ne faut pas concaténer ou normaliser des identifiants en perdant les zéros initiaux, ni remplacer un identifiant manquant par un identifiant géographique approché.

Les fichiers de pondération 2021/22 exposent `grappe` et `menage` mais pas nécessairement `vague` ou `hhid`. La jointure vers ces fichiers doit être justifiée par les règles officielles et testée pour unicité ; ne pas imposer artificiellement une clé identique à tous les fichiers.

## 2. Fichiers et champs officiellement répertoriés

### 2018/19
- `s00_me_tgo2018` : `vague`, `grappe`, `menage`, informations de résidence et résultat d'interview.
- `s20_me_tgo2018` : `vague`, `grappe`, `menage`, `s20q00`, items subjectifs `s20q01` à `s20q06`.
- `ehcvm_individu_tgo2018` : `hhid`, `vague`, `grappe`, `menage`, `numind`, `hhweight`.
- `ehcvm_ponderations_tgo2018` : 540 lignes documentées, champs `grappe` et `hhweight`.
- `ehcvm_welfare_tgo2018` : cible/agrégats de bien-être et variables de pondération, à vérifier dans la version exacte.

### 2021/22
- `s00_me_tgo2021` : `grappe`, `menage`, `vague`, `PanelHH`, `s00q07d`, `s00q07e`, `s00q07f1`, `s00q07f2`.
- `s20a_me_tgo2021` : `grappe`, `menage`, `vague`, `s20q00), `s20aq01) à `s20aq06`.
- `ehcvm_individu_tgo2021` : `hhid`, `vague`, `grappe`, `menage`, `numind`, `hhweight`.
- `ehcvm_ponderations_tgo2021` : `grappe`, `menage`, `poids`, `panel), région, préfecture/arrondissement et milieu.

## 3. Comparabilité des items subjectifs

Les items se ressemblent, mais leur préfixe et leur dictionnaire diffèrent :

| Dimension | 2018/19 | 2021/22 | Décision |
|---|---|---|---|
| Perception de la pauvreté du pays | `s20q01` | `s20aq01` | concept proche ; modalités à harmoniser après libellés complets |
| Niveau de vie compte tenu du revenu | `s20q02` | `s20aq02` | vérifier ordre et étiquettes |
| Comparaison avec voisins | `s20q03` | `s20aq03` | vérifier libellés exacts |
| Comparaison avec capitale | `s20q04` | `s20aq04` | vérifier libellés exacts |
| Rang subjectif de bien-être | `s20q05` | `s20aq05` | vérifier échelle et bornes |
| Minimum mensuel décent | `s20q06` | `s20aq06` | variable numérique ; vérifier devise, unité, période et valeurs aberrantes |

Les modalités numériques ne sont pas déduites de la seule proximité des noms. Les ensembles codés présents dans les validateurs logiciels actuels sont des contrôles provisoires de domaine, pas une transcription validée des codebooks. Aucun recodage directionnel (plus élevé = plus optimiste, plus pauvre ou meilleur bien-être) n'est autorisé avant inspection des labels.

### Non-réponses et filtres
- Conserver les codes manquants et non applicables distincts des réponses substantielles.
- Examiner les labels Stata/SAV et le questionnaire correspondant pour chaque item.
- Vérifier si `s20q00` identifie le répondant par index de membre ou par code autonome ; ne pas l'utiliser comme identifiant de personne avant concordance avec `numind`.
- Vérifier les valeurs de `s20aq06/s20q06` (unités monétaires, période mensuelle, montants nuls/aberrants) sans imputation automatique.
- Pour les questions à catégories ordonnées, préserver les codes bruts et créer une variable harmonisée distincte avec table de correspondance versionnée et justification.
- Les deux éditions ne doivent pas être fusionnées avant contrôle des libellés, filtres, unités, saison et répondant.

## 4. Panel : champs de suivi et incohérence connue

En 2021/22, le dictionnaire de couverture documente `PanelHH`, `s00q07d` (ménage interviewé en 2018/19 ?), `s00q07e` (même logement ?), `s00q07f1` (ancienne grappe) et `s00q07f2` (ancien numéro ménage). La classification `PanelHH=1` compte 4 377 cas dans une version publique du dictionnaire ; les variables de rappel consultées ont des effectifs valides nettement inférieurs. Cette divergence doit être auditée dans les fichiers réels et les versions du DDI.

Les codes numériques de `s00q07d), `s00q07e` et `PanelHH` ne doivent pas être recodés à partir de leur ordre ou d'une documentation d'un autre pays. La sortie logicielle de l'audit de chaînage doit afficher les fréquences brutes et ne pas nommer « oui/non » avant validation.

## 5. Conditions de fermeture de l'audit des modalités

L'audit est considéré comme terminé uniquement lorsque :
1. les fichiers DDI complets et questionnaires des deux éditions ont été archivés avec version, date et empreinte ;
2. chaque code substantiel et chaque code de non-réponse des variables retenues a un libellé officiel ;
3. les bornes et unités des variables continues sont documentées ;
4. les identifiants sont uniques à leur niveau attendu et les relations inter-fichiers vérifiées ;
5. la correspondance inter-édition est définie sans clé de secours non justifiée ;
6. les mappings de comparabilité sont versionnés et testés sur les données réelles autorisées ;
7. les scripts rendent un rapport agrégé, sans lignes individuelles ni identifiants personnels.

## 6. Sources publiques consultées

- [2018/19 — couverture](https://microdata.worldbank.org/catalog/4298/data-dictionary/F1)
- [2018/19 — module pauvreté relative](https://microdata.worldbank.org/catalog/4298/data-dictionary/F49)
- [2018/19 — individus](https://microdata.worldbank.org/catalog/4298/data-dictionary/F62)
- [2018/19 — pondérations/consommation](https://microdata.worldbank.org/catalog/4298/data-dictionary/F65)
- [2021/22 — couverture](https://microdata.worldbank.org/catalog/6279/data-dictionary/F1)
- [2021/22 — pauvreté subjective](https://microdata.worldbank.org/catalog/6279/data-dictionary/F38)
- [2021/22 — individus](https://microdata.worldbank.org/catalog/6279/data-dictionary/F52)
- [2021/22 — pondérations](https://microdata.worldbank.org/catalog/6279/data-dictionary/F55)

**Statut :** les noms des identifiants et des items sont vérifiés dans les dictionnaires publics ; les modalités codées, leur sémantique exacte et les correspondances inter-édition restent à authentifier sur DDI/questionnaires et microdonnées.
