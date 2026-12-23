# CES — Validation leave-one-country-out, vague 81 (run 49725489963)

**Statut :** transport géographique interne à la CES ; ce n'est ni une validation externe indépendante ni un test causal.

## Provenance

- Exécution GitHub Actions : [49725489963](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49725489963), terminée avec succès le 16 décembre 2026.
- Branche : `research/psychobusiness-multivariate-validation`.
- Commit : `c729689887a710d63bcd2f796200d65f9818aef9`.
- Script : `scripts/run_psychobusiness_leave_one_country_out.py`, blob Git `9d9a88e88db2d4281296182a26c22dd6d4bcc78f`.
- Workflow : `.github/workflows/psychobusiness-leave-one-country-out.yml`, blob Git `c493dfc53e06cf4fff68a9e6da5d4af085323226`.
- Artefact : `psychobusiness-leave-one-country-out-wave81`, ID `16966286287`.
- SHA-256 de l'archive : `553dcc8056ed75eb19e225de32c78ef85121d47d991b4362b24b641168e54008`.
- SHA-256 du JSON extrait : `4e6596a349117351bfaab608666b872738c33b778450be2c5c66c9a278996332`.

Le JSON de résultat ne contient pas les empreintes SHA-256 des fichiers CES d'entrée. La version exacte des fichiers doit donc être enregistrée lors d'une prochaine exécution avant toute publication scientifique définitive.

## Protocole

- Vague évaluée : 81.
- Échantillon complet : 19 272 observations.
- Pays : AT, BE, DE, EL, ES, FI, FR, IE, IT, NL et PT.
- Chaque pays est retiré entièrement de l'entraînement et prédit à partir des dix autres pays.
- Aucun indicateur du pays tenu à l'écart n'est fourni comme prédicteur.
- Référence principale : modèle démographique seul.
- Modèle enrichi : variables démographiques + perceptions subjectives, confiance, risque, planification et connaissances.
- Les résultats agrégés sont pondérés avec les poids Monthly combinés. Il ne s'agit pas d'une variance d'enquête pleinement design-based.

## Comparaison groupée hors pays

| Issue | R² démographie seule | R² démographie + Psychobusiness | Gain de R² |
|---|---:|---:|---:|
| Anticipation des prix (MAM) | 0,00713 | 0,03557 | +0,02844 |
| Incertitude sur les prix (ERPS) | 0,03741 | 0,05896 | +0,02155 |
| Anticipation des prix immobiliers (MAM) | −0,02197 | −0,02406 | −0,00209 |
| Incertitude sur les prix immobiliers (ERPS) | 0,02533 | 0,04237 | +0,01703 |
| Anticipation des revenus (MAM) | −0,00071 | −0,00096 | −0,00025 |
| Incertitude sur les revenus (ERPS) | 0,03050 | 0,04712 | +0,01661 |

Le gain incrémental de R² est positif pour quatre issues sur six et légèrement négatif pour les deux anticipations MAM immobilière et de revenus. Les MAE évoluent dans le même sens général : elles diminuent pour quatre issues et augmentent légèrement pour ces deux issues.

La moyenne pondérée des dix pays d'entraînement est une référence naïve ; la comparaison pertinente pour la valeur ajoutée est celle au modèle démographique seul.

## Limites d'interprétation

- Les pays appartiennent tous au même dispositif CES : le test ne remplace pas une enquête indépendante.
- Aucun intervalle d'incertitude des différences de performance n'est fourni dans cet artefact.
- Les résultats MAM reposent sur des milieux de classes fixes ; ERPS est une mesure ordinale de dispersion.
- Les poids Monthly combinés ne constituent pas une estimation complète de variance du plan d'enquête.
- Les résultats sont prédictifs et non causaux.
- Le test ne valide pas directement les mesures WPIV U_it et D_g,t.

## Conclusion

Le modèle enrichi apporte une information prédictive incrémentale au-delà des caractéristiques démographiques pour quatre des six issues évaluées dans ce test géographique interne. Les deux exceptions sont des anticipations ponctuelles (MAM), pour lesquelles le gain de R² est légèrement négatif. Ce résultat doit être décrit comme un signal de transportabilité interne partiel, non comme une preuve de validité universelle ou une réplication indépendante.
