# CES — Holdout temporel Background–Monthly, vague 73 vers vague 81

**Statut :** validation temporelle interne à la CES ; non indépendante de l'enquête et non causale.

## Provenance

- Exécution GitHub Actions : [49741050072](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49741050072), terminée avec succès le 16 décembre 2026.
- Branche : `research/psychobusiness-science-book-v1`.
- Commit : `4ea8adf8c55cb26364717980d6b0cb83183164a7`.
- Script : `scripts/run_psychobusiness_temporal_holdout.py`, blob Git `bafe133253256a63af82ded68673f880015a7180`.
- Workflow : `.github/workflows/psychobusiness-temporal-holdout.yml`, blob Git `29d167644c856d9c2f2f46881e3f93d952af675d`.
- Artefact : `psychobusiness-temporal-holdout-wave73-to-81`, ID `16971853276`.
- SHA-256 de l'archive : `a5b6849e149813fa392bff58f6c3045708a84761874e5b69780efca4f4e413b8`.
- SHA-256 du JSON extrait : `25d72ebaa9e776c3fbd149725b4ec4d7194300e3bf1d51765c995c7614a63ee3`.

Le JSON de résultat ne fournit pas les empreintes SHA-256 des fichiers CES d'entrée. Les données sont désignées par les modules Background et Monthly CES et par les vagues utilisées ; cette absence d'empreintes d'entrée demeure une limite de traçabilité à corriger dans une nouvelle exécution.

## Échantillon et protocole

- Entraînement : vague 73, 19 364 observations complètes.
- Test : vague 81, 19 272 observations complètes.
- Répondants présents dans les deux vagues : 8 377.
- Répondants du test absents de la vague d'entraînement : 10 895.
- Les onze pays sont présents dans l'entraînement et le test.
- Comparaison principale : modèle pays seul contre modèle pays + variables Background.
- Pondération : poids Monthly combinés ; ce n'est pas une estimation complète de variance fondée sur le plan de sondage.
- Six issues : MAM et ERPS pour les anticipations de prix, de prix immobiliers et de revenus.

## Gains incrémentaux de R² pondéré

Les valeurs sont des différences de R² du modèle « Background + pays » moins le modèle « pays seul ».

| Issue | Ensemble du test | Nouveaux répondants du test |
|---|---:|---:|
| Anticipation des prix (MAM) | +0,0366 | +0,0409 |
| Incertitude sur les prix (ERPS) | +0,0354 | +0,0472 |
| Anticipation des prix immobiliers (MAM) | +0,0027 | +0,0037 |
| Incertitude sur les prix immobiliers (ERPS) | +0,0241 | +0,0278 |
| Anticipation des revenus (MAM) | +0,0040 | +0,0001 |
| Incertitude sur les revenus (ERPS) | +0,0295 | +0,0346 |

**Correction éditoriale importante :** pour l'ensemble du test, les gains vont de 0,27 à 3,66 points de R², et non de 0,27 à 4,09 points. Le gain de 4,09 points concerne l'issue « anticipation des prix » chez les nouveaux répondants uniquement. Pour l'anticipation des revenus MAM chez ces nouveaux répondants, le gain est pratiquement nul.

## Limites

1. La vague 73 est l'unique vague d'entraînement ; la vague 81 est tenue à l'écart dans le temps.
2. Le test reste dans la même enquête CES. Il ne s'agit pas d'une validation externe indépendante.
3. Les répondants peuvent réapparaître entre les vagues ; les résultats sont également rapportés pour les 10 895 nouveaux répondants.
4. MAM utilise les milieux fixes des classes et reste une approximation ; ERPS est une mesure ordinale de dispersion.
5. Les poids Monthly combinés ne remplacent pas une estimation de variance tenant compte de l'ensemble du plan d'enquête.
6. La performance prédictive ne démontre aucun effet causal.
7. Les fichiers d'entrée ne sont pas identifiés par empreinte dans le JSON de ce run.

## Conclusion

Ce test soutient une information prédictive incrémentale des variables Background pour plusieurs anticipations Monthly dans la même enquête, mais l'ampleur varie fortement selon l'issue. Le résultat est presque nul pour l'anticipation des revenus MAM chez les nouveaux répondants. Il ne valide pas directement les mesures WPIV d'entropie individuelle ou de désaccord collectif.

