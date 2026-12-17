# Journal d'exécution autonome — 17 décembre 2026

## Branche et révision

- Dépôt : `MasterSpectro/psychobusiness_wpiv`
- Branche : `data/togo-official-source-registry-2026-12-17`
- HEAD vérifié : `8c5ff043dd7d178236445f367c0a011e8b7cebb6`

## Travaux de ce lot

1. Ajout de `wpiv/hicp.py` : lecture du JSON-stat Eurostat, validation stricte des dimensions France / mensuel / all-items / taux annuel, conservation des indicateurs de statut et des valeurs manquantes, archive immuable JSON + CSV + sidecar SHA-256.
2. Ajout de `scripts/fetch_hicp.py` : commande de téléchargement de la série officielle `prc_hicp_minr`.
3. Ajout de `tests/test_hicp.py` : tests unitaires sur le parsing, les valeurs manquantes, les flags, les empreintes, l'absence d'écrasement et l'alignement des mois.
4. Ajout de la correspondance mensuelle A0030 → mois de vague → mois cible HICP à douze mois. Elle est limitée au module mensuel et documentée à partir du guide ECB version 9.
5. Correction de `config/study.yml` : distinction entre l'horizon primaire HICP de douze mois calendaires après la vague et l'horizon secondaire individuel « prochaine vague ».
6. Correction de `config/outcome.yml` : date d'origine de prévision fondée sur la date de publication du millésime CES effectivement utilisé.
7. Mise à jour du README pour refléter le périmètre C1152-only du test primaire HICP.
8. Documentation de la distinction entre le test primaire HICP agrégé et le script micro-panel individuel `scripts/run_wpiv.py`.

## Résultat de l'audit de calendrier

Le guide ECB 2026 version 9 définit A0030 pour le module mensuel comme un numéro de vague commençant à 4 en avril 2020 et progressant chaque mois. La vague 31 correspond à juillet 2022. Avec la couverture Eurostat actuelle jusqu'à novembre 2026, les vagues 31 à 71 donnent au maximum 41 origines dont le mois cible HICP à +12 est couvert (juillet 2023 à novembre 2026).

Ces 41 origines sont une borne théorique de calendrier. Le nombre d'observations réellement admissibles reste à calculer après téléchargement et vérification des données HICP, contrôle des vecteurs C1152, des vagues disponibles et des dates de publication des millésimes CES.

## Vérification des tests et blocages

- GitHub Actions run `50103556274`, tentative 2 : échec de job, mais les jobs consultés ne fournissent aucune étape d'exécution (`steps: null`) et aucun runner assigné.
- Il n'est donc pas possible de conclure que les tests ont échoué sur le code ; leur exécution reste non vérifiée.
- Le téléchargeur Eurostat est implémenté mais n'a pas été exécuté dans cet environnement. Aucun fichier HICP Eurostat ni aucun manifeste d'extraction réelle n'a été créé.
- L'assemblage CES-HICP, l'estimation M0-M3, les diagnostics d'inférence temporelle et la validation prédictive restent non exécutés.

## Prochaine séquence

1. Exécuter `python scripts/fetch_hicp.py` dans un environnement réseau, puis vérifier le JSON-stat brut et les flags de chaque observation.
2. Archiver les versions et dates de publication des fichiers CES et déterminer le premier instant où chaque millésime était publiquement disponible.
3. Construire le panel mensuel des vagues C1152 admissibles et la cible HICP à +12, sans utiliser de dates de publication futures.
4. Calculer les variables agrégées pondérées, l'ESS, la dispersion et les mesures d'entropie/désaccord présélectionnées.
5. Fixer le jeu de contrôles économiques, la fenêtre d'estimation et les origines de test avant d'estimer M0-M3.
6. Exécuter les comparaisons hors échantillon M3 contre M2 avec inférence tenant compte du chevauchement des horizons.
