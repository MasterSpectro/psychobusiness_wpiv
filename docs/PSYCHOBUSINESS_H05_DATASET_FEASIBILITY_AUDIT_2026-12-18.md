# Psychobusiness — audit de faisabilité empirique de H05 et choix du jeu de données
**Date :** 18 décembre 2026  
**Branche :** `research/psychohistory-hypothesis-pruning-2026-12-18`  
**Statut :** audit documentaire de faisabilité ; aucune analyse de microdonnées CES exécutée et aucun résultat prédictif revendiqué.

## 1. Question centrale

H05 demande si des variables psychologiques/sociales mesurées avant un comportement économique apportent une amélioration prédictive hors échantillon, répliquée, au-delà d'un benchmark économique et démographique. Le test exige : identifiant stable, ordre temporel non ambigu, cible comportementale réellement observée, prédicteurs disponibles avant cette cible, covariables économiques pertinentes, échantillon suffisant, attrition et pondérations documentées.

Le choix des données est piloté par ces exigences, et non par la préférence géographique ou le volume apparent d'une base.

## 2. Conclusion de l'audit documentaire

**Le CES de la BCE est actuellement le meilleur candidat pour une première démonstration prospective de H05.** Sa documentation officielle confirme :
- un identifiant individuel stable (`A0010`) dans les modules de fond, mensuel, trimestriel et thématique ;
- un identifiant de vague (`A0030`) permettant le chaînage temporel ;
- un fichier de fond cumulatif et des fichiers mensuels/trimestriels par année ;
- des poids transversaux mensuels et trimestriels (`WGT`, `WGT_Q`) ;
- des variables économiques et comportementales récurrentes ;
- des variables de risque, d'horizon de planification et de confiance dans le module de fond.

Ces éléments établissent une faisabilité documentaire du panel, pas encore la faisabilité statistique finale. Celle-ci dépendra du taux de réapparition des individus, des vagues admissibles, des distributions, des non-réponses, des changements de questionnaire et des effectifs de transition.

Source principale : BCE, *CES Microdata guide — 2026, version 9* et page officielle « Data and methodological information » (liens en section 10).

## 3. Cible comportementale candidate — demande de crédit observée

La variable trimestrielle `Q4011_1-11` (« Applied for credit ») est documentée comme une réponse effective, au niveau du ménage, portant sur les demandes de crédit au cours des trois derniers mois. Elle est en usage depuis la vague 10 (octobre 2020) et distingue plusieurs catégories de crédit, dont hypothèque, véhicule, crédit à la consommation, carte/ découvert et éducation. La réponse « aucune demande » est explicitement prévue.

Cette variable est préférable, pour une première étude, à une intention d'achat future : elle rapporte un comportement déclaré comme ayant eu lieu pendant une période rétrospective délimitée. Elle reste toutefois un comportement autodéclaré, et non une transaction administrative vérifiée, une obtention de prêt ou une mesure de qualité du crédit.

### Estimand opérationnel proposé

Parmi les répondants/ménages observés à une vague trimestrielle (t) sans demande de crédit pendant les trois mois de référence, estimer la probabilité d'une demande de crédit déclarée dans la période de trois mois de la vague trimestrielle ultérieure (t+1), conditionnellement à l'information disponible à (t).

Le protocole doit :
1. vérifier le calendrier exact des vagues et l'absence de chevauchement inadmissible des périodes de référence ;
2. définir la population à risque et exclure/traiter séparément les personnes non exposées au besoin ou à l'accès au crédit ;
3. distinguer le type de crédit de l'indicateur binaire « toute demande » ;
4. contrôler le comportement antérieur, la dette, la liquidité, le revenu, l'emploi, le logement et le contexte pays-vague ;
5. éviter d'interpréter une demande de crédit comme une amélioration du bien-être ou une réussite financière.

**Risque de validité majeur :** la demande de crédit dépend de la nécessité, de l'éligibilité, de l'offre bancaire et des contraintes institutionnelles. Le modèle ne doit pas interpréter l'absence de demande comme une préférence psychologique stable.

## 4. Variables candidates et statut de mesure

### 4.1 Bloc psychosocial initial, sans score latent présumé

| Variable CES | Contenu documenté | Usage proposé | Limite |
|---|---|---|---|
| `B4050` | Choix entre un gain certain et un jeu de pile ou face | Mesure observée de préférence au risque | Item unique, contexte hypothétique ; ne pas appeler « échelle validée » |
| `B4020` | Horizon temporel de planification des décisions d'épargne/investissement | Mesure observée d'horizon de planification | Mesure ménage, catégories ordinales ; ne démontre pas une préférence temporelle pure |
| `B4100` | Confiance générale envers les autres, échelle 0–10 | Candidat social exploratoire | Confiance généralisée, pas confiance bancaire ou institutionnelle |

Ces items sont collectés dans le module de fond. Ils peuvent être utilisés comme prédicteurs observés, sans les agréger en un indice. Leur valeur prédictive doit être testée séparément puis par blocs préspécifiés. Leur statut de mesure doit rester « item observé/candidat », non « construit psychométrique validé ».

### 4.2 Benchmark économique minimal

Le benchmark B1 devra être établi à partir des variables réellement présentes dans les mêmes vagues et inclure, selon disponibilité et qualité :
- revenu du ménage (quintile CES et/ou mesure disponible à la date de prévision) ;
- statut d'emploi et trajectoire professionnelle ;
- âge, éducation, composition du ménage ;
- statut résidentiel et dette/logement ;
- liquidité déclarée et accès au crédit ;
- comportement financier antérieur et demandes de crédit précédentes ;
- pays, vague et contexte macroéconomique disponible à (t).

Les contrôles doivent être disponibles à la date de prévision. Toute variable issue de la vague (t+1) est interdite dans les prédicteurs de (t).

## 5. Comparaison de modèles à préenregistrer

- **B0 — référence naïve :** fréquence de base de la demande de crédit dans la population à risque, avec une règle de persistance si elle est définie sans fuite.
- **B1 — benchmark économique :** ressources, emploi, caractéristiques du ménage, dette/liquidité, comportement antérieur et contexte.
- **P1 — psychosocial seul :** `B4050`, `B4020`, `B4100`, chacun conservé séparément.
- **P2 — modèle augmenté :** B1 + bloc psychosocial préspécifié.
- **P3 — interactions :** uniquement si une justification théorique précise est écrite avant analyse ; sinon omis.

Comparer les modèles sur les mêmes individus, mêmes vagues, mêmes périodes et mêmes informations disponibles. Utiliser une validation temporelle et des erreurs regroupées au niveau approprié. Toute sélection, imputation, transformation et calibration doit être ajustée dans les seules données d'entraînement.

Mesures de performance : score de Brier, log-loss, calibration, AUC en complément seulement, et utilité décisionnelle uniquement si un seuil d'action réaliste est défini. Rapporter les différences absolues et leurs incertitudes, la stabilité par pays, vague et sous-groupe, ainsi que les résultats nuls.

Aucun seuil de « gain minimal » ne doit être inventé après lecture des résultats. Il doit être justifié avant l'analyse par la fréquence de base, la précision atteignable, les coûts d'erreur et l'usage visé.

## 6. Conditions bloquantes avant toute estimation

1. Obtenir les fichiers officiels CES et les métadonnées complètes ; vérifier le format, les versions et les empreintes.
2. Vérifier le chaînage `A0010`–`A0030` entre modules et la continuité de l'identifiant après la mise à jour de 2024 Q2.
3. Établir le tableau de disponibilité par variable, vague, pays et répondant.
4. Calculer le taux de panel équilibré/déséquilibré, l'attrition, les retours après absence et les profils de non-réponse.
5. Vérifier les filtres, les valeurs spéciales et la comparabilité des modalités.
6. Confirmer que les poids trimestriels sont adaptés à l'estimand longitudinal ; ne pas appliquer automatiquement les poids transversaux à une analyse de transitions.
7. Vérifier les restrictions d'usage et obtenir, si nécessaire, une autorisation écrite pour toute diffusion commerciale de résultats, de logiciel ou de livre fondée sur ces microdonnées.
8. Figer le protocole, les exclusions, les métriques, les modèles et le plan de réplication avant de consulter les résultats de test.

## 7. Restrictions d'utilisation CES — point juridique à traiter

La page officielle de la BCE précise que les microdonnées CES ne peuvent être utilisées qu'à des fins scientifiques ou en soutien de mesures/décisions concernant une entité, et interdit leur emploi ou divulgation à des fins commerciales. Elle rappelle également que les réponses sont autodéclarées et interdit toute tentative de désanonymisation ou de rapprochement individuel avec d'autres bases.

**Conséquence opérationnelle :** le CES peut être candidat à une étude scientifique non commerciale. Avant d'intégrer des résultats issus de ces microdonnées dans une offre commerciale Psychobusiness, une version payante du logiciel ou un livre vendu, il faut demander une clarification/autorisation écrite à la BCE. Ne pas présumer que la publication commerciale de résultats dérivés est autorisée. Aucune microdonnée ni identifiant ne doit être commité dans le dépôt.

## 8. Comparaison avec les sources Togo

### Afrobarometer Togo R10

La R10 Togo est une coupe transversale : elle peut soutenir un pilote descriptif et associatif, mais pas un test longitudinal individuel de H05. Les vagues antérieures répétées ne forment pas un panel individuel sans identifiants longitudinaux validés. La question de plan d'échantillonnage (PSU/strates/poids/variance) reste indépendante. R10 demeure donc hors du test prospectif H05.

### EHCVM Togo 2018/19 et 2021/22

Les métadonnées publiques confirment des variables de ressources, emploi, épargne/crédit, consommation, actifs et entreprises non agricoles. Elles indiquent aussi deux visites/vagues dans chaque édition pour traiter la saisonnalité et une collecte 2021/22 dans les mêmes grappes que 2018/19. **Cela ne suffit pas à établir un panel longitudinal des mêmes ménages ou individus entre les éditions.** Les deux vagues saisonnières ne doivent pas être confondues avec une mesure pré/post comportementale, et le partage de grappes n'est pas une preuve de suivi des mêmes ménages.

L'EHCVM reste une piste de réplication Togo si les identifiants de panel, la correspondance des ménages, les variables psychosociales comparables et les périodes de référence sont authentifiés dans les microdonnées et documents techniques. En l'état documentaire, elle n'est pas retenue comme jeu principal de test de H05.

## 9. Décision et prochaines étapes

**Décision : CES retenu comme candidat principal à la phase de faisabilité microdonnées de H05, pas encore comme étude validée ni comme résultat scientifique.**

Ordre de travail :
1. auditer le guide et les métadonnées CES (fait au niveau documentaire initial) ;
2. obtenir les microdonnées et effectuer l'audit des identifiants, vagues, attrition, poids et effectifs ;
3. décider si la cible « demande de crédit ultérieure » est assez fréquente et comparable pour une validation prédictive ;
4. si la cible échoue, évaluer une autre cible comportementale CES préspécifiée, sans multiplier les essais jusqu'à trouver un résultat positif ;
5. construire un protocole de réplication indépendant et, à terme, une étude Togo dédiée avec mesures psychosociales et comportements observés.

**Règle d'arrêt :** si l'échantillon longitudinal admissible, la qualité des mesures, la fréquence de la cible ou la comparabilité ne permettent pas un test fiable, déclarer H05 non testable avec ce jeu de données dans son périmètre actuel. Ne pas remplacer les observations manquantes par une simulation présentée comme preuve.

## 10. Sources documentaires officielles

- ECB, *Data and methodological information*: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- ECB, *CES Microdata guide — 2026, version 9*: https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
- World Bank Microdata Library, Togo EHCVM 2021/22: https://microdata.worldbank.org/catalog/6279
- IHSN, Togo EHCVM 2018/19: https://catalog.ihsn.org/catalog/10304
- Afrobarometer, Togo Round 10 questionnaire: https://www.afrobarometer.org/survey-resource/togo-round-10-questionnaire-2025/

---
**Conclusion scientifique :** le CES fournit enfin une architecture longitudinale plausible, avec mesures psychosociales et comportements financiers répétés. La prochaine preuve à produire n'est pas un nouveau modèle simulé : c'est un audit transparent des microdonnées, de la structure de panel, de l'attrition, de la cible comportementale et des restrictions d'usage.