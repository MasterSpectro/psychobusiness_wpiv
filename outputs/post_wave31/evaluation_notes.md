# Évaluation hors période — statut

La cible jointe est le taux annuel HICP France à t+12, obtenu depuis l’API officielle ECB/Data Portal. La série récupérée s’arrête à décembre 2025 ; 30 vagues C1152 (vagues 31 à 60) disposent donc d’une issue t+12 observable. Les vagues plus récentes restent dans le fichier de mesures mais sont exclues de l’évaluation jusqu’à publication de leur issue.

Le fichier `evaluation_panel_hicp_tplus12.csv` est un panneau d’évaluation, pas un résultat causal. Il doit encore être utilisé pour estimer M0–M3 avec une coupure temporelle pré-spécifiée, erreurs robustes et comparaison hors période. Avec seulement 30 observations agrégées par vague, toute conclusion doit rester prudente et ne peut pas être interprétée comme une validation définitive de H_P2.
