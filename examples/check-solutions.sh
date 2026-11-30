#!/bin/sh
# Verifie les corriges reportes en fin de document (solutions=end).
#
# Les questions d'un corrige repartent de 1 (ocots-latex-template#123) : la
# boite qui rejoue un corrige ne remettait pas le compteur a zero, et la
# numerotation continuait d'un corrige au suivant. Defaut silencieux : le
# document compile sans avertissement.
#
# Convention, posee par variants/solutions-end.tex : chaque question de
# corrige contient « SOLCHECK <exercice> <question> ».
#
# Usage : check-solutions.sh <fichier.pdf>
# Sortie : 0 si tout est conforme ; 1 sinon.
#
# Necessite pdftotext (poppler-utils). Absent -> averti, non bloquant.

set -eu

pdf="${1:?usage: check-solutions.sh <fichier.pdf>}"

if ! command -v pdftotext >/dev/null 2>&1; then
  echo "  (pdftotext absent : verification des corriges ignoree)" >&2
  exit 0
fi

text=$(pdftotext -enc UTF-8 "$pdf" - 2>/dev/null)
status=0

expect() {
  if printf '%s\n' "$text" | grep -aqF -- "$1"; then :; else
    echo "attendu, absent : $1"; status=1
  fi
}

expect "1. SOLCHECK un un"
expect "2. SOLCHECK un deux"
expect "1. SOLCHECK deux un"
expect "2. SOLCHECK deux deux"
expect "3. SOLCHECK deux trois"

# note= : « Exercice 1.2 (NOTECHECK) (solution p. N) » puis, dans le corrige,
# « Corrige de l'exercice 1.2 (NOTECHECK) p. N » : deux occurrences. Le texte
# est lu sans les sauts de ligne, que pdftotext insere au gre de la coupure.
flat=$(printf '%s\n' "$text" | tr '\n' ' ')
n=$(printf '%s' "$flat" | grep -ao '(NOTECHECK)' | wc -l | tr -d ' ')
if [ "$n" -ne 2 ]; then
  echo "note= : (NOTECHECK) attendu 2 fois (enonce et corrige), trouve $n"; status=1
fi

exit $status
