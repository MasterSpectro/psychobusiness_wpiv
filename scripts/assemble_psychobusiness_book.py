#!/usr/bin/env python3
"""Deterministically assemble the six Psychobusiness manuscript lots into one Markdown draft."""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
LOTS = [
    "LOT_01_FONDEMENTS.md",
    "LOT_02_MESURE_CONCEPTS.md",
    "LOT_03_METHODES_INFRASTRUCTURE.md",
    "LOT_04_PROGRAMME_EMPIRIQUE_CES.md",
    "LOT_05_VALIDATION_PREDICTION_CAUSALITE.md",
    "LOT_06_APPLICATIONS_AFRIQUE_ETHIQUE.md",
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        default="book/PSYCHOBUSINESS_MANUSCRIPT_DRAFT.md",
        help="Output path relative to the repository root.",
    )
    args = parser.parse_args()

    missing = [name for name in LOTS if not (BOOK / name).is_file()]
    if missing:
        raise FileNotFoundError("Missing manuscript lots: " + ", ".join(missing))

    parts = []
    toc = []
    bibliography_path = BOOK / "BIBLIOGRAPHIE_GENERALE.md"
    if not bibliography_path.is_file():
        raise FileNotFoundError("Missing consolidated bibliography: book/BIBLIOGRAPHIE_GENERALE.md")
    for name in LOTS:
        text = (BOOK / name).read_text(encoding="utf-8").strip()
        # The final assembler replaces per-lot reference lists with one deduplicated bibliography.
        reference_start = text.find("\n## Références")
        if reference_start >= 0:
            text = text[:reference_start].rstrip()
        if not text:
            raise ValueError(f"Manuscript lot is empty: {name}")
        parts.append(text)
        for line in text.splitlines():
            if line.startswith("## Chapitre ") or line.startswith("## Annexe "):
                toc.append(line[3:])

    bibliography = bibliography_path.read_text(encoding="utf-8").strip()
    toc.append("Bibliographie générale")

    front_matter = """# PSYCHOBUSINESS — Science des connaissances, perceptions et anticipations économiques

## Fondements théoriques, méthodes empiriques et programme de validation

**Auteur : Tété Etonam Kondo (T.E. KONDO)**

**Manuscrit de travail — consolidation des six lots**

## Résumé

Psychobusiness est un programme interdisciplinaire de recherche empirique qui étudie comment les perceptions, croyances, connaissances, confiance, incertitude, anticipations et interactions sociales des agents économiques, en relation avec leurs ressources, contraintes et institutions, sont associées à leurs décisions et aux résultats économiques observables. Le noyau empirique initial porte sur les anticipations économiques des ménages mesurées dans des enquêtes répétées, notamment l'ECB Consumer Expectations Survey (CES). Il examine si les distributions d'anticipations, l'incertitude subjective, le désaccord et les informations contextuelles apportent une information descriptive ou prédictive supplémentaire par rapport à des références économiques et démographiques.

Les résultats disponibles sont circonscrits à des protocoles précis : certaines structures et relations entre blocs de réponses CES sont descriptivement reproductibles ; les deux hypothèses confirmatoires françaises WPIV ne sont pas soutenues dans la spécification pondérée gelée ; le modèle WPIV M3 n'a pas démontré de gain prédictif matériel sur M0 dans le test rapporté ; aucun effet causal général n'est établi. Les anticipations déclarées ne sont pas assimilées aux dépenses réalisées. Les dynamiques collectives, historiques et institutionnelles, les réseaux et les horizons de plusieurs décennies ou siècles sont des extensions théoriques à tester séparément, non des capacités prédictives déjà démontrées.

**Mots-clés :** anticipations économiques, croyances, incertitude subjective, enquêtes, psychométrie, analyse multivariée, prévision, validation externe, causalité.

## Positionnement scientifique

Ce manuscrit ne prétend pas qu'une discipline universelle ou une théorie causale appelée Psychobusiness est déjà validée. Il expose un programme de recherche en construction, ses résultats reproductibles, ses limites, ses conditions de réfutation et les expériences nécessaires à une validation indépendante.

---

## Table des matières

""" + "\n".join(f"- {entry}" for entry in toc) + """

---

## Note éditoriale

Ce document consolide les six lots de rédaction. Il demeure un manuscrit de travail soumis à relecture scientifique, vérification bibliographique, contrôle des droits d'utilisation des sources et édition finale. Les résultats sont présentés selon leur niveau de preuve ; les associations ne sont pas assimilées à des effets causaux.

---

"""
    output = (ROOT / args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(front_matter + "\n\n---\n\n".join(parts) + "\n\n---\n\n" + bibliography + "\n", encoding="utf-8")
    print(f"Assembled {len(LOTS)} lots and {len(toc)} headings into {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
