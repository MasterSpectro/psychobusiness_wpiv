# Psychobusiness — registre des preuves et décisions scientifiques

**Version : 1.1 — 21 décembre 2026**  
**Usage :** registre de contrôle du livre et du programme de recherche. Les statuts doivent être actualisés à partir d'artefacts ou de rapports vérifiables, jamais à partir d'une impression générale.

## Mise à jour documentaire — 21 décembre 2026

L'audit de provenance des chapitres 18, 19 (WPIV), 22.2, 22.4 et 23 est consigné dans `docs/PSYCHOBUSINESS_EVIDENCE_PROVENANCE_AUDIT_2026-12-21.md`. Les rapports de sensibilité dynamique, holdout temporel et LOCO ont été ajoutés dans `docs/`. Les exécutions 49599603940, 49724872292, 49725489963, 49741050072 et 50017870307 sont terminées avec succès ; leurs commits et empreintes d'artefacts sont documentés.

La correction éditoriale importante du chapitre 22.2 porte sur la plage de gains : 0,27 à 3,66 points de R² pour l'ensemble du test ; 4,09 points seulement pour l'anticipation des prix chez les nouveaux répondants. La sous-section BCS/Eurostat du chapitre 19 reste à auditer séparément. Les empreintes des fichiers d'entrée des runs temporel et LOCO manquent encore. La commercialisation du livre reste suspendue dans l'attente d'une clarification écrite de la BCE.

## Tableau de statut courant — 21 décembre 2026

Ce tableau prévaut pour l'état présent du programme. Les sections historiques ci-dessous sont conservées pour la traçabilité et doivent être lues selon leur date de rédaction.

| Domaine / porte | Statut courant | Preuve vérifiée | Limite restante |
|---|---|---|---|
| G0 — Gouvernance | En place, contrôle continu | Branches et PR dédiées, PR maintenues en brouillon, aucun merge automatique | Revue humaine et ordre des PR empilées |
| G1 — Fondements | En cours | Cadre interdisciplinaire et hypothèses réfutables présents | Revue de littérature systématique et avis externes |
| G2 — Mathématiques | En cours | Définitions et formalisation PPM V2, contre-exemples et DGP | Revue indépendante des preuves et domaines de validité |
| G3 — Logiciel | Avancé | Runs 49941042049 et 49941294289 réussis ; contrats EHCVM/Global Findex et validateur de cohorte testés | Tests logiciels ne démontrent pas les hypothèses scientifiques |
| G4 — Simulations | Avancé, non clos | Run 49941042049 : benchmark 30 graines et Monte-Carlo 100 graines ; sous DGP nul, sélection psychologique group-lasso 0,956 / 0,789 / 0,067 selon la pénalité ; M3 ne gagne pas en moyenne sous nul ou mesure bruitée | Compromis faux positifs/stabilité, validité externe des DGP et scénarios adversariaux à examiner |
| G5 — Empirique indépendant | Non satisfait | Afrobarometer R10 : LPI reproduit et benchmark Leave-One-Region-Out exécuté ; EHCVM panel documenté | Résultat Afrobarometer négatif/mixte, sans gain robuste M1–M3 ; EHCVM/Findex microdonnées non acquises, pas de validation temporelle indépendante |
| G6 — Afrobarometer design-based | Bloqué | CSV/SAV audités, LPI reproduit | PSU/strates/variance authentifiées manquantes dans les exports |
| G7 — Synthèse et revue externe | Non satisfait | Manuscrit structurellement assemblé et audit de preuves disponible | Réplication indépendante, relecture scientifique, droits et édition |

### Mise à jour des sources EHCVM

Le DDI officiel EHCVM 2021/22 Version 02 documente `PanelHH` (4 377 ménages panel et 2 085 non-panel dans le fichier de couverture), `s00q07d`, `s00q07f1` et `s00q07f2`. Le rapport INSEED décrit une cohorte entre les éditions 2018/19 et 2021/22. Le baseline 2018/19 Version 03 (catalogue 4298) et le suivi 2021/22 Version 02 (catalogue 6279) sont désormais inscrits au registre. Cette structure rend une analyse longitudinale possible à tester, mais aucun appariement réel, attrition, harmonisation ou poids de panel n'a encore été validé sur les microdonnées. Le lien catalogue 6521 est un World Bank Group Country Survey 2024, pas une source EHCVM.

**Règle d'interprétation :** les deux vagues saisonnières à l'intérieur d'une édition ne sont pas des réinterviews de cohorte. La dimension panel concerne le suivi entre les éditions 2018/19 et 2021/22.

## 1. Ce que les données soutiennent actuellement

| Proposition / résultat | État documenté | Interprétation autorisée |
|---|---|---|
| Mesure française WPIV de l'incertitude individuelle et du désaccord | Protocole gelé et pipeline reproductible documentés | Les variables peuvent être construites selon le protocole sous les règles de qualité décrites |
| H1 confirmatoire française : incertitude individuelle associée à l'anticipation de dépenses suivante | β = −0,2549 ; p = 0,154 dans l'estimation pondérée de référence | Hypothèse non soutenue au seuil de 5 % dans cette spécification |
| H2 confirmatoire française : désaccord collectif associé à l'anticipation de dépenses suivante | β = +0,00750 ; p = 0,802 | Hypothèse non soutenue au seuil de 5 % dans cette spécification |
| Test conjoint H1/H2 | χ²(2) = 2,096 ; p = 0,351 | Pas de soutien conjoint dans la spécification confirmatoire rapportée |
| Sensibilité non pondérée H1 | p = 0,027 sur le même échantillon | Sensibilité à la pondération ; ce n'est pas une réplication indépendante et cela ne remplace pas l'estimation pondérée primaire |
| Holdout temporel WPIV | Pas d'amélioration prédictive matérielle de M3 sur M0 rapportée dans le protocole gelé | La valeur prédictive incrémentale n'est pas démontrée dans ce test |
| Alternatives M3 utilisant IQR/MAD | Pas de soutien à H2 au seuil de 5 % dans les résultats documentés | Les alternatives de dispersion n'établissent pas l'hypothèse dans ces spécifications |
| Analyses internationales WPIV | Associations négatives de U_it rapportées dans les cohortes six et onze pays ; D_g,t non significatif dans les estimations décrites | Résultats exploratoires, sensibles aux cohortes et non causaux ; pas de confirmation indépendante |
| Analyses multivariées CES | Structures descriptives reproductibles et associations inter-blocs rapportées | Faisabilité empirique et cartographie exploratoire ; aucun construit latent global ni indice Psychobusiness général validé |
| Prototype WLS à poids | Tests unitaires de contrat réussis | Prototype d'estimation ponctuelle ; pas d'inférence complète pour plans de sondage complexes |

## 2. Ce qui n'est pas encore démontré

- Que Psychobusiness constitue un construit psychologique unique ou une échelle psychométrique générale.
- Qu'un indice composite général possède une validité de mesure, une invariance et une utilité décisionnelle suffisantes.
- Que les relations exploratoires sont causales.
- Que les variables Psychobusiness améliorent de manière stable les prévisions macroéconomiques hors échantillon par rapport à des modèles de référence.
- Que les résultats se transportent à de nouveaux pays, périodes et populations.
- Que les résultats obtenus sur les anticipations déclarées prédisent les comportements effectivement réalisés.
- Que les résultats CES se reproduisent dans une collecte indépendante ou une source externe.

## 3. Garde-fous de démonstration

### Gate A — Données et provenance
Fichiers officiels versionnés, empreintes, dictionnaires, règles d'éligibilité, clés d'appariement, couverture pays-vague, exclusions et confidentialité documentés.

### Gate B — Validité des mesures
Définition conceptuelle de chaque variable, preuve de contenu, cohérence avec les instruments, sensibilité aux catégories, fiabilité et invariance lorsqu'elles sont requises.

### Gate C — Reproductibilité analytique
Code versionné, tests, environnement, résultats agrégés, réplication des tableaux et analyses de sensibilité préspécifiées.

### Gate D — Confirmation hors échantillon
Spécifications gelées avant ouverture des nouvelles données ; holdout temporel ou géographique ; comparaison à des références ; absence de fuite d'information ; intervalles d'incertitude.

### Gate E — Réplication et transportabilité
Nouvelles périodes, nouveaux pays ou échantillons indépendants ; mesure comparable ; hétérogénéité documentée ; réplication par une équipe indépendante si possible.

### Gate F — Causalité et utilité
Expériences, quasi-expériences ou autres stratégies d'identification crédibles ; résultats comportementaux pertinents ; analyse des coûts, risques et effets indésirables avant toute recommandation opérationnelle.

Aucun gate ne peut être déclaré franchi sur la seule base d'une CI verte.

## 4. Priorités de recherche ordonnées

1. Terminer et auditer le run WPIV en cours, conserver les rapports agrégés et vérifier les résultats pays par pays.
2. Réconcilier les divergences C1150/C1152 et la couverture pays-vague avec les métadonnées officielles avant toute harmonisation déclarée validée.
3. Finaliser l'audit de préparation à soumission des deux articles sans transformer les résultats nuls en résultats positifs.
4. Compléter le protocole macro : séries candidates, sources, fréquence, décalages, benchmark, fenêtres d'entraînement et de test, métriques et règles d'exclusion.
5. Enregistrer le protocole macro avant d'ouvrir les vagues confirmatoires postérieures à la vague 81 ou une nouvelle collecte indépendante.
6. Réaliser une évaluation prédictive en rolling-origin et comparer les modèles Psychobusiness à des références macro et naïves.
7. Organiser une validation externe indépendante ; le pont NY Fed SCE et les sources alternatives ne sont pas considérés validés tant que les schémas, appariements et résultats n'ont pas été audités.
8. Préparer un protocole de collecte originale en Afrique de l'Ouest, avec adaptation linguistique, prétest cognitif, plan d'échantillonnage et consentement.
9. Tester les mécanismes causaux uniquement avec un design adapté et un préenregistrement distinct.
10. Publier les résultats favorables, nuls et contraires avec les données agrégées, scripts et limites nécessaires à la reproduction.

## 5. Statut opérationnel au 15 décembre 2026

- Macro measurement CI : run 49599018437 terminé avec succès ; cela valide les tests de contrat logiciel concernés, pas la validité empirique.
- WPIV reproducible pipeline : run 49599603940 ; tests scientifiques, audit CES, construction des variables, descriptifs, diagnostics économiques et audit de comparabilité terminés avec succès ; estimation pays par pays et groupée encore en cours au dernier contrôle.
- Weekly research code integrity : runs 49729141523, 49729165664 et 49729171924 terminés avec succès sur la branche complète de recherche ; compilation, 44 tests unittest, 23 tests macro pytest et présence des protocoles vérifiées. La PR #3 reste ouverte ; le déclenchement hebdomadaire du lundi 06:17 UTC ne sera actif qu'après fusion dans `main`.
- Livre : lots 1 et 2 en cours de rédaction dans une branche dédiée ; ils ne sont pas encore fusionnés.
- Préenregistrement macro : version 0.1 présente comme projet de protocole ; non enregistrée et non confirmatoire.

## 6. Règle de rédaction

Toute phrase du livre qui affirme « les résultats démontrent », « Psychobusiness prédit » ou « Psychobusiness explique » doit être reliée à un résultat identifié dans ce registre et à son niveau de preuve. À défaut, employer une formulation de proposition, d'hypothèse ou de piste de recherche.


## 7. Mise à jour après audit du run WPIV 49599603940 — 16 décembre 2026

Le run complet est terminé avec succès et son artefact agrégé a été téléchargé, inspecté et résumé dans `docs/WPIV_RUN_49599603940_RESULTS_AUDIT.md`.

- Échantillon français : 231 240 lignes auditées ; 0 doublon répondant-vague ; 218 540 distributions probabilistes valides et 12 700 invalides ; 140 352 observations complètes pour M0–M3.
- H1 France : β(U_it) = −0,2549 ; SE = 0,1786 ; p = 0,1536. Hypothèse non soutenue.
- H2 France : β(D_gt) = +0,00750 ; SE = 0,0299 ; p = 0,8019. Hypothèse non soutenue.
- Test conjoint France : χ²(2) = 2,096 ; p = 0,3507.
- Holdout temporel : MAE M0 = 3,3105 contre M3 = 3,3071 ; RMSE M0 = 7,5733 contre M3 = 7,5808. Pas de gain prédictif matériel démontré.
- Cohorte six pays : association groupée U_it β = −0,3642 ; p = 0,000062 ; D_gt p = 0,7639.
- Cohorte onze pays : association groupée U_it β = −0,2404 ; p = 0,0183 ; D_gt p = 0,7920.
- Sensibilité stricte du support effectif dans l'échantillon M3 exact : le signal U_it reste négatif dans les deux cohortes (six pays p = 0,000078 ; onze pays p = 0,0354), tandis que D_gt reste non significatif.
- Hétérogénéité des coefficients U_it : tests Q p = 0,498 (six pays) et p = 0,276 (onze pays). Ne pas interpréter ces non-rejets comme preuve d'équivalence entre pays.

**Conclusion mise à jour :** un signal associatif international concernant l'incertitude individuelle mérite réplication indépendante. Il coexiste avec un résultat confirmatoire français nul et une absence d'amélioration prédictive matérielle au holdout actuel. Le programme n'a pas encore démontré de causalité, de transportabilité indépendante, de construit latent général ou d'indice global validé.

## 8. État du livre

- Lot 1 — fondements, définition et logique de preuve : présent.
- Lot 2 — concepts et mesures : présent.
- Lot 3 — méthodes longitudinales, panel, multivarié, prévision et réplication : présent.
- Registre des preuves : mis à jour avec le run WPIV complet.
- Lots 4 à 6 et annexes : à rédiger ; bibliographie finale à vérifier référence par référence.
- Aucun lot n'est fusionné dans un manuscrit définitif tant que la revue scientifique et éditoriale de l'ensemble n'est pas terminée.


## 9. Source and publication-rights gate

The CES microdata guide and ECB disclaimer must be checked before any public or commercial release of a CES-derived work. The official documentation states that the microdata are for scientific purposes and excludes commercial use, requires source attribution and an acknowledgement, and asks researchers to share their research with the CES team. The book therefore includes a publication-rights checkpoint: obtain written clarification from the ECB before commercializing the manuscript or a product based on CES microdata. No assumption is made that derived tables or aggregate analyses are automatically exempt.

## 10. Book lots

- Lot 1 — foundations: drafted.
- Lot 2 — concepts and measurement: drafted.
- Lot 3 — methods and empirical infrastructure: drafted.
- Lot 4 — CES empirical programme and results: drafted with current run 49599603940 and official ECB source references.
- Lot 5 — predictive validation, external replication and causal research design: pending further workflows and protocol work.
- Lot 6 — applications, West Africa, ethics and future research: pending.


## 11. Validation externe partielle — NY Fed SCE

Le run 49724893316 a réussi. Dans deux extractions SCE (2020–2024 et 2025–2026), les associations pondérées entre scores objectifs de numératie/littératie financière et dispersion de la distribution d'inflation Q9_iqr sont négatives. Les résultats ajustés HC3 conservent ce signe. Il s'agit d'une validation externe partielle d'un sous-mécanisme, non d'une réplication exacte de la mesure CES, non d'une validation de WPIV H1/H2 et non d'une preuve causale. Le rapport est `docs/NYFED_SCE_EXTERNAL_BRIDGE_RUN_49724893316.md`.

Cette preuve renforce la plausibilité d'une relation entre connaissance financière et incertitude subjective, mais reste limitée à une enquête américaine, à des répondants nouvellement recrutés et à une inférence qui n'est pas entièrement fondée sur le plan de sondage. Elle ne valide pas une échelle globale de Psychobusiness.


## 12. Test temporel Background–Monthly, vagues 73→81

Le run 49724879009 a terminé avec succès. Il entraîne les modèles sur la vague 73 (19 364 observations) et les teste sur la vague 81 (19 272 observations), dans les onze pays. Les deux vagues partagent 8 377 répondants ; 10 895 répondants du test n'étaient pas observés dans la vague d'entraînement.

Les variables Background améliorent le (R^2) pondéré hors échantillon sur les six issues, par rapport au modèle pays seul, mais les gains sont hétérogènes. Parmi les nouveaux répondants, les gains sont de +4,09 points pour l'anticipation des prix, +4,72 pour l'incertitude des prix, +0,37 pour l'anticipation immobilière, +2,78 pour l'incertitude immobilière, environ +0,01 pour l'anticipation des revenus et +3,46 pour l'incertitude des revenus.

**Interprétation :** validation temporelle interne prometteuse de l'information apportée par les caractéristiques Background pour certaines anticipations Monthly. Ce test ne valide pas directement les variables WPIV (U_{it}) ou (D_{gt}), et ne constitue pas une validation externe indépendante. Les MAM sont des approximations par milieux de classes ; les ERPS sont des caractéristiques ordinales.

## 13. Validation leave-one-country-out — révision du benchmark en cours

Le premier rapport LOCO a révélé que le champ nommé `country_only_baseline` correspondait en réalité à une moyenne pondérée globale des dix pays d'entraînement. Cette appellation a été corrigée. Le protocole a ensuite été renforcé pour comparer une moyenne d'entraînement, un modèle démographique seul et un modèle démographie + variables Psychobusiness. Le run de la version renforcée est en cours ; aucune conclusion LOCO finale ne doit être reprise avant audit de son nouvel artefact.

## 14. Travaux encore en cours au moment de cette mise à jour

- Sensibilités reviewer : exclusion de la France dans les cohortes internationales et exclusion des valeurs C1120 −100/+100 dans les modèles français ; run 49725222077 encore en cours au dernier contrôle.
- Pipeline WPIV complet : le run 49599603940 a terminé avec succès ; un rerun après resserrement des déclencheurs/concurrence (49725982356) était encore en cours au dernier contrôle.
- Les sensibilités dynamiques, le LOCO avec benchmark démographique, le pont NY Fed SCE, les CCA bootstrap/LOCO sur trois vagues, les diagnostics de connaissance et la CFA ordinale sont terminés.
- Le manuscrit consolidé de 30 chapitres, deux annexes et une bibliographie générale est versionné ; relecture scientifique et éditoriale restantes.


## 15. État éditorial du manuscrit

- Lot 1 — fondements : rédigé.
- Lot 2 — concepts et mesures : rédigé.
- Lot 3 — méthodes et infrastructure empirique : rédigé.
- Lot 4 — programme empirique CES : rédigé, avec résultats WPIV et pont NY Fed.
- Lot 5 — validation prédictive, réplication et causalité : rédigé en version de travail.
- Lot 6 — applications, Afrique de l'Ouest, éthique et agenda : rédigé en version de travail.
- Relecture scientifique globale, vérification finale des références sur les pages de titre, harmonisation terminologique, édition et contrôle des droits : non achevés.

Les six lots sont consolidés dans `book/PSYCHOBUSINESS_MANUSCRIPT_DRAFT.md` (environ 17 900 mots). Il s'agit d'un brouillon complet en structure, pas d'un livre final prêt à publier.


## 16. Leave-one-country-out avec benchmark démographique — terminé

Le run 49725489963 a terminé avec succès sur 19 272 observations complètes de la vague 81, en excluant chaque pays de l'entraînement à tour de rôle. Le modèle démographie + variables Psychobusiness améliore le (R^2) pondéré par rapport à la démographie seule sur quatre issues sur six : anticipation des prix (+0,0284), incertitude prix (+0,0215), incertitude immobilière (+0,0170) et incertitude revenus (+0,0166). Les gains sont négatifs pour l'anticipation immobilière (−0,0021) et l'anticipation de revenus (−0,0003).

Le premier benchmark mal nommé « country-only » a été corrigé avant ce run : il s'agissait d'une moyenne pondérée globale d'entraînement. Le test renforcé utilise maintenant une comparaison démographie seule contre démographie + variables Psychobusiness. Le rapport audité est `docs/LOCO_BACKGROUND_MONTHLY_RUN_49725489963.md`.

**Interprétation :** preuve prometteuse de valeur prédictive transportable à l'intérieur de la CES pour certaines issues, au-delà de caractéristiques démographiques. Ce n'est ni une validation indépendante, ni une preuve causale, ni une validation de WPIV U_it/D_gt. Les différences de performance n'ont pas encore d'intervalles d'incertitude.


## 17. Sensibilité dynamique WPIV — terminée

Le run 49724872292 a réussi. L'alignement des retards est exact sur 113 053 paires consécutives. L'effet fixe sans C6120_t donne β(U_it)=−0,324, p=0,085 sous pondération ; la version non pondérée donne p=0,008, indiquant une sensibilité aux poids. D_gt reste non significatif.

Quatre des cinq spécifications différence-GMM échouent au diagnostic AR(2) ou Hansen. La seule spécification dont les diagnostics ne rejettent pas ces conditions ne soutient ni U_it (p=0,772) ni D_gt (p=0,771), et n'utilise pas les poids CES. La sensibilité dynamique ne renverse pas la conclusion confirmatoire française et n'identifie aucun effet causal. Rapport : `docs/WPIV_DYNAMIC_PANEL_BIAS_RUN_49724872292.md`.


## 18. CCA bootstrap et LOCO CCA — trois vagues terminées

Les nouvelles exécutions CCA du dépôt MasterSpectro ont terminé les analyses bootstrap des vagues 73, 76 et 81 avec 199 réplications réussies par vague. Les deux premières corrélations WGT de test ont des intervalles bootstrap entièrement positifs dans les trois vagues : 0,292/0,234 (vague 73), 0,238/0,148 (vague 76) et 0,264/0,177 (vague 81). La troisième composante est faible et son intervalle pondéré inclut zéro.

Le LOCO CCA transporte les deux premières directions dans les onze pays sur les trois vagues. Après correction de Holm, la première composante est significative dans 11/11 pays à chaque vague ; la deuxième dans 10/11 pays en vagues 73 et 76 et 11/11 en vague 81. La troisième composante est faible.

Ces résultats renforcent la preuve de deux ponts statistiques interblocs au sein de la CES. Ils ne valident pas de facteurs psychologiques latents, ne démontrent pas de causalité et ne constituent pas une validation externe indépendante. Rapport : `docs/CCA_BOOTSTRAP_LOCO_MASTERSPECTRO_2026-12-16.md`.


## 19. Diagnostics de connaissance financière — terminés

Le run 49726995545 a audité 168 185 répondants. Les taux de bonnes réponses vont de 34,51 % (B5050) à 79,38 % (B5020). Le KR-20 des quatre items est 0,462 ; la corrélation de Spearman entre autoévaluation et score objectif est 0,204. Le fichier Background ne fournit pas de poids, donc l'analyse est non pondérée.

**Décision :** ne pas présenter ces quatre items comme une échelle unidimensionnelle validée. Conserver les items, les réponses « ne sait pas » et l'autoévaluation comme indicateurs distincts ou score exploratoire clairement étiqueté. Rapport : `docs/FINANCIAL_KNOWLEDGE_RUN_49726995545.md`.


## 20. CCA MasterSpectro — trois vagues terminées

Les runs CCA bootstrap et LOCO CCA ont maintenant terminé les vagues 73, 76 et 81 :
- 199/199 réplications bootstrap réussies par vague ;
- les deux premières corrélations canoniques WGT ont des intervalles bootstrap entièrement positifs dans les trois vagues ;
- LOCO CCA : les deux premières directions sont positives dans les 11 pays sur les trois vagues ;
- après correction de Holm, la première composante est significative dans 11/11 pays pour chaque vague ; la deuxième dans 10/11 pays en vagues 73 et 76 et 11/11 en vague 81 ;
- la troisième composante est faible et n'est pas retenue.

Cette preuve soutient deux ponts statistiques interblocs reproductibles au sein de la CES, pas des facteurs psychologiques latents ni une causalité. Le LOCO utilise le centrage dans le pays test et n'est pas une prévision individuelle prospective sans calibration. Rapport consolidé : `docs/CCA_BOOTSTRAP_LOCO_MASTERSPECTRO_2026-12-16.md`.


## 21. Bloc de confiance institutionnelle — vague 80

Le run 49727001894 a terminé avec succès sur 18 679 cas complets et onze pays. L'ACP sur corrélations de Spearman pondérées donne 80,91 % de variance expliquée par le premier axe et un alpha standardisé de 0,941. Les deux moitiés stratifiées sont proches (alpha 0,943 et 0,939).

**Interprétation :** forte cohérence descriptive du bloc dans cette vague. Ce n'est pas une preuve d'unidimensionnalité latente, de validité ou d'invariance. La CFA ordinale dédiée est en cours de réexécution ; jusqu'à son audit, ne pas produire de score latent ni comparer des moyennes nationales. Rapport : `docs/INSTITUTIONAL_TRUST_BLOCK_WAVE80_RUN_49727001894.md`.


## 22. CFA ordinale du bloc confiance — terminée, conclusion prudente

Le run 49727008359 a terminé l'analyse WLSMV des cinq items C8011 sur les vagues 74, 77 et 80. Le modèle configural présente un RMSEA robuste élevé (≈0,317), malgré des CFI robustes ≈0,988 et SRMR ≈0,028. Les modèles à seuils contraints ont des indices absolus plus favorables, mais les tests de différence rejettent les contraintes de seuils entre pays et entre vagues. L'égalité des charges est mieux soutenue temporellement (p=0,329) que par pays (p<0,001) ; le split-half est mitigé.

**Décision :** l'invariance complète et un facteur réflexif unique ne sont pas établis. Garder les cinq items séparés ; ne pas publier de score latent ou comparer les moyennes latentes entre pays/vagues. Les analyses sont non pondérées et ne sont pas design-based. Rapport : `docs/ORDINAL_CFA_TRUST_INVARIANCE_RUN_49727008359.md`.
