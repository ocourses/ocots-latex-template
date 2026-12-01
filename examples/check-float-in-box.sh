#!/bin/sh
# Verifie les flottants ecrits dans une boite (ocots-latex-template#137).
#
# Une figure ou une table ecrite dans une preuve, une remarque... est mise en
# file et posee juste apres la boite la plus externe. variants/float-in-box.tex
# compile sans erreur (avant le correctif : « Not in outer par mode ») ; ce
# script verifie en plus ce qu'une compilation reussie ne garantit pas :
#   - chaque legende est presente, avec le numero attendu, dans l'ordre
#     d'apparition (Figure 1.1 a 1.6, Table 1.1) ;
#   - aucun renvoi n'est reste « ?? » ;
#   - l'ecart entre une preuve contenant une figure placee ailleurs ([p]) et la
#     boite suivante egale celui de la meme preuve sans figure, a 1pt pres
#     (mesures OCOTS-POS du journal, comme check-spacing.sh).
#
# Usage : check-float-in-box.sh <fichier.pdf> <fichier.log>
# Sortie : 0 si tout est conforme ; 1 sinon.
#
# Necessite pdftotext (poppler-utils). Absent -> averti, non bloquant pour la
# partie PDF ; l'espacement est verifie dans tous les cas.

set -eu

pdf="${1:?usage: check-float-in-box.sh <fichier.pdf> <fichier.log>}"
log="${2:?usage: check-float-in-box.sh <fichier.pdf> <fichier.log>}"
status=0

if command -v pdftotext >/dev/null 2>&1; then
  text=$(pdftotext -enc UTF-8 "$pdf" - 2>/dev/null)
  prev=0
  for caption in "Figure 1.1 – Premier" "Figure 1.2 – Deuxieme" \
                 "Figure 1.3 – Troisieme" "Table 1.1 – Une table" \
                 "Figure 1.4 – Quatrieme" "Figure 1.5 – Cinquieme" \
                 "Figure 1.6 – Sixieme"; do
    line=$(printf '%s\n' "$text" | grep -anF -- "$caption" | head -1 | cut -d: -f1)
    if [ -z "$line" ]; then
      echo "  legende absente : $caption"; status=1
    elif [ "$line" -le "$prev" ]; then
      echo "  legende hors d'ordre : $caption"; status=1
    else
      prev=$line
    fi
  done
  if printf '%s\n' "$text" | grep -aqF '??'; then
    echo "  renvoi non resolu (??)"; status=1
  fi
else
  echo "  (pdftotext absent : legendes et renvois non verifies)" >&2
fi

grep -a '^OCOTS-POS ' "$log" | awk '
  { pos[$2] = $3 }
  function gap(c) {
    if (!((c "-a") in pos) || !((c "-b") in pos)) {
      printf "  cas %s : mesure absente du journal\n", c; bad = 1; return 0 }
    return pos[c "-a"] - pos[c "-b"]
  }
  END {
    g = gap("float"); e = gap("ref2"); d = g - e; if (d < 0) d = -d
    if (d > 65536) {
      printf "  ecart apres la preuve %.1fpt, attendu %.1fpt\n", g/65536, e/65536
      bad = 1
    }
    exit bad
  }' || status=1

exit $status
