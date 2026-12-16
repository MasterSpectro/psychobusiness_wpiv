# CES — audit psychométrique exploratoire des quatre items de connaissance financière

**Run :** [49726995545](https://github.com/MasterSpectro/psychobusiness_wpiv/actions/runs/49726995545)  
**Dépôt :** `MasterSpectro/psychobusiness_wpiv`  
**Statut :** success  
**Artefact :** `psychobusiness-financial-knowledge-diagnostics`, ID 16965748522.

## 1. Échantillon et codage

Le fichier Background fournit 169 785 lignes en entrée. Après contrôle des quatre items, 168 185 répondants sont conservés (99,06 %). Les quatre questions binaires sont notées selon le corrigé documenté :
- B5020 : réponse correcte 1 ;
- B5030 : réponse correcte 3 ;
- B5040 : réponse correcte 2 ;
- B5050 : réponse correcte 2.

Les réponses « ne sait pas » sont conservées comme catégorie distincte dans les descriptifs. Pour le nombre de bonnes réponses sur 0–4, elles contribuent à zéro ; l'exactitude parmi les réponses tentées est rapportée séparément.

## 2. Taux de bonnes réponses

| Item | Taux de réponses correctes |
|---|---:|
| B5020 | 79,38 % |
| B5030 | 73,57 % |
| B5040 | 63,18 % |
| B5050 | 34,51 % |

L'item B5050 est nettement plus difficile et son item-rest correlation est la plus faible (0,170). Les corrélations phi entre items varient approximativement de 0,109 à 0,278.

## 3. Fiabilité et validité convergente

- KR-20 : 0,462.
- Corrélations item-rest : 0,277 ; 0,333 ; 0,288 ; 0,170.
- Corrélation de Spearman entre autoévaluation et nombre de bonnes réponses : ρ = 0,204 (N = 168 185).

La relation entre connaissance subjective et objective est positive mais modeste. Le KR-20 ne soutient pas l'usage des quatre items comme échelle unidimensionnelle fiable dans cette application.

## 4. Différences entre groupes

Le nombre moyen de réponses correctes augmente selon l'autoévaluation :
- « pas connaisseur » : 1,84/4 ;
- « plus ou moins connaisseur » : 2,42/4 ;
- « connaisseur » : 2,70/4 ;
- « très connaisseur » : 2,78/4.

Cette progression est compatible avec une validité convergente partielle, mais la corrélation globale reste faible et la différence entre les deux catégories supérieures est limitée.

## 5. Limites

1. Analyse non pondérée : le fichier Background publié ne fournit pas de poids d'échantillonnage.
2. KR-20 et score 0–4 sont des diagnostics, pas une échelle validée.
3. La structure factorielle, l'invariance entre pays et les propriétés ordinales n'ont pas été établies.
4. Les « ne sait pas » sont rapportés séparément ; leur traitement dans le score doit être justifié selon l'usage.
5. Le score ne doit pas être utilisé comme profil individuel de compétence financière ou comme critère d'accès à un service.

## 6. Décision

Les quatre items ne doivent pas être agrégés en une échelle globale de littératie financière validée. Ils peuvent être utilisés comme indicateurs observés séparés ou comme score exploratoire, avec une mention explicite de la faible cohérence interne (KR-20 = 0,462). Le programme doit tester d'autres items et une structure de mesure plus riche avant de construire un facteur latent.
