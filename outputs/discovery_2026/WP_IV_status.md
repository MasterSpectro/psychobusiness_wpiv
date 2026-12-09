# WP IV — état d’avancement après découverte CES

## Réalisé

- téléchargé depuis l’ECB : background, monthly 2026, quarterly 2026 et archive metadata ;
- filtré la France et inventorié les vagues ;
- vérifié les identifiants `A0010`, `A0020`, `A0030`, les poids `WGT`/`WGT_Q` et `B7040_QUINTILE` ;
- confirmé que `C1152_1-10` est l’instrument actif en 2026 et que ses valeurs sont des points de 0 à 100 ;
- confirmé que `C1150_1-8` est absent des vagues 2026.

## Résultat scientifique actuel

L’analyse peut commencer par une mesure intra-instrument de l’hétérogénéité avec C1152. L’analyse longitudinale comparant C1150 et C1152 reste bloquée : le guide ECB indique que C1152 remplace C1150 à partir de la vague 31, mais le support commun à retenir pour WP IV doit être explicitement fixé avant toute agrégation.

L’estimation de H_P2 reste également en attente de la définition opérationnelle de `Y_{t+h}` et de l’import des séries économiques officielles correspondantes.

## Statut

`blocked_before_estimation`
