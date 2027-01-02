# Audit d'accès aux données et assainissement du dépôt public

**Date de vérification :** 2 janvier 2027  
**Dépôt audité :** `MasterSpectro/psychobusiness_wpiv` (public)  
**Statut :** audit documentaire et proposition de retrait des fichiers de microdonnées suivies par Git.  
**Important :** la suppression dans cette branche ne purge pas l'historique Git déjà publié. Une revue humaine et une opération distincte de réécriture d'historique peuvent être nécessaires.

## 1. Constat immédiat

L'arbre public de `main` au commit `b9d27a755195b35dc5151df347e5d8958fcad3ea` contenait sept fichiers CSV de microdonnées CES : mensuels 2022, 2023, 2024, 2025 et 2026, trimestriel 2026, ainsi que le fichier background. Les tailles cumulées étaient d'environ 450,5 Mo. Ces fichiers ne sont pas nécessaires pour documenter le schéma ou tester les calculateurs.

Le présent lot propose de retirer ces sept fichiers de l'arbre versionné. Les métadonnées agrégées (dictionnaires, labels et nombres d'observations) ne sont pas assimilées à des microdonnées dans cet audit, mais leur provenance, conditions de réutilisation et empreintes doivent rester documentées.

**Limite de remédiation :** une suppression dans un commit ultérieur ne supprime pas les blobs des commits antérieurs. Tant que l'historique n'est pas réécrit et les caches/forks traités, il faut considérer les anciennes données comme potentiellement accessibles. Ne pas prétendre que le retrait de cette PR purge l'exposition passée.

## 2. Sources officielles et implications

### ECB Consumer Expectations Survey

La page ECB « Data and methodological information », consultée le 2 janvier 2027, indique que les microdonnées CES sont des fichiers individuels anonymisés publiés trimestriellement et accompagnés de métadonnées. Les conditions d'utilisation interdisent leur divulgation ou emploi à des fins commerciales ; l'usage est limité à des fins scientifiques ou à l'appui de mesures/décisions concernant une entité particulière. Elles interdisent aussi toute tentative de désanonymisation, exigent la citation « ECB Consumer Expectations Survey », la mention « This paper uses data from the ECB Consumer Expectations Survey. » et l'envoi d'une copie des recherches à l'ECB.

Conséquences :
- ne pas versionner ni redistribuer les fichiers CES individuels dans ce dépôt public ;
- ne pas intégrer les microdonnées CES ou des sorties qui les divulgueraient dans un produit commercial ;
- utiliser les microdonnées uniquement dans un environnement de recherche approprié, après acceptation et vérification des conditions de la version ;
- conserver hors Git les fichiers téléchargés, leurs copies de travail et les journaux contenant des identifiants ;
- ne publier que des résultats agrégés contrôlés contre les risques de divulgation, et uniquement si les conditions applicables le permettent ;
- maintenir la séparation entre le démonstrateur logiciel synthétique et toute analyse empirique CES.

Références :
- https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html
- https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/ecb.cesfaq.et.html

### World Bank Microdata Library / EHCVM

La bibliothèque distingue l'accès direct, les fichiers Public Use, les fichiers sous licence et les données en enclave. Les conditions générales des microdonnées imposent notamment un usage de recherche statistique/scientifique, la non-redistribution sans accord écrit, l'absence de tentative d'identification et de rapprochement visant à identifier des personnes ou organisations, ainsi que la citation propre au jeu. Les jeux provenant de partenaires externes restent soumis aux conditions du fournisseur d'origine.

Conséquences :
- ne pas télécharger automatiquement un fichier sur la seule base de sa présence dans un catalogue ;
- vérifier pour chaque étude l'autorité d'accès, le type de licence, les conditions de redistribution, l'usage commercial et les exigences d'organisation/chercheur ;
- ne pas placer les microdonnées EHCVM dans Git, même si des métadonnées et questionnaires sont accessibles publiquement ;
- conserver la version, l'identifiant de référence, la date de téléchargement et la citation dans un manifeste non sensible.

Références :
- https://microdata.worldbank.org/terms-of-use
- https://datacatalog.worldbank.org/public-licenses

### Global Findex

La page officielle de téléchargement présente la base 2025, les données pays agrégées et les fichiers individuels accessibles via la Microdata Library. Les métadonnées du Togo indiquent une collecte du 1er mai au 31 décembre 2024, avec une version de métadonnées 02 datée du 15 décembre 2025. L'existence d'un fichier téléchargeable ne suffit pas à conclure que le microjeu peut être redistribué ou exploité commercialement. Les conditions propres à la fiche microdata doivent être suivies.

Conséquences :
- privilégier les séries pays agrégées publiées sous une licence explicitement indiquée, avec attribution et version ;
- traiter le microjeu individuel séparément, selon sa politique d'accès et ses conditions ;
- ne pas assimiler les années 2011/2014/2017/2021/2024 à une série temporelle mensuelle ou à un panel individuel ;
- documenter les estimands, la périodicité et la comparabilité.

Références :
- https://www.worldbank.org/en/publication/globalfindex/download-data
- https://microdata.worldbank.org/catalog/7986
- https://datacatalog.worldbank.org/public-licenses

### Eurostat / Business and Consumer Surveys

Aucune décision générale de licence n'est prise dans ce document. Les agrégats publiés, les fichiers de microdonnées et les bases de fournisseurs tiers peuvent relever de conditions différentes. Chaque produit, version et endpoint doit être vérifié avant téléchargement, stockage, redistribution ou usage commercial. L'accès à un tableau public ne vaut pas licence générale sur les microdonnées sous-jacentes.

## 3. Registre d'admissibilité provisoire

| Source / produit | Usage de recherche | Usage commercial | Redistribution / stockage Git | Décision actuelle |
|---|---|---|---|---|
| ECB CES microdata | Oui, sous conditions ECB | Interdit par les conditions affichées | Pas de redistribution ; microdonnées hors Git | Recherche contrôlée uniquement |
| ECB CES agrégats publiés | Selon conditions du produit | À vérifier pour chaque produit | Ne pas supposer une licence universelle | Audit produit/version requis |
| EHCVM microdata | Selon accès et licence de l'étude | Selon licence, souvent restreint | Ne pas versionner les microdonnées | Environnement contrôlé après autorisation |
| Global Findex pays agrégé | Selon licence de chaque fichier ; attribution requise | Possible si licence CC-BY ou autre licence le permet | Seulement si redistribution autorisée | Préférer l'agrégé officiel versionné par source |
| Global Findex microdata | Selon politique de la fiche | Ne pas présumer | Hors Git | Accès individuel et conditions à confirmer |
| Eurostat / BCS agrégats | À vérifier selon produit | À vérifier selon licence | Uniquement fichiers explicitement réutilisables | Admissibilité par produit/version |
| Afrobarometer R10 Togo | Selon conditions d'accès et d'usage | Ne pas présumer | Microdonnées hors Git | Exploratoire ; pas d'inférence design-based sans PSU/strates/poids/variance officiels |

## 4. Procédure obligatoire par version

Avant tout téléchargement ou calcul réel, créer un manifeste de provenance contenant uniquement des métadonnées non sensibles :
1. source, propriétaire, identifiant du jeu, URL officielle et citation ;
2. version, date de publication, date d'accès et empreinte SHA-256 calculée localement ;
3. type d'accès, licence/conditions exactes, droits de recherche et droits commerciaux ;
4. unité, période, géographie, fréquence, variables et plan d'échantillonnage ;
5. poids, PSU, strates, replicate weights et informations de variance effectivement documentés ;
6. emplacement contrôlé hors dépôt, contrôle d'accès et politique de suppression ;
7. transformations, versions logicielles, sorties agrégées et règles de divulgation.

Aucune microdonnée, ligne individuelle, identifiant, jeton, mot de passe ou secret ne doit être inscrit dans ce manifeste. Ne pas stocker les empreintes des individus ; l'empreinte porte sur le fichier source autorisé, dans le manifeste local ou un registre de provenance non public si nécessaire.

## 5. Contrôle du dépôt public

Le script `scripts/check_public_repository_data_policy.py` échoue si des fichiers CES individuels interdits sont suivis par Git. Il s'agit d'un contrôle de prévention minimal : il ne détecte pas toutes les formes de données personnelles, ne remplace pas une revue humaine et ne purge pas l'historique Git.

Les fichiers supprimés de cette branche sont :
- `data/raw/ecb.CES_data_2022_monthly.en.csv`
- `data/raw/ecb.CES_data_2023_monthly.en.csv`
- `data/raw/ecb.CES_data_2024_monthly.en.csv`
- `data/raw/ecb.CES_data_2025_monthly.en.csv`
- `data/raw/ecb.CES_data_2026_monthly.en.csv`
- `data/raw/ecb.CES_data_2026_quarterly.en.csv`
- `data/raw/ecb.CES_data_background.en.csv`

## 6. Limites et décisions humaines

Cette branche n'effectue pas de réécriture destructive de l'historique, de suppression de caches/forks, ni de changement de licence. Elle n'affirme pas que les fichiers précédemment publiés ont été rendus inaccessibles. La revue humaine doit décider d'une purge coordonnée de l'historique Git, puis vérifier l'état public après intervention.

Aucune microdonnée n'est téléchargée dans le cadre de ce lot. Les recherches web servent uniquement à documenter les conditions et la provenance des sources.
