# Confiance institutionnelle — validité convergente et discriminante par ancrages externes

**Workflow :** [GitHub Actions run 48596460570](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596460570)  
**Vague :** 80  
**Échantillon :** 19 268 cas complets liés, onze pays  
**Méthode :** corrélations de Spearman pondérées, rangs centrés intra-pays, IC bootstrap 95 % stratifiés par pays (499 réplications).

## 1. Ancrages externes

Le bloc institutionnel comporte cinq items (BCE, Commission européenne, Parlement européen, ONU, banque centrale nationale). Deux variables Background sont utilisées comme ancrages externes, sans les traiter comme des facteurs latents :
- b4100 : confiance généralisée/interpersonnelle ;
- b4150 : perception des inégalités de revenu.

Les corrélations intra-pays sont calculées après classement et centrage pondéré des rangs dans chaque pays. Cette étape évite que les différences de moyennes nationales soient prises pour des relations individuelles.

## 2. Corrélations pondérées intra-pays

| Item institutionnel | Avec confiance généralisée b4100 | IC 95 % bootstrap | Avec inégalité perçue b4150 | IC 95 % bootstrap |
|---|---:|---:|---:|---:|
| BCE (c8011_1) | 0,295 | [0,275 ; 0,316] | −0,079 | [−0,100 ; −0,059] |
| Commission européenne (c8011_2) | 0,304 | [0,284 ; 0,323] | −0,058 | [−0,078 ; −0,037] |
| Parlement européen (c8011_3) | 0,310 | [0,290 ; 0,328] | −0,041 | [−0,061 ; −0,020] |
| ONU (c8011_4) | 0,283 | [0,265 ; 0,303] | −0,023 | [−0,045 ; −0,001] |
| Banque centrale nationale (c8011_5) | 0,291 | [0,271 ; 0,308] | −0,102 | [−0,124 ; −0,081] |

Les corrélations pooled et intra-pays sont proches après centrage correct, ce qui suggère que les associations ne sont pas principalement dues aux différences de niveau moyen entre pays.

## 3. Hétérogénéité entre pays

Les médianes des corrélations nationales avec b4100 sont comprises entre 0,300 et 0,315 selon l'institution. Les étendues nationales vont approximativement de 0,126 à 0,373 : l'association positive est présente dans tous les pays, avec une intensité variable.

Les médianes nationales avec b4150 sont négatives, entre −0,064 et −0,126. Les étendues sont plus hétérogènes et certaines approchent zéro, notamment pour l'ONU et le Parlement européen.

## 4. Décision

Les résultats apportent un soutien externe cohérent :
- **Convergence :** les cinq items institutionnels sont modérément associés à la confiance généralisée (r intra-pays ≈ 0,28–0,31), avec des intervalles bootstrap entièrement positifs.
- **Différenciation :** les associations avec la perception des inégalités sont faibles et négatives (r ≈ −0,02 à −0,10), nettement plus faibles que celles avec la confiance généralisée.

Cela soutient l'interprétation d'un bloc de confiance institutionnelle relié à la confiance généralisée, mais qui n'est pas réductible à la perception des inégalités.

**Limite :** b4100 et b4150 sont des ancrages observés à item unique, pas des facteurs latents. Ces corrélations constituent une preuve de validité convergente/discriminante externe préliminaire, pas une démonstration complète de validité discriminante entre deux construits latents. Elles ne remplacent pas l'examen des résidus CFA et des dépendances locales entre les cinq items institutionnels.

Aucun score individuel ni facteur global n'est produit.
