# PPM — interface de variance par poids répliqués, V1

## Objectif

Le prototype de pondération par cas ne suffit pas pour l'inférence fondée sur un plan d'enquête complexe. Cette extension ajoute une interface générique pour calculer la covariance d'estimateurs à partir de poids répliqués fournis par le plan d'enquête.

## Formule

Pour un estimateur complet \\(\hat\beta\\), des estimations répliquées \\(\hat\beta_r\\), un facteur global \\(c\\) et des facteurs individuels \\(r_r\\), la covariance est calculée sous la forme :

\\[
\widehat{V}(\hat\beta)=c\sum_{r=1}^{R} r_r
(\hat\beta_r-\beta_c)(\hat\beta_r-\beta_c)^T.
\\]

Le centre \\(\beta_c\\) est explicitement choisi entre l'estimation complète et la moyenne des estimations répliquées. Ce choix, le facteur global, les facteurs de réplication et le nom du schéma doivent provenir de la documentation de l'enquête.

## Implémentation

- `research_architecture/survey_design/replicate_variance.py` : calcul de covariance générique et intégration avec le WLS pondéré.
- `research_architecture/survey_design/tests/test_replicate_variance.py` : tests de formule, centrage, validation des facteurs et intégration WLS.
- `.github/workflows/ppm-survey-design.yml` : CI ciblée pour cette interface, distincte du grand banc Monte Carlo.

L'interface ne devine pas les facteurs BRR, Fay-BRR, jackknife ou bootstrap. Elle refuse les métadonnées incomplètes ou incohérentes.

## Limites

Cette extension ne produit pas automatiquement des degrés de liberté, des valeurs critiques, des p-values ou des intervalles de confiance. Elle ne reconstruit pas les strates ou unités primaires manquantes et ne remplace pas les poids répliqués officiels. Une estimation n'est défendable que si le schéma, les facteurs et la convention de centrage correspondent à la documentation du plan d'enquête.

Aucune donnée d'enquête réelle n'est encore branchée. Les tests sont synthétiques et valident seulement le contrat logiciel.
