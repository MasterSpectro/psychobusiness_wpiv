# Matrice multi-sources de validation empirique de Psychobusiness

**Statut :** architecture de validation candidate ; aucune microdonnée EHCVM ou Global Findex n'a été téléchargée ou analysée. Le LPI Afrobarometer a été reproduit sur le CSV fourni selon la syntaxe du codebook, mais ses résultats sont descriptifs.

## 1. Pourquoi trois sources distinctes

Les trois enquêtes couvrent des dimensions complémentaires, mais ne mesurent pas le même construit. Elles ne doivent pas être fusionnées dans un score unique sans théorie de mesure, invariance et validation psychométrique.

| Source | Construit subjectif observé | Résultats matériels/comportementaux | Échelle de validation |
|---|---|---|---|
| EHCVM Togo 2018–2019 / 2021–2022 | pauvreté perçue, niveau de vie compte tenu du revenu, comparaison sociale, rang subjectif, seuil de vie décente | consommation par personne, dépenses, seuil de pauvreté, actifs, sécurité alimentaire, chocs | réplication temporelle EHCVM1→EHCVM2 ; split par grappe si identifiants vérifiés |
| Afrobarometer Togo Round 10 (2024) | Lived Poverty Index (Q7A–Q7E), évaluation de la situation économique et de la vie | comportements déclarés, participation, confiance, expériences de privation | réplication descriptive/predictive exploratoire ; PSU et strate opérationnels absents des exports audités |
| Global Findex Togo 2024 | principale préoccupation financière (fin45), difficulté de réunir des fonds d'urgence (fin24a), durée de couverture des dépenses après perte de revenu (fin24b) | épargne, emprunt, détention de comptes, paiements numériques | validation exploratoire pondérée ; PSU et strates absents du dictionnaire public |

## 2. État de maturité des données

| Source | Microdonnées disponibles dans l'environnement de travail | Poids documentés | PSU / grappe | Strates | Variance / réplication | Conclusion actuelle |
|---|---|---|---|---|---|---|
| EHCVM1 2018–2019 | Non ; accès à autoriser | hhweight ménage dans welfare ; fichier pondérations séparé au niveau grappe | grappe documentée | 11 strates annoncées, champ ménage opérationnel à confirmer | documentation complète à obtenir | candidate temporelle |
| EHCVM2 2021–2022 | Non ; accès à autoriser | poids dans fichier pondérations et hhweight welfare, équivalence à contrôler | grappe documentée | 11 strates annoncées, champ ménage opérationnel à confirmer | documentation complète à obtenir | candidate externe ciblée |
| Afrobarometer R10 | CSV/SAV fournis et audités antérieurement | withinwt_ea, withinwt_hh | design documenté, identifiant absent des exports | dimensions région et urbain/rural documentées, identifiant exact absent | méthode détaillée/poids répliqués absents | descriptif ; pas d'inférence design-based |
| Global Findex 2024 | Non ; accès à autoriser | wgt final documenté | PSU non publiée dans le dictionnaire de 199 variables | strate non publiée dans le dictionnaire | design effect 2,10 et MoE 4,5 publiés, sans détail de variance individuel | candidate exploratoire |

## 3. Hypothèses propres à chaque source

### EHCVM — perception économique et bien-être matériel

Question : les perceptions subjectives de pauvreté et de niveau de vie apportent-elles une amélioration prédictive sur la consommation par personne, au-delà des caractéristiques socio-économiques ? Le noyau catégoriel commun `s20q01–s20q05` / `s20aq01–s20aq05` est le candidat primaire. Le montant minimal décent reste exclu du test primaire tant que les unités et valeurs extrêmes ne sont pas auditées.

### Afrobarometer — privation vécue et perceptions publiques

Question : les dimensions de privation vécue et les perceptions économiques sont-elles associées aux comportements et attitudes déclarés ? Le LPI officiel Q7A–Q7E est une mesure de privation vécue, pas une mesure objective de consommation. Les items de perception de la situation économique sont distincts. Le codebook confirme le plan de sondage, mais les identifiants PSU/strates restent manquants dans les exports.

### Global Findex — inquiétude financière et résilience

Question : les préoccupations financières et la résilience subjective ajoutent-elles une information prédictive sur l'épargne, l'emprunt ou l'inclusion financière, au-delà de l'âge, du sexe, de l'éducation, du revenu, de l'emploi et du milieu ? `fin45` est une seule préoccupation principale, pas une échelle psychométrique. `fin24a` et `fin24b` sont des évaluations subjectives de résilience, pas des résultats financiers réalisés.

## 4. Règles communes de validation

1. Chaque source garde son propre dictionnaire, ses unités d'analyse, son échelle et ses poids.
2. Les résultats subjectifs et les résultats matériels/comportementaux ne sont jamais confondus.
3. Les variables qui construisent un outcome ne sont pas réintroduites comme prédicteurs.
4. Les catégories « Ne sait pas », « Refus » et « Non applicable » sont séparées ou exclues selon le dictionnaire ; elles ne sont jamais recodées silencieusement comme « Non ».
5. Les transformations, imputations, normalisations et sélections de variables sont ajustées uniquement dans les plis d'apprentissage.
6. La validation par groupe doit utiliser la véritable clé PSU/cluster ; un identifiant de répondant n'est pas un PSU.
7. Les poids finaux sont appliqués selon l'estimand et la documentation du producteur ; les poids au niveau grappe ne sont pas diffusés aux ménages.
8. Les erreurs-types design-based exigent PSU, strates et méthode de variance/poids répliqués.
9. Les métriques prédictives pondérées ne deviennent pas automatiquement des estimations design-based.
10. Les résultats négatifs sont conservés ; aucune causalité n'est inférée à partir d'enquêtes transversales.

## 5. Comparaison des performances

Les coefficients bruts ne sont pas comparés entre enquêtes comme s'ils mesuraient le même phénomène. L'unité de comparaison transversale est l'apport prédictif incrémental à l'intérieur de chaque source :
- performance d'un modèle socio-économique de référence ;
- performance du même modèle augmenté par les perceptions propres à la source ;
- amélioration sur un test hors échantillon ;
- calibration et stabilité ;
- analyses de sensibilité selon les poids et les règles de non-réponse.

Une synthèse multi-sources ne sera produite qu'après validation dans chaque domaine et devra présenter les différences de population, période, instrument et résultat.

## 6. Ordre de priorité

1. Finaliser la documentation de sondage EHCVM et la correspondance panel/poids ; demander les champs manquants à l'INSEED.
2. Obtenir d'Afrobarometer/CROP la clé PSU pseudonymisée, le champ de strate et les détails de variance.
3. Accéder au microfichier Global Findex sous les conditions officielles et confirmer la possibilité d'obtenir des identifiants PSU/strates auprès de Gallup/World Bank.
4. Exécuter des validations exploratoires pondérées uniquement avec les éléments actuellement documentés.
5. Réserver les validations confirmatoires et les erreurs-types de sondage à la réception des métadonnées complètes.

**Décision scientifique :** ces trois sources forment un portefeuille de tests complémentaires pour des sous-domaines de Psychobusiness. Elles ne valident pas encore une discipline autonome ni un mécanisme causal général.
