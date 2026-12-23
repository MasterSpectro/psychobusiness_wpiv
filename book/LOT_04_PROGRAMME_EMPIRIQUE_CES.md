# Partie IV — Le programme empirique CES

**Lot 4 — version de travail, 16 décembre 2026**  
**Auteur : Tété Etonam Kondo**

## Chapitre 16 — La Consumer Expectations Survey : instruments, population et limites



### 16.1. Une enquête conçue pour mesurer les anticipations des ménages

La Consumer Expectations Survey (CES) de la Banque centrale européenne est une enquête en ligne auprès de consommateurs de la zone euro. Elle recueille des perceptions, des anticipations et des informations sur les comportements économiques et financiers. Les domaines couverts comprennent notamment l'inflation, la consommation, les revenus, le logement, le marché du travail, le crédit et les conditions financières.

La CES est un panel : elle permet de suivre des personnes au fil des vagues, sous réserve de leur présence effective et de la qualité des identifiants. Elle ne doit pas être assimilée à un recensement ni à une observation administrative exhaustive de la population.

### 16.2. Extension géographique et temporelle

La CES a commencé avec six pays : Belgique, Allemagne, Espagne, France, Italie et Pays-Bas. Cinq pays ont été ajoutés en 2022 : Autriche, Finlande, Grèce, Irlande et Portugal. Les vagues mensuelles commencent à la vague 4, en avril 2020. La couverture géographique dépend donc de la période étudiée : une comparaison à onze pays ne peut pas être étendue mécaniquement aux premières vagues.

Le guide de calcul des statistiques agrégées de la BCE distingue les séries historiques à six pays et celles à onze pays. Cette différence doit être explicitement intégrée aux analyses et aux figures.

### 16.3. Architecture modulaire

Les microdonnées CES sont organisées en modules dont les fréquences et les univers diffèrent :

- **Background :** informations recueillies à l'entrée du répondant dans le panel, notamment des caractéristiques individuelles et du ménage.
- **Monthly :** questions régulières posées chaque mois, notamment sur les anticipations économiques et les perceptions.
- **Quarterly :** questions régulières posées chaque trimestre, notamment sur des probabilités subjectives liées au marché du travail.
- **Topical modules :** modules thématiques annuels ou ponctuels, par exemple logement, finances des ménages, marché du travail et banque centrale.

Les modules ne peuvent pas être fusionnés sans tenir compte de leurs dates, filtres, univers, identifiants et périodes de référence. Une question absente d'une vague ne doit pas être assimilée à une réponse manquante ordinaire.

### 16.4. Identifiants, vagues et appariement

L'identifiant A0010 permet de suivre un répondant entre vagues. A0030 identifie la vague. La clé analytique d'un panel mensuel est donc au minimum individu × vague, et l'appariement entre modules doit vérifier le pays et la période de référence.

L'audit WPIV du 15 décembre 2026 a détecté zéro doublon répondant-vague dans les fichiers français utilisés. Pour l'analyse trimestrielle de l'emploi, l'appariement exact A0010 × A0030 a relié 75 197 lignes sur 75 227, soit 99,960 %. Ce taux élevé est un contrôle de cohérence technique ; il ne prouve pas que les observations appariées sont exemptes de sélection.

### 16.5. Pondérations et estimands

Les poids doivent être interprétés selon le module et l'estimand. Le dépôt distingue les poids mensuels WGT, trimestriels WGT_Q et thématiques WGT_T. Ils ne sont pas interchangeables. L'usage d'un poids dans une régression ne suffit pas à reproduire une variance fondée sur un plan complexe.

Les chercheurs doivent consulter le guide méthodologique et le dictionnaire officiel pour documenter les strates, les unités primaires, les ajustements, les poids longitudinaux et les éventuels poids de réplication. Si ces éléments ne sont pas disponibles ou ne sont pas utilisés, la limite doit être explicite.

### 16.6. Microdonnées anonymisées et responsabilité scientifique

La BCE et son prestataire appliquent des procédures d'anonymisation. L'utilisateur ne doit pas tenter de réidentifier les répondants ni combiner les microdonnées dans ce but. Les sorties du projet Psychobusiness doivent rester agrégées et ne jamais exposer des identifiants ou des lignes individuelles.

La page officielle de la BCE, mise à jour le 23 octobre 2026, précise les conditions d'utilisation des microdonnées CES. Elle exige de citer la source « ECB Consumer Expectations Survey », d'inclure la mention exacte « This paper uses data from the ECB Consumer Expectations Survey », de transmettre une copie de toute recherche fondée sur ces données à ecb-ces@ecb.europa.eu et interdit d'employer ou de divulguer les données à des fins commerciales. Elle recommande aussi le mot-clé « Consumer Expectations Survey » sur la page de titre et la référence aux travaux ECB (2021), ECB (2024) et Georgarakos et Kenny (2022) dans la présentation de la source.

La formulation officielle doit être conservée même dans un ouvrage en français :

> This paper uses data from the ECB Consumer Expectations Survey.

**La vente de ce livre est suspendue jusqu'à l'obtention d'une clarification écrite de la BCE** sur le traitement des résultats agrégés, coefficients, tableaux et graphiques dérivés des microdonnées. Le disclaimer ne permet pas, à lui seul, de conclure si la commercialisation d'un ouvrage présentant uniquement des résultats agrégés est autorisée ou non. Il serait imprudent de supposer que la publication scientifique et la vente d'un ouvrage sont juridiquement équivalentes.

La demande de clarification préparée est archivée dans `docs/ECB_CES_PUBLICATION_RIGHTS_REQUEST_DRAFT.md`. La réponse de la BCE n'est pas encore obtenue à la date du manuscrit. Les sorties Psychobusiness doivent rester agrégées : aucune microdonnée, aucun identifiant et aucune ligne individuelle ne doivent être publiés. (Banque centrale européenne, 2026, mise à jour du 23 octobre.)

### Développement pédagogique — comprendre le mécanisme

La CES est une enquête auprès de consommateurs de la zone euro ; elle offre des réponses répétées et des informations sur les anticipations. Elle n'est ni un recensement, ni une enquête universelle sur toutes les dimensions psychologiques, ni une mesure directe de tous les comportements réalisés. Ses vagues, pays, questions et poids définissent ce qu'il est possible d'estimer.

### Exemple concret

Si un chercheur utilise la CES pour étudier les anticipations d'inflation, il doit préciser les pays et les vagues, vérifier les répondants suivis, respecter les poids et distinguer l'inflation anticipée de l'inflation réellement observée. Il ne peut pas conclure directement sur les habitudes d'épargne de tous les Européens si cette issue n'est pas mesurée.

### Ce que cet exemple ne prouve pas

La base de données détermine le périmètre des conclusions ; le nom d'une enquête ne garantit pas une couverture totale.
## Chapitre 17 — Le programme WPIV : incertitude individuelle et désaccord collectif



### 17.1. Question de recherche

Le programme WPIV étudie si les distributions probabilistes individuelles d'anticipations d'inflation et la dispersion des anticipations entre membres d'un groupe apportent une information conditionnelle sur l'anticipation de dépenses ultérieure.

La question est volontairement limitée. Elle ne cherche pas à prouver que la psychologie « détermine » la consommation, mais à tester si deux mesures subjectives spécifiques apportent une information incrémentale après prise en compte de variables et d'effets fixes définis dans le protocole.


**Attention à la numérotation des hypothèses.** Les hypothèses WPIV appelées H1 et H2 sont deux propositions confirmatoires propres à ce protocole français. Elles ne doivent pas être confondues avec H1 et H2 parmi les six hypothèses structurantes générales de Psychobusiness (régularités collectives et hétérogénéité comportementale). La similarité des étiquettes ne signifie ni identité théorique ni équivalence des tests.

### 17.2. Incertitude individuelle

Les répondants distribuent des probabilités entre des intervalles d'inflation. Pour une distribution discrète harmonisée (q_{it1},\ldots,q_{itK}), l'entropie de Shannon normalisée est :

\[
U_{it}=-\frac{\sum_{k=1}^{K}q_{itk}\ln(q_{itk})}{\ln(K)}.
\]

La mesure varie de zéro à un. Elle décrit la dispersion de la distribution déclarée, et non un état psychologique directement observé. Elle ne doit pas être nommée anxiété, pessimisme ou confusion.

Le protocole WPIV harmonise les instruments C1150 et C1152 en six catégories. Cette transformation doit rester documentée et faire l'objet de contrôles de sensibilité, car une correspondance de catégories n'est pas à elle seule une preuve d'équivalence de mesure.

### 17.3. Désaccord collectif

Le désaccord collectif est mesuré par la dispersion pondérée des anticipations ponctuelles C1120 dans une cellule pays × vague × quintile de revenu. Pour éviter que la réponse de l'individu contribue mécaniquement à la statistique qui lui est assignée, une mesure leave-one-out exclut le répondant :

\[
D_{gt}^{(-i)}=SD_w\{C1120_{jt}:j\in g, j\ne i\}.
\]

Le désaccord entre personnes n'est pas l'incertitude de chaque personne. Un groupe peut contenir des répondants individuellement certains mais en désaccord, ou des répondants incertains dont les distributions sont similaires.

### 17.4. Issue, contrôles et modèles emboîtés

L'issue principale est l'anticipation de dépenses C6120 à la vague suivante, pour les répondants appariés entre deux vagues consécutives. Les modèles M0 à M3 ajoutent progressivement les variables explicatives préspécifiées. La structure de panel inclut des effets fixes individuels et temporels ; les estimations principales utilisent WGT et des erreurs-types regroupées par répondant.

La comparaison entre modèles teste une information incrémentale conditionnelle, pas une causalité. Les variables subjectives peuvent être endogènes, mesurées avec erreur ou influencées par des événements communs.

### 17.5. Protocole gelé et séparation des analyses

La spécification française confirmatoire est gelée. Les analyses exploratoires internationales, les diagnostics d'identification, les modèles alternatifs et les analyses multivariées ne doivent pas servir à modifier rétroactivement le protocole confirmatoire. Cette séparation protège contre la sélection analytique.

### Développement pédagogique — comprendre le mécanisme

WPIV constitue un test précis : il examine si une mesure de l'incertitude individuelle et une mesure du désaccord collectif apportent une information sur l'anticipation de dépenses ultérieure. Il ne teste pas toutes les dimensions de Psychobusiness et ne doit pas être utilisé pour confirmer rétrospectivement les six hypothèses générales.

### Exemple concret

Imaginez deux vagues d'enquête. À la première, on calcule pour chaque répondant la dispersion de ses probabilités d'inflation et, pour son groupe, le désaccord moyen des autres répondants. À la seconde, on observe son anticipation de dépenses. Le protocole teste si les deux mesures antérieures ajoutent quelque chose aux variables de référence.

### Ce que cet exemple ne prouve pas

Un test WPIV négatif limite cette spécification et cette population ; il ne réfute pas toutes les relations psychosociales possibles.
## Chapitre 18 — Résultats français : ce que les estimations soutiennent et ne soutiennent pas



### 18.1. Audit de données

Le run 49599603940 a traité 231 240 lignes françaises, sans doublon répondant-vague. 218 540 distributions probabilistes ont été jugées valides selon les règles de contrôle et 12 700 invalides. Le panel construit comprend 190 473 lignes individu-vague et 15 110 répondants ; 162 387 liens consécutifs vers la vague suivante sont identifiés. Les modèles principaux utilisent 140 352 observations complètes.

Ces nombres décrivent les fichiers et règles de cette exécution. Ils ne doivent pas être présentés comme la taille d'une population nationale ou comme la preuve de représentativité.

**Traçabilité :** run WPIV 49599603940, commit `23add674dc3f086c21295d3c391522c721fb4f79`, artefact agrégé ID 16912188780. Les empreintes des sept fichiers CES mensuels 2020–2026 et du fichier Background sont consignées dans `docs/PSYCHOBUSINESS_EVIDENCE_PROVENANCE_AUDIT_2026-12-21.md`. Le rapport de provenance détaille également le modèle, l'échantillon et les résultats confirmatoires.

### 18.2. Résultats H1 et H2

Dans la spécification pondérée gelée, H1 donne β = −0,2549, erreur-type = 0,1786 et p = 0,1536. Le résultat n'est pas statistiquement soutenu au seuil de 5 %. H2 donne β = +0,00750, erreur-type = 0,0299 et p = 0,8019 ; elle n'est pas soutenue non plus. Le test conjoint donne χ²(2) = 2,096 et p = 0,3507.

Les analyses à double regroupement des erreurs-types donnent p = 0,161 pour l'entropie et p = 0,785 pour le désaccord. Elles ne changent pas la conclusion. Une estimation non pondérée antérieure donne un résultat H1 plus significatif, mais elle utilise le même échantillon et n'est pas une réplication indépendante. Elle signale une sensibilité à la pondération.

### 18.3. Amplitude explicative

Le (R^2) within passe de 0,02472 dans M0 à 0,02516 dans M3. L'augmentation est d'environ 0,00044. Les gains incrémentaux liés à l'entropie et au désaccord sont encore plus faibles. Le résultat ne justifie donc pas d'affirmer que ces mesures expliquent une part importante des variations d'anticipations de dépenses dans le modèle français étudié.

### 18.4. Prévision temporelle

Sur 12 825 observations de test, M0 atteint une MAE de 3,3105 et une RMSE de 7,5733. M3 atteint une MAE de 3,3071 et une RMSE de 7,5808. Le gain de MAE est d'environ 0,10 %, tandis que la RMSE se dégrade légèrement.

Cette comparaison ne démontre pas une amélioration prédictive matérielle. La formulation correcte est que les variables WPIV n'ont pas apporté de gain convaincant dans ce holdout particulier.

### 18.5. Conclusion pour le cas français

Le résultat français est un résultat négatif au regard des deux hypothèses confirmatoires. Il ne signifie pas que toute relation entre psychologie et économie est impossible. Il signifie que les mesures et la spécification testées n'ont pas apporté le soutien statistique attendu dans cette application.

Un programme scientifique crédible doit conserver ce résultat, en examiner les limites et proposer des tests nouveaux sans le réécrire comme une confirmation.

### 18.6. Sensibilité aux panels dynamiques

Le run 49724872292 a testé l'omission du résultat retardé et plusieurs spécifications différence-GMM Arellano–Bond sur le même échantillon complet M3 (140 352 observations, 13 475 répondants). L'alignement du retard est vérifié sur 113 053 paires consécutives.

Dans le modèle à effets fixes sans C6120_t, le coefficient pondéré de l'entropie devient plus négatif (β = −0,324) mais reste non significatif (p = 0,085). Le modèle non pondéré devient significatif (β = −0,437 ; p = 0,008), ce qui confirme une sensibilité à la pondération. Le désaccord collectif reste non significatif.

Quatre des cinq spécifications GMM échouent au test AR(2) ou au test de Hansen. La seule spécification dont les diagnostics ne rejettent pas ces conditions utilise deux retards du résultat ; elle ne soutient ni l'entropie (p = 0,772), ni le désaccord (p = 0,771). Elle est en outre non pondérée, car l'implémentation GMM ne prend pas en charge WGT.

La sensibilité dynamique ne renverse donc pas la conclusion française : H1 et H2 ne sont pas soutenues dans les estimations pondérées gelées, et aucune causalité n'est identifiée. Le rapport complet est `docs/WPIV_DYNAMIC_PANEL_BIAS_RUN_49724872292.md`.

### Développement pédagogique — comprendre le mécanisme

Un résultat non significatif ne démontre pas que l'effet est exactement nul. Il indique que les données et la méthode utilisées ne fournissent pas suffisamment d'éléments pour écarter l'hypothèse nulle au seuil retenu. Il faut regarder la taille de l'effet, son intervalle d'incertitude, la puissance et la stabilité entre spécifications.

### Exemple concret

Si l'estimation donne un coefficient positif mais un intervalle très large qui inclut zéro, on ne peut pas affirmer que l'effet positif est établi. On ne doit pas non plus conclure que l'effet est impossible. La conclusion correcte est que le test n'apporte pas de soutien suffisamment précis à l'effet dans cette spécification.

### Ce que cet exemple ne prouve pas

Les résultats défavorables doivent être conservés ; ils empêchent de transformer le projet en récit de confirmation.
## Chapitre 19 — Comparaisons internationales : couverture, harmonisation et hétérogénéité



### 19.1. Cohortes de pays

L'audit international a contrôlé les six pays initiaux de la CES sur les vagues 4 à 81 et les onze pays sur les vagues 28 à 81. Les pays attendus sont présents et aucun trou n'a été détecté dans les fichiers audités. Les modèles d'anticipation à la vague suivante utilisent jusqu'à la vague 80.

L'absence de trou dans les fichiers disponibles ne garantit pas l'équivalence des échantillons, des instruments ou des poids. Elle répond uniquement à une question de disponibilité des fichiers selon le manifeste retenu.

### 19.2. Résultats groupés

Dans le modèle groupé à six pays, l'entropie présente une association négative avec l'anticipation de dépenses ultérieure (β = −0,3642 ; p = 0,000062). Dans le modèle à onze pays, l'association est également négative (β = −0,2404 ; p = 0,0183). Le désaccord collectif n'est pas soutenu dans les deux cohortes (p = 0,7639 et p = 0,7920).

Ces résultats sont exploratoires. Le modèle groupé ne démontre pas que la relation est identique dans tous les pays, ni qu'elle est causale. Les coefficients nationaux sont parfois imprécis ; dans la cohorte six pays, l'association est statistiquement détectable en Allemagne mais pas dans les cinq autres pays au seuil de 5 %.

**Traçabilité :** ces estimations proviennent du run 49599603940 (commit `23add674dc3f086c21295d3c391522c721fb4f79`), dans le fichier agrégé `cross_country_estimation.json`. Les spécifications, cohortes, tailles d'échantillon et résultats de sensibilité sont décrits dans `docs/PSYCHOBUSINESS_EVIDENCE_PROVENANCE_AUDIT_2026-12-21.md`.

### 19.3. Sensibilité au support des cellules

Le seuil d'effectif effectif est appliqué lors de la construction initiale des statistiques de groupe. Après restriction à l'échantillon complet du modèle M3, certaines cellules ont un effectif effectif inférieur à 100. Une sensibilité stricte recalcule le support dans l'échantillon M3 exact.

Après cette restriction, le coefficient groupé de l'entropie reste négatif dans les deux cohortes : β = −0,3678 (p = 0,000078) pour six pays et β = −0,2285 (p = 0,0354) pour onze pays. Le désaccord reste non significatif. Cette sensibilité renforce la robustesse interne du signal groupé, sans fournir une réplication indépendante.

### 19.4. Hétérogénéité et prudence

Les tests de Cochran Q ne détectent pas de dispersion statistiquement nette des coefficients nationaux de l'entropie (p = 0,498 pour six pays ; p = 0,276 pour onze pays). Un non-rejet ne prouve pas l'équivalence : il peut refléter une puissance insuffisante. Il faut rapporter les coefficients, leurs intervalles, les effectifs et les résultats de sensibilité pays par pays.

La comparaison internationale autorise donc une conclusion limitée : une association négative groupée mérite une réplication indépendante, tandis que la généralisation à chaque pays et à toute période reste ouverte.

### 19.5. BCS agrégé : distributions de réponses et limites du niveau d'analyse

La Commission européenne diffuse, dans le cadre du programme harmonisé des enquêtes auprès des entreprises et des consommateurs (BCS), des soldes et des distributions de réponses permettant d'étudier les anticipations des ménages à une fréquence mensuelle. Cette source complète les microdonnées CES, mais elle ne doit pas être confondue avec elles : les instruments, les populations, les niveaux d'agrégation et les règles de diffusion diffèrent.

Un audit des classeurs officiels de parts de réponses montre que les distributions détaillées des questions Q2 (évolution attendue de la situation financière du ménage au cours des douze prochains mois) et Q9 (intentions de dépenses pour les achats importants) sont disponibles pour les agrégats de l'Union européenne et de la zone euro, mais pas au niveau de chaque pays. Les séries mensuelles couvrent janvier 1985 à novembre 2026. Elles distinguent six modalités : très positif, positif, stable, négatif, très négatif et « ne sait pas ». Les réponses sont non désaisonnalisées.

Cette disponibilité autorise une analyse de séries temporelles agrégées, mais pas la construction d'un panel psychologique pays-mois, ni l'étude des transitions individuelles. Les agrégats UE et zone euro se recouvrent géographiquement et ne constituent pas deux réplications indépendantes. Les caractéristiques calculées à partir de ces parts — par exemple l'entropie de Shannon, la dispersion ordinale ou la part des réponses extrêmes — décrivent la distribution agrégée des réponses ; elles ne mesurent pas directement l'incertitude subjective d'un individu.

Un premier audit de couverture associe ces distributions à des séries Eurostat pour l'agrégat EU27_2020 : volume des ventes de détail NACE G47, inflation HICP, chômage et indicateur de confiance des consommateurs. La fenêtre commune initiale de ces séries est de 311 mois, de décembre 2000 à octobre 2026. Les parts de réponses détaillées couvrent une période plus longue, mais les changements de composition de l'Union, de pondérations et de méthodes d'enquête imposent des analyses de rupture et de sensibilité.

Le test proposé est limité : déterminer si l'entropie des distributions Q2 et Q9 apporte une information prédictive supplémentaire sur la croissance mensuelle du volume des ventes au détail, au-delà des soldes moyens de ces questions et des fondamentaux économiques. Cette comparaison est particulièrement exigeante parce que le Consumer Confidence Indicator officiel inclut déjà les soldes des questions Q2 et Q9. Le CCI a par ailleurs été redessiné en janvier 2019. L'indicateur officiel d'incertitude des consommateurs (CONS_UNC) constitue un benchmark distinct, disponible depuis la phase de test d'avril 2019 et obligatoire dans le programme à partir de mai 2021.

Au 17 décembre 2026, l'acquisition et l'extraction des données sont automatisées et les contrôles initiaux de sommes et de couverture ont réussi. Toutefois, le registre INFO officiel signale des ruptures qui touchent directement les parts détaillées : Allemagne/Finlande (mai 2019), Suède (novembre 2020), Roumanie (avril 2024), Espagne (mai 2025), Estonie (mai 2026) et une rupture potentielle des parts polonaises en janvier 2018. Les changements de mode liés au COVID-19 et les révisions de pondérations s'ajoutent à ces événements. Dans plusieurs cas, les soldes agrégés ont été corrigés alors que les parts détaillées n'ont pas été restaurées de manière cohérente.

En conséquence, la série est techniquement complète mais sa comparabilité distributionnelle n'est pas établie. Aucun modèle prédictif confirmatoire BCS ne doit être estimé sur la période complète avant l'obtention des données originales pré-restauration, des périodes de chevauchement ou d'une méthode de correction validée. La Commission indique que certaines données sont disponibles sur demande à ECFIN-BCS-MAIL@ec.europa.eu ; aucune demande n'a été envoyée. Faute de millésimes historiques, toute validation ultérieure restera pseudo-réaliste. Aucun effet individuel ou causal ne peut être inféré de ce test agrégé.

**Statut de provenance :** la section BCS/Eurostat est distincte des résultats CES microdonnées ci-dessus. Son audit des fichiers sources, versions, empreintes, scripts et exécutions n'est pas encore relié au présent registre de provenance. Les chiffres de cette sous-section doivent rester provisoires jusqu'à cet audit séparé ; ils ne sont pas couverts par le run WPIV 49599603940.

### Développement pédagogique — comprendre le mécanisme

Les comparaisons entre pays nécessitent une définition commune des variables, des populations et des périodes. Une même question peut être comprise différemment selon les langues, les institutions et les conditions économiques. Les agrégats peuvent aussi masquer des différences de composition.

### Exemple concret

Un taux de confiance de 60 % dans un pays et de 45 % dans un autre ne prouve pas à lui seul une différence culturelle. Les échantillons peuvent différer en âge, revenu, emploi ou méthode de collecte ; le sens de la question peut aussi varier. Il faut harmoniser, documenter et tester l'invariance avant d'interpréter les écarts.

### Ce que cet exemple ne prouve pas

Une différence entre pays est une observation à expliquer, pas une explication culturelle en elle-même.
## Chapitre 20 — Analyses multivariées : structures descriptives et limites psychométriques



### 20.1. Background : attitudes, connaissances et décisions

L'analyse des correspondances multiples sur dix variables Background repose sur 165 882 observations complètes. Les cinq premiers axes expliquent 18,44 % de l'inertie. Les réponses aux questions objectives de connaissance financière et les modalités « ne sait pas » dominent les premiers axes ; confiance, inégalité perçue, planification et décisions financières contribuent à d'autres dimensions.

Les profils de contribution sont très reproductibles entre deux moitiés stratifiées par pays. Cependant, cette stabilité descriptive ne suffit pas à nommer les axes comme des facteurs psychologiques validés. Exclure les réponses « ne sait pas » réduit fortement l'échantillon et peut introduire une sélection.

### 20.2. Connaissances financières

Le run 49726995545 a audité 168 185 répondants sur 169 785 lignes initiales. Les taux de bonnes réponses sont 79,38 % (B5020), 73,57 % (B5030), 63,18 % (B5040) et 34,51 % (B5050). Les quatre items objectifs donnent un KR-20 de 0,462 ; l'item-rest correlation de B5050 est la plus faible (0,170). La corrélation de Spearman entre auto-évaluation et nombre de bonnes réponses est de 0,204. Ces résultats ne justifient pas de présenter les quatre items comme une échelle unidimensionnelle validée. Il faut conserver séparément les réponses correctes, l'auto-évaluation et les réponses « ne sait pas ». Le fichier Background ne fournissant pas de poids, ces diagnostics sont non pondérés.

### 20.3. Anticipations qualitatives et confiance institutionnelle

Les réponses qualitatives mensuelles présentent des profils d'ACM reproductibles sur les vagues 73, 76, 79, 80 et 81. Les cinq premiers axes expliquent environ 30,4 % à 31,2 % de l'inertie. La confiance institutionnelle mesurée sur cinq items de 0 à 10 présente une forte cohérence interne et une structure temporelle reproductible sur les vagues disponibles.

Une forte cohérence interne peut toutefois refléter une redondance d'items. La CFA ordinale unidimensionnelle WLSMV a été testée avec identification Wu–Estabrook, mais le modèle présente un RMSEA robuste très élevé malgré des CFI/SRMR favorables. Le facteur réflexif unique n'est donc pas accepté : les cinq items restent des variables observées distinctes, sans score latent ni comparaison des moyennes nationales. Les ancrages externes donnent des corrélations préliminaires modérées avec la confiance généralisée (r ≈ 0,28–0,31) et faibles/négatives avec l'inégalité perçue (r ≈ −0,02 à −0,10).

### 20.4. Distributions probabilistes et incertitude

Les vecteurs probabilistes de la vague 81 présentent une structure statistique commune pour les mesures d'incertitude ordinale ERPS, distincte des approximations de changement attendu MAM. Les MAM sont calculées à partir de milieux de classes et ne doivent pas être présentées comme les moments officiels obtenus par les méthodes d'ajustement de la BCE.

Ces analyses suggèrent que les réponses probabilistes contiennent plusieurs dimensions statistiques. Elles ne prouvent pas l'existence d'un facteur psychologique unique d'incertitude.

### 20.5. Associations entre blocs Background et Monthly

La fusion de la vague 81 produit 20 035 correspondances techniques et 19 272 cas complets dans onze pays. Les modèles pondérés expliquent une part modeste de la variance des issues, avec des (R^2) d'environ 3,4 % à 7,0 %. Les connaissances financières apportent la contribution conditionnelle la plus importante dans les modèles d'incertitude ERPS ; confiance et inégalité perçue contribuent davantage à l'approximation d'anticipation des prix.

Les associations se répètent sur les vagues 73, 76 et 81, mais les répondants peuvent être communs entre vagues. Il s'agit d'une réplication temporelle d'associations, non d'échantillons indépendants. Les modèles ajustés montrent aussi des différences d'amplitude entre pays. Les résultats ne justifient pas d'attribuer des « types psychologiques » à des nations.

### 20.6. Bilan du programme CES

Les analyses multivariées montrent que plusieurs blocs de réponses CES présentent des structures descriptives reproductibles et que certaines caractéristiques Background sont associées aux anticipations Monthly. Le signal est plus avancé qu'une intuition théorique isolée, mais demeure exploratoire.

À ce stade :
- plusieurs structures statistiques sont observées et reproductibles ;
- deux ponts statistiques CCA entre blocs sont documentés et testés hors échantillon ;
- des associations inter-blocs modestes sont documentées ;
- l'invariance formelle des mesures n'est pas établie ;
- une typologie universelle n'est pas validée ;
- aucun indice global Psychobusiness n'est validé ;
- la causalité n'est pas démontrée.

### 20.7. CCA : deux ponts statistiques entre blocs

La MFA équilibrée Background–Monthly ne révèle pas de facteur commun dominant : la corrélation pondérée des scores des deux blocs sur le premier axe est de 0,168, et les axes suivants sont principalement dominés par un seul bloc. Cette absence d'axe global fort n'exclut pas des relations ciblées entre certaines combinaisons de variables.

La CCA régularisée identifie deux associations canoniques positives entre le bloc Background et les caractéristiques probabilistes Monthly. Les nouvelles exécutions MasterSpectro ont terminé les vagues 73, 76 et 81 avec 199 réplications bootstrap stratifiées par pays réussies par vague, sans échec. Pour la pondération WGT, les corrélations de test des deux premières composantes sont de 0,292 et 0,234 en vague 73 (IC bootstrap 95 % : [0,208 ; 0,359] et [0,148 ; 0,282]), 0,238 et 0,148 en vague 76 (IC : [0,192 ; 0,275] et [0,098 ; 0,173]), puis 0,264 et 0,177 en vague 81 (IC : [0,210 ; 0,293] et [0,138 ; 0,203]). Les intervalles sont entièrement positifs dans les trois vagues. Les résultats non pondérés confirment les deux premières composantes. La troisième composante est faible et son intervalle pondéré contient zéro dans les trois vagues ; elle n'est pas retenue.

Une sensibilité complémentaire a évalué les six pénalités ridge préspécifiées sur les mêmes partitions externes de la vague 81, sans utiliser les scores de test pour sélectionner la pénalité. Les médianes des corrélations de test des deux premières composantes restent positives sur toute la grille : 0,246–0,260 et 0,174–0,177 en pondéré ; 0,275–0,283 et 0,176–0,186 en non pondéré. Cette stabilité soutient la robustesse des deux premiers ponts aux valeurs de pénalité examinées ; elle ne constitue pas une réplication indépendante. La troisième composante demeure faible. Le détail est donné dans le rapport de sensibilité CCA ridge-grid du 17 décembre 2026.

Le test leave-one-country-out CCA transporte les deux premières directions dans les onze pays sur les trois vagues. En pondération WGT, les corrélations médianes des pays exclus sont 0,228 et 0,184 en vague 73, 0,231 et 0,178 en vague 76, puis 0,2445 et 0,1791 en vague 81. Les deux composantes sont positives dans les onze pays à chaque vague. Après correction de Holm, la première composante est significative dans 11/11 pays sur les trois vagues ; la deuxième l'est dans 10/11 pays en vagues 73 et 76 et 11/11 en vague 81. La troisième composante est faible et beaucoup moins souvent significative.

Les deux ponts retenus provisoirement sont :
1. un profil de réponses aux questions de connaissance objective associé à l'incertitude des anticipations probabilistes ;
2. un profil combinant attitudes sociales, planification et certaines réponses de connaissance associé au contraste entre anticipations de prix/logement et anticipations de revenu.

Ces résultats sont des combinaisons statistiques de variables hétérogènes. Ils ne valident ni une échelle de littératie financière (KR-20 = 0,462), ni des facteurs psychologiques réflexifs, ni une causalité. Le test LOCO CCA utilise les moyennes marginales du pays test pour le centrage ; il transporte des directions d'association intra-pays, mais ne constitue pas une prévision individuelle prospective sans calibration locale.

Les résultats et leurs limites sont documentés dans `docs/INSTITUTIONAL_TRUST_BLOCK_WAVE80_RUN_49727001894.md`, `docs/ORDINAL_CFA_TRUST_INVARIANCE_RUN_49727008359.md`, `docs/FINANCIAL_KNOWLEDGE_RUN_49726995545.md`, `docs/CCA_BOOTSTRAP_LOCO_MASTERSPECTRO_2026-12-16.md`, `docs/psychobusiness_cca_wave81_full_loadings.md` et `docs/CCA_LOCO_WAVE81_RUN_49726853035.md`.

### 20.8. Pont externe avec la Survey of Consumer Expectations de la Federal Reserve Bank of New York

Le run 49724893316 a terminé avec succès un pont empirique partiel entre connaissances financières et incertitude subjective sur l'inflation dans la Survey of Consumer Expectations (SCE) américaine. L'indicateur d'incertitude est l'intervalle interquartile de la distribution d'inflation à un an (Q9_iqr), distinct de l'entropie CES.

Dans l'archive 2020–2024, les corrélations de Spearman pondérées sont négatives : −0,377 pour la numératie, −0,307 pour la littératie financière et −0,406 pour le score exploratoire à sept items. Les intervalles bootstrap à 95 % excluent zéro. Les régressions pondérées ajustées sur la médiane de l'anticipation et les catégories démographiques donnent également des coefficients négatifs. Le fichier récent 2025–2026 reproduit les mêmes signes sur un échantillon plus petit.

Cette convergence fournit une preuve externe partielle d'une relation entre capacités de traitement de l'information financière et dispersion des anticipations. Elle ne constitue pas une réplication exacte de la CES, ni de WPIV H1/H2. La SCE est américaine, Q9_iqr n'est pas l'entropie CES, les questions de connaissance sont posées aux nouveaux répondants, et les erreurs-types HC3/bootstrap ne reproduisent pas entièrement le plan de sondage. Aucun effet causal n'est identifié.

Le rapport complet et les limites figurent dans `docs/NYFED_SCE_EXTERNAL_BRIDGE_RUN_49724893316.md`. Ce résultat renforce la plausibilité d'un sous-mécanisme de Psychobusiness ; il ne valide ni un construit global ni un indice composite.






### Développement pédagogique — comprendre le mécanisme

Les méthodes multivariées permettent d'examiner les relations entre plusieurs blocs de variables. Elles peuvent révéler des structures descriptives reproductibles, mais ces structures ne sont pas automatiquement des facteurs psychologiques universels. Une corrélation canonique ou un axe factoriel résume une relation statistique selon un échantillon et une spécification.

### Exemple concret

Une analyse peut trouver que les personnes qui répondent correctement à certaines questions financières déclarent aussi des anticipations particulières. Cela indique un pont statistique entre blocs. Pour en faire une échelle de « compétence économique », il faudrait une théorie de mesure, des tests de validité, une stabilité et une comparaison entre groupes.

### Ce que cet exemple ne prouve pas

Une structure statistique stable n'est pas nécessairement un construit latent valide.

## Références officielles et méthodologiques

- European Central Bank. (2026). *ECB Consumer Expectations Survey — Microdata guide*, 2026, version 10. https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
- European Central Bank. (2026). *Consumer Expectations Survey: Guide to the computation of aggregate statistics*. https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.en.pdf
- European Central Bank. (2026). *Consumer Expectations Survey in depth*. https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/indepth/html/index.en.html
- European Central Bank. (2021). *ECB Consumer Expectations Survey: An Overview and First Evaluation*. Occasional Paper Series No. 287.
- Georgarakos, D., & Kenny, G. (2022). Household Spending and Fiscal Support During the COVID-19 Pandemic: Insights from a New Consumer Survey. *Journal of Monetary Economics*, 129, 1–14.
- Federal Reserve Bank of New York. *Survey of Consumer Expectations — Data and methodology*. https://www.newyorkfed.org/microeconomics/sce
- Federal Reserve Bank of New York. *Survey of Consumer Expectations: Frequently Asked Questions*. https://www.newyorkfed.org/microeconomics/sce/sce-faq

- European Commission. (2026). *User Guide to the Joint Harmonised EU Programme of Business and Consumer Surveys* (March 2026). https://economy-finance.ec.europa.eu/document/download/426aefda-4888-42e7-ac02-1ac85f979b3d_en?filename=bcs_user_guide_Mar_26.pdf
- European Commission. *Methodological Concepts — Business and Consumer Surveys*. https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/methodology-business-and-consumer-surveys/methodological-concepts_en
- Eurostat. *Business and consumer surveys (ei_bcs) — metadata*. https://ec.europa.eu/eurostat/cache/metadata/en/ei_bcs_esms.htm
- European Commission. (2019). *A revised Consumer Confidence Indicator*. https://economy-finance.ec.europa.eu/system/files/2022-12/new_cci_en.pdf
- European Commission. (2021). *European Economic Forecast — Autumn 2021*, Box 1.2.1: consumer uncertainty indicator. https://economy-finance.ec.europa.eu/system/files/2021-11/ecfin_forecast_autumn_2021_box-1-2-1_en.pdf

## Références officielles et méthodologiques

- European Central Bank. (2026). *ECB Consumer Expectations Survey — Microdata guide*, 2026, version 10. https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/ecb.CES_microdata_guide.en.pdf
- European Central Bank. (2026). *Consumer Expectations Survey: Guide to the computation of aggregate statistics*. https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.en.pdf
- European Central Bank. (2026). *Consumer Expectations Survey in depth*. https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/indepth/html/index.en.html
- European Central Bank. (2021). *ECB Consumer Expectations Survey: An Overview and First Evaluation*. Occasional Paper Series No. 287.
- Georgarakos, D., & Kenny, G. (2022). Household Spending and Fiscal Support During the COVID-19 Pandemic: Insights from a New Consumer Survey. *Journal of Monetary Economics*, 129, 1–14.
- Federal Reserve Bank of New York. *Survey of Consumer Expectations — Data and methodology*. https://www.newyorkfed.org/microeconomics/sce
- Federal Reserve Bank of New York. *Survey of Consumer Expectations: Frequently Asked Questions*. https://www.newyorkfed.org/microeconomics/sce/sce-faq

- European Commission. (2026). *User Guide to the Joint Harmonised EU Programme of Business and Consumer Surveys* (March 2026). https://economy-finance.ec.europa.eu/document/download/426aefda-4888-42e7-ac02-1ac85f979b3d_en?filename=bcs_user_guide_Mar_26.pdf
- European Commission. *Methodological Concepts — Business and Consumer Surveys*. https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/methodology-business-and-consumer-surveys/methodological-concepts_en
- Eurostat. *Business and consumer surveys (ei_bcs) — metadata*. https://ec.europa.eu/eurostat/cache/metadata/en/ei_bcs_esms.htm
- European Commission. (2019). *A revised Consumer Confidence Indicator*. https://economy-finance.ec.europa.eu/system/files/2022-12/new_cci_en.pdf
- European Commission. (2021). *European Economic Forecast — Autumn 2021*, Box 1.2.1: consumer uncertainty indicator. https://economy-finance.ec.europa.eu/system/files/2021-11/ecfin_forecast_autumn_2021_box-1-2-1_en.pdf

### Développement pédagogique — comprendre le mécanisme

Les méthodes multivariées permettent d'examiner les relations entre plusieurs blocs de variables. Elles peuvent révéler des structures descriptives reproductibles, mais ces structures ne sont pas automatiquement des facteurs psychologiques universels. Une corrélation canonique ou un axe factoriel résume une relation statistique selon un échantillon et une spécification.

### Exemple concret

Une analyse peut trouver que les personnes qui répondent correctement à certaines questions financières déclarent aussi des anticipations particulières. Cela indique un pont statistique entre blocs. Pour en faire une échelle de « compétence économique », il faudrait une théorie de mesure, des tests de validité, une stabilité et une comparaison entre groupes.

### Ce que cet exemple ne prouve pas

Une structure statistique stable n'est pas nécessairement un construit latent valide.
