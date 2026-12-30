#!/bin/sh
set -eu

SOURCE="book/PSYCHOBUSINESS_MANUSCRIPT_COMPLETE_2026-12-22.md"
OUT="dist/psychobusiness"
mkdir -p "$OUT"

test -s "$SOURCE" || { echo "Manuscript source is missing or empty: $SOURCE" >&2; exit 1; }
command -v pandoc >/dev/null 2>&1 || { echo "pandoc is required" >&2; exit 1; }
command -v xelatex >/dev/null 2>&1 || { echo "xelatex is required for PDF output" >&2; exit 1; }

chapters=$(grep -cE '^## Chapitre [0-9]+ —' "$SOURCE" || true)
annexes=$(grep -cE '^## Annexe [A-Z] —' "$SOURCE" || true)
[ "$chapters" -eq 30 ] || { echo "Expected 30 chapters, found $chapters" >&2; exit 1; }
[ "$annexes" -eq 2 ] || { echo "Expected 2 appendices, found $annexes" >&2; exit 1; }
grep -Eq '^#{1,2} Bibliographie générale([[:space:]]|$)' "$SOURCE" || {
  echo "Bibliography heading missing" >&2
  exit 1
}
if grep -Ein '\\b(TODO|TBD|PLACEHOLDER|À COMPLÉTER|INSÉRER ICI)\\b' "$SOURCE"; then
  echo "Placeholder marker found" >&2
  exit 1
fi
grep -q '^# PSYCHOBUSINESS$' "$SOURCE" || {
  echo "Unexpected manuscript title" >&2
  exit 1
}

words=$(wc -w < "$SOURCE" | tr -d ' ')
echo "Structural validation passed: $chapters chapters, $annexes appendices, $words words."

cp "$SOURCE" "$OUT/PSYCHOBUSINESS_manuscript_source.md"

pandoc "$SOURCE" \
  --from=markdown+tex_math_dollars+tex_math_single_backslash+pipe_tables+strikeout \
  --to=docx --standalone --toc --toc-depth=2 \
  --metadata title="PSYCHOBUSINESS" \
  --metadata subtitle="Comprendre les mécanismes psychologiques et sociaux des comportements économiques" \
  --metadata author="Tété Etonam Kondo (T.E. KONDO)" \
  --metadata lang="fr-FR" \
  --output="$OUT/PSYCHOBUSINESS_Manuscrit_complet.docx"

pandoc "$SOURCE" \
  --from=markdown+tex_math_dollars+tex_math_single_backslash+pipe_tables+strikeout \
  --to=pdf --pdf-engine=xelatex --standalone --toc --toc-depth=2 \
  --metadata title="PSYCHOBUSINESS" \
  --metadata subtitle="Comprendre les mécanismes psychologiques et sociaux des comportements économiques" \
  --metadata author="Tété Etonam Kondo (T.E. KONDO)" \
  --metadata lang="fr-FR" \
  --output="$OUT/PSYCHOBUSINESS_Manuscrit_complet.pdf"

test -s "$OUT/PSYCHOBUSINESS_Manuscrit_complet.docx" || {
  echo "DOCX output missing or empty" >&2
  exit 1
}
test -s "$OUT/PSYCHOBUSINESS_Manuscrit_complet.pdf" || {
  echo "PDF output missing or empty" >&2
  exit 1
}

sha=$(sha256sum "$SOURCE" | cut -d ' ' -f 1)
{
  echo "PSYCHOBUSINESS — rapport de compilation"
  echo "Source : $SOURCE"
  echo "SHA-256 : $sha"
  echo "Mots (wc -w) : $words"
  echo "Structure : 30 chapitres ; 2 annexes ; bibliographie présente."
  echo "Statut : compilation éditoriale automatisée ; aucune validation scientifique ou juridique supplémentaire."
  echo "Fichiers : DOCX éditable, PDF de lecture, source Markdown."
} > "$OUT/COMPILATION_REPORT.txt"
