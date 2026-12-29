#!/usr/bin/env bash
set -euo pipefail

SOURCE="book/PSYCHOBUSINESS_MANUSCRIPT_COMPLETE_2026-12-22.md"
OUT="dist/psychobusiness"
mkdir -p "$OUT"

test -s "$SOURCE"
python - "$SOURCE" <<'PY'
import pathlib, re, sys
p = pathlib.Path(sys.argv[1])
s = p.read_text(encoding="utf-8")
chapters = re.findall(r"^## Chapitre\s+\d+\s+—", s, flags=re.M)
annexes = re.findall(r"^## Annexe\s+[A-Z]\s+—", s, flags=re.M)
assert len(chapters) == 30, f"Expected 30 chapters, found {len(chapters)}"
assert len(annexes) == 2, f"Expected 2 annexes, found {len(annexes)}"
assert re.search(r"^## Bibliographie générale\s*$", s, flags=re.M), "Bibliography heading missing"
assert not re.search(r"\b(TODO|TBD|PLACEHOLDER|À COMPLÉTER|INSÉRER ICI)\b", s, flags=re.I), "Placeholder marker found"
assert s.startswith("# PSYCHOBUSINESS"), "Unexpected manuscript title"
print(f"Structural validation passed: {len(chapters)} chapters, {len(annexes)} appendices, {len(s.split())} words.")
PY

cp "$SOURCE" "$OUT/PSYCHOBUSINESS_manuscript_source.md"

pandoc "$SOURCE" \
  --from=markdown+tex_math_dollars+tex_math_single_backslash+pipe_tables+strikeout \
  --to=docx \
  --standalone \
  --toc --toc-depth=2 \
  --metadata title="PSYCHOBUSINESS" \
  --metadata subtitle="Comprendre les mécanismes psychologiques et sociaux des comportements économiques" \
  --metadata author="Tété Etonam Kondo (T.E. KONDO)" \
  --metadata lang="fr-FR" \
  --output="$OUT/PSYCHOBUSINESS_Manuscrit_complet.docx"

libreoffice --headless --convert-to pdf --outdir "$OUT" "$OUT/PSYCHOBUSINESS_Manuscrit_complet.docx" >/tmp/lo.txt 2>&1
test -s "$OUT/PSYCHOBUSINESS_Manuscrit_complet.pdf"

python - "$SOURCE" "$OUT/COMPILATION_REPORT.txt" <<'PY'
import hashlib, pathlib, sys
src = pathlib.Path(sys.argv[1])
data = src.read_bytes()
words = len(data.decode("utf-8").split())
report = [
    "PSYCHOBUSINESS — rapport de compilation",
    "Source : " + str(src),
    "SHA-256 : " + hashlib.sha256(data).hexdigest(),
    f"Mots (comptage espaces) : {words}",
    "Structure : 30 chapitres ; 2 annexes ; bibliographie présente.",
    "Statut : compilation éditoriale automatisée ; aucune validation scientifique ou juridique supplémentaire.",
    "Fichiers : DOCX éditable, PDF de lecture, source Markdown.",
]
pathlib.Path(sys.argv[2]).write_text("\n".join(report) + "\n", encoding="utf-8")
PY
