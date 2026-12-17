# Outil d'audit de chaînage EHCVM Togo 2018/19–2021/22

## Objet

`ehcvm_linkage_audit.py` réalise un diagnostic structurel local du chaînage exact candidat entre le fichier de couverture EHCVM 2018/19 et celui de 2021/22. Il a été conçu après la découverte de deux constats documentaires qui doivent être réconciliés : `PanelHH=1` est documenté pour 4 377 lignes, tandis que les champs de rappel de l'ancien ménage n'ont que 1 941 valeurs valides dans les pages de dictionnaire consultées.

L'outil ne décide pas qu'un ménage est longitudinalement identique. Il classe les clés comme correspondance exacte unique, clé ancienne ambiguë ou absence de correspondance. Il compare aussi les comptages du flag panel et des variables de rappel, sans recoder les modalités non confirmées.

## Données attendues

Deux exports CSV locaux des fichiers de couverture :
- EHCVM 2018/19 : au minimum `grappe`, `menage` ;
- EHCVM 2021/22 : `PanelHH`, `s00q07d`, `s00q07e`, `s00q07f1`, `s00q07f2`.

Les noms de colonnes et le mapping doivent être confirmés dans la version des fichiers effectivement téléchargée. Les identifiants sont comparés comme chaînes après retrait des espaces périphériques ; aucune coercition numérique n’est appliquée, afin de préserver les zéros initiaux et les formats distincts.

## Exécution locale

```bash
python -m research_architecture.predictive_mathematics.ehcvm_linkage_audit \
  --wave-2018 /chemin/local/s00_me_tgo2018.csv \
  --wave-2021 /chemin/local/s00_me_tgo2021.csv \
  --output /chemin/local/ehcvm_linkage_audit.json
```

Les chemins sont des exemples ; les fichiers de microdonnées ne doivent jamais être placés dans le dépôt. L'outil n'envoie aucune donnée vers GitHub ou un service externe.

## Sorties

Le JSON ne contient que :
- empreintes SHA-256, noms de fichiers et tailles d'échantillons ;
- fréquences des modalités brutes ;
- nombre de clés anciennes uniques ou dupliquées ;
- nombre de clés rappelées manquantes, exactes uniques, ambiguës ou sans correspondance ;
- collisions de clés et tableau croisé agrégé `PanelHH × s00q07d`.

Aucune ligne individuelle, clé de ménage, coordonnée GPS ou valeur de répondant n'est restituée.

## Limites

- CSV uniquement ; convertir localement les fichiers Stata/SAV avec un outil approuvé.
- Les codes de `s00q07d` sont affichés bruts, sans supposer que 1 signifie oui avant vérification du codebook Togo complet.
- Une correspondance exacte sur grappe et ménage ne prouve pas la continuité de l'unité économique.
- Les ménages scindés/recomposés, changements de répondant, migrations, attrition et éventuels changements de clé exigent un audit qualitatif et méthodologique.
- Aucun poids longitudinal, ajustement d'attrition, variance complexe ou représentativité n'est estimé.
- Les deux vagues saisonnières sont des sous-échantillons, pas un panel intra-annuel.

## Tests

Tests synthétiques couvrant correspondances uniques, clés ambiguës, conservation stricte du format des identifiants, colonnes manquantes et absence de fuite d'identifiants dans le rapport. Ces tests vérifient le logiciel, pas les microdonnées réelles.
