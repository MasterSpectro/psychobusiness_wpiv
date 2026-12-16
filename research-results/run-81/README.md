# Archive des résultats WPIV — run 81

## Provenance

- Dépôt source : `Spectro-Etonam01/psychobusiness_wpiv`
- Dépôt central : `MasterSpectro/psychobusiness_wpiv`
- Branche de travail : `automation/wpiv-reproducible-pipeline`
- Commit analysé : `1cc7ded734eb15283c6b92ca3b53266efb591448`
- Exécution GitHub Actions source : [run 81](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48499901363)
- Artifact : `wpiv-audit-reports`, ID `16386520906`
- SHA-256 de l'archive : `923b5088f5ac9cecbe256395421707a933d2571870b732d26452d6b5886e9b21`
- Généré le 10 décembre 2026 ; expiration annoncée de l'artifact : 9 janvier 2027.

Cette note archive les principaux résultats agrégés du run source. Elle ne remplace pas l'archive Actions originale et ne contient aucune microdonnée ni aucun identifiant de répondant.

## État technique

Le job `audit-and-describe` et toutes ses étapes ont terminé avec succès : téléchargement des fichiers CES, installation, tests scientifiques, audit, construction des variables, estimation, comparabilité internationale et publication des rapports agrégés.

Statut global du manifeste : `COMPLETED_WITH_DOCUMENTED_SECONDARY_LIMITS`.

## Audit CES France

- 231 240 lignes répondants-vagues auditées ; vagues 4 à 81.
- 0 doublon de clé répondant-vague.
- 218 540 lignes probabilistes valides et 12 700 invalides/exclues.
- Échantillon de modèles individuels M2 et de groupe M3 : 140 352 observations.

## Résultats confirmatoires français

| Test | Estimation | p-value | Conclusion à 5 % |
|---|---:|---:|---|
| H1 — coefficient de (U_{it}) | −0,25491 | 0,1536 | Non significatif |
| H2 — coefficient de (D_{gt}) | +0,00750 | 0,8019 | Non significatif |
| Test conjoint H1/H2 | χ²(2) = 2,0958 | 0,3507 | Non significatif |

Ces résultats ne soutiennent pas H1 ni H2 au seuil de 5 %. Ils ne démontrent pas non plus que les effets sont nuls.

## Validation temporelle

Le test hors période porte sur les vagues 69–80 (12 825 observations de test).

| Modèle | MAE | RMSE |
|---|---:|---:|
| M0 | 3,31055 | 7,57330 |
| M1 | 3,30850 | 7,58027 |
| M2 | 3,31137 | 7,58127 |
| M3 | 3,30714 | 7,58077 |

Le gain MAE de M3 par rapport à M0 est minime (+ aucun gain substantiel : environ 0,0034 point de baisse), tandis que le RMSE est légèrement moins bon. Le run 81 ne démontre donc pas un gain prédictif robuste de M3.

## Extension internationale — exploratoire

Les modèles internationaux restent distincts du benchmark confirmatoire français.

- Cohorte de six pays : M3, (U_{it}) = −0,36417 (p = 0,000062) ; (D_{gt}) = −0,00399 (p = 0,764).
- Cohorte de onze pays : M3, (U_{it}) = −0,24043 (p = 0,0183) ; (D_{gt}) = −0,00334 (p = 0,792).

Les associations de (U_{it}) ne sont pas des effets causaux. Le désaccord collectif (D_{gt}) n'est pas significatif dans ces deux estimations groupées.

## Extension trimestrielle

- 75 227 observations françaises sur 26 vagues trimestrielles.
- Appariement exact avec les mesures mensuelles : 75 197 observations, soit 99,960 %.
- Q2302 présente un support intra-individuel faible ; Q2302 et Q2352 restent des probabilités subjectives et ne sont jamais assimilées à des transitions d'emploi réalisées.

## Décisions de continuité

1. Conserver le protocole confirmatoire français et ses conclusions non significatives.
2. Garder les extensions internationales et trimestrielles comme analyses secondaires/exploratoires.
3. Ne pas convertir une association prédictive en preuve causale.
4. Poursuivre les diagnostics d'identification économique sur l'échantillon M3 gelé, sans modifier silencieusement la spécification confirmatoire.
5. Maintenir les rapports agrégés uniquement ; ne jamais publier les microdonnées CES ou les identifiants individuels.

Voir aussi `results_summary.json` pour les valeurs structurées.
