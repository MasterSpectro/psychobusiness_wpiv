# Audit de reproductibilité et de gouvernance des artefacts du dépôt

**Date :** 21 décembre 2026  
**Branche auditée :** `main`  
**Périmètre :** inventaire Git, tests visibles et workflows GitHub Actions.  
**Statut :** audit documentaire fondé sur les métadonnées et fichiers du dépôt ; aucune donnée brute n'a été téléchargée, ouverte ou analysée pendant cet audit.

## 1. Résumé

L'inventaire de `main` révèle trois points qui empêchent de considérer la reproductibilité et la gouvernance des artefacts comme closes :

1. Plusieurs fichiers CSV de grande taille sont versionnés sous `data/raw/`, notamment des extractions CES mensuelles 2022–2026 et un fichier trimestriel 2026. Leur présence dans Git ne prouve ni leur licence, ni leur provenance complète, ni leur admissibilité à la redistribution dans ce dépôt privé.
2. Des artefacts d'environnement Python et des caches compilés sont versionnés sous `runtime/`, `tests/__pycache__/` et `wpiv/__pycache__/`. Ils rendent le dépôt plus lourd et peuvent masquer la dépendance à un environnement local particulier.
3. Les quatre workflows visibles sur `main` sont déclenchés par des branches spécifiques et des chemins spécifiques, ou par lancement manuel. Aucun workflow générique de tests Python sur toutes les pull requests n'a été trouvé dans l'inventaire de `.github/workflows/`.

Ces constats sont des problèmes de gouvernance/reproductibilité à examiner ; ils ne démontrent pas que les données sont illicites ou que les résultats scientifiques sont erronés.

## 2. Inventaire vérifié

### 2.1 Données versionnées

Les chemins suivants figurent dans l'arbre Git de `main` :

- `data/raw/ecb.CES_data_2022_monthly.en.csv` — 83 094 002 octets ;
- `data/raw/ecb.CES_data_2023_monthly.en.csv` — 94 979 693 octets ;
- `data/raw/ecb.CES_data_2024_monthly.en.csv` — 99 468 812 octets ;
- `data/raw/ecb.CES_data_2025_monthly.en.csv` — 89 582 616 octets ;
- `data/raw/ecb.CES_data_2026_monthly.en.csv` — 62 180 316 octets ;
- `data/raw/ecb.CES_data_2026_quarterly.en.csv` — 10 619 836 octets ;
- `data/raw/ecb.CES_data_background.en.csv` — 10 530 380 octets.

Les trois classeurs de métadonnées CES se trouvent séparément sous `data/metadata/`. Cet inventaire ne vérifie pas le contenu, les colonnes, les identifiants, les restrictions de licence ni la présence éventuelle de données personnelles.

**Action de gouvernance requise avant toute diffusion ou nouvelle copie :** vérifier, fichier par fichier, la source officielle, la version, les conditions d'utilisation et de redistribution, la présence d'identifiants directs ou indirects et le besoin réel de conserver une copie brute dans Git. Tant que cette vérification n'est pas faite, ne pas étendre ces fichiers à d'autres branches, artefacts ou dépôts. Ne pas supprimer ou réécrire l'historique dans le cadre de cet audit documentaire.

### 2.2 Artefacts d'exécution

L'arbre contient un environnement Python embarqué Windows sous `runtime/` (interpréteur, DLL et archive ZIP), ainsi que des fichiers `.pyc` dans `tests/__pycache__/` et `wpiv/__pycache__/`.

Ces éléments ne remplacent pas une définition explicite de l'environnement reproductible. Le dépôt ne présente pas de `.gitignore` à sa racine dans l'inventaire consulté.

**Recommandation :** définir l'environnement source (version Python, dépendances directes et verrouillage des dépendances), puis traiter les binaires/caches comme des artefacts générés. Toute suppression des éléments déjà suivis doit faire l'objet d'une PR dédiée après vérification des usages Windows et de la chaîne de distribution ; ne pas les retirer implicitement dans ce lot.

### 2.3 Tests et workflows

Le fichier `tests/test_scientific.py` contient quatre tests unitaires sur l'entropie normalisée, la taille d'échantillon effective, la distribution pondérée/Jensen–Shannon et le journal d'exclusion de vecteurs de probabilités invalides.

Quatre workflows sont présents sur `main` :

- `ppm-alternative-hypotheses.yml` : branche `research/ppm-alternative-hypotheses-v1` ;
- `ppm-measurement-uncertainty.yml` : branche `research/ppm-survey-weights-prototype` ;
- `ppm-sensitivity-benchmark.yml` : branche `research/ppm-survey-weights-prototype` ;
- `ppm-survey-design.yml` : branche `research/ppm-survey-weights-prototype`.

Ils couvrent des suites spécialisées, mais leurs déclencheurs ne constituent pas une couverture générique de tous les changements de code du dépôt. Le workflow de sensibilité utilise notamment Python 3.12 et installe `jsonschema==4.23.0`. Les workflows observés référencent des actions par tags majeurs (`@v4`, `@v5`) plutôt que par SHA complet ; ce n'est pas une preuve de compromission, mais la traçabilité de la dépendance d'action est moins stricte qu'un verrouillage par SHA.

## 3. Ce qui a été vérifié — et ce qui ne l'a pas été

**Vérifié par lecture de l'arbre et des fichiers Git :**
- existence et tailles des chemins listés ;
- présence des artefacts Python et caches ;
- contenu des quatre tests visibles ;
- déclencheurs et commandes des quatre workflows visibles.

**Non exécuté dans cet audit :**
- aucune suite Python locale : l'environnement de cette exécution n'a pas été cloné ni préparé pour exécuter le projet ;
- aucun workflow n'a été déclenché manuellement ;
- aucune donnée CES brute n'a été ouverte ou analysée ;
- aucune validation de licence, anonymisation ou provenance des CSV ;
- aucun contrôle d'historique Git sur la présence antérieure d'identifiants ou de secrets.

L'absence d'exécution ne doit pas être présentée comme un test réussi. Les statuts CI doivent être lus à partir des runs correspondant exactement au commit et à la branche concernés.

## 4. Plan de remédiation par lots séparés

1. **Gouvernance des données (revue humaine indispensable avant action destructive)** : établir une matrice source/licence/provenance/champs/risque/règle de stockage pour chaque fichier de `data/raw/`. Déterminer si le dépôt peut conserver les fichiers, seulement des empreintes et scripts de téléchargement, ou des extraits synthétiques.
2. **Hygiène Git** : proposer un `.gitignore` et une PR distincte pour les caches nouvellement générés. Examiner séparément le statut des binaires `runtime/` et les besoins de distribution Windows.
3. **Environnement reproductible** : définir une seule source de vérité pour les dépendances et la version Python, sans installer de dépendances flottantes dans les workflows de recherche.
4. **CI transversale** : ajouter, dans une PR indépendante, une suite minimale non destructive sur les changements Python, sans exécuter ni modifier les analyses confirmatoires WPIV/CES. Les tests spécifiques et benchmarks lourds restent dans leurs workflows spécialisés.
5. **Sécurité des actions** : inventorier les actions et leurs SHA de release vérifiés, puis envisager leur épinglage par SHA complet selon le guide GitHub et SPEC 8 Scientific Python.

## 5. Protection du périmètre scientifique

Cet audit n'a modifié ni les données, ni le code, ni les analyses confirmatoires WPIV/CES. Il n'ajoute aucun résultat empirique et ne constitue pas une validation du PPM ou de Psychobusiness.

Les travaux de recherche peuvent continuer sur des branches séparées, mais la clôture G0/G3 du plan autonome doit rester conditionnée à la résolution documentée des points de gouvernance et à des exécutions de tests effectivement observées.

## 6. Références de pratiques

- GitHub, *Building and testing Python*: https://docs.github.com/en/actions/tutorials/build-and-test-code/python
- Scientific Python Development Guide, *GitHub Actions: Introduction*: https://learn.scientific-python.org/development/guides/gha-basic/
- Scientific Python, *SPEC 8 — Securing the Release Process*: https://scientific-python.org/specs/spec-0008/

Ces références guident les recommandations d'ingénierie ; elles ne constituent pas des preuves sur le comportement de ce dépôt.
