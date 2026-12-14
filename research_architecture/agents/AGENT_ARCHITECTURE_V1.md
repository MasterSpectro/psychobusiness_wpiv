# Architecture des agents scientifiques Psychobusiness

**Version :** 1.0 — 14 décembre 2026  
**Statut :** spécification fonctionnelle ; les rôles sont définis, leur exécution autonome n'est pas activée.

## 1. Principes d'architecture

1. Un agent n'est pas une autorité scientifique : il produit des propositions et des artefacts vérifiables.
2. Toute tâche possède un identifiant, un objectif, des entrées versionnées, un responsable logique, une sortie attendue et des critères d'acceptation.
3. Aucun agent ne peut modifier silencieusement une définition validée ou un résultat antérieur.
4. L'agent critique doit pouvoir contester les hypothèses du directeur et des autres agents.
5. L'agent d'audit exerce un contrôle indépendant ; il ne doit pas être l'auteur unique du résultat qu'il valide.
6. Les conclusions doivent être étiquetées : observation, hypothèse, interprétation, estimation, prédiction ou conclusion causale.
7. Les données brutes sensibles ne sont jamais transférées dans les journaux ou artefacts publics.
8. Le système conserve les résultats négatifs, les erreurs et les versions précédentes.

## 2. Rôles et contrats

| Agent | Mission | Entrées principales | Livrables | Critère d'acceptation |
|---|---|---|---|---|
| Directeur | Orchestrer le programme | Roadmap, décisions, tâches | Plan, arbitrages, rapports de synthèse | Dépendances respectées, décisions traçables |
| CORE | Analyser la source littéraire | Texte identifié de CORE, édition, passages | Matrice passage → idée → interprétation → proposition testable | Chaque extraction renvoie à une page/section ; aucune invention |
| Théorie | Définir les concepts | Littérature, résultats, notes | Glossaire, propositions, périmètre | Concepts distingués et reliés aux disciplines existantes |
| Épistémologie | Évaluer statut et originalité | Théorie, littérature, preuves | Carte des revendications, critères de preuve | Nouveauté non présumée ; alternatives discutées |
| Psychométrie | Développer les mesures | Items, questionnaires, données | Dictionnaire, modèles de mesure, rapports de validité | Validité adaptée à l'usage et comparabilité examinée |
| Mathématique | Formaliser les objets | Définitions, hypothèses, données | Notation, propriétés, dérivations, limites | Hypothèses explicites, symboles définis, identifiabilité discutée |\n| Mathématiques prédictives (PPM) | Concevoir et auditer les prévisions | Protocoles préenregistrés, données alignées, mesures incertaines | Baselines, validation rolling-origin, comparaisons, calibration, diagnostics de dérive | Aucune revendication prédictive sans validation hors échantillon, contrôle des fuites et incertitude |
| Données | Auditer les sources | Fichiers, dictionnaires, licences | Inventaire, couverture, harmonisation, audit | Provenance, version, population et manquants documentés |
| Économétrie | Tester les hypothèses | Données auditées, préenregistrement | Scripts, estimations, validations, diagnostics | Modèles reproductibles, inférence appropriée |
| Critique | Chercher à réfuter | Protocoles, résultats, code | Rapport contradictoire, explications concurrentes | Au moins une tentative de réfutation substantielle |
| Applications | Traduire les résultats | Résultats audités, contexte utilisateur | Cas d'usage, limites, spécifications produit | Pas d'usage dépassant les preuves |
| Audit scientifique | Contrôler indépendamment | Sources, code, données autorisées, résultats | Rapport d'audit et statut | Traçabilité, reproduction et cohérence vérifiées |

## 3. Flux de travail

1. Le directeur ouvre une tâche et en fixe le périmètre.
2. Les agents théorique, épistémologie, données et mathématique définissent les objets et contraintes en amont.
3. L'agent psychométrie valide la qualité des mesures avant leur agrégation.
4. Les agents économétrie et mathématiques prédictives réalisent les estimations et évaluations prévisionnelles prévues, selon des protocoles distincts et documentés.
5. L'agent critique tente de réfuter les résultats et documente les alternatives.
6. L'agent d'audit vérifie indépendamment les sources, calculs, scripts et affirmations.
7. Le directeur accepte, rejette ou renvoie les livrables avec une justification enregistrée.
8. L'agent applications ne peut transformer en recommandations que les résultats dont le statut et les limites sont explicites.

## 4. États d'un livrable

- `proposed` : proposition non examinée ;
- `in_progress` : travail en cours ;
- `needs_source` : source ou donnée manquante ;
- `under_critique` : soumis à contradiction ;
- `under_audit` : contrôle indépendant ;
- `accepted_provisional` : accepté provisoirement, révisable ;
- `accepted` : validé selon les critères préétablis ;
- `rejected` : rejeté, motif conservé ;
- `superseded` : remplacé par une version ultérieure.

Le statut `accepted` ne signifie pas vérité définitive ; il signifie que le livrable satisfait les critères déclarés.

## 5. Gouvernance de la mémoire scientifique

La mémoire centrale conserve :
- décisions et justifications ;
- définitions et versions ;
- hypothèses et préenregistrements ;
- sources et licences ;
- données, empreintes et dictionnaires ;
- scripts, environnements et versions ;
- résultats, incertitudes et diagnostics ;
- rapports critiques et audits ;
- limites, désaccords et éléments non résolus.

Une décision doit comporter date, auteur logique, objet, justification, preuves, statut et référence de version. Les changements de définition exigent un nouvel identifiant ou un historique explicite.

## 6. Programme transversal PPM\n\nLe PPM est un programme méthodologique, pas une revendication de nouvelle discipline mathématique autonome déjà établie. Son protocole détaillé, les modèles M0-M3, les règles de préspécification, la validation temporelle/géographique, les métriques, la propagation d'incertitude et les simulations synthétiques sont décrits dans predictive_mathematics/PPM_PROTOCOL_V1.md. Les simulations testent le pipeline, pas la théorie sur des données réelles.\n\n## 7. Limites opérationnelles

Cette architecture est une spécification. Elle ne crée pas à elle seule des agents persistants, ne leur donne pas d'accès aux données et ne lance pas de tâches en arrière-plan. Un runtime d'agents devra gérer l'authentification, les autorisations minimales, les limites de coût, les journaux, les reprises sur erreur et l'approbation humaine des actions sensibles.

L'Agent CORE reste en état `needs_source` pour l'extraction textuelle tant que le livre ou des extraits autorisés ne sont pas fournis au système.
