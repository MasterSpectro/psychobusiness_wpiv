# CFA ordinale et invariance du bloc de confiance institutionnelle

**Run :** [49727008359](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49727008359)  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Statut :** success  
**Artefact :** `psychobusiness-ordinal-cfa-invariance-trust`, ID 16966073021.

## 1. Question et échantillons

Le test porte uniquement sur le candidat de confiance institutionnelle à cinq items C8011 (BCE, Commission européenne, Parlement européen, Nations unies et banque centrale nationale), réponses ordinales 0–10. Les codes de refus, « ne sait pas » et valeurs de saut sont traités comme manquants.

| Vague | N brut | N complet | Pays |
|---|---:|---:|---:|
| 74 | 19 518 | 18 911 | 11 |
| 77 | 19 514 | 18 916 | 11 |
| 80 | 19 268 | 18 679 | 11 |

La CFA utilise WLSMV, paramétrisation theta et identification catégorielle Wu–Estabrook. Les analyses sont non pondérées.

## 2. Ajustement du modèle configural

Le modèle configural converge dans les analyses pays, temporelles et split-half. Toutefois, son RMSEA robuste est élevé :
- tous répondants vague 80 : 0,322 ;
- groupes pays vague 80 : 0,317 ;
- groupes temporels 74/77/80 : 0,316 ;
- split-half vague 80 : 0,321.

Les CFI robustes sont proches de 0,986–0,988 et les SRMR proches de 0,028–0,030. Les indices d'ajustement ne racontent donc pas tous la même histoire : le RMSEA robuste du modèle configural est défavorable malgré les CFI/SRMR élevés.

## 3. Modèles avec seuils et charges contraints

| Comparaison | Modèle plus contraint : RMSEA robuste | CFI robuste | Test WLSMV de différence | ΔCFI | Décision |
|---|---:|---:|---:|---:|---|
| Pays : seuils vs configural | 0,0765 | 0,9941 | p = 1,19×10⁻⁴⁵ | +0,00635 | Test rejette l'égalité stricte des seuils ; indices absolus s'améliorent |
| Pays : seuils + charges vs seuils | 0,0739 | 0,9940 | p = 1,22×10⁻³³ | −0,00009 | Test rejette strictement les charges égales ; changement CFI minime |
| Temps : seuils vs configural | 0,0836 | 0,9936 | p = 0,00293 | +0,00803 | Test rejette l'égalité stricte des seuils |
| Temps : seuils + charges vs seuils | 0,0779 | 0,9940 | p = 0,329 | +0,00038 | Pas de rejet de l'égalité des charges |
| Split-half : seuils vs configural | 0,0973 | 0,9939 | p = 0,445 | +0,00715 | Pas de rejet des seuils |
| Split-half : seuils + charges vs seuils | 0,0911 | 0,9943 | p = 0,0258 | +0,00033 | Rejet statistique faible, changement d'indice minime |

Les contraintes de seuils améliorent fortement les indices absolus RMSEA/CFI, alors que les tests de différence WLSMV rejettent certaines contraintes, particulièrement entre pays. Les résultats temporels sont plus favorables pour l'égalité des charges, tandis que les résultats split-half sont mitigés.

## 4. Décision de mesure

La CFA ne fournit pas une conclusion simple et robuste en faveur d'un facteur réflexif invariant :
- le modèle configural a un RMSEA robuste élevé ;
- les indices absolus et les tests de différence donnent des diagnostics partiellement contradictoires ;
- les contraintes de seuils sont rejetées entre pays et entre vagues ;
- l'égalité des charges est mieux soutenue dans les groupes temporels que dans les groupes pays ;
- l'analyse reste non pondérée et ne constitue pas une estimation design-based.

**Décision conservatrice :** ne pas publier de score latent unique ni comparer des moyennes latentes entre pays ou vagues. Conserver les cinq items comme variables observées distinctes. Le bloc peut être décrit comme fortement cohérent au niveau descriptif, mais la validité du construit et l'invariance complète ne sont pas établies.

## 5. Limites

1. WLSMV n'utilise pas les poids CES WGT.
2. Le modèle teste un facteur unique pour un bloc étroit, pas un facteur général Psychobusiness.
3. Les groupes temporels attribuent chaque répondant à une seule vague afin d'éviter les doublons de panel.
4. Les groupes split-half testent la stabilité interne, pas une réplication indépendante.
5. Les décisions reposent sur plusieurs indices et tests ; aucun seuil isolé ne doit être traité comme preuve automatique.
