# Plan préenregistré — validation externe partielle de la confiance institutionnelle (ESS Round 11)

**Source indépendante proposée :** European Social Survey (ESS), Round 11, integrated file, edition 4.2 (2023).  
**Portail / DOI :** https://doi.org/10.21338/ess11e04_2  
**Codebook :** https://stessrelpubprodwe.blob.core.windows.net/data/round11/survey/ESS11_appendix_a7_e03.pdf  
**Statut :** source et protocole identifiés ; voie d'automatisation préparée via l'API ESS. L'exécution reste conditionnée à un identifiant utilisateur ESS obtenu après connexion au portail, ou à la fourniture sécurisée du fichier authentique.

## 1. Pourquoi cette source ?

L'ESS Round 11 est indépendante du panel ECB CES. Elle contient des items ordonnés 0–10 de confiance dans le Parlement européen (`trstep`), l'ONU (`trstun`), le parlement national (`trstprl`), le système juridique (`trstlgl`), les responsables politiques (`trstplt`) et les partis (`trstprt`). Elle comprend également trois indicateurs de confiance interpersonnelle (`ppltrst`, `pplfair`, `pplhlp`). Le protocole ESS indique les catégories 0–10 et les codes manquants 77, 88 et 99. Le guide de pondération recommande `anweight` par défaut pour les analyses nationales et multi-pays.

La source offre donc une réplication externe de la distinction conceptuelle entre confiance institutionnelle et confiance interpersonnelle, mais pas une réplication exacte du bloc CES à cinq institutions.

## 2. Correspondance CES–ESS

| CES | Institution | ESS | Niveau de correspondance |
|---|---|---|---|
| c8011_3 | Parlement européen | trstep | Exacte, échelle 0–10 |
| c8011_4 | Nations unies | trstun | Exacte, échelle 0–10 |
| c8011_1 | BCE | — | Absente |
| c8011_2 | Commission européenne | — | Absente |
| c8011_5 | Banque centrale nationale | — | Absente |
| b4100 | Confiance généralisée | ppltrst / pplfair / pplhlp | Concept proche, items distincts |

Cette asymétrie interdit de déclarer que l'ESS réplique intégralement la CFA CES à cinq items. Les items institutionnels supplémentaires de l'ESS (parlement national, justice, responsables politiques, partis) élargissent le domaine conceptuel et doivent être modélisés comme indicateurs d'un facteur institutionnel plus large, non substitués aux items manquants de la BCE/Commission/banque centrale.

## 3. Hypothèses et analyses préspécifiées

- **E1 — Structure institutionnelle :** les six items institutionnels ESS forment-ils, à eux seuls, une structure ordinale cohérente, avec ajustement global et résidus locaux acceptables ?
- **E2 — Distinction interpersonnelle :** un modèle à deux facteurs corrélés (institutionnel / interpersonnel) s'ajuste-t-il mieux et se distingue-t-il empiriquement d'un modèle à facteur unique ?
- **E3 — Convergence des items communs :** les deux items strictement communs CES–ESS (Parlement européen, ONU) présentent-ils des profils de distribution et des associations comparables après harmonisation des populations et des pondérations ?
- **E4 — Hétérogénéité nationale :** les directions des associations restent-elles cohérentes entre pays, sans confondre les différences de niveaux nationaux avec les associations individuelles ?

## 4. Protocole d'estimation

1. Vérifier l'édition, les libellés, les pays, la couverture et les catégories observées.
2. Traiter 77 (refus), 88 (ne sait pas) et 99 (sans réponse) comme valeurs manquantes.
3. Utiliser `anweight` comme poids principal pour les analyses multi-pays, conformément au guide ESS ; présenter les résultats non pondérés et, en sensibilité, `pspwght`. Conserver `stratum` et `psu` pour les diagnostics tenant compte du plan de sondage. Ne pas remplacer `anweight` par `pspwght` seul dans les estimations européennes agrégées.
4. Estimer trois CFA ordinaux WLSMV distincts : (a) un facteur institutionnel sur les six items institutionnels, (b) un facteur général de confiance sur les neuf items, et (c) deux facteurs corrélés institutionnel/interpersonnel sur les mêmes neuf items.
5. Examiner CFI/TLI, RMSEA robuste, SRMR, résidus de corrélation, charges, intervalles et comparaisons de modèles.
6. Répéter les diagnostics par pays uniquement lorsque les effectifs et la couverture catégorielle le permettent.
7. Ne jamais fusionner les variables ESS et CES au niveau répondant : ce sont deux enquêtes indépendantes.

## 5. Critères de décision

- L'ESS peut apporter une **validation conceptuelle externe** de la séparation institutionnel/interpersonnel si le modèle à deux facteurs est bien ajusté, identifiable et discriminant.
- Les deux items communs peuvent apporter une **réplication partielle au niveau des items**, pas une validation complète de la mesure CES.
- La CCA Background–Monthly et ses ponts fondés sur les anticipations probabilistes ne peuvent pas être répliqués dans ESS Round 11 avec les variables identifiées ici : les distributions probabilistes de prix, logement et revenus n'y sont pas équivalentes.
- Aucun résultat ESS ne sera présenté avant exécution sur le fichier microdonnées authentique et archivage de son édition, de son dictionnaire et de son empreinte SHA-256.

## 6. Donnée nécessaire pour lancer l'exécution

### Option A — téléchargement API automatisé

1. Se connecter au portail ESS et récupérer son identifiant utilisateur dans la rubrique API du compte.
2. Dans GitHub, ouvrir **Settings → Secrets and variables → Actions → New repository secret** et créer `ESS_API_USER_ID` avec cet identifiant.
3. Lancer manuellement le workflow `Psychobusiness ESS11 independent external trust validation` depuis l'onglet Actions. Le script télécharge l'édition 4.2 en CSV, vérifie les colonnes requises, calcule SHA-256 et ne conserve les microdonnées que dans le runner éphémère. Seuls le rapport agrégé et le manifeste de provenance sont exportés.

### Option B — fichier fourni localement

Télécharger l'édition 4.2 depuis le portail ESS, l'exporter en CSV et la placer sous `data/external/ESS11e04_2.csv` dans un environnement local. Exécuter `Rscript scripts/run_ess11_external_trust_validation.R`. Ne pas committer ni redistribuer le fichier brut.

Le pipeline contrôle les colonnes requises et s'arrête explicitement si elles sont absentes. Aucun fichier synthétique ne sera utilisé comme substitut.
