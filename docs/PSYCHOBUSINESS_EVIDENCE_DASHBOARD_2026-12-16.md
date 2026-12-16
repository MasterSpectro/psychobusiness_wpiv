# Psychobusiness — tableau de bord des preuves

**État au 16 décembre 2026 — dépôt MasterSpectro/psychobusiness_wpiv**

## Conclusion en une phrase

Psychobusiness produit déjà des résultats empiriques reproductibles et certaines variables apportent une information prédictive au-delà de références simples dans des tests temporels et géographiques CES ; toutefois, le noyau WPIV confirmatoire français n'est pas soutenu, la causalité n'est pas établie et aucun indice global n'est validé.

## Matrice de preuve

| Question | État | Résultat vérifiable | Limite principale |
|---|---|---|---|
| Les données et calculs CES sont-ils auditables ? | Soutenu pour les pipelines exécutés | WPIV run 49599603940 terminé ; tests, audit, estimation et rapports agrégés | Un pipeline reproductible ne valide pas une théorie |
| Les mesures descriptives ont-elles une structure reproductible ? | Soutenu dans plusieurs blocs | MCA/ACM, ERPS et profils de réponse reproduits sur plusieurs vagues | Structure statistique ≠ construit latent |
| Existe-t-il des relations entre blocs ? | Soutenu pour deux ponts statistiques ciblés | CCA bootstrap MasterSpectro : 199/199 réplications réussies en vagues 73, 76 et 81 ; LOCO CCA : deux directions positives dans 11/11 pays sur les trois vagues | Pas de facteur psychologique général ; la troisième composante est faible |
| Les variables Background prédisent-elles certaines anticipations futures ? | Signal positif | Holdout vague 73→81 : gains de R² sur 6 issues, mais hétérogènes | Même enquête ; benchmarks macro plus forts à ajouter |
| Les variables Psychobusiness transportent-elles leur information vers un pays non entraîné ? | Signal positif partiel | LOCO wave 81 : gain au-delà de la démographie sur 4 issues sur 6 | Même vague/source ; différences sans IC |
| Existe-t-il une validation externe indépendante ? | Partielle | NY Fed SCE : connaissances financières négativement associées à l'IQR d'incertitude inflationniste sur deux périodes | Mesures et population différentes ; pas de causalité |
| H1 WPIV est-elle confirmée en France ? | Non soutenue | β(U_it)=−0,2549 ; p=0,1536 | Sensibilité à la pondération et à la dynamique |
| H2 WPIV est-elle confirmée en France ? | Non soutenue | β(D_gt)=+0,00750 ; p=0,8019 | Aucune preuve incrémentale |
| Les variables WPIV améliorent-elles la prévision des dépenses ? | Pas démontré | M3 MAE 0,10 % meilleure mais RMSE légèrement pire que M0 | Gain trop faible et non robuste |
| Le signal U_it se retrouve-t-il dans les modèles internationaux ? | Signal associatif exploratoire | 6 pays p=0,000062 ; 11 pays p=0,0183 | Non causal, résultats pays par pays parfois imprécis |
| Un facteur général ou un indice Psychobusiness est-il validé ? | Non | MFA sans axe commun dominant ; CFA trust à diagnostics mixtes, invariance complète non établie ; KR-20 connaissance=0,462 | Conserver les blocs séparés |
| Psychobusiness identifie-t-il des effets causaux ? | Non | Aucun design causal identifié à ce stade | Expériences/quasi-expériences à préenregistrer |

## Résultats prédictifs les plus importants

### Holdout temporel Background–Monthly

- Entraînement : vague 73, N=19 364.
- Test : vague 81, N=19 272.
- Nouveaux répondants dans le test : 10 895.
- Les variables Background améliorent le R² sur les six issues par rapport au modèle pays seul.
- Parmi les nouveaux répondants, les gains sont les plus élevés pour l'anticipation et l'incertitude des prix et l'incertitude des revenus ; le gain pour l'anticipation de revenus est quasi nul.

Rapport : [BACKGROUND_MONTHLY_TEMPORAL_HOLDOUT_RUN_49724879009.md](BACKGROUND_MONTHLY_TEMPORAL_HOLDOUT_RUN_49724879009.md).

### Leave-one-country-out avec benchmark démographique

- N=19 272 ; chaque pays est exclu de l'entraînement à tour de rôle.
- Démographie + variables Psychobusiness améliore le R² par rapport à la démographie seule sur 4 issues sur 6.
- Gains : prix MAM +0,0284 ; prix ERPS +0,0215 ; logement ERPS +0,0170 ; revenus ERPS +0,0166.
- Pas de gain pour logement MAM (−0,0021) ni revenus MAM (−0,0003).

Rapport : [LOCO_BACKGROUND_MONTHLY_RUN_49725489963.md](LOCO_BACKGROUND_MONTHLY_RUN_49725489963.md).

### Validation externe partielle NY Fed SCE

Les scores de numératie/littératie financière sont négativement associés à la dispersion des anticipations d'inflation Q9_iqr dans les fichiers SCE 2020–2024 et 2025–2026. C'est un pont conceptuel partiel, pas une réplication exacte de WPIV.

Rapport : [NYFED_SCE_EXTERNAL_BRIDGE_RUN_49724893316.md](NYFED_SCE_EXTERNAL_BRIDGE_RUN_49724893316.md).

## Résultats confirmatoires WPIV à ne pas embellir

- France H1 : non soutenue (p=0,1536).
- France H2 : non soutenue (p=0,8019).
- Test conjoint : p=0,3507.
- Holdout M0–M3 : pas d'amélioration prédictive matérielle.
- GMM : la plupart des spécifications échouent à AR(2)/Hansen ; la seule avec diagnostics non rejetés ne soutient ni H1 ni H2.

Rapports :
- [WPIV_RUN_49599603940_RESULTS_AUDIT.md](WPIV_RUN_49599603940_RESULTS_AUDIT.md)
- [WPIV_DYNAMIC_PANEL_BIAS_RUN_49724872292.md](WPIV_DYNAMIC_PANEL_BIAS_RUN_49724872292.md)

## Décisions de recherche

1. Conserver une architecture modulaire et relationnelle plutôt qu'un score global.
2. Répliquer les ponts CCA sur le dépôt MasterSpectro et auditer les différences de version.
3. Terminer les sensibilités leave-France-out et valeurs extrêmes C1120.
4. Compléter les tests de mesure ordinale, de stabilité et de comparabilité.
5. Renforcer les benchmarks et quantifier l'incertitude des gains prédictifs.
6. Développer une collecte indépendante en Afrique de l'Ouest avant toute extrapolation.
7. Préenregistrer les designs causaux et les critères d'échec.
8. Clarifier par écrit les droits BCE avant commercialisation d'un ouvrage ou produit reposant sur les microdonnées CES.

## Statut éditorial

Le livre comporte six lots, 30 chapitres et deux annexes, avec un manuscrit consolidé en Markdown. La relecture scientifique, la vérification bibliographique finale, l'harmonisation éditoriale et le contrôle des droits de publication restent à faire.


### CCA : réexécution MasterSpectro

- Vague 73 : corrélations de test WGT 0,292 et 0,234 ; IC bootstrap 95 % entièrement positifs.
- Vague 81 : 0,264 et 0,177 ; IC bootstrap 95 % entièrement positifs.
- 199 réplications réussies par vague ; la troisième composante reste faible et son intervalle pondéré inclut zéro.
- LOCO CCA vague 81 : corrélations médianes 0,2445 et 0,1791 ; 11/11 pays positifs et Holm significatif à 5 %.

Rapports : [CCA full loadings wave 81](psychobusiness_cca_wave81_full_loadings.md) et [CCA LOCO wave 81](CCA_LOCO_WAVE81_RUN_49726853035.md). Les trois vagues 73, 76 et 81 sont maintenant terminées.


### Mesure de la confiance et des connaissances

- Confiance C8011, vague 80 : 18 679 cas complets, premier axe descriptif 80,91 %, alpha standardisé 0,941.
- CFA ordinale WLSMV : modèle configural avec RMSEA robuste élevé ; contraintes de seuils rejetées entre pays/vagues, égalité des charges mieux soutenue temporellement. Invariance complète non établie ; items séparés.
- Connaissance financière : 168 185 répondants, KR-20=0,462 ; pas d'échelle unidimensionnelle validée.

Rapports : [CFA ordinale](ORDINAL_CFA_TRUST_INVARIANCE_RUN_49727008359.md), [bloc confiance](INSTITUTIONAL_TRUST_BLOCK_WAVE80_RUN_49727001894.md), [connaissance](FINANCIAL_KNOWLEDGE_RUN_49726995545.md).
