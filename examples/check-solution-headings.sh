#!/bin/sh
# Verifie les intertitres des corriges reportes
# (\ocotscollectsolutions[headings=chapter], solutions=end).
#
# Quand tous les corriges sont imprimes ensemble, chaque chapitre qui a un
# exercice corrige recoit un intertitre « Chapitre n  Titre » (« Annexe A »
# pour une annexe), place avant son premier corrige ; un chapitre sans
# exercice corrige n'en a pas, et le titre court est utilise s'il existe.
# Defauts silencieux : le document compile sans avertissement.
#
# Convention, posee par variants/solutions-headings.tex : chaque corrige
# contient « HEADCHECK corrige <rang> ».
#
# Usage : check-solution-headings.sh <fichier.pdf>
# Sortie : 0 si tout est conforme ; 1 sinon.
#
# Necessite pdftotext (poppler-utils). Absent -> averti, non bloquant.

set -eu

pdf="${1:?usage: check-solution-headings.sh <fichier.pdf>}"

if ! command -v pdftotext >/dev/null 2>&1; then
  echo "  (pdftotext absent : verification des intertitres de corriges ignoree)" >&2
  exit 0
fi

# Texte de la partie « Corrigés des exercices » seulement (apres la table des
# matieres et les enonces), une ligne par ligne du PDF.
text=$(pdftotext -enc UTF-8 "$pdf" - 2>/dev/null | tr -d '\f' \
       | sed -n '/^Corrig.*s des exercices/,$p' | tail -n +2)
status=0

# Ordre attendu : intertitres (numero seul sur sa ligne dans pdftotext) et
# corriges.
expected="Chapitre 1
HEADCHECK corrige un
HEADCHECK corrige deux
Chapitre 3
HEADCHECK corrige trois
Annexe A
HEADCHECK corrige quatre"

got=$(printf '%s\n' "$text" \
      | grep -aE '^(Chapitre|Annexe) [0-9A-Z]+$|HEADCHECK' \
      | sed 's/.*\(HEADCHECK corrige [a-z]*\).*/\1/')

if [ "$got" != "$expected" ]; then
  echo "intertitres ou ordre inattendus"
  echo "  attendu :"; printf '%s\n' "$expected" | sed 's/^/    /'
  echo "  obtenu :";  printf '%s\n' "$got" | sed 's/^/    /'
  status=1
fi

for titre in "Premier chapitre" "Titre court" "Une annexe"; do
  printf '%s\n' "$text" | grep -aqF "$titre" || {
    echo "attendu, absent : titre $titre"; status=1; }
done

if printf '%s\n' "$text" | grep -aqF "Un titre long"; then
  echo "present, inattendu : titre long au lieu du titre court"; status=1
fi

if printf '%s\n' "$text" | grep -aq "Chapitre 2"; then
  echo "present, inattendu : intertitre du chapitre sans exercice"; status=1
fi

exit $status
