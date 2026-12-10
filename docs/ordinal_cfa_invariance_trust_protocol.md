# Psychobusiness — protocole CFA ordinale et invariance du bloc de confiance institutionnelle

**Statut au 10 décembre 2026 :** une première exécution a produit des modèles convergents, mais son ordre de comparaison était inadéquat pour des indicateurs ordinaux : lavaan a signalé que le modèle « scalaire » n'était pas imbriqué dans le modèle « métrique ». Ses tests de différence ne sont donc pas interprétés. Le script a été corrigé pour suivre l'identification ordinale de Wu–Estabrook : seuils d'abord, puis seuils + charges. Le run de cette séquence corrigée doit être examiné avant toute conclusion.

## 1. Pourquoi commencer par ce bloc ?

Les cinq items CES `c8011_1` à `c8011_5` mesurent la confiance déclarée envers la BCE, la Commission européenne, le Parlement européen, les Nations unies et la banque centrale nationale. Ils utilisent une échelle ordonnée commune de 0 à 10. Le bloc est disponible aux vagues 74, 77 et 80. Les diagnostics descriptifs antérieurs indiquent une forte cohérence interne (alpha standardisé 0,9392–0,9406) et une première composante dominante (80,56–80,91 % de variance des rangs).

Ce bloc est le meilleur candidat disponible pour un premier test ordinal multi-indicateurs. Il ne représente qu'une dimension étroite de confiance institutionnelle ; il ne doit pas être confondu avec la confiance interpersonnelle du Background (`b4100`).

## 2. Modèle préspécifié

Un modèle unidimensionnel ordinal est testé :

```text
trust =~ c8011_1 + c8011_2 + c8011_3 + c8011_4 + c8011_5
```

- Estimateur : WLSMV.
- Paramétrisation : theta.
- Les cinq items sont déclarés ordonnés, avec les modalités 0–10 conservées.
- Les codes spéciaux (-888, -666, -777, -555, -999) sont traités comme non-réponses, jamais comme des points de l'échelle.
- Aucun regroupement de catégories, parcel, modification guidée par les indices de modification ou suppression post-hoc d'items n'est autorisé dans ce premier test.
- Les sorties ne contiennent que des diagnostics agrégés ; aucun score factoriel individuel n'est exporté.

## 3. Deux tests de comparabilité distincts

### 3.1 Comparabilité entre pays — vague 80

Une CFA multi-groupe est estimée pour les onze pays de la vague 80. Trois niveaux sont comparés :

1. Configural : même forme du modèle dans chaque pays.
2. Métrique : charges factorielles contraintes à l'égalité.
3. Scalaire ordinale : charges et seuils des réponses contraintes à l'égalité.

Les tests WLSMV de différence de modèles et les changements de CFI/RMSEA sont rapportés. Les seuils usuels (par exemple |ΔCFI| ≤ 0,010 et |ΔRMSEA| ≤ 0,015) sont des repères de diagnostic, pas une règle mécanique. La qualité d'ajustement absolue, les paramètres, les résidus et les groupes sont inspectés conjointement.

### 3.2 Comparabilité temporelle — vagues 74, 77 et 80

Les répondants peuvent revenir dans plusieurs vagues. Pour éviter de traiter une même personne comme trois observations indépendantes dans une CFA multi-groupe transversale, le script attribue chaque répondant à une seule des vagues auxquelles il a répondu, au moyen d'une affectation aléatoire reproductible (graine 20261210). Une CFA multi-groupe compare ensuite les trois groupes indépendants ainsi constitués.

Ce test évalue une comparabilité transversale entre groupes de vagues. Il ne remplace pas une CFA longitudinale à mesures répétées avec structure de covariance intra-individu.

## 4. Limites et décisions

- Les CFA sont non pondérées : les sorties ne sont pas des estimations de population tenant compte du plan de sondage.
- L'absence de certaines catégories 0–10 dans un groupe-item entraîne un statut `category_support_failure`. Aucune fusion de catégories n'est faite automatiquement.
- Les catégories rares, l'asymétrie, les dépendances résiduelles et la redondance des cinq items doivent être examinées.
- L'alpha très élevé peut signaler une redondance ; il ne suffit pas à prouver la validité convergente ou discriminante.
- Un modèle qui converge n'est pas automatiquement accepté. Si l'ajustement configural est insuffisant, les tests d'invariance ne justifient aucune conclusion.
- Même si l'invariance du bloc est soutenue, elle ne valide ni la totalité de Psychobusiness, ni les autres dimensions, ni un indice global.

## 5. Exécution reproductible

- Script : `scripts/run_psychobusiness_ordinal_cfa_invariance.R`.
- Workflow : `.github/workflows/psychobusiness-ordinal-cfa.yml`.
- Rapport agrégé attendu : `outputs/psychobusiness_ordinal_cfa_invariance_trust.json`.

L'exécution doit être terminée avec succès et le rapport examiné avant toute mise à jour des conclusions du manuscrit. Le test du bloc de confiance est un premier jalon ; les items Background de planification, risque, confiance interpersonnelle, inégalité et connaissances ne doivent pas être agrégés en un facteur unique. Plusieurs sont des indicateurs isolés ou des mesures de choix et exigent une stratégie de mesure différente.


## 8. Résultats du run threshold-first — 10 décembre 2026

Le run corrigé [48593757423](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593757423) a convergé pour les comparaisons pays et temporelles ; les diagnostics post-estimation sont positifs. Les comparaisons utilisent désormais la séquence ordinale seuils, puis seuils + charges, sans avertissement de non-nesting.

- Pays, vague 80 : modèle seuils + charges, CFI scaled = 0,99399 ; TLI = 0,99866 ; RMSEA scaled = 0,07394 ; SRMR = 0,02851. Par rapport au modèle seuils, ΔCFI = −0,00009 et ΔRMSEA = −0,00261. Le test WLSMV exact rejette l'égalité stricte (p = 1,22 × 10⁻³³), mais les changements d'ajustement approximatif sont négligeables.
- Temps, vagues 74/77/80 attribuées à des répondants distincts : CFI scaled = 0,99396 ; TLI = 0,99824 ; RMSEA scaled = 0,07791 ; SRMR = 0,02925. Par rapport au modèle seuils, ΔCFI = +0,00038 et ΔRMSEA = −0,00572 ; le test WLSMV n'est pas significatif (p = 0,329).

Les charges standardisées configurationnelles sont élevées et stables : entre pays, les plages vont de 0,767 à 0,968 selon l'item ; entre vagues, elles vont de 0,806 à 0,942. Le modèle configurationnel libre présente toutefois un RMSEA scaled élevé (~0,316) malgré CFI et SRMR favorables ; ce diagnostic doit rester visible dans toute publication.

**Décision provisoire :** forte cohérence unidimensionnelle et comparabilité temporelle approximative soutenue ; comparabilité pays approximative plausible mais égalité stricte rejetée par le test exact. Ne pas comparer les moyennes latentes par pays sans diagnostics supplémentaires et sans examiner les résidus locaux. Le rapport complet est dans [monthly_wave80_trust_cfa_invariance.md](monthly_wave80_trust_cfa_invariance.md).
