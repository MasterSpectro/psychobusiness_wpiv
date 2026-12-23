# Revue scientifique et éditoriale — manuscrit Psychobusiness

**Date :** 21 décembre 2026  
**Périmètre :** version assemblée `book/PSYCHOBUSINESS_MANUSCRIPT_COMPLETE_2026-12-21.md`, six lots éditoriaux et documents d'architecture présents sur la branche de la PR #74.  
**Statut :** audit de première passe ; ce document ne constitue ni une expertise scientifique indépendante ni une validation juridique.

## 1. Conclusion exécutive

Le manuscrit présente un cadrage scientifique globalement prudent : il distingue anticipations déclarées et comportements réalisés, sépare description, explication, causalité et prédiction, rapporte les résultats confirmatoires français non soutenus, et classe les horizons séculaires parmi les extensions théoriques. Cette discipline de formulation est un acquis à préserver.

En revanche, le manuscrit **n'est pas encore prêt pour publication commerciale ou comme ouvrage scientifique final**. Trois obstacles prioritaires ressortent de cette revue :

1. **Droits CES : point bloquant à clarifier avant commercialisation.** Les conditions officielles d'accès aux microdonnées CES interdisent leur emploi ou leur divulgation à des fins commerciales, demandent une citation/mention obligatoire et l'envoi d'une copie des recherches à la BCE. Le manuscrit contient des analyses et résultats dérivés de ces microdonnées. Une simple mention bibliographique ne suffit pas à résoudre la question de la vente d'un livre contenant ces résultats. Il faut obtenir une réponse écrite de la BCE sur le manuscrit commercial, ses tableaux, ses coefficients et les résultats dérivés. Source officielle : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
2. **Traçabilité insuffisante des affirmations empiriques.** Le manuscrit comprend 30 chapitres et une bibliographie générale, mais la recherche automatisée de citations dans le corps n'a relevé que 17 lignes comportant des références explicites (essentiellement dans la bibliographie et une ligne contenant des dates). Les références ne sont donc pas rattachées de façon systématique aux affirmations, définitions, chiffres, tableaux ou descriptions de méthodes. Il faut ajouter des citations auteur-date ou notes de source au fil du texte.
3. **Auditabilité des résultats chiffrés.** Plusieurs sections rapportent des coefficients, erreurs-types, valeurs p, effectifs, métriques et identifiants de runs. Ils doivent être accompagnés d'un lien direct vers le rapport source exact, le protocole, la version des données et le script correspondant. Sans ce chaînage, le lecteur ne peut pas vérifier que les chiffres du livre correspondent aux résultats archivés. Ne pas modifier les analyses WPIV/CES confirmatoires dans le cadre de cette revue.

## 2. Vérifications positives

- La version assemblée contient 30 chapitres, 6 parties et 2 annexes.
- Chaque chapitre comprend les trois rubriques pédagogiques attendues : développement, exemple concret et limite d'interprétation.
- Le fichier contient 24 260 mots selon un comptage par espaces sur la version récupérée.
- La définition de Psychobusiness est cohérente avec la concordance méthodologique : programme interdisciplinaire de recherche empirique, et non discipline autonome déjà validée.
- Le noyau empirique initial est correctement circonscrit aux anticipations des ménages, aux distributions probabilistes, à l'incertitude subjective, au désaccord et aux enquêtes répétées, principalement CES.
- Les extensions vers les comportements réalisés, l'Afrique de l'Ouest et les dynamiques historiques de longue durée sont présentées comme des extensions à tester.
- Le texte précise qu'une validation géographique interne à CES n'est pas une validation externe indépendante.
- Les résultats WPIV français défavorables ne sont pas maquillés en confirmation ; la sensibilité à la pondération et les limites des tests dynamiques sont rapportées.

## 3. Points prioritaires à corriger

### P0 — Clarification écrite des droits CES avant publication commerciale

La page officielle BCE indique notamment :
- usage des microdonnées limité aux finalités scientifiques ou à l'appui de mesures/décisions concernant une entité ;
- interdiction de divulguer ou d'employer les données à des fins commerciales ;
- mention obligatoire de la source et formulation d'acknowledgement ;
- transmission d'une copie des recherches à l'équipe CES ;
- données auto-déclarées et sujettes à erreur de mesure.

Le manuscrit contient des résultats dérivés des microdonnées CES et prévoit une publication grand public/commerciale possible. **Ne pas présumer que la vente du livre est autorisée parce que seules des statistiques agrégées sont présentées.** Demander à la BCE une interprétation écrite couvrant explicitement : texte narratif, coefficients et statistiques dérivées, graphiques/tableaux, annexes, diffusion numérique et vente sur plateformes commerciales. En attendant, suspendre toute commercialisation de cette version contenant des résultats CES.

Source : ECB, *Data and methodological information / Disclaimer for the use of CES microdata*, page consultée le 21 décembre 2026 : https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html

### P1 — Ajouter des citations dans le corps du texte

La bibliographie générale comprend des références utiles (Manski, Kahneman et Tversky, Shannon, Messick, Vandenberg et Lance, Groves et al., Kish, Arellano et Bond, Hernán et Robins, Roberts et al., ECB, Georgarakos et Kenny, NY Fed). Mais les références sont rarement reliées à des affirmations précises dans les chapitres.

À faire :
- ajouter une citation immédiatement après chaque définition ou proposition théorique empruntée ;
- citer les sources institutionnelles pour la description des enquêtes, leurs vagues, modules, identifiants, poids et règles de diffusion ;
- distinguer les citations qui justifient une méthode des sources qui documentent un résultat propre au projet ;
- ajouter les citations exactes dans les légendes de tableaux et figures ;
- ne pas faire porter à une référence générale une affirmation plus précise qu'elle ne documente.

La BCE recommande en particulier de référencer l'aperçu CES de 2021, les informations méthodologiques CES de 2024 et Georgarakos & Kenny (2022), et demande l'acknowledgement officiel. Source : page BCE ci-dessus.

### P1 — Créer une chaîne de provenance pour chaque résultat du projet

Pour chaque résultat chiffré du livre, ajouter un identifiant de preuve avec :
1. nom du rapport source dans le dépôt ;
2. identifiant du run ou commit ;
3. version exacte du jeu de données et date d'extraction ;
4. population, pays, vagues, variables et filtres ;
5. estimand et modèle ;
6. pondération et méthode d'estimation de variance ;
7. métrique, intervalle d'incertitude et règle de décision ;
8. statut : confirmatoire, exploratoire, sensibilité ou validation interne.

Les identifiants de runs cités dans le texte ne doivent pas être la seule référence : ajouter le chemin du rapport lisible et conserver les artefacts de calcul associés. Pour une publication, le lecteur doit pouvoir suivre le résultat sans avoir à deviner le nom d'un fichier.

### P1 — Vérifier les statistiques et interprétations contre les rapports sources

Priorité de vérification :
- Chapitre 18 : effectifs, coefficients, erreurs-types, p-values, R² within, MAE/RMSE et conclusions WPIV France.
- Chapitre 19 : cohortes 6/11 pays, résultats groupés, tests Q et cellules effectives.
- Chapitre 22 : résultats Background–Monthly, gains de R² et validation leave-one-country-out.
- Chapitre 23 : pont NY Fed SCE, définition de Q9_iqr, périodes, pondérations et limites de comparaison.

Ne pas remplacer un résultat non significatif par une affirmation d'absence d'effet. Rapporter les intervalles de confiance ou d'incertitude lorsque les artefacts les fournissent ; sinon signaler leur absence comme limite.

### P2 — Actualiser les références institutionnelles et les conditions de réutilisation

- Ajouter la référence BCE 2024 sur les informations méthodologiques de l'enquête, mentionnée dans les recommandations actuelles de la BCE.
- Vérifier que la version du guide CES citée correspond bien à celle réellement utilisée pour les extractions et aux vagues couvertes.
- Pour les analyses NY Fed SCE, intégrer la formulation d'attribution et de disclaimer exigée pour toute publication ou présentation des données. Source : https://www.newyorkfed.org/privacy/termsofuse.html
- Distinguer clairement les licences des données, les droits de reproduction des questionnaires et les droits sur les résultats dérivés.

### P2 — Relecture éditoriale et pédagogie

Les rubriques pédagogiques répétées donnent une structure claire, mais peuvent créer un effet de répétition mécanique. À la relecture :
- varier les exemples sans introduire de faits locaux non mesurés ;
- réduire les répétitions des mêmes avertissements lorsqu'ils sont déjà expliqués en profondeur ;
- conserver les limites à proximité de chaque résultat sensible ;
- vérifier que les termes « incertitude », « désaccord », « confiance », « anticipation », « prévision » et « prospective » gardent le même sens dans les 30 chapitres ;
- séparer visuellement les résultats du projet, les résultats de la littérature et les exemples fictifs.

## 4. Observation sur la bibliographie

La bibliographie est utile comme socle initial, mais sa propre note éditoriale reconnaît que certains livres et documents institutionnels restent à contrôler sur les pages de titre. Le titre « Références vérifiées » est donc trop catégorique pour un manuscrit qui indique encore des vérifications à faire. Recommandation : remplacer par « Bibliographie de travail — références à vérifier avant publication » jusqu'à la validation complète des notices, DOI, éditions et dates.

## 5. Écart documentaire dans la PR

La description actuelle de la PR #74 mentionne 23 863 mots dans la section « Vérification structurelle complémentaire », alors que le fichier assemblé récupéré sur la branche contient 24 260 mots. Corriger la description de PR et conserver une seule valeur calculée à partir du fichier final.

Le contrôle structurel rapporté est utile, mais il ne doit pas être décrit comme une exécution de CI. Aucun workflow n'a été retrouvé associé au commit de tête vérifié.

## 6. Ordre de travail recommandé

1. Obtenir la clarification écrite de la BCE sur la publication commerciale des résultats CES.
2. Faire un audit de provenance des résultats chiffrés des chapitres 18, 19, 22 et 23.
3. Ajouter les citations auteur-date et les attributions institutionnelles dans le corps.
4. Vérifier les notices bibliographiques et les conditions NY Fed.
5. Effectuer une révision éditoriale finale et régénérer le manuscrit depuis les six lots.
6. Recompter, vérifier les liens internes, puis seulement préparer une version destinée à la publication.

## 7. Sources institutionnelles consultées

- ECB, *Data and methodological information — Consumer Expectations Survey*, https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- ECB, *Consumer Expectations Survey — Microdata guide*, https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
- Federal Reserve Bank of New York, *Terms of Use*, https://www.newyorkfed.org/privacy/termsofuse.html

**Décision de revue :** conserver la PR en brouillon. Le manuscrit est une base de travail sérieuse et mieux délimitée scientifiquement, mais il ne doit pas être considéré comme prêt à publier tant que les droits CES, les citations internes et la traçabilité des résultats ne sont pas résolus.


## Suivi documentaire du 21 décembre 2026

Un audit de provenance complémentaire a été effectué après la première passe. Les exécutions WPIV France (49599603940), sensibilité dynamique (49724872292), holdout temporel (49741050072), leave-one-country-out (49725489963) et pont externe NY Fed SCE (50017870307) ont été rapprochées de leurs artefacts, commits, scripts et métriques. Les rapports correspondants sont référencés dans `docs/PSYCHOBUSINESS_EVIDENCE_PROVENANCE_AUDIT_2026-12-21.md`.

La correction numérique du chapitre 22.2 est appliquée : le gain de R² sur l'ensemble du test est de 0,27 à 3,66 points ; 4,09 points concernent uniquement les nouveaux répondants pour l'anticipation des prix. Les chapitres 18, 19 (WPIV), 22.2, 22.4 et 23 comportent désormais des notes de traçabilité. La bibliographie a été requalifiée comme bibliographie de travail et les sources institutionnelles CES/SCE ont été ajoutées.

Le manuscrit synchronisé compte maintenant 25 047 mots, 30 chapitres, 6 parties et 2 annexes. Les 30 chapitres conservent un développement pédagogique, un exemple et une limite d'interprétation. Les fichiers assemblés sont identiques. Aucun workflow CI n'est revendiqué pour cette mise à jour.

Les réserves majeures demeurent : clarification écrite de la BCE avant commercialisation ; empreintes des fichiers CES d'entrée manquantes dans les artefacts temporel et LOCO ; audit de provenance distinct de la sous-section BCS/Eurostat ; citations auteur-date à compléter dans l'ensemble du manuscrit ; revue scientifique indépendante et mise en page finale. Le présent suivi ne transforme donc pas le manuscrit en ouvrage prêt à publier.
