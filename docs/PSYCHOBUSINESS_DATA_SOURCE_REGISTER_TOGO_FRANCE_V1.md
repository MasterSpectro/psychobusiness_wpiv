# Registre initial des sources — Togo et France

**Statut :** inventaire de faisabilité documentaire ; accès effectif aux microdonnées non présumé.  
**Version :** 1.0 — 17 décembre 2026.

| Pays | Source | Structure | Variables/domaines potentiels | Usage principal | Risque/condition bloquante |
|---|---|---|---|---|---|
| Togo | EHCVM 2018/19 | Enquête ménages ; coupe et éventuel sous-panel à vérifier | Consommation, pauvreté, emploi, épargne/crédit, chocs, sécurité alimentaire, actifs | Transversal ; transitions uniquement si appariement documenté | Clés de suivi, attrition, poids longitudinaux, harmonisation |
| Togo | EHCVM 2021/22 | Enquête ménages nationale ; deux passages saisonniers | Mêmes domaines sous réserve des questionnaires et fichiers | Transversal ; panel partiel à vérifier | Ne pas confondre deux passages saisonniers avec un panel longitudinal |
| Togo | Afrobarometer R10 | Coupe transversale, environ 1 200 répondants | Perceptions économiques, confiance, attitudes, satisfaction, institutions | Explication et prédiction transversales | Date de diffusion postérieure au terrain ; aucune trajectoire individuelle |
| Togo | Global Findex 2011–2024 | Coupes répétées irrégulières | Épargne, emprunt, paiements, inclusion financière | Comparaison inter-vagues | Pas de panel individuel ; questionnaire et échantillon à harmoniser |
| Togo | BCEAO / INSEED | Séries agrégées selon indicateur et fréquence | Prix, monnaie, crédit, emploi, activité, agrégats macro | Prévision temporelle par indicateur | Fréquence, vintages, révisions, profondeur et disponibilité |
| France | SRCV / EU-SILC post-2020 | Annuel, panel rotatif quatre ans | Revenus, pauvreté, privations, emploi, santé, bien-être, satisfaction | Transversal et transitions micro | Accès, identifiants, attrition, poids ; H60 individuel non soutenu par la fenêtre récente |
| France | SRCV pré-2020 | Panel historique généralement neuf ans | Conditions de vie et revenus selon questionnaire de l'époque | Analyses historiques distinctes | Rupture méthodologique 2020 ; harmonisation et suivi nécessaires |
| France | CAMME | Enquête mensuelle ; certaines unités interrogées trois mois consécutifs ; séries agrégées longues | Confiance, attentes financières, épargne, chômage, prix, achats | Prévision agrégée temporelle | Révisions CVS, dates de publication, ruptures, accès aux séries et millésimes |
| France/Europe | European Social Survey | Coupes répétées par vagues | Confiance sociale/institutionnelle, attitudes, bien-être, valeurs | Réplication conceptuelle | Pas un panel individuel par défaut ; non disponible automatiquement pour le Togo |

## Variables candidates à cartographier

Les variables sont des familles conceptuelles, pas une affirmation de présence uniforme dans chaque source :

- Perception de la situation économique personnelle et nationale.
- Anticipations de revenus, prix, emploi et conditions de vie.
- Confiance sociale, institutionnelle et interpersonnelle.
- Sentiment de contrôle, auto-efficacité et capacité perçue à faire face aux chocs.
- Normes sociales, soutien, participation et réseaux.
- Aversion au risque, préférence temporelle ou comportements de précaution lorsque mesurés directement.
- Comportements économiques observés : épargne, emprunt, consommation, emploi, investissement et utilisation des services financiers.
- Contraintes objectives : revenu, patrimoine, prix, emploi, éducation, composition du ménage, accès aux services et exposition aux chocs.

## Métadonnées obligatoires pour chaque variable

source_id, source_version, country, survey_wave, instrument_id, variable_id, question_text, language, response_scale, unit_of_analysis, reference_period_start, reference_period_end, fieldwork_start, fieldwork_end, public_release_date, revision_or_vintage_date, weight_variable, strata_variable, cluster_variable, missingness_code, license_or_access_terms, harmonization_status.

Les dates ou millésimes inconnus doivent rester explicitement inconnus et rendre la variable inadmissible à une revendication de prévision en temps réel jusqu'à résolution. Aucune interpolation artificielle de perceptions d'enquête n'est admise.
