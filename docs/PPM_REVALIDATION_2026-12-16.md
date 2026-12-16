# PPM — journal de continuité MasterSpectro, 16 décembre 2026

## Portée

Travail limité à la branche `research/ppm-survey-weights-prototype` et au programme de mathématiques prédictives PPM. Les analyses confirmatoires WPIV/CES ne sont pas réécrites et la PR #3 n'est pas fusionnée.

## État antérieur confirmé

Le workflow PPM run `49595433908` est terminé avec succès dans MasterSpectro :
- tests de contrats et de validation : succès ;
- smoke tests des scénarios synthétiques : succès ;
- moteur prévisionnel M0–M3 : succès ;
- benchmark Monte Carlo à 100 graines : succès ;
- artifact agrégé `ppm-monte-carlo-results`, ID `16908135001`, SHA-256 `73a1d6b59e440c73ed6489a71824f57edfda18390720e5e1ab8496e8f5e67a82`.

L'artifact contient `monte_carlo_results_v2.json`, avec 100 graines, deux tailles de panel (200 et 350), six DGP, une validation expanding-window à un pas et des gains MAE/RMSE inter-graines. Sous le DGP nul, M3 améliore M0 dans 49 % des graines à n=200 et 50 % à n=350 ; sous mesure bruitée, M3 dégrade M0 dans 57 % et 55 % des graines. Ces fréquences sont descriptives et conditionnelles aux DGP, pas des p-values ni des preuves sur des données réelles.

## V1.1 ajoutée

- Paramètres séparés pour l'intensité de l'effet structurel et le bruit de mesure.
- Grille de sensibilité couvrant six scénarios, deux tailles de panel, quatre intensités d'effet pour les scénarios à signal, quatre niveaux de bruit et 50 graines par cellule.
- Origines temporelles densifiées à un pas de 10 observations.
- Holdout chronologique final de 20 %, non utilisé pour le choix ou le réglage des modèles.
- Comparaison de la persistance naïve, M0, M1, M2 et M3.
- OLS et WLS non régularisés par défaut ; une pénalité ridge doit être spécifiée explicitement.
- Tests dédiés aux paramètres d'effet/bruit, à la séparation chronologique, à la pondération et à l'absence de régularisation implicite.

## CI V1.1

- Run `49744160050` : suite complète de tests réussie ; benchmark de référence à 100 graines réussi ; grille effet/bruit en cours au moment de cette note.
- Run `49744284767` : exécution identique déclenchée par l'archivage de la spécification ; en cours au même stade.
- Contract CI run `49743897390` : terminé avec succès.

Les conclusions définitives de V1.1 seront ajoutées après la fin des exécutions et l'inspection des artifacts agrégés.

## Limites et prochaine étape

Le prototype WLS applique des poids de cas et rapporte la taille effective de Kish. Il ne prend pas encore en charge l'inférence fondée sur un plan complexe (strates, PSU, poids répliqués, correction de population finie et non-réponse). Il ne doit pas produire d'erreurs-types ou d'intervalles de confiance d'enquête réelle.

Après audit des sorties V1.1, la prochaine extension PPM sera une interface explicite pour les poids répliqués et leur facteur de variance, sans inventer de schéma BRR, jackknife ou bootstrap à la place des métadonnées propres à une enquête. La propagation de l'incertitude psychométrique, les intervalles prédictifs, la calibration et la validation sur données réelles restent à développer.

Aucun résultat synthétique ne sera présenté comme validation empirique de Psychobusiness.
