# Exigences scientifiques du logiciel Psychobusiness

**Version :** 0.1 — 17 décembre 2026  
**Statut :** spécification fonctionnelle et méthodologique ; aucune fonctionnalité décrite ici n'est réputée implémentée tant qu'elle n'est pas vérifiée dans le code.

## 1. Principe directeur

Le logiciel Psychobusiness ne doit pas fabriquer une apparence de scientificité à partir de tableaux de bord, de scores composites ou de prédictions. Il doit rendre explicites la provenance des données, les définitions, les transformations, les hypothèses, les modèles de référence, les validations et les limites.

Le logiciel est un instrument d'analyse et de traçabilité. Il n'est pas une preuve en soi.

## 2. Architecture fonctionnelle cible

### Module A — Registre des données
Pour chaque jeu de données :
- identifiant stable, titre, organisme producteur, URL/source, version, date de collecte/publication ;
- population cible, unité d'analyse, couverture géographique et temporelle ;
- plan d'échantillonnage, poids, strates, grappes/PSU, documentation ;
- licence, conditions d'accès, consentement et restrictions d'usage ;
- empreinte cryptographique, format, date d'importation et journal d'import ;
- statut de contrôle : déclaré, documenté, vérifié dans le fichier, validé par test.

Aucune source ne doit être affichée comme « vérifiée » sur la seule base d'une URL.

### Module B — Dictionnaire de variables
Chaque variable contient :
- nom source exact et libellé ;
- définition et concept associé ;
- unité et niveau de mesure (nominal, ordinal, intervalle, ratio, date/temps, texte) ;
- modalités et codes substantiels ;
- codes spéciaux distincts : NSP, refus, non applicable, non posé, manquant système ;
- règles de recodage versionnées ;
- provenance (document, page, ligne ou table) ;
- statut de vérification et responsable de validation.

Le logiciel doit bloquer les recodages globaux dangereux tels que « toutes les valeurs 8 et 9 sont manquantes ».

### Module C — Registre des construits
Chaque construit doit avoir une fiche :
- définition théorique et périmètre ;
- distinction avec les concepts voisins ;
- niveau d'analyse ;
- dimensions proposées et mécanisme ;
- indicateurs observés et justification de leur sélection ;
- modèle de mesure (formatif, réflexif, indicateur unique, composite descriptif) ;
- validation de contenu, structure, convergente, discriminante et invariance si pertinente ;
- limites culturelles et contextuelles ;
- statut : proposé, opérationnalisé, mesure évaluée, mesure validée dans un contexte, répliqué.

Le système ne doit jamais attribuer automatiquement le statut « validé » à un score sur la seule base d'un alpha de Cronbach ou d'une corrélation élevée.

### Module D — Registre des hypothèses
Une hypothèse est un objet versionné comprenant :
- identifiant et date d'enregistrement ;
- formulation réfutable ;
- population, contexte, unité et horizon ;
- prédicteur(s), résultat(s), direction ou forme attendue ;
- variables de confusion prévues ;
- mécanisme supposé et explications concurrentes ;
- benchmark(s) et métriques ;
- critère de soutien, de rejet ou d'indétermination ;
- statut : brouillon, préenregistrée, testée, soutenue provisoirement, non soutenue, réfutée, répliquée.

Une hypothèse ne peut pas être modifiée silencieusement après accès aux résultats. Toute modification produit une nouvelle version et conserve l'historique.

### Module E — Pipeline analytique reproductible
Chaque analyse enregistre :
- version des données et empreinte ;
- version du dictionnaire et des construits ;
- script, commit Git, dépendances et paramètres ;
- filtres, recodages et exclusions ;
- effectifs à chaque étape ;
- spécification du modèle et estimateur ;
- gestion du plan de sondage et des poids ;
- diagnostics, incertitudes et métriques ;
- graines aléatoires lorsque pertinentes ;
- environnement d'exécution et journaux.

Les transformations doivent être déterministes lorsque possible. Les données brutes sont immuables ; les transformations créent des dérivés traçables.

### Module F — Comparaison et validation
Le logiciel doit distinguer :
- ajustement descriptif dans l'échantillon ;
- association ajustée ;
- valeur explicative incrémentale ;
- validation interne ;
- validation externe ;
- validation temporelle/prospective ;
- évaluation causale ;
- utilité décisionnelle.

Les modèles concurrents doivent être évalués sur les mêmes unités et informations disponibles au même moment. Le système doit détecter ou signaler les risques de fuite temporelle, de surajustement et d'échantillons de comparaison différents.

### Module G — Rapport scientifique
Tout rapport contient :
1. question et estimand ;
2. données, provenance, licence et population ;
3. mesures et statut de validité ;
4. préspécification et écarts ;
5. échantillon, exclusions et données manquantes ;
6. méthode et plan d'échantillonnage ;
7. résultats avec incertitude ;
8. benchmarks et métriques ;
9. analyses de sensibilité ;
10. limites et interprétation autorisée ;
11. code, données dérivées et artefacts reproductibles.

Le logiciel doit permettre de publier des résultats nuls, contradictoires ou négatifs au même titre que les résultats positifs.

## 3. Statuts de preuve — vocabulaire contrôlé

| Statut | Signification | Formulation autorisée |
|---|---|---|
| Proposé | Définition théorique non encore testée | « construit proposé » |
| Documenté | Source et libellé documentés | « variable documentée » |
| Audité | Domaine, codage et données contrôlés | « variable auditée dans cette version » |
| Opérationnalisé | Indicateurs définis et calcul reproductible | « opérationnalisation testée » |
| Mesure évaluée | Propriétés de mesure examinées dans un échantillon | « mesure évaluée dans l'échantillon X » |
| Validé dans un contexte | Validité soutenue pour une population/contexte défini | « validé dans le contexte X » |
| Répliqué | Résultat reproduit dans une étude indépendante appropriée | « résultat répliqué dans X » |
| Prospectivement validé | Performance confirmée sur un jeu temporel indépendant ou étude prospective | « validé prospectivement pour l'horizon X » |

Le statut est toujours attaché à une version, un échantillon, un contexte et une date. Aucun statut général ou permanent n'est accordé à un construit ou modèle.

## 4. Règles de sécurité analytique

- Ne pas mélanger perception et mesure objective.
- Ne pas appeler « prédiction » un ajustement rétrospectif.
- Ne pas appeler « causal » un coefficient de régression observationnelle sans stratégie d'identification.
- Ne pas produire d'inférence design-based sans plan de sondage authentifié.
- Ne pas construire un indice composite sans théorie de mesure et validation.
- Ne pas masquer les non-réponses et les exclusions.
- Ne pas utiliser un test final pour sélectionner les variables, seuils ou hyperparamètres.
- Ne pas permettre de réutiliser les données de test final comme données d'entraînement.
- Ne pas transformer automatiquement une corrélation en recommandation d'action.

## 5. MVP scientifique prioritaire

Le premier MVP ne doit pas essayer de couvrir tous les domaines du business. Il doit réussir un cas reproductible et auditable.

### MVP-1 : pilote Afrobarometer Togo R10
- import contrôlé du CSV/SAV ;
- empreinte et provenance ;
- validation des colonnes, libellés, modalités et codes spéciaux ;
- audit de complétude et des distributions ;
- authentification du poids, des strates et de la PSU ;
- reproduction du Lived Poverty Index officiel ;
- modèles B0/B1/P1/P2/P3 du plan préanalytique ;
- rapport d'effectifs, données manquantes, diagnostics et limites ;
- export des seuls agrégats, jamais du microfichier brut.

**Critère de sortie :** audit reproductible, tests réussis, métadonnées de plan vérifiées, analyses préspécifiées exécutées sur le fichier officiel et résultats interprétables avec leurs incertitudes. Si l'identifiant PSU ou les métadonnées sont insuffisants, le logiciel doit bloquer l'inférence design-based et afficher explicitement cette limite.

### MVP-2 : registre des construits et hypothèses
- fiches de concepts ;
- hypothèses versionnées ;
- lien entre hypothèse, indicateurs, jeu de données, script et rapport ;
- journal des changements et écarts à la préspécification.

### MVP-3 : évaluation prédictive prospective
À construire seulement après obtention de données longitudinales ou temporelles adaptées, avec séparation temporelle, benchmark et holdout indépendant.

## 6. Gouvernance et qualité

- Les définitions, hypothèses et scripts sont versionnés.
- Les résultats doivent pouvoir être reconstruits depuis un commit et un jeu de données identifiés.
- Les changements de code de recodage déclenchent les tests correspondants.
- Les données brutes ne sont pas commitées dans Git.
- Les secrets, données personnelles et identifiants ne sont jamais placés dans les artefacts publics.
- Les artefacts CI sont agrégés, documentés, limités dans le temps et inspectables.
- Une exécution échouée reste visible ; aucune défaillance ne doit être masquée par un rapport partiel.

## 7. Critères d'acceptation du produit

Une fonctionnalité analytique est acceptée si :
1. son objectif scientifique est documenté ;
2. les entrées et sorties sont spécifiées ;
3. les transformations ont des tests ;
4. les valeurs manquantes et cas limites sont traités ;
5. la provenance est conservée ;
6. le résultat peut être reproduit ;
7. les limites sont affichées à l'utilisateur ;
8. aucune revendication de preuve supérieure n'est faite que celle autorisée par le protocole.

**Décision de conception :** le logiciel Psychobusiness doit être construit autour de la traçabilité scientifique et des niveaux de preuve, et non autour d'un « score universel » qui résumerait artificiellement les comportements économiques.
