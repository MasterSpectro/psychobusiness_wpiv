# WPIV — audit de la sensibilité aux panels dynamiques

**Run :** [49724872292](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49724872292)  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Date :** 16 décembre 2026  
**Statut :** success  
**Artefact :** `wpiv-dynamic-panel-bias-sensitivity`, ID 16966505828.

## 1. Échantillon et contrôle d'alignement

- 140 352 observations complètes M3 ;
- 13 475 répondants ;
- 77 vagues, de 4 à 80 ;
- mêmes observations pour les modèles FE dynamiques et sans retard ;
- 113 053 paires consécutives vérifiées ;
- 100 % des retards appariés satisfont l'égalité attendue entre le retard du résultat et C6120 à la vague précédente.

Le protocole est explicitement exploratoire et ne modifie pas la spécification confirmatoire gelée.

## 2. Effets fixes : sensibilité à l'omission du résultat retardé

| Modèle | (U_{it}) β | p | (D_{gt}) β | p |
|---|---:|---:|---:|---:|
| M3 dynamique pondéré, référence | −0,2548 | 0,1533 | +0,00750 | 0,8019 |
| M3 sans C6120_t, pondéré | −0,3242 | 0,0849 | +0,02140 | 0,4950 |
| M3 sans C6120_t, non pondéré | −0,4374 | 0,0081 | +0,02278 | 0,3724 |
| M3 sans C6120_t, pondéré, double cluster répondant × vague | −0,3242 | 0,0883 | +0,02140 | 0,5130 |

L'omission du résultat retardé rend le coefficient d'entropie plus négatif, mais il reste non significatif dans les spécifications pondérées. La version non pondérée devient significative ; il s'agit du même échantillon, non d'une réplication. Le résultat dépend donc de la pondération et de la dynamique conditionnelle. Le désaccord collectif reste non significatif dans toutes ces sensibilités.

## 3. Différence-GMM Arellano–Bond

Les modèles GMM sont non pondérés : l'implémentation `pydynpd` utilisée ne prend pas en compte les poids CES WGT. Les erreurs-types sont robustes à deux étapes avec correction de Windmeijer. Les instruments GMM sont collapsés, avec effets temporels et estimation en différences.

| Spécification d'instruments | N | Groupes | Instruments | Hansen p | AR(1) p | AR(2) p | Diagnostic |
|---|---:|---:|---:|---:|---:|---:|---|
| Retards 2–3 | 95 281 | 13 475 | 91 | 0,050 | <0,001 | 0,005 | AR(2) rejeté ; Hansen limite |
| Retards 2–4 | 95 281 | 13 475 | 99 | <0,001 | <0,001 | 0,023 | Hansen et AR(2) rejetés |
| Retards 3–5 | 94 684 | 13 475 | 98 | 0,591 | <0,001 | <0,001 | AR(2) rejeté |
| Retards 3–6 | 94 684 | 13 475 | 106 | 0,354 | <0,001 | <0,001 | AR(2) rejeté |
| Deux retards du résultat, instruments 3–5 | 82 197 | 13 475 | 91 | 0,311 | 0,023 | 0,515 | Diagnostics AR(2)/Hansen non rejetés |

Les quatre premières spécifications ne satisfont pas le diagnostic AR(2), ou échouent aussi au test de Hansen. Elles ne doivent pas être interprétées comme des estimations dynamiques valides.

La dernière spécification est la seule dont les diagnostics rapportés ne rejettent pas les restrictions de suridentification ni l'absence d'AR(2). Cependant, son coefficient du résultat retardé n'est pas significatif (β = 0,325 ; SE = 0,301 ; p = 0,280), et les coefficients d'intérêt ne sont pas soutenus :
- (U_{it}) : β = −1,078 ; SE = 3,724 ; p = 0,772 ;
- (D_{gt}) : β = +0,161 ; SE = 0,553 ; p = 0,771.

La spécification GMM la plus acceptable du point de vue des diagnostics ne fournit donc pas de soutien à H1 ou H2.

## 4. Décision scientifique

1. L'alignement des retards est correctement vérifié.
2. Le résultat français H1 demeure non soutenu dans le modèle dynamique pondéré principal.
3. L'omission du retard rend H1 plus négative, mais le résultat pondéré reste non significatif ; la significativité non pondérée souligne une sensibilité aux poids.
4. La plupart des spécifications différence-GMM échouent au test AR(2) et/ou Hansen.
5. La spécification GMM avec deux retards du résultat présente des diagnostics plus acceptables, mais H1 et H2 restent très imprécises et non significatives.
6. Aucun résultat de ce workflow ne justifie une interprétation causale.

**Conclusion :** la sensibilité dynamique ne renverse pas la conclusion confirmatoire française. Elle indique que l'association estimée de l'entropie dépend de la dynamique et de la pondération, et que le GMM disponible ne fournit pas de preuve robuste en faveur de H1 ou H2.
