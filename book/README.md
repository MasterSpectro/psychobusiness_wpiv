# Livre Psychobusiness — chantier éditorial

Ce dossier accueille l'ouvrage de synthèse du programme de recherche Psychobusiness. Les six lots sont les sources éditoriales de référence ; le manuscrit complet est assemblé automatiquement à partir d'eux.

## Règles éditoriales non négociables

1. Distinguer les résultats confirmatoires, les analyses secondaires, les explorations et les hypothèses théoriques.
2. Ne jamais transformer une corrélation, une prédiction ou une structure descriptive en preuve causale.
3. Présenter Psychobusiness comme un programme scientifique en construction, et non comme une discipline déjà validée.
4. Ne pas postuler un facteur psychologique général, une typologie universelle ou un indice global sans validation.
5. Séparer construits, indicateurs, variables observées et résultats.
6. Rapporter les résultats nuls, les échecs de mesure, les limites de transportabilité et les incertitudes.
7. N'inclure aucune microdonnée, aucun identifiant de répondant ni aucune sortie ré-identifiante.
8. Déclarer le niveau de vérification des références ; les métadonnées contrôlées ne signifient pas que les textes intégraux ont été lus.

## Organisation

- `00_architecture_editoriale.md` : titre, structure, public et portes de validation.
- `LOT_01_FONDEMENTS.md` à `LOT_06_APPLICATIONS_AFRIQUE_ETHIQUE.md` : sources éditoriales canoniques.
- `PSYCHOBUSINESS_MANUSCRIPT_DRAFT.md` : compilation des six lots, générée par script.
- `PSYCHOBUSINESS_MANUSCRIPT_COMPLETE_2026-12-21.md` : instantané daté du manuscrit pédagogique enrichi.
- `BIBLIOGRAPHIE_GENERALE.md` : bibliographie de travail consolidée, références restant à vérifier.
- `REGISTRE_DES_PREUVES.md` : statut des affirmations et résultats.
- `chapters/` : premiers fichiers de chapitres autonomes, conservés comme documents de travail et non comme source de compilation.
- `references/` : registres de vérification bibliographique.
- `FINAL_PUBLICATION_CHECKLIST.md` : conditions de publication.

## Registres de provenance et droits des données

- `../docs/PSYCHOBUSINESS_EVIDENCE_PROVENANCE_AUDIT_2026-12-21.md` : audit des exécutions et chiffres des chapitres 18, 19, 22 et 23.
- `../docs/WPIV_DYNAMIC_PANEL_BIAS_RUN_49724872292.md` : rapport de sensibilité dynamique.
- `../docs/PSYCHOBUSINESS_TEMPORAL_HOLDOUT_RUN_49741050072.md` : holdout temporel Background–Monthly.
- `../docs/LOCO_BACKGROUND_MONTHLY_RUN_49725489963.md` : validation leave-one-country-out.
- `../docs/psychobusiness_nyfed_sce_external_bridge_validation.md` : pont externe NY Fed SCE.
- `../docs/ECB_CES_PUBLICATION_RIGHTS_REQUEST_DRAFT.md` : demande de clarification à envoyer à la BCE.

## Concordance scientifique et enrichissement pédagogique

`../docs/PSYCHOBUSINESS_MANUSCRIPT_ARCHITECTURE_H1_H6_CONCORDANCE_2026-12-21.md` fixe la définition de référence, distingue le noyau empirique CES des extensions et relie les trente chapitres aux hypothèses H1–H6. Les documents sources d'architecture méthodologique, d'opérationnalisation H1–H6, de formalisation mathématique et de réutilisation de la littérature sont intégrés dans `../docs/`. Les six lots ont été enrichis par une explication pédagogique, un exemple concret et une limite d'interprétation pour chacun des trente chapitres. Les lots restent les sources canoniques ; le manuscrit complet doit être régénéré par le script d'assemblage.

## État éditorial au 21 décembre 2026

Le manuscrit de travail comprend six parties, trente chapitres, deux annexes et 25 047 mots après enrichissement pédagogique, mise à jour de la provenance et synchronisation bibliographique ; 30 chapitres avec exemples. L'audit structurel antérieur a réussi, mais il ne certifie ni la validité scientifique, ni l'exactitude de chaque chiffre, ni les droits de publication.

Les résultats empiriques doivent conserver leur statut réel :
- les hypothèses confirmatoires WPIV françaises H1 et H2 ne sont pas soutenues dans la spécification pondérée gelée ;
- les analyses multivariées CES décrivent des structures et associations reproductibles, sans établir un facteur Psychobusiness global ;
- le pont NY Fed SCE est une validation externe partielle, pas une réplication complète ;
- les résultats prédictifs Background–Monthly restent spécifiques à leur protocole et exigent des benchmarks et réplications plus forts.

## Automatisation

Le workflow `.github/workflows/psychobusiness-book-assembly.yml` assemble les six lots, audite l'ordre des chapitres et produit un rapport structurel. Il ne réalise pas la revue scientifique, la vérification intégrale des références, la correction éditoriale ou l'autorisation de publication.

## Statut de publication

**Manuscrit de travail — non prêt à publier.** La checklist finale reste la référence pour les revues scientifiques, les droits ECB/NY Fed, la bibliographie, la correction linguistique et les exports DOCX/PDF.
