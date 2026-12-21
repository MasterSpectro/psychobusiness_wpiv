> **Note de mise à jour — 21 décembre 2026 :** ce document contient un plan éditorial historique. Pour la définition scientifique actuelle, le périmètre empirique, la concordance H1–H6 et l'état des trente chapitres, se référer à `00_architecture_editoriale.md` et `../docs/PSYCHOBUSINESS_MANUSCRIPT_ARCHITECTURE_H1_H6_CONCORDANCE_2026-12-21.md`. Les chapitres et intitulés ci-dessous ne prévalent pas sur le manuscrit consolidé de trente chapitres.\n\n# Psychobusiness — projet de livre scientifique

**Auteur : Tété Etonam Kondo**  
**Version de travail : 0.2 — 16 décembre 2026**  
**Statut :** manuscrit en construction par lots. Les conclusions empiriques restent subordonnées aux audits, aux résultats reproductibles et aux réplications indépendantes.

## Titre de travail

**Psychobusiness — Psychologie économique des décisions, des anticipations et des comportements : fondements, mesures et preuves empiriques**

## Promesse scientifique du livre

Ce livre ne cherchera pas à proclamer que Psychobusiness « marche ». Il exposera une théorie et un programme de recherche qui doivent pouvoir être testés, reproduits, contestés et, si nécessaire, corrigés. Le terme Psychobusiness désigne ici un cadre interdisciplinaire pour étudier les liens entre perceptions économiques, anticipations subjectives, connaissances, confiance, préférences, contraintes matérielles et décisions économiques.

La preuve recherchée doit être graduelle :
1. **Validité descriptive :** les variables et distributions sont correctement mesurées.
2. **Validité de mesure :** les indicateurs représentent bien les concepts annoncés.
3. **Reproductibilité :** les résultats résistent aux choix analytiques raisonnables et aux rééchantillonnages.
4. **Transportabilité :** les relations se retrouvent dans d'autres périodes, populations et pays, avec des mesures comparables.
5. **Validité prédictive :** les variables Psychobusiness améliorent les prévisions hors échantillon par rapport à des références simples et solides.
6. **Identification causale :** seulement lorsqu'un dispositif crédible permet d'isoler un effet causal.

Une étape franchie ne vaut pas validation des étapes suivantes.

## Architecture du livre

### Partie I — Fonder le champ
1. Pourquoi étudier ensemble psychologie et économie ?
2. Définir précisément Psychobusiness : objet, concepts et frontières.
3. De l'intuition à l'hypothèse falsifiable.
4. Ce que les premières recherches CES permettent de dire.
5. Ce qui compte comme preuve scientifique — et ce qui n'en est pas.

### Partie II — Construire les concepts et les mesures
6. Perceptions, croyances et anticipations économiques.
7. Incertitude subjective, désaccord et distributions de croyances.
8. Connaissances financières, confiance, risque et horizon temporel.
9. Mesures latentes, indicateurs observés et indices composites.
10. Erreurs de mesure, non-réponse, pondérations et comparabilité.

### Partie III — Méthodes et infrastructure empirique
11. Enquêtes longitudinales et données répétées.
12. Statistiques descriptives, modèles à effets fixes et erreurs-types.
13. ACM, MFA, CFA, CCA et méthodes adaptées aux échelles.
14. Validation croisée temporelle, bootstrap et tests de robustesse.
15. Préenregistrement, traçabilité, code et reproductibilité.

### Partie IV — Le programme empirique CES
16. La Consumer Expectations Survey : population, instruments et limites.
17. Le programme WPIV : incertitude individuelle et désaccord collectif.
18. Les résultats français : ce que les estimations soutiennent et ne soutiennent pas.
19. Les comparaisons internationales : couverture, harmonisation et hétérogénéité.
20. Les analyses multivariées : structures descriptives et limites psychométriques.

### Partie V — Démontrer la valeur ajoutée de Psychobusiness
21. Comparer les prévisions aux références macroéconomiques.
22. Prévoir hors échantillon, sans fuite d'information.
23. Réplications indépendantes et validation externe.
24. Expériences et stratégies d'identification causale.
25. Critères de succès, critères d'échec et conditions de révision.

### Partie VI — Applications et limites
26. Décision des ménages, entreprises et institutions.
27. Afrique de l'Ouest : contextualisation, données et agenda de recherche.
28. Éthique, confidentialité, biais et risques d'instrumentalisation.
29. Limites actuelles du champ.
30. Programme de recherche pour les dix prochaines années.

### Annexes
- Glossaire des concepts.
- Dictionnaire des variables et instruments.
- Protocoles et préenregistrements.
- Tables de résultats et rapports d'audit.
- Code, versions, empreintes et instructions de reproduction.
- Bibliographie vérifiée.

## Règles éditoriales non négociables

- Ne jamais présenter une corrélation comme une causalité.
- Ne jamais appeler « validation » un simple test unitaire ou un ajustement du code.
- Ne jamais fusionner un score statistique et un construit psychologique sans validation de mesure.
- Ne jamais masquer les résultats nuls, instables ou contradictoires.
- Séparer systématiquement les analyses exploratoires rétrospectives des tests confirmatoires sur données nouvelles.
- Indiquer pour chaque résultat : échantillon, période, variable, modèle, pondération, incertitude, tests de robustesse et limites.
- Les résultats CES actuellement disponibles sont des preuves de faisabilité empirique et des associations exploratoires ; ils ne constituent pas encore une validation générale ou causale de Psychobusiness.

## Processus de rédaction par lots

Chaque lot comprend : (a) un chapitre rédigé, (b) une vérification des affirmations et références, (c) une revue de cohérence avec les documents scientifiques du dépôt, (d) une liste des données ou analyses encore nécessaires. Les lots sont conservés séparément. La fusion en manuscrit intégral n'intervient qu'après revue de tous les lots, harmonisation terminologique et contrôle des références.

## État initial du manuscrit

- Lot 1 : fondements, définition et logique de preuve — en rédaction.
- Lots suivants : mesure, méthodes, programme CES, évaluation prédictive, réplication et applications.
- Aucun résultat futur ne doit être anticipé dans le texte comme s'il était déjà observé.


## Conformité aux conditions de la source CES

La documentation officielle de la BCE limite l'usage des microdonnées CES aux fins scientifiques et exclut leur utilisation commerciale. Elle demande de citer la source, d'inclure une mention d'utilisation des données et de transmettre une copie des recherches au projet CES. En conséquence, aucune commercialisation du livre ni d'un produit dérivé ne sera entreprise avant clarification écrite de la BCE sur les droits applicables aux résultats agrégés et à leur publication. Les microdonnées individuelles ne seront jamais reproduites dans le manuscrit.


## Consolidation automatique

Le script `scripts/assemble_psychobusiness_book.py` assemble les six lots dans `book/PSYCHOBUSINESS_MANUSCRIPT_DRAFT.md`. Le workflow `.github/workflows/psychobusiness-book-assembly.yml` vérifie l'assemblage à chaque mise à jour d'un lot et publie un artefact consolidé. Une première consolidation de 30 chapitres et deux annexes est maintenant versionnée dans la branche du manuscrit.

Le fichier consolidé reste un brouillon. La version finale exigera une relecture intégrale, une bibliographie unique vérifiée, une harmonisation du style, le contrôle des droits de publication des données CES et l'intégration des résultats de validation encore en cours.


## Bibliographie et consolidation éditoriale

Les références des lots sont regroupées dans `book/BIBLIOGRAPHIE_GENERALE.md`. Le script d'assemblage retire les listes de références locales des six lots et ajoute une bibliographie générale unique à la fin du manuscrit. Les références institutionnelles conservent leurs liens officiels ; les références bibliographiques doivent encore être contrôlées sur les pages de titre avant publication.


## État de consolidation

Le manuscrit consolidé `book/PSYCHOBUSINESS_MANUSCRIPT_DRAFT.md` contient 30 chapitres, deux annexes et une bibliographie générale unique (environ 17 900 mots). Il est généré par le script d'assemblage et versionné dans cette branche. Il s'agit d'une version de travail complète en structure, pas encore d'une édition prête à publier.


La checklist de sortie éditoriale et scientifique est disponible dans `book/FINAL_PUBLICATION_CHECKLIST.md`. Elle sépare les tâches déjà réalisées des validations obligatoires avant publication commerciale.
