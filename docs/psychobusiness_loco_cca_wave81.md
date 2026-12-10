# Psychobusiness — validation leave-one-country-out des ponts CCA (vague 81)

**Workflow :** [GitHub Actions run 48595757401](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595757401)  
**Script :** scripts/run_psychobusiness_loco_cca.py  
**Méthode :** CCA régularisée, pénalisation choisie sur les dix pays d'entraînement, centrage intra-pays, test dans le pays exclu, 499 permutations et correction de Holm.  
**Statut :** transportabilité des deux premières associations soutenue dans les onze pays.

## 1. Protocole

Pour chaque pli :
1. un pays est entièrement exclu de l'estimation des directions canoniques ;
2. les dix autres pays servent à choisir la pénalisation ridge par validation interne et à estimer les directions ;
3. les variables sont centrées par pays dans l'entraînement ;
4. dans le pays test, seules les moyennes marginales de chaque bloc sont utilisées pour centrer les variables ; aucune covariance interblocs du pays test n'entre dans l'estimation des directions ;
5. les corrélations canoniques sont calculées dans le pays laissé de côté ;
6. 499 permutations des scores Monthly sont réalisées dans ce pays, avec correction de Holm sur les trois composantes.

Le centrage par moyennes marginales du pays test signifie que ce protocole mesure le **transport de l'association intra-pays**. Il ne s'agit pas d'une prédiction prospective individuelle pour un nouveau pays, car les moyennes de blocs du pays test sont nécessaires au centrage.

## 2. Résultats pondérés CES

| Composante | Corrélation test médiane | Étendue entre pays | Pays avec corrélation positive | Pays significatifs Holm p < 0,05 | Pays Holm p < 0,01 |
|---|---:|---:|---:|---:|---:|
| 1 | 0,244 | 0,152–0,336 | 11/11 | 11/11 | 10/11 |
| 2 | 0,179 | 0,080–0,303 | 11/11 | 11/11 | 10/11 |
| 3 | 0,033 | −0,003–0,076 | 10/11 | 3/11 | 1/11 |

La troisième composante n'est pas retenue : l'amplitude est faible et la significativité ne se transporte pas régulièrement.

## 3. Sensibilité non pondérée

| Composante | Corrélation test médiane | Étendue entre pays | Pays positifs | Pays significatifs Holm p < 0,05 |
|---|---:|---:|---:|---:|
| 1 | 0,238 | 0,207–0,358 | 11/11 | 11/11 |
| 2 | 0,171 | 0,099–0,253 | 11/11 | 11/11 |
| 3 | 0,035 | −0,002–0,105 | 10/11 | 5/11 |

Les deux premières associations sont positives et significatives dans les onze pays, avec ou sans pondération.

## 4. Congruence des profils de structure dans les pays exclus

Les profils de structure test de chaque pays exclu sont comparés au profil global de la vague 81. Les congruences ci-dessous sont calculées sur les variables communes, avec orientation identique des axes.

| Bloc | Composante | Congruence médiane | Étendue |
|---|---:|---:|---:|
| Background | 1 | 0,974 | 0,924–0,988 |
| Background | 2 | 0,967 | 0,916–0,981 |
| Monthly probabiliste | 1 | 0,995 | 0,982–0,999 |
| Monthly probabiliste | 2 | 0,974 | 0,913–0,997 |

Ces congruences élevées indiquent que les variables associées aux deux directions sont similaires dans les pays exclus. La stabilité concerne les profils de structure ; elle ne transforme pas les combinaisons canoniques en échelles réflexives.

## 5. Décision scientifique

Les deux premières associations passent désormais trois portes complémentaires :
1. test hors échantillon dans trois partitions de la vague 81 ;
2. réplication temporelle dans les vagues 73, 76 et 81 ;
3. transport de la relation intra-pays par validation leave-one-country-out dans les onze pays.

**Décision :** les deux ponts Background–Monthly sont des associations statistiques transversales et interculturelles robustes dans les données CES analysées. La troisième composante n'est pas retenue.

Cette preuve ne signifie pas que tous les pays ont le même niveau moyen, que les associations sont causales ou que les variables mesurent un trait psychologique unique. Elle ne valide pas un indice global Psychobusiness.

## 6. Limites restantes

- Le centrage du pays test utilise ses moyennes marginales de blocs ; il s'agit d'un test de transport de structure, pas d'une prédiction sans données du pays test.
- Les permutations ne remplacent pas l'inférence complète tenant compte du plan d'échantillonnage CES.
- Les items de connaissance ne forment pas une échelle fiable (KR-20 = 0,462) ; le premier pont concerne un profil de réponses, pas une échelle de littératie financière.
- Les vagues réutilisent des répondants ; la stabilité temporelle est interne au panel CES.
- Une interprétation psychologique exige encore des libellés officiels précis, une théorie préalable, la validité discriminante et une validation externe indépendante.

## 7. Place dans l'architecture Psychobusiness

Le résultat soutient deux relations entre modules :
- réponses aux items de connaissance objective ↔ incertitude des anticipations probabilistes ;
- attitudes sociales et planification ↔ contraste entre anticipations de prix/logement et anticipations de revenu.

Ces relations peuvent servir de ponts dans une architecture multidimensionnelle. Elles ne doivent pas être fusionnées en un facteur général, un score individuel ou une typologie de ménage sans nouvelle validation.
