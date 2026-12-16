# Audit du fichier microdonnées — Afrobarometer Togo R10

**Date de l'audit local :** 16 décembre 2026  
**Fichier examiné :** `TOG_R10.Data_11Dec24.wtd_.final_.release_updated.13Feb25-1 (2).csv`  
**Statut :** contrôle technique local effectué ; aucun enregistrement individuel reproduit dans ce rapport ni transmis à GitHub.

## 1. Intégrité et structure

| Contrôle | Résultat |
|---|---:|
| Format | CSV |
| Taille | 7 716 280 octets |
| Lignes répondants | 1 200 |
| Colonnes | 373 |
| Identifiants RESPNo distincts | 1 200 |
| Doublons RESPNo | 0 |
| Champs avec valeurs nulles CSV | 0 / 373 |
| Dates d'entretien valides | 1 200 / 1 200 |
| Période observée | 14–30 novembre 2024 |
| Empreinte SHA-256 | `16cf224978035a6efeb47c068e77e39dcb30135374c3164534f107467e91fd15` |

**Attention sur les valeurs manquantes :** zéro cellule CSV vide ne signifie pas zéro non-réponse. Les modalités « Ne sait pas », « Refuse de répondre » et « Ne sait pas / n'en a jamais entendu parler » sont présentes comme chaînes textuelles et doivent être traitées comme codes de non-réponse selon chaque question.

## 2. Variables de plan et limite majeure

Champs présents :
- `RESPNO` : identifiant répondant unique ;
- `REGION` : 6 modalités ;
- `URBRUR` : urbain/rural ;
- `LOCATION.LEVEL.1` : 37 modalités ;
- `DATEINTR` : date d'entretien ;
- `withinwt_ea` et `withinwt_hh` : deux poids présents.

**Aucun champ explicitement identifiable comme PSU, cluster, grappe ou strate n'a été trouvé parmi les 373 colonnes.** `RESPNO` est un identifiant individuel, pas un PSU. `LOCATION.LEVEL.1` est une localisation administrative à 37 modalités, pas un substitut démontré des PSU. Les variables commençant par `EA_` décrivent des caractéristiques de l'aire d'énumération (services, équipements, sécurité, routes) et ne constituent pas, à elles seules, un identifiant de grappe.

Conséquence : le split par PSU prévu dans le pré-enregistrement n'est pas exécutable avec ce CSV seul. Il est interdit de fabriquer un identifiant PSU à partir de `RESPNO`, de la préfecture ou des caractéristiques EA. La variance design-based ne peut pas non plus être reconstruite avec certitude sans PSU et strates.

## 3. Distribution géographique observée

| Région | n |
|---|---:|
| Lomé Commune | 360 |
| Plateaux | 232 |
| Maritime | 200 |
| Savane | 144 |
| Kara | 144 |
| Centrale | 120 |
| **Total** | **1 200** |

| Milieu | n |
|---|---:|
| Rural | 640 |
| Urbain | 560 |

Ces effectifs sont des comptes bruts, non des estimations nationales pondérées.

## 4. Poids disponibles

| Poids | n | Moyenne | Écart-type | Min. | Médiane | Max. |
|---|---:|---:|---:|---:|---:|---:|
| `withinwt_ea` | 1 200 | 1,000 | 0,148 | 0,648 | 0,983 | 1,594 |
| `withinwt_hh` | 1 200 | 1,000 | 0,546 | 0,163 | 0,905 | 4,877 |

Les deux poids sont complets et normalisés à une moyenne de 1 dans ce fichier. Leur présence ne résout pas l'absence des identifiants PSU/strates. Le choix du poids principal doit rester lié à l'estimand et au protocole Afrobarometer ; une analyse de sensibilité entre les deux est prévue.

## 5. Variables analytiques vérifiées

### Q6 — anticipation économique nationale

Les sept modalités observées sont :
- Meilleures : 479
- Pires : 269
- Identiques : 183
- Ne sait pas : 117
- Bien pires : 83
- Bien meilleures : 68
- Refuse de répondre : 1

Q6 porte sur les conditions économiques du pays attendues dans les 12 mois à venir. C'est une anticipation déclarée par le répondant, pas une mesure objective de l'économie future. Elle peut être une cible transversale de perception ou un prédicteur dans une analyse d'un autre résultat, mais elle ne permet pas à elle seule de valider une prévision économique réalisée à t+h.

### Q7A–Q7E — privations vécues

Les cinq items sont présents sous forme de libellés textuels :
- Q7A : nourriture ;
- Q7B : eau potable ;
- Q7C : soins médicaux ;
- Q7D : combustible de cuisson ;
- Q7E : revenu en espèces.

Les modalités de fréquence observées sont « Jamais », « Juste 1 ou 2 fois », « Quelques fois », « Plusieurs fois » et « Toujours ». Des non-réponses « Ne sait pas » apparaissent dans Q7C (3), Q7D (1) et Q7E (4). Il faut appliquer les règles officielles de recodage et de données manquantes avant de calculer le Lived Poverty Index. Le score n'a pas été calculé dans cet audit.

### Q37A–Q37M — confiance institutionnelle

Les 13 items sont présents avec des modalités textuelles ordonnées : « Pas du tout confiance », « Juste un peu confiance », « Partiellement confiance », « Beaucoup confiance », plus certaines non-réponses. Ils doivent rester distincts au départ ; aucune échelle latente globale ne doit être imposée sans analyse psychométrique et validation.

## 6. Décisions méthodologiques immédiates

1. **Ne pas lancer le split PSU** : le champ PSU n'est pas présent/identifié dans le CSV livré.
2. **Ne pas prétendre à une validation temporelle** : `DATEINTR` couvre une seule vague transversale sur 17 jours ; les dates d'entretien ne sont pas des vagues de panel.
3. **Ne pas utiliser des libellés comme codes numériques sans table de correspondance validée.** Le fichier est catégoriel textuel pour les items examinés, contrairement aux hypothèses de codage numérique du template initial.
4. **Ne pas calculer le LPI à partir d'un codage improvisé.** Reproduire exactement le codebook officiel, y compris les non-réponses et les seuils.
5. **Conserver la séparation des blocs** : Q7A–Q7E ne peuvent pas être prédicteurs si le LPI construit à partir de ces items est la cible.
6. **Ne jamais verser le CSV ni les lignes répondants dans le dépôt Git.** Seuls les métadonnées agrégées et scripts sans données individuelles peuvent être versionnés.

## 7. Blocage précis à lever

Il faut obtenir d'Afrobarometer la version officielle SPSS (.sav) ou un fichier technique complémentaire contenant les identifiants PSU/cluster et strates correspondant à cette version, ainsi que la syntaxe officielle du LPI si elle n'est pas intégralement disponible dans le codebook. Il faudra ensuite vérifier que les identifiants correspondent bien aux 1 200 lignes et à la version CSV dont l'empreinte est consignée ci-dessus.

**Décision :** fichier authentifié comme structurellement exploitable pour audit descriptif et analyses transversales prudentes ; validation prédictive groupée par PSU et inférence respectant le plan d'échantillonnage restent bloquées. Aucune conclusion empirique sur la capacité prédictive de Psychobusiness n'est encore possible.


## 8. Reproduction du Lived Poverty Index (LPI) — contrôle descriptif

Le codebook officiel recode Q7A–Q7E en conservant les valeurs 0 à 4 et transforme toute autre modalité en valeur manquante système. Il calcule ensuite la moyenne arithmétique des cinq items, divisée par 5. La version catégorielle utilise les intervalles officiels : 0 ; 0,2–1,0 ; 1,2–2,0 ; 2,2–4,0. La syntaxe du codebook est reproduite en traitant les libellés textuels du CSV comme suit : « Jamais » = 0 ; « Juste 1 ou 2 fois » = 1 ; « Quelques fois » = 2 ; « Plusieurs fois » = 3 ; « Toujours » = 4 ; toutes les autres modalités sont manquantes. Le score est calculé uniquement si les cinq items sont renseignés, conformément à la formule arithmétique officielle (pas de moyenne partielle).

Résultat sur ce CSV :
- 1 192 répondants complets sur 1 200 ; 8 exclus du calcul du LPI pour non-réponse sur au moins un item.
- Moyenne LPI non pondérée : 1,6755 ; écart-type : 0,8246 ; médiane : 1,6.
- Catégories non pondérées : aucune pauvreté vécue 20 ; faible 284 ; modérée 545 ; élevée 343.
- Moyenne pondérée `withinwt_hh` : 1,6875 ; moyenne pondérée `withinwt_ea` : 1,6739.

Répartition catégorielle pondérée parmi les 1 192 cas complets :

| Catégorie LPI | `withinwt_hh` | `withinwt_ea` |
|---|---:|---:|
| Aucune pauvreté vécue | 1,80 % | 1,66 % |
| Faible pauvreté vécue | 23,11 % | 23,95 % |
| Pauvreté vécue modérée | 44,81 % | 45,63 % |
| Pauvreté vécue élevée | 30,27 % | 28,75 % |

Ces statistiques sont descriptives et calculées à partir du fichier fourni. Les pourcentages pondérés ne sont pas accompagnés d'intervalles de confiance respectant le plan de sondage, car les identifiants PSU/strates ne sont pas présents dans le CSV. Elles ne constituent pas un test prédictif ni une preuve de validité du modèle Psychobusiness.

**Contrôle important :** la reproduction du score LPI est maintenant effectuée. Le blocage principal du protocole empirique reste l'absence des identifiants PSU/strates, nécessaire à la validation groupée prévue et à l'incertitude fondée sur le plan d'échantillonnage.


## 9. Contrôle complémentaire du fichier SPSS (.sav) fourni

Un second fichier, au format SPSS `.sav`, a été reçu et son dictionnaire interne ainsi que son en-tête binaire ont été examinés localement. L'examen a porté sur les métadonnées du dictionnaire, sans exporter ni publier de lignes répondants. Son empreinte SHA-256 est `6a2b96630ed1f54a2d3d1d20aa18da11681c952f10d909785bf92b413189fabb`.

| Élément | Résultat |
|---|---|
| Format / version | SPSS Statistics 30, format `$FL2` |
| Date/heure inscrite dans l'en-tête | 14 février 2025, 15:23:43 |
| Nombre de cas annoncé dans l'en-tête | 1 200 |
| Variables du dictionnaire | 376 |
| Compression | activée |
| Index de pondération actif dans l'en-tête | 0 (aucune variable de pondération activée dans le fichier) |
| Variable `WITHINWT` | présente, libellé « Facteur de pondération nationale » |
| Variable `V373_A` | présente, libellé « Facteur de pondération nationale (nouveau) » |

Les variables d'identification géographique visibles dans le dictionnaire comprennent `REGION`, `URBRUR` et `LOCATION` (libellé « Préfecture »). Les variables `EA_SVC_*`, `EA_FAC_*`, `EA_SEC_*` et `EA_ROAD` sont des caractéristiques de l'aire d'énumération, pas des identifiants PSU démontrés. Aucun nom de variable explicitement identifiable comme PSU, grappe, cluster ou strate n'a été trouvé parmi les 376 entrées.

### Comparaison avec le CSV

Le CSV précédemment audité comporte 373 colonnes et deux colonnes de poids nommées `withinwt_ea` et `withinwt_hh`. Le dictionnaire SPSS expose 376 variables, dont `WITHINWT` et `V373_A`, mais pas ces deux noms CSV exacts. Le fichier SPSS porte une date de février 2025 et ne peut donc pas être présumé strictement identique au CSV actualisé sans comparaison des données et des métadonnées de version.

**Point de vigilance majeur :** le fait que le dictionnaire SPSS contienne des variables de poids ne signifie pas qu'elles soient appliquées comme poids actifs dans le fichier. L'index de pondération actif de l'en-tête vaut zéro. Il ne faut pas confondre ce réglage avec l'existence de colonnes de poids.

L'examen actuel est un audit de dictionnaire/en-tête, pas une lecture complète des valeurs des 1 200 cas. La comparaison numérique des poids SPSS avec les deux poids du CSV reste à réaliser avec un lecteur SPSS compatible.

### Décision après réception du SAV

Le fichier SPSS reçu **ne résout pas le blocage PSU/strates** : aucune variable d'identification de grappe ou de strate n'a été trouvée dans son dictionnaire. Le split PSU et l'inférence design-based restent donc non exécutables à partir des deux fichiers fournis. Il faut une documentation de plan d'échantillonnage distincte ou une version enrichie contenant les identifiants de sélection, si Afrobarometer les communique.

Le fichier `.sav` n'a pas été versé dans GitHub. Aucune donnée individuelle n'a été publiée.


## 10. Vérification du portail officiel des ressources Afrobarometer

Le lien transmis le 16 décembre 2026 a été examiné. Le filtre Togo affiche 25 ressources au total et place en tête :
- le jeu de données Togo Round 10 (publié le 27 février 2026) ;
- le codebook Togo Round 10 (publié le 27 février 2026) ;
- le questionnaire Togo Round 10 en français (publié le 10 décembre 2025).

Les pages officielles de données proposent explicitement un téléchargement CSV et un téléchargement SAV ; la page du codebook propose le codebook, et la page du questionnaire le document français. Aucune ressource distincte intitulée « Technical Information Report » (TIR), « sample design », « PSU » ou « Enumeration Area list » n'apparaît parmi les ressources Togo R10 visibles sur la page filtrée examinée. Cela ne prouve pas qu'un document interne n'existe pas ; cela signifie seulement qu'il n'est pas exposé comme ressource publique distincte dans cette liste.

Le manuel officiel Round 10 d'Afrobarometer précise que le plan standard utilise huit entretiens par PSU/EA et qu'un échantillon de 1 200 répondants correspond normalement à 150 PSU/EA (1 200 ÷ 8). Le résumé technique Togo R10 confirme pour le Togo : échantillon 1 200, stratification région × urbain/rural, UPE sélectionnées avec probabilité proportionnelle à la taille, et huit ménages par UPE. Il ne publie toutefois pas les identifiants individuels des UPE.

### Conséquence et voie de résolution

Le nombre de 150 PSU/EA est une attente dérivée du protocole standard, pas un identifiant de cluster récupérable dans les microdonnées. Il ne faut donc pas reconstruire artificiellement les grappes en découpant les 1 200 répondants en blocs de huit ou en se servant de l'ordre des lignes.

La prochaine demande technique doit être adressée à Afrobarometer et à son partenaire national au Togo, le Center for Research and Opinion Polls (CROP), en demandant explicitement :
1. la variable qui identifie l'UPE/PSU/EA dans les fichiers diffusables, ou un identifiant pseudonymisé de grappe ;
2. la définition exacte des strates utilisées pour Togo R10 (les variables Région × urbain/rural suffisent-elles ou existe-t-il une stratification plus fine ?) ;
3. le plan de sondage final et les probabilités de sélection / informations nécessaires à une variance design-based ;
4. la correspondance officielle entre les variables de poids du CSV (`withinwt_ea`, `withinwt_hh`) et celles du SAV (`WITHINWT`, `V373_A`), y compris le poids recommandé pour chaque estimand ;
5. la confirmation de la possibilité d'utiliser des identifiants de PSU pseudonymisés pour la validation scientifique sans divulguer les lieux précis.

Le partenaire national indiqué dans le résumé technique est CROP ; Afrobarometer publie l'adresse de contact `administration@crop-africa.org`. La demande de documentation doit être formulée avant tout split par grappe ou calcul d'incertitude respectant le plan.

**Statut :** les ressources publiques identifiées confirment le dessin d'échantillonnage, mais ne fournissent pas dans les exports consultés les clés PSU/strates nécessaires. Le blocage reste ouvert.


## 11. Mise à jour après lecture du codebook technique officiel

Le codebook officiel préparé en juillet 2025 confirme que le plan est national, probabiliste, stratifié, en grappes et à plusieurs degrés ; les dimensions de stratification sont région et milieu urbain/rural ; les PSU sont tirées avec probabilité proportionnelle à la taille ; la taille de grappe est de huit ménages. Le cadre est le RGPH5 de novembre 2022 ; le taux de substitution des aires d'énumération est de 0,6 %. Le taux de réponse publié est de 56,34 %.

Le codebook décrit deux poids nationaux :
- withinwt_ea corrige la taille de population de l'aire d'énumération ;
- withinwt_hh corrige la taille de population de l'aire et la taille du ménage, et constitue le candidat principal pour un estimand individuel, sous réserve de vérifier l'équivalence CSV/SAV.

Le codebook ne donne pas, dans les exports contrôlés, le nom de la variable d'identification PSU ni un identifiant explicite de strate. Il confirme les dimensions de stratification, mais cela n'autorise pas à créer un identifiant PSU ni à fabriquer un champ de strate à partir de REGION × URBRUR sans confirmation du nombre et de la définition exacts des strates. La méthode de variance et les poids de réplication ne sont pas documentés dans le fichier.

La syntaxe LPI officielle est confirmée : Q7A–Q7E sont recodés en 0–4 ; toute autre modalité devient manquante ; le score est la moyenne des cinq items ; les catégories sont 0, 0,2–1,0, 1,2–2,0 et 2,2–4,0. Le calcul local de la section 8 reproduit cette syntaxe sur les 1 192 répondants complets.

**Décision mise à jour :** le dessin d'échantillonnage et les poids sont documentés officiellement, mais la validation groupée par PSU et l'inférence design-based restent bloquées par l'absence de la clé PSU/strate dans les exports fournis et l'absence de méthode de variance détaillée.
