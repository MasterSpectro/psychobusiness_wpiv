# Psychobusiness — incertitude bootstrap des ponts CCA (vagues 73, 76 et 81)

**Workflow final :** [GitHub Actions run 48598729686](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48598729686)  
**Méthode :** bootstrap stratifié par pays, 199 réplications, avec rééchantillonnage séparé des répondants d'entraînement et de test ; réestimation du centrage, de la standardisation, de la pénalisation ridge et des directions CCA à chaque réplication. Les composantes sont alignées à la structure d'entraînement de référence par permutation et concordance de signe avant le calcul des intervalles de chargement.

## 1. Résultats sur les corrélations canoniques hors échantillon

| Vague | Pondération | Composante 1 | IC 95 % | Composante 2 | IC 95 % | Composante 3 | IC 95 % |
|---|---|---:|---:|---:|---:|---:|---:|
| 73 | WGT | 0,292 | [0,208 ; 0,359] | 0,234 | [0,148 ; 0,282] | 0,053 | [−0,005 ; 0,095] |
| 73 | Non pondérée | 0,282 | [0,236 ; 0,311] | 0,213 | [0,162 ; 0,235] | 0,065 | [0,014 ; 0,079] |
| 76 | WGT | 0,238 | [0,192 ; 0,275] | 0,148 | [0,098 ; 0,173] | 0,045 | [−0,002 ; 0,078] |
| 76 | Non pondérée | 0,237 | [0,197 ; 0,262] | 0,165 | [0,125 ; 0,181] | 0,056 | [0,015 ; 0,080] |
| 81 | WGT | 0,264 | [0,210 ; 0,293] | 0,177 | [0,138 ; 0,203] | 0,031 | [−0,024 ; 0,072] |
| 81 | Non pondérée | 0,291 | [0,250 ; 0,313] | 0,191 | [0,153 ; 0,206] | 0,056 | [0,005 ; 0,077] |

Les 199 réplications ont toutes abouti pour les deux régimes de pondération et les trois vagues (1 194 ajustements bootstrap au total). Les intervalles des deux premières corrélations sont entièrement positifs dans les six configurations. La troisième composante est faible et son intervalle pondéré contient zéro dans les trois vagues.

## 2. Stabilité des structures — première composante

Les structures sont alignées avant le bootstrap. Les principaux profils mensuels sont reproduits :

| Vague | Variables Monthly dominantes | Médiane bootstrap | IC 95 % |
|---|---|---:|---:|
| 73 | income_erps | −0,844 | [−0,928 ; −0,530] |
| 73 | price_mam | 0,635 | [0,392 ; 0,880] |
| 73 | price_erps | −0,836 | [−0,940 ; −0,439] |
| 76 | price_mam | 0,813 | [0,583 ; 0,905] |
| 76 | income_erps | −0,695 | [−0,883 ; −0,490] |
| 76 | home_price_erps | −0,660 | [−0,891 ; −0,468] |
| 81 | price_erps | −0,880 | [−0,939 ; −0,716] |
| 81 | income_erps | −0,871 | [−0,927 ; −0,701] |
| 81 | price_mam | 0,638 | [0,468 ; 0,828] |

Les réponses de connaissance objective structurent également la composante 1 dans les trois vagues : les modalités correctes/incorrectes de b5030, b5040 et b5020 présentent des intervalles bootstrap cohérents et des fréquences de même signe généralement proches de 1. Les profils de confiance et d'attitudes contribuent, mais ne constituent pas un score homogène.

## 3. Stabilité des structures — deuxième composante

La deuxième composante est moins forte mais reste positive hors échantillon. Les variables de connaissance b5020/b5030 et plusieurs modalités d'attitudes/confiance contribuent à sa structure. Côté Monthly, les contrastes entre MAM de revenu et MAM de prix, associés aux ERPS de prix/logement/revenu, sont retrouvés dans les trois vagues après alignement des signes.

Les intervalles des principales variables Monthly sont non nuls dans la majorité des cas. Les modalités moins dominantes (notamment certaines catégories de b4010, b4020 et b4150) ont des intervalles qui recouvrent zéro ou une stabilité de signe plus faible : elles ne doivent pas être utilisées pour nommer le construit.

## 4. Décision scientifique

1. **Deux ponts statistiques sont conservés provisoirement.** Les corrélations des deux premières composantes sont robustes au rééchantillonnage des répondants, à la pondération et aux vagues 73/76/81.
2. **La composante 3 n'est pas retenue.** Son amplitude est faible et sa stabilité dépend davantage du régime de pondération.
3. **Les structures sont suffisamment stables pour décrire les profils dominants**, en particulier les réponses de connaissance et les dimensions probabilistes d'anticipation.
4. **Aucun facteur psychologique réflexif n'est validé.** Les variables Background sont hétérogènes et catégorielles ; la CCA identifie des combinaisons statistiques de blocs.
5. **Aucune causalité ni prédiction individuelle n'est démontrée.** Le bootstrap est stratifié dans les onze pays mais ne rééchantillonne pas les pays ; il quantifie l'incertitude répondant/estimation conditionnellement à l'ensemble des pays et à la partition externe choisie.

## 5. Décision d'architecture

Le résultat justifie de maintenir deux relations interblocs dans l'architecture Psychobusiness, mais de les décrire comme des **ponts empiriques** :
- un pont entre profils de réponses aux questions de connaissance et incertitude/anticipations probabilistes ;
- un pont entre profils d'attitudes/confiance/connaissance et contrastes d'anticipations par domaine.

Les noms conceptuels précis restent provisoires jusqu'à la vérification des libellés officiels de toutes les modalités et à une validation indépendante. La MFA ne montrant pas de facteur général dominant, ces ponts ne doivent pas être agrégés en un indice global.

## 6. Reproductibilité

- Script : `scripts/run_psychobusiness_cca_bootstrap.py`
- Workflow : `.github/workflows/psychobusiness-cca-bootstrap.yml`
- Rapport agrégé : artefacts du workflow 48598729686 (vagues 73, 76 et 81).
- Graine : 20261210 ; 199 réplications par vague et régime de pondération.
