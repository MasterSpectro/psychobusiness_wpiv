# WPIV — Sensibilité aux panels dynamiques (run 49724872292)

**Statut :** analyse exploratoire de sensibilité. Elle ne modifie pas la spécification confirmatoire WPIV M0–M3 gelée.

## Provenance et reproductibilité

- Exécution GitHub Actions : [49724872292](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49724872292), terminée avec succès le 16 décembre 2026.
- Branche d'exécution : `research/psychobusiness-multivariate-validation`.
- Commit exact : `6c1bf2374aa7df73eb229985570bf1f25c5c5adb`.
- Script : `analysis/wpiv_dynamic_panel_bias.py`, blob Git `a10272a83a0d594f1a1bee327a3ce742e41d07f5`.
- Workflow : `.github/workflows/wpiv-dynamic-panel-bias.yml`, blob Git `4c357b2ead33f596fe1d1a1f19c179dd07592207`.
- Artefact GitHub Actions : `wpiv-dynamic-panel-bias-sensitivity`, ID `16966505828`.
- Empreinte SHA-256 de l'archive : `b3d7993ef5d07580eba2b8a70e32cc5c23867eefaf98aca9a401f51186978c8f`.
- Empreinte SHA-256 du JSON extrait : `722cc893d8e343317c2acc3de9be1242dc0559961f630b45161598d598daab77`.
- Le JSON contient des sorties agrégées uniquement, sans identifiants ni lignes individuelles. L'artefact GitHub est soumis à expiration ; les empreintes ci-dessus permettent de vérifier une copie conservée.

Le rapport de cette exécution ne contient pas lui-même les empreintes individuelles des fichiers CES d'entrée. Le run WPIV principal 49599603940 fournit un audit de données avec les empreintes des fichiers mensuels et Background ; la filiation de branche est documentée, mais l'identité bit-à-bit des entrées de ces deux exécutions n'est pas affirmée sur la seule base du JSON dynamique.

## Échantillon et spécification

- Même échantillon complet M3 : 140 352 observations, 13 475 répondants, 77 vagues.
- Contrôle de l'alignement temporel : 113 053 paires consécutives ; dans 100 % de ces paires, le résultat retardé correspond à C6120 observé à la vague précédente.
- Les modèles à effets fixes utilisent WGT ou une version non pondérée, avec erreurs-types regroupées par répondant.
- Les modèles différence-GMM Arellano–Bond sont non pondérés : l'implémentation utilisée ne prend pas en charge WGT.

## Résultats à retenir

| Spécification | Coefficient U_it | p-value | Coefficient D_g,t | p-value |
|---|---:|---:|---:|---:|
| M3 pondéré avec C6120_t | −0,2548 | 0,1533 | +0,00750 | 0,8019 |
| M3 pondéré sans C6120_t | −0,3242 | 0,0849 | +0,02140 | 0,4950 |
| M3 non pondéré avec C6120_t | −0,3506 | 0,0260 | +0,01563 | 0,5198 |
| M3 non pondéré sans C6120_t | −0,4374 | 0,0081 | +0,02278 | 0,3724 |

La sensibilité à la pondération est importante : le coefficient de U_it devient statistiquement significatif dans certaines versions non pondérées, mais pas dans la spécification pondérée de référence. Ces résultats ne constituent ni une nouvelle confirmation ni une réplication indépendante.

## Diagnostics Difference-GMM

| Fenêtre d'instruments / modèle | Instruments | Groupes | p AR(2) | p Hansen | Diagnostic |
|---|---:|---:|---:|---:|---|
| Retards 2–3 | 91 | 13 475 | 0,005 | 0,050 | AR(2) défavorable |
| Retards 2–4 | 99 | 13 475 | 0,023 | <0,001 | AR(2) et Hansen défavorables |
| Retards 3–5 | 98 | 13 475 | <0,001 | 0,591 | AR(2) défavorable |
| Retards 3–6 | 106 | 13 475 | <0,001 | 0,354 | AR(2) défavorable |
| Deux retards du résultat, instruments 3–5 | 91 | 13 475 | 0,515 | 0,311 | Diagnostics non rejetés |

La dernière spécification est la seule des cinq dont les tests AR(2) et Hansen ne rejettent pas les conditions diagnostiques usuelles. Elle est non pondérée. Dans cette spécification, U_it a p = 0,772 et D_g,t p = 0,771 : aucun des deux termes n'est soutenu.

## Interprétation autorisée

Cette analyse indique que la conclusion WPIV française ne devient pas positive dans les spécifications pondérées de sensibilité. Les spécifications GMM les plus simples présentent des problèmes de diagnostics ; la seule spécification dont les diagnostics ne rejettent pas les conditions usuelles ne soutient ni U_it ni D_g,t.

Le Difference-GMM est ici un estimateur dynamique alternatif, non une stratégie d'identification causale. Il ne transforme pas les associations en effets causaux. Le résultat confirmatoire gelé reste celui du rapport WPIV principal.

## Références liées

- [Run WPIV principal 49599603940](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49599603940).
- [Run de sensibilité dynamique 49724872292](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49724872292).
- Arellano, M., & Bond, S. (1991). Some Tests of Specification for Panel Data: Monte Carlo Evidence and an Application to Employment Equations. *Review of Economic Studies*, 58(2), 277–297. https://doi.org/10.2307/2297968.
