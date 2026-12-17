# Contrat d'évaluation comparative multi-horizons PPM

**Statut :** contrat logiciel et protocole d'audit. Aucun modèle réel n'a été ajusté et aucune performance empirique n'est revendiquée.

## Objet

Le module `multihorizon_evaluation.py` impose une comparaison équitable des modèles B0, B1, P1, P2 et P3 sur les horizons préenregistrés de 12, 24, 36 et 60 mois. Les horizons peuvent être exécutés par sous-ensemble, mais ne doivent pas être fusionnés dans une métrique unique qui masquerait les différences de difficulté.

- B0/B1 : références conventionnelles, dont la composition exacte doit être documentée dans le registre du modèle.
- P1/P2/P3 : modèles enrichis, dont l'ajout de variables psychologiques/sociales doit être explicite et traçable.
- Chaque modèle doit utiliser les mêmes cas d'origine, les mêmes fenêtres cibles, les mêmes valeurs observées et le même périmètre de population pour un horizon donné.
- Chaque prédicteur effectivement utilisé doit appartenir aux métadonnées auditées pour le cas et être admissible à la date d'origine.
- Les transformations, imputations, standardisations et sélections doivent être ajustées uniquement sur l'information d'entraînement de chaque origine.

## Contrat des données

Chaque cas fournit un identifiant stable, une date d'origine, un horizon, une fenêtre cible strictement postérieure à l'origine, l'identifiant de la cible et les métadonnées de provenance de l'union des variables candidates. Chaque sortie de modèle fournit l'identifiant du cas, les identifiants des prédicteurs utilisés, la prédiction et la valeur observée.

Le contrôle rejette les cas dont les métadonnées temporelles sont inadmissibles, les modèles qui ne couvrent pas les mêmes cas, les cibles observées divergentes entre modèles et les prédicteurs non audités. Les résultats sont comptés séparément par horizon.

## Chevauchement des fenêtres cibles

Deux origines peuvent produire des fenêtres cibles qui se chevauchent. Les erreurs correspondantes ne sont alors pas indépendantes. En l'absence d'une méthode d'inférence dépendance-aware déclarée (par exemple bootstrap par blocs, HAC ou regroupement par origine), le contrat rejette l'analyse. La déclaration d'une méthode ne signifie pas que cette méthode a été calculée : son implémentation, ses hypothèses et ses diagnostics restent à fournir avant toute inférence.

## Limites

Le module ne forme aucun modèle, ne calcule aucune métrique de performance, n'authentifie aucune source, ne reconstruit aucun millésime historique et ne calcule aucun intervalle de confiance. Son statut `admissible_for_descriptive_comparison` autorise uniquement une comparaison descriptive sur des cas communs et temporellement admissibles. Il ne constitue ni validation prédictive, ni preuve causale, ni démonstration générale de Psychobusiness.

Les résultats synthétiques servent exclusivement à tester le contrat logiciel. Aucun microfichier n'est intégré au dépôt.
