# WP IV — audit initial CES 2026

Source officielle : publication CES du 23 octobre 2026, fichiers background, monthly 2026 et quarterly 2026, plus archive de métadonnées. L’audit est descriptif ; il ne constitue pas une estimation de l’hypothèse H_P2.

## Couverture observée

| Fichier | Lignes France | Vagues France | Poids | Variable probabiliste |
|---|---:|---|---|---|
| Background | 24 457 | selon le module background | — | — |
| Monthly 2026 | 27 626 | 73–81 | `WGT` | `C1152_1-10` |
| Quarterly 2026 | 9 119 | 73, 76, 79 | `WGT_Q` | module trimestriel |

## Contrôles bloquants

- `A0010`, `A0020`, `A0030`, `WGT`, `B7040_QUINTILE` sont présents dans le mensuel France 2026.
- `C1152_1-10` est présent et renseigné dans les lignes France 2026.
- `C1150_1-8` est absent du mensuel 2026, conformément au guide : C1150 a été remplacé par C1152 à partir de la vague 31 (juillet 2022).
- Les valeurs C1152 observées sont des points de 0 à 100, et non des probabilités déjà normalisées. Le contrôle de somme doit donc viser 100 avant division par 100.
- La comparaison C1150/C1152 et toute harmonisation vers un support commun restent bloquées jusqu’à décision explicite du protocole WP IV.

## Conséquence scientifique

L’analyse 2026 peut mesurer l’hétérogénéité intra-instrument avec C1152, mais ne doit pas présenter cette vague comme directement comparable à une période C1150 sans transformation documentée et testée. Aucun indicateur de polarisation ou de concentration d’influence n’est activé par défaut.
