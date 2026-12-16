#!/usr/bin/env python3
"""Structural and editorial guardrails for the Psychobusiness manuscript."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
MANUSCRIPT = BOOK / "PSYCHOBUSINESS_MANUSCRIPT_DRAFT.md"
EXPECTED_LOTS = [
    "LOT_01_FONDEMENTS.md",
    "LOT_02_MESURE_CONCEPTS.md",
    "LOT_03_METHODES_INFRASTRUCTURE.md",
    "LOT_04_PROGRAMME_EMPIRIQUE_CES.md",
    "LOT_05_VALIDATION_PREDICTION_CAUSALITE.md",
    "LOT_06_APPLICATIONS_AFRIQUE_ETHIQUE.md",
]


def main() -> None:
    missing = [name for name in EXPECTED_LOTS if not (BOOK / name).is_file()]
    if missing:
        raise SystemExit("Missing lots: " + ", ".join(missing))
    if not (BOOK / "BIBLIOGRAPHIE_GENERALE.md").is_file():
        raise SystemExit("Missing general bibliography")
    if not MANUSCRIPT.is_file():
        raise SystemExit("Consolidated manuscript was not assembled")

    text = MANUSCRIPT.read_text(encoding="utf-8")
    headings = re.findall(r"^## Chapitre (\d+)\s+—\s+(.+)$", text, flags=re.M)
    chapter_numbers = [int(number) for number, _ in headings]
    expected_numbers = list(range(1, 31))
    if chapter_numbers != expected_numbers:
        raise SystemExit(f"Expected chapters 1–30 in order; found {chapter_numbers}")

    appendices = re.findall(r"^## Annexe ([A-Z])\s+—\s+(.+)$", text, flags=re.M)
    if [letter for letter, _ in appendices] != ["A", "B"]:
        raise SystemExit(f"Expected appendices A and B; found {appendices}")

    parts = re.findall(r"^# Partie [IVXLC]+\s+—\s+(.+)$", text, flags=re.M)
    if len(parts) != 6:
        raise SystemExit(f"Expected six parts; found {len(parts)}")

    words = len(text.split())
    if not 15000 <= words <= 50000:
        raise SystemExit(f"Unexpected manuscript length: {words} words")

    forbidden_placeholders = [
        r"\bTODO\b", r"\bTBD\b", r"\bFIXME\b",
        r"à rédiger", r"à compléter", r"\[à vérifier\]",
    ]
    found = [pattern for pattern in forbidden_placeholders if re.search(pattern, text, flags=re.I)]
    if found:
        raise SystemExit("Editorial placeholders remain: " + ", ".join(found))

    if "## Bibliographie générale" not in text:
        raise SystemExit("General bibliography missing from assembled manuscript")
    if "Spectro-Etonam01/psychobusiness_wpiv" in text:
        raise SystemExit("Old repository owner reference remains in manuscript")
    if "sandbox:/mnt/data/" in text:
        raise SystemExit("Sandbox link found in manuscript")

    report = {
        "status": "passed",
        "parts": len(parts),
        "chapters": len(headings),
        "appendices": len(appendices),
        "words": words,
        "bibliography": True,
        "editorial_placeholders": 0,
        "old_repository_links": 0,
        "note": "Structural checks do not certify scientific validity, factual accuracy, or publication rights.",
    }
    output = BOOK / "BOOK_AUDIT_REPORT.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
