# Revue critique scientifique et bibliographie vérifiée — Psychobusiness V1

**Date :** 14 décembre 2026  
**Périmètre :** examen conceptuel et méthodologique de `research_architecture/FOUNDATION_V1.md`  
**Statut :** rapport de revue interne ; il ne constitue ni une revue systématique ni une validation empirique.

## 1. Conclusion exécutive

La V1 fournit une base de travail cohérente : elle définit un objet provisoire, distingue les niveaux d'analyse, reconnaît les limites de l'agrégation, sépare association, prédiction et causalité, et prévoit la possibilité de résultats nuls. Ces choix sont à conserver.

La nouveauté scientifique de la Psychobusiness n'est toutefois pas établie. L'étude des anticipations subjectives et de leurs liens avec les décisions économiques est déjà bien développée ; les distributions, le désaccord et la polarisation disposent également de littératures statistiques propres. La contribution distinctive devra donc être démontrée par une synthèse théorique précise et surtout par une valeur ajoutée empirique reproductible, et non par la seule juxtaposition de ces thèmes.

**Verdict de revue :** V1 acceptable comme document de cadrage interne ; insuffisante, en l'état, comme article théorique publiable ou comme fondation bibliographique définitive.

## 2. Points solides à préserver

1. **Statut épistémique prudent.** Le texte ne présente pas la discipline comme empiriquement validée.
2. **Niveaux d'analyse distincts.** La règle anti-erreur écologique est essentielle.
3. **Hétérogénéité au-delà de la moyenne.** Le programme ne réduit pas une population à son seul centre.
4. **Mesure avant agrégation.** Les construits, items, échelles et comparabilités doivent être examinés avant de fabriquer des indices.
5. **Réfutabilité.** Les résultats nuls, l'instabilité et l'absence de gain prédictif sont explicitement reconnus comme des issues possibles.
6. **Séparation des volets empiriques.** Les résultats CES/WPIV ne sont pas présentés comme preuve générale de la discipline.

## 3. Corrections scientifiques prioritaires

### C1 — Démontrer la démarcation par rapport aux disciplines existantes

Les travaux sur les anticipations subjectives montrent déjà que les croyances déclarées des ménages peuvent contribuer à expliquer des décisions de consommation, d'épargne, d'investissement et d'endettement. Les travaux de mesure des anticipations soulignent aussi les difficultés de leur elicitation et de leur interprétation.

La V1 doit donc formuler explicitement ce qui distingue son programme : l'objet n'est pas simplement « psychologie et économie », mais l'étude comparative de l'information portée par les distributions collectives — leur forme, leur hétérogénéité et leur évolution — au-delà des niveaux individuels et des agrégats usuels. Cette distinction reste une proposition à tester.

**Action :** ajouter une section « Positionnement par rapport aux champs voisins » avec une matrice : champ voisin, objet déjà étudié, méthode existante, question non résolue, contribution testable proposée.

### C2 — Clarifier les unités statistiques et les modèles M0–M3

Les modèles M0–M3 sont une bonne architecture de comparaison, mais ils doivent être définis sur une même unité d'observation et un même horizon de prédiction. Un modèle individuel et un modèle pays-année ne sont pas directement comparables si la cible, l'échantillon ou l'information disponible diffèrent.

**Action :**
- définir l'unité d'analyse primaire pour chaque étude (individu, groupe-vague, pays-année, entreprise-période) ;
- préciser comment les variables individuelles sont agrégées et à quelle date ;
- distinguer les gains dus aux variables psychologiques individuelles de ceux dus aux statistiques distributionnelles ;
- utiliser des validations temporelles ou géographiques adaptées au plan de données ;
- déclarer les règles de traitement des groupes de petite taille et des cellules non représentatives.

### C3 — Propager l'incertitude des statistiques collectives

Les statistiques Ψ_t sont estimées à partir d'échantillons d'enquête. Elles ne sont pas des covariables observées sans erreur. Les pondérations, la stratification, la grappe, la non-réponse et les ajustements de poids affectent leur variance.

**Action :** documenter le plan de sondage et utiliser, selon les données disponibles, poids de réplication, linéarisation, bootstrap respectant le plan, ou une procédure équivalente. Dans les modèles de second étage, tenir compte de l'incertitude des agrégats et de la dépendance induite par leur estimation. Le nombre effectif d'unités indépendantes au niveau groupe-temps, et non le seul nombre de répondants individuels, borne l'information disponible pour les effets contextuels.

### C4 — Rendre les mesures distributionnelles opérationnelles

La moyenne, la dispersion, l'asymétrie, l'entropie, la polarisation, la multimodalité et la concentration ne sont pas des indicateurs interchangeables.

- Pour les items ordinaux, conserver les proportions par modalité et privilégier des résumés compatibles avec l'échelle ; toute moyenne suppose une justification.
- Pour l'entropie, spécifier les catégories, le traitement des modalités rares, la base du logarithme et l'analyse de sensibilité au regroupement des catégories. L'entropie de Shannon s'applique naturellement à une distribution discrète ; l'entropie différentielle d'une variable continue n'a pas les mêmes propriétés.
- Pour la polarisation, sélectionner une mesure théoriquement justifiée et adaptée à la variable. La variance ne constitue pas, à elle seule, une mesure de polarisation.
- Pour la concentration, nommer précisément l'objet mesuré : concentration des réponses, des poids, de l'exposition ou de l'influence. La concentration de l'influence requiert des données relationnelles adaptées.

**Action :** établir un dictionnaire de mesures avec formule, domaine, hypothèses, invariances, sensibilité, taille minimale d'échantillon et procédure d'incertitude.

### C5 — Encadrer la formulation en information conditionnelle

L'expression (I(Y_{t+h};\Psi_t\mid X_t,M_t)>0) peut formaliser une dépendance conditionnelle dans la population. Elle ne suffit pas à établir, à elle seule, une amélioration prédictive utile dans un échantillon fini. L'estimation de l'information mutuelle conditionnelle est délicate, particulièrement en dimension élevée, et dépend de l'estimateur et de la taille d'échantillon.

**Action :** conserver cette expression comme motivation théorique, mais faire du critère empirique principal un gain de performance hors échantillon, évalué avec une fonction de perte adaptée à la cible, une incertitude sur la différence de performance et un protocole de validation défini à l'avance. Ne pas présenter l'information mutuelle estimée comme preuve autonome de valeur prédictive.

### C6 — Distinguer dynamique, rétroaction et causalité

Les équations couplées F et G expriment une dynamique possible, mais ne résolvent pas l'identification. Si les variables sont mesurées simultanément, la direction de la relation reste ambiguë. Les retards temporels ne suffisent pas non plus à garantir une interprétation causale.

**Action :** préciser les calendriers de mesure, les hypothèses d'exogénéité, les facteurs confondants, les chocs communs, les effets fixes éventuels et les stratégies d'identification. Sans design approprié, employer « association dynamique » plutôt que « effet ».

### C7 — Nuancer l'invariance psychométrique

La comparabilité entre pays, langues ou vagues ne se résume pas à appliquer mécaniquement un test d'invariance. Les propriétés du construit, la traduction, les usages de réponse et la validité nomologique doivent guider la stratégie. Les tests d'invariance sont importants lorsqu'on compare des construits latents, mais leur pertinence et leur interprétation doivent être justifiées pour chaque instrument.

**Action :** distinguer les comparaisons d'items observés, de distributions de réponses et de variables latentes ; documenter les adaptations linguistiques et examiner le fonctionnement différentiel des items lorsque cela est pertinent.

## 4. Bibliographie initiale vérifiée

Les références ci-dessous ont été contrôlées à partir de notices d'éditeurs, de revues, de dépôts institutionnels ou de textes primaires accessibles. Elles constituent une bibliographie de départ ciblée, pas une revue exhaustive.

1. **Manski, C. F. (2004).** Measuring Expectations. *Econometrica, 72*(5), 1329–1376. https://doi.org/10.1111/j.1468-0262.2004.00537.x  
   **Utilité :** fondements et difficultés de la mesure des anticipations subjectives.

2. **D’Acunto, F., & Weber, M. (2024).** Why Survey-Based Subjective Expectations Are Meaningful and Important. *Annual Review of Economics, 16*, 329–357. https://doi.org/10.1146/annurev-economics-091523-043659  
   **Utilité :** synthèse récente sur les anticipations déclarées et les décisions économiques hétérogènes ; référence centrale pour situer la Psychobusiness dans la littérature existante.

3. **Shannon, C. E. (1948).** A Mathematical Theory of Communication. *The Bell System Technical Journal, 27*(3), 379–423, et *(4), 623–656.  
   DOI partie I : https://doi.org/10.1002/j.1538-7305.1948.tb01338.x  
   DOI partie II : https://doi.org/10.1002/j.1538-7305.1948.tb00917.x  
   **Utilité :** fondement de l'entropie discrète et de l'information ; ne justifie pas automatiquement un indice psychologique d'entropie.

4. **Esteban, J.-M., & Ray, D. (1994).** On the Measurement of Polarization. *Econometrica, 62*(4), 819–851. https://doi.org/10.2307/2951734  
   **Utilité :** fondements conceptuels et axiomatiques de la polarisation, distincte de l'inégalité ou de la variance.

5. **Duclos, J.-Y., Esteban, J., & Ray, D. (2004).** Polarization: Concepts, Measurement, Estimation. *Econometrica, 72*(6), 1737–1772. https://doi.org/10.1111/j.1468-0262.2004.00552.x  
   **Utilité :** mesure et estimation de la polarisation, y compris l'incertitude d'échantillonnage.

6. **Putnick, D. L., & Bornstein, M. H. (2016).** Measurement Invariance Conventions and Reporting: The State of the Art and Future Directions for Psychological Research. *Developmental Review, 41*, 71–90. https://doi.org/10.1016/j.dr.2016.06.004  
   **Utilité :** comparabilité psychométrique entre groupes et dans le temps.

7. **Diebold, F. X., & Mariano, R. S. (1995).** Comparing Predictive Accuracy. *Journal of Business & Economic Statistics, 13*(3), 253–263. https://doi.org/10.1080/07350015.1995.10524599  
   **Utilité :** comparaison formelle de la précision prédictive de deux modèles ; l'application doit respecter les conditions du test et la structure des erreurs.

8. **Park, I., & Lee, H. (2004).** Design Effects for the Weighted Mean and Total Estimators Under Complex Survey Sampling. *Survey Methodology, 30*(2).  
   **Utilité :** effets de plan et variance sous échantillonnage complexe. Les détails de pagination et l'identifiant bibliographique devront être confirmés avant une citation finale en article.

## 5. Décisions recommandées pour la prochaine version

| Priorité | Décision | Motif |
|---|---|---|
| P0 | Ajouter une section de positionnement disciplinaire | La nouveauté n'est pas encore démontrée |
| P0 | Définir les unités d'analyse et l'alignement temporel M0–M3 | Éviter les comparaisons non équivalentes |
| P0 | Définir le traitement de l'incertitude des agrégats | Les statistiques collectives sont estimées |
| P1 | Ajouter un dictionnaire formel des mesures distributionnelles | Éviter les indices arbitraires |
| P1 | Reformuler l'information conditionnelle comme motivation, non critère de succès autonome | Éviter une surinterprétation |
| P1 | Préciser les conditions d'identification des dynamiques | Éviter les conclusions causales non justifiées |
| P2 | Étendre la bibliographie à la psychologie économique, aux croyances hétérogènes, à l'inférence multiniveau et aux enquêtes complexes | Couvrir les champs voisins avant toute revendication d'originalité |

## 6. Règle de gouvernance bibliographique

Une référence ne sera marquée `verified` que lorsque les éléments suivants sont confirmés : identité des auteurs, titre exact, année, revue ou éditeur, volume/pages si disponibles, DOI ou URL institutionnelle, et proposition précise que la source soutient. La vérification de la notice ne signifie pas que le texte intégral a été lu. Chaque source doit donc recevoir deux statuts distincts : `metadata_verified` et `content_reviewed`.

Les références de travail ne doivent pas être utilisées pour attribuer à un auteur une conclusion plus large que celle effectivement soutenue par son texte.

## 7. Sources de contrôle en ligne

- Manski (2004), notice éditeur : https://onlinelibrary.wiley.com/doi/10.1111/j.1468-0262.2004.00537.x
- D’Acunto & Weber (2024), Annual Review of Economics : https://www.annualreviews.org/content/journals/10.1146/annurev-economics-091523-043659
- Shannon (1948), texte primaire : https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf
- Esteban & Ray (1994), texte primaire : https://pages.nyu.edu/debraj/Courses/Readings/Esteban%20Ray94.pdf
- Duclos, Esteban & Ray (2004), notice revue : https://ideas.repec.org/a/ecm/emetrp/v72y2004i6p1737-1772.html
- Putnick & Bornstein (2016), texte accessible via PubMed Central : https://pmc.ncbi.nlm.nih.gov/articles/PMC5145197/
- Diebold & Mariano (1995), notice revue : https://www.tandfonline.com/doi/abs/10.1080/07350015.1995.10524599
- Park & Lee (2004), Statistics Canada : https://www150.statcan.gc.ca/n1/en/pub/12-001-x/2004002/article/7751-eng.pdf

---
**Conclusion :** la V1 mérite d'être poursuivie, mais la prochaine version doit être plus précise sur les unités d'analyse, l'incertitude des agrégats et la démarcation par rapport à la littérature existante. La priorité n'est pas d'élargir le nombre d'hypothèses : c'est de rendre les tests plus difficiles à réussir par hasard et plus faciles à reproduire indépendamment.
