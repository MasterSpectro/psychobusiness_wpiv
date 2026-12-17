# Psychobusiness — WP IV (France, ECB CES)

Ce dépôt développe un test empirique reproductible de l'apport des distributions d'anticipations individuelles à l'explication et à la prévision d'une issue économique agrégée. Les simulations et les contrôles logiciels ne sont pas des preuves empiriques.

## Question primaire

Les caractéristiques distributionnelles des anticipations probabilistes d'inflation (C1152) apportent-elles une information explicative et prédictive supplémentaire au-delà des variables économiques de référence et de la moyenne pondérée des anticipations ?

La comparaison confirmatoire est **M3 contre M2**, sur les mêmes origines de prévision et les mêmes observations de test :
- M0 : référence parcimonieuse (persistance/niveau et saisonnalité préspécifiés) ;
- M1 : M0 augmenté de contrôles économiques conventionnels disponibles à l'origine ;
- M2 : M1 augmenté de la moyenne pondérée des anticipations ;
- M3 : M2 augmenté de caractéristiques distributionnelles C1152 présélectionnées.

L'analyse primaire est limitée au module mensuel France, C1152, vague A0030 31 et suivantes. C1150 n'est pas fusionné dans l'analyse primaire. Les caractéristiques distributionnelles ne sont pas assimilées à la polarisation ni à l'influence sociale.

## Issue primaire et calendrier

L'issue primaire est le taux annuel de variation HICP France « all-items » du mois de vague CES + 12 mois, provenant du jeu Eurostat `prc_hicp_minr`, dimensions `freq=M`, `geo=FR`, `coicop18=TOTAL`, `unit=RCH_A`.

Le guide ECB distingue A0030 du module mensuel de celui du module trimestriel. Pour le module mensuel, A0030 commence à 4 pour avril 2020 et progresse d'une unité par vague mensuelle. La date d'origine d'une prévision en temps réel est toutefois la date de publication publique du millésime exact des microdonnées CES utilisé, et non le mois A0030. L'issue cible est à douze mois du mois de vague, mais son horizon opérationnel peut être inférieur à douze mois lorsque les microdonnées sont publiées plus tard.

## Références et audits

- [Chapitre méthodologique de référence](docs/CHAPITRE_METHODOLOGIQUE_REFERENCE_WPIV.md)
- [Audit de maturité du moteur empirique](docs/AUDIT_MATURITE_MOTEUR_EMPIRIQUE_2026-12-17.md)
- [Vérification du dictionnaire ECB C1152](docs/ECB_CES_C1152_DICTIONARY_VERIFICATION_2026-12-17.md)
- [Audit de la source HICP et de son calendrier](docs/HICP_OUTCOME_SOURCE_AUDIT_2026-12-17.md)
- [Séparation test HICP primaire / micro-panel secondaire](docs/PRIMARY_HICP_VS_MICRO_PANEL_SCOPE_2026-12-17.md)
- [Journal d'exécution autonome](docs/AUTONOMOUS_PROGRESS_LOG_2026-12-17.md)

## Ingestion HICP

La récupération reproductible de la série Eurostat est préparée avec :

```bash
python scripts/fetch_hicp.py
```

Le script archive le JSON-stat brut, un CSV normalisé et un manifeste de provenance (date de récupération, date de mise à jour déclarée, dimensions, indicateurs, valeurs manquantes et SHA-256). Il ne doit pas écraser un millésime existant. L'extraction doit être exécutée dans un environnement disposant d'un accès réseau avant tout assemblage ou estimation.

Les fonctions de parsing et de correspondance mensuelle sont dans `wpiv/hicp.py`. Elles incluent le calcul du mois de cible HICP à partir du numéro A0030 **mensuel** ; elles ne déterminent pas la date de publication du fichier microdonnées CES.

## Ingestion CES et tests

1. Déposer les fichiers CES originaux dans `data/raw/` sans les modifier.
2. Vérifier les dictionnaires et métadonnées correspondant au millésime exact.
3. Contrôler l'instrument, les vagues, les poids, les doublons et la complétude des vecteurs.
4. Archiver chaque version des fichiers avec SHA-256 et date de téléchargement.

Les identifiants de référence sont A0010 (répondant), A0020 (pays), A0030 (vague mensuelle), WGT (poids mensuel), WGT_Q (poids trimestriel), B7040_QUINTILE et les modules C1150/C1152. Les poids mensuels et trimestriels ne sont pas interchangeables.

Lancer les tests standards :

```bash
python -m unittest discover -s tests -v
```

GitHub Actions exécute la suite sur les changements du code, des tests, des scripts et de la configuration. Les derniers jobs observés n'avaient pas de runner assigné et aucune étape d'exécution ; leur échec ne prouve donc pas un échec des tests.

## Statut scientifique

Le CLI `python -m wpiv --config config/study.yml run` effectue actuellement l'inventaire et un audit CSV partiel. Il ne réalise pas encore l'estimation primaire HICP M0–M3 ni la validation prédictive.

Le script `scripts/run_wpiv.py` est une analyse secondaire de panel individuel dont l'issue est C6120 à la vague suivante. Ses résultats éventuels ne doivent pas être présentés comme validation du test primaire HICP ; les deux périmètres et leurs modèles sont documentés séparément.

Aucune estimation M0–M3 ni preuve d'un gain prédictif de M3 sur M2 n'est actuellement disponible.

## Conditions d'utilisation des microdonnées CES

Les microdonnées CES sont réservées à un usage scientifique. Aucune tentative de désanonymisation ou de rapprochement visant à identifier des individus n'est permise. Toute publication doit citer « ECB Consumer Expectations Survey », inclure la mention « This paper uses data from the ECB Consumer Expectations Survey. » et transmettre une copie de la recherche à `ecb-ces@ecb.europa.eu`.
