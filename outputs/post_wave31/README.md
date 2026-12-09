# Post-vague 31 — mesures C1152

Le fichier `c1152_distribution_by_wave.csv` agrège les répondants France du mensuel 2026 avec `WGT`.

- `entropy_normalized` : entropie de la distribution moyenne des dix bins, normalisée par `log(10)` ;
- `mean_individual_entropy` : incertitude moyenne des profils individuels ;
- `disagreement_kl_to_wave_distribution` : divergence KL moyenne des profils individuels par rapport à la distribution de la vague ;
- `increase_mass` / `decrease_mass` : masse pondérée des bins d’augmentation / diminution ;
- `extreme_mass` : masse des catégories les plus extrêmes (>=8% ou <=-8% dans le support C1152).

Ces mesures distinguent l’incertitude individuelle du désaccord interindividuel. Elles ne sont pas étiquetées « polarisation » : une mesure de polarisation doit encore être pré-spécifiée et identifiée séparément.

Les effectifs effectifs observés dépassent 2 300 par vague, mais le fichier ne couvre que neuf vagues 2026. Cela suffit pour l’audit et la préparation, pas pour une validation temporelle robuste de H_P2.
