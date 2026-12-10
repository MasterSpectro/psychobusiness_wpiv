> **Rectificatif méthodologique — 10 décembre 2026 :** le run initial 48595867070 a convergé, mais son résultat n'est pas accepté comme validation. L'ajustement robuste du modèle dit configurationnel était insuffisant (RMSEA scaled = 0,317 pour la comparaison entre pays ; 0,321 pour le split-half ; 0,316 pour les groupes temporels). En outre, la spécification initiale s'appuyait sur l'identification catégorielle implicite de lavaan. Les conclusions de comparabilité présentées ci-dessous sont donc **suspendues** et ne doivent pas être citées comme preuve d'invariance. Une nouvelle estimation avec identification catégorielle explicite Wu–Estabrook via semTools et diagnostics de résidus est en cours (workflow 48598017882 et relance 48598208351). Jusqu'à obtention et audit de ce résultat, le bloc reste un candidat ordinal exploratoire, pas un construit psychométriquement validé.

# Confiance institutionnelle — CFA ordinale et invariance (vagues 74, 77, 80)

**Workflow :** [GitHub Actions run 48593757423](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593757423)  
**Script :** scripts/run_psychobusiness_ordinal_cfa_invariance.R  
**Méthode :** CFA ordinale WLSMV, paramétrisation theta ; séquence de comparabilité ordinale : configuration, seuils égaux, seuils + charges égaux.  
**Statut :** forte structure unidimensionnelle observée ; soutien à l'invariance approximative des seuils et charges, avec réserves sur l'ajustement configurationnel et les tests exacts en grand échantillon.

## 1. Échantillon et disponibilité

Les cinq items sont disponibles en vagues 74, 77 et 80, mais pas en vague 81. La vague 80 est la dernière vague où le bloc est renseigné.

- Vague 80 : 19 268 observations brutes ; 18 679 cas complets (96,94 %) ; 589 répondants avec au moins un « Don't know » explicite exclus de la CFA.
- Pays : 11 ; effectifs complets par pays de 915 à 3 052.
- Les cinq items évaluent la confiance envers la BCE, la Commission européenne, le Parlement européen, l'ONU et la banque centrale nationale, sur une échelle ordinale 0–10.

Pour la comparaison temporelle, chaque répondant a été attribué à une seule de ses vagues observées parmi 74, 77 et 80 ; le script conserve effectivement la ligne de la vague attribuée. Les groupes sont donc disjoints en identifiant répondant : 11 035, 10 104 et 11 152 observations. Cette comparaison transversale entre sous-échantillons ne remplace pas une CFA longitudinale à mesures répétées.

## 2. Séquence ordinale correcte

Les modèles ordinaux ne suivent pas mécaniquement l'ordre « charges puis intercepts » utilisé pour les indicateurs continus. La comparaison impose d'abord l'égalité des seuils, puis l'égalité des seuils et des charges. Les tests de différence sont interprétés seulement lorsque le nesting est confirmé. La première exécution a été écartée car elle comparait un modèle « scalaire » à un modèle « métrique » non imbriqué ; les p-values de cette exécution ne sont pas utilisées.

## 3. Invariance entre les onze pays — vague 80

| Modèle | CFI scaled | TLI scaled | RMSEA scaled | SRMR |
|---|---:|---:|---:|---:|
| Configuration libre | 0,98773 | 0,97546 | 0,31686 | 0,02834 |
| Seuils égaux | 0,99408 | 0,99857 | 0,07654 | 0,02834 |
| Seuils + charges égaux | 0,99399 | 0,99866 | 0,07394 | 0,02851 |

Comparaison seuils + charges versus seuils :
- ΔCFI = −0,00009 ;
- ΔRMSEA = −0,00261 ;
- différence WLSMV : Δχ² = 257,87, Δdf = 40, p = 1,22 × 10⁻³³.

Les indices d'ajustement approximatifs ne se détériorent pratiquement pas lorsque les charges sont contraintes. Le test exact du chi-deux détecte néanmoins une différence, ce qui est attendu avec près de 19 000 observations et impose de ne pas présenter l'égalité exacte comme démontrée.

**Réserve :** le modèle configurationnel libre présente un RMSEA scaled élevé (0,317), malgré un CFI élevé et un SRMR faible. Le modèle avec seuils égaux présente un ajustement nettement meilleur. Cette particularité doit être discutée comme une limite d'identification/ajustement des modèles ordinaux multigroupes ; elle interdit de transformer le seul résultat des modèles contraints en preuve absolue.

Les charges factorielles standardisées configurationnelles restent élevées et assez proches entre pays :

| Item | Minimum | Maximum | Moyenne |
|---|---:|---:|---:|
| BCE (c8011_1) | 0,876 | 0,934 | 0,912 |
| Commission européenne (c8011_2) | 0,919 | 0,968 | 0,944 |
| Parlement européen (c8011_3) | 0,916 | 0,957 | 0,938 |
| ONU (c8011_4) | 0,767 | 0,871 | 0,814 |
| Banque centrale nationale (c8011_5) | 0,824 | 0,887 | 0,865 |

Les diagnostics post-estimation lavaan sont positifs pour les trois modèles (post.check = TRUE).

## 4. Comparabilité temporelle — vagues 74, 77 et 80

| Modèle | CFI scaled | TLI scaled | RMSEA scaled | SRMR |
|---|---:|---:|---:|---:|
| Configuration libre | 0,98556 | 0,97112 | 0,31580 | 0,02925 |
| Seuils égaux | 0,99359 | 0,99797 | 0,08363 | 0,02925 |
| Seuils + charges égaux | 0,99396 | 0,99824 | 0,07791 | 0,02925 |

Comparaison seuils + charges versus seuils :
- ΔCFI = +0,00038 ;
- ΔRMSEA = −0,00572 ;
- différence WLSMV : Δχ² = 9,16, Δdf = 8, p = 0,329.

La contrainte supplémentaire sur les charges ne détériore pas l'ajustement ; le test de différence n'est pas significatif. Les charges standardisées restent stables entre les trois groupes de vagues :

| Item | Minimum | Maximum | Moyenne |
|---|---:|---:|---:|
| BCE (c8011_1) | 0,906 | 0,913 | 0,911 |
| Commission européenne (c8011_2) | 0,941 | 0,942 | 0,941 |
| Parlement européen (c8011_3) | 0,931 | 0,937 | 0,934 |
| ONU (c8011_4) | 0,806 | 0,815 | 0,809 |
| Banque centrale nationale (c8011_5) | 0,855 | 0,862 | 0,859 |

La comparabilité temporelle est donc mieux étayée que l'égalité exacte entre pays. Elle concerne les sous-échantillons disjoints construits par attribution d'une seule vague par répondant ; elle ne démontre pas une invariance longitudinale individuelle.

## 5. Décision psychométrique

Les résultats convergent avec les diagnostics antérieurs :
- alpha standardisé pondéré autour de 0,94 ;
- premier composant expliquant environ 81 % de la variance des rangs ;
- profils split-half très stables ;
- charges factorielles standardisées élevées pour les cinq institutions ;
- modèle seuils + charges présentant un ajustement approximatif stable entre pays et entre vagues.

**Décision :** le bloc de cinq items peut être conservé comme mesure ordinale institutionnelle fortement cohérente, avec soutien à une comparabilité approximative des seuils et charges. La comparabilité temporelle est particulièrement encourageante. L'invariance exacte entre pays n'est pas établie, car le test du chi-deux rejette l'égalité stricte malgré des variations d'indices d'ajustement très faibles.

La forte cohérence ne prouve pas que les cinq items soient non redondants. Les résidus locaux et les éventuelles dépendances spécifiques entre institutions restent à examiner avant une utilisation comme score latent comparatif.

## 6. Frontières d'interprétation

- Ce facteur concerne la confiance envers cinq institutions ; il ne doit pas être confondu avec la confiance généralisée Background (b4100).
- Il ne mesure pas directement la confiance économique générale, la confiance interpersonnelle ou l'optimisme.
- Aucun score individuel n'est exporté.
- Aucune moyenne latente par pays n'est comparée dans ce rapport.
- Aucune relation causale ni aucun indice Psychobusiness global n'est proposé.

## 7. Suite

1. Examiner les résidus standardisés et les dépendances locales entre les cinq institutions.
2. Tester la robustesse sur une séparation split-half CFA, sans modifier les catégories.
3. Tester une invariance partielle uniquement si des paramètres locaux précis échouent et si le modèle partiel est justifié théoriquement.
4. Intégrer ce bloc comme dimension institutionnelle distincte dans les tests de convergente/discriminante validité avec la confiance généralisée et les attitudes sociales.


## Décision finale après audit des modèles à un groupe — 10 décembre 2026

Workflow corrigé : [48599386585](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48599386585). L'identification catégorielle Wu–Estabrook a été appliquée et les modèles à un groupe ont été estimés séparément pour l'échantillon global, chacun des onze pays, les groupes temporels et les deux moitiés indépendantes.

| Échantillon | N | CFI robuste | TLI robuste | RMSEA robuste | SRMR |
|---|---:|---:|---:|---:|---:|
| Ensemble vague 80 | 18 679 | 0,987 | 0,973 | 0,322 | 0,029 |
| Pays — médiane des 11 modèles | — | 0,989 | 0,979 | 0,287 | 0,026 |
| Groupes temporels — médiane | — | 0,986 | 0,971 | 0,313 | 0,029 |
| Split-half — médiane | — | 0,987 | 0,974 | 0,321 | 0,029 |

Pour les onze modèles nationaux, le RMSEA robuste varie de 0,200 à 0,352. Les CFI/TLI et SRMR sont plus favorables, mais les indices sont contradictoires et le RMSEA reste très élevé, y compris dans les modèles estimés séparément. Le modèle réflexif à un facteur ne franchit donc pas notre règle d'acceptation.

Les contraintes de seuils et de charges produisent des CFI robustes proches de 0,994 et des SRMR proches de 0,029 dans les modèles multigroupes. Les tests robustes de différences rejettent plusieurs contraintes, notamment entre pays. Les modèles configurationnels ont eux-mêmes un RMSEA robuste très élevé. Il serait donc abusif de déclarer une invariance suffisante pour comparer des moyennes latentes. Les corrélations résiduelles multigroupes restent modestes (maximum inférieur à 0,08 ; aucune supérieure à 0,10), mais cela ne compense pas l'insuffisance d'ajustement global.

**Décision scientifique :**
1. Le facteur réflexif unique « confiance institutionnelle » n'est pas validé.
2. Les cinq items `c8011_1` à `c8011_5` restent cinq variables observées distinctes, sans score latent commun.
3. Les associations externes avec la confiance généralisée restent des résultats relationnels au niveau des items, pas une preuve d'unidimensionnalité.
4. Aucune moyenne latente nationale, aucun classement de pays et aucun score psychologique institutionnel ne seront publiés.
5. Une structure multidimensionnelle ne sera proposée qu'après analyse exploratoire préspécifiée, justification théorique et réplication indépendante.

**Statut final :** CFA unidimensionnelle non acceptée pour insuffisance d'ajustement absolu ; variables institutionnelles conservées séparément.
