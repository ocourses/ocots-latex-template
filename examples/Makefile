# Compilation des exemples du template — harnais de non-régression.
#
#   make                     compile tout : 16 supports, 68+21 variantes, verification
#   make themes              les 16 supports (4 themes x 4 supports)
#   make themes/legacy/poly  un seul document
#   make theme-variants      les 68 variantes de facette (matrice complete, par theme)
#   make variants            les 21 variantes independantes du theme (lang=, solutions=, compat...)
#   make check               revérifie les journaux sans recompiler
#   make clean               efface les auxiliaires (garde les PDF)
#   make mrproper             efface tout, PDF compris
#
# `make` est VERT si aucune erreur n'est rencontrée. La liste KNOWN sert à
# tolérer un défaut connu et documenté le temps qu'il soit corrigé ; elle est
# vide depuis que l'étape 2 a remplacé le chargement de paquets de la v0.
#
# grep -a, pas grep : sous locale C (LANG vide), grep decide qu'un .log
# contenant de l'UTF-8 (accents francais dans le texte source cite par les
# messages d'erreur) est binaire et ne renvoie RIEN — ni erreur, ni "0",
# juste silence. Le harnais annoncerait alors VERT sur un document qui ne
# compile pas. Piege decouvert en verifiant poly/ a la main, cf. 04-journal.md.
#
# `check` relit aussi variants/paper-cleveref{,-fr}.pdf avec check-crefnames.sh :
# les cinq familles de boites partagent un compteur, et cleveref en deduit le
# type d'une etiquette — une definition se citait « Theorem 2.7 ». Le defaut est
# silencieux, donc invisible pour une relecture de journaux.
#
# `check` relit aussi variants/build/spacing.log avec check-spacing.sh : un
# \footnotetext pose entre deux boites ne doit pas doubler l'espace qui les
# separe (ocots-latex-template#51). Defaut silencieux lui aussi : l'ecart est
# mesure par \pdfsavepos et compare a celui de deux boites consecutives.
#
# `check` relit aussi themes/ocots/poly.pdf avec check-qed.sh : aucun symbole
# de fin (■, □) rejete seul sur sa ligne -- ce que \qedhere evite a la fin
# d'une liste ou d'une equation (ocots-latex-template#48). variants/qed-lone.pdf
# est le temoin negatif : check-qed.sh DOIT l'y signaler, sinon le detecteur
# est casse et le test positif ne prouve plus rien.
#
# `check` relit aussi variants/slides-qed-overlay.pdf avec check-qed-overlays.sh :
# le symbole de fin d'une boite decoupee en overlays n'apparait que sur la derniere
# diapositive (une page = un overlay). Defaut silencieux, invisible de check-qed.sh.
#
# `check` relit aussi variants/slides-appendix.pdf avec check-appendix.sh : les
# diapositives d'une annexe (\slideappendix) numerotent en lettre la section, les
# boites et les renvois (B.1, B.1.1), et le bandeau porte « Annexe B ». Defaut
# silencieux lui aussi.
#
# `check` relit aussi variants/td-numbering.pdf avec check-td-numbering.sh : dans
# un TD sans section, les boites ne portent pas de numero de section
# (« Remarque 1 », pas « Remarque 0.1 »), et une question ou une sous-question
# se cite par \ref avec le numero affiche (2.2, 2.2.2) -- ocots-latex-template#67.
# Defauts silencieux eux aussi.
#
# `check` relit aussi variants/answerspace-{none,inline}.pdf avec
# check-answerspace.sh : une question laisse la place de reponse demandee dans
# le sujet (solutions=none) et aucune dans le corrige -- ocots-latex-template#85.
# Defaut silencieux lui aussi.
#
# `check` relit aussi variants/solutions-end.pdf avec check-solutions.sh : les
# questions d'un corrige reporte (solutions=end) repartent de 1 --
# ocots-latex-template#123. Defaut silencieux lui aussi.
#
# `check` relit aussi variants/solutions-headings.pdf avec
# check-solution-headings.sh : avec \ocotscollectsolutions[headings=chapter],
# chaque chapitre qui a un exercice corrige a son intertitre, avant son premier
# corrige, et un chapitre sans exercice n'en a pas. Defaut silencieux lui aussi.
#
# `check` relit aussi variants/float-in-box.{pdf,log} avec check-float-in-box.sh :
# une figure ou une table ecrite dans une boite est posee apres la boite la plus
# externe, avec le bon numero, dans l'ordre, sans renvoi « ?? » ni changement de
# l'espacement entre boites -- ocots-latex-template#137.
#
# `check` refuse aussi un label multiplement defini dans variants/compat : une
# boite de l'ancienne syntaxe a clef vide (`\begin{mydefinition}{Titre}{}',
# `myexercisecb<>') ne pose pas d'etiquette -- elle posait le prefixe seul,
# `def:' ou `ex:', une fois par boite. Avertissement seulement pour LaTeX ;
# erreur pour la CI des cours (ocourses/agents, latex-pr.yml).
#
# `check` relit aussi themes/ocots/poly.pdf avec check-numbering.sh : un
# numero ne designe qu'un seul objet au sein de sa famille (resultats, qui
# partagent un compteur ; exemples ; remarques), une propriete que « pas
# d'erreur LaTeX » ne peut pas verifier —
# elle echoue en silence. Necessite pdftotext ; sans lui cette verification
# est ignoree, pas bloquante. Fait une seule fois (pas pour les 4 themes) :
# c'est une invariante du noyau/compteurs, independante du theme — un theme
# ne repeint que des couleurs et des formes de boite, jamais les compteurs.
# L'etendre a $(THEMES) est un changement d'une ligne (boucle sur $(THEMES)
# dans la cible check) si on veut plus de redondance.

THEMES   := ocots legacy charter slate
SUPPORTS := poly slides td exam

# Variantes de facette, par theme : la matrice complete — une variante par
# valeur de chaque facette, y compris la valeur propre du theme (reference
# explicite, la note du PDF le precise). fonts (setfont=/calfont=) reste une
# variante a part. Voir doc/themes.md.
THEME_VARIANTS := $(foreach t,$(THEMES), \
                   $t/fonts \
                   $(foreach v,plain bracket framed sidebar shaded,$t/boxform-$v) \
                   $(foreach v,plain rules bignum,$t/titles-$v) \
                   $(foreach v,highlight flat rule none,$t/mathbox-$v) \
                   $(foreach v,card framed lines shade,$t/listing-$v))

# Variantes independantes du theme : meme corps, options lang=/solutions=/
# compat/hooks differentes. Toutes utilisent le theme par defaut (`ocots`).
VARIANTS := fr-none fr-inline en-end compat header-article slides-hook slides-appendix \
            math-modules draft binding institution-inp institution-insa \
            paper-preprint paper-draft paper-fr paper-index \
            paper-cleveref paper-cleveref-fr spacing qed-lone slides-qed-overlay slides-enumerate td-numbering \
            answerspace-none answerspace-inline solutions-end solutions-headings \
            float-in-box

# Le template est trouvé par TEXINPUTS : les documents n'ont plus de chemin
# relatif à tenir à jour, contrairement au \relativePath de la v0 (défaut D12).
TEMPLATE := $(abspath ..)
export TEXINPUTS := $(TEMPLATE)/tex//:$(TEMPLATE)/assets//:$(TEXINPUTS)

LATEXMK := latexmk -pdf -f -interaction=nonstopmode -file-line-error \
           -emulate-aux-dir -auxdir=build \
           -e '$$makeindex = q(makeindex %O -o %D %S);'

# Défauts tolérés, un motif grep -E par ligne. Vide = aucune tolérance.
# (Le \nplus de newtxmath/stmaryrd sous le thème charter, toléré jusqu'à la
# v1.17.1, est corrigé : ocots-latex-template#120.)
KNOWN :=

# Ce qui compte comme une erreur dans un .log. Avec -file-line-error, une erreur
# est « <fichier>:<ligne>: <message> » — le fichier peut être ./x, ../../content/x,
# un chemin absolu ou nu. L'ancien motif « ^\./ » ratait les erreurs venues
# d'un \input de ../../content/ (piège découvert en portant les tableaux).
ERRPAT := ^[^ ]*:[0-9]+: |^! |^Emergency|^Fatal|Undefined control sequence

THEME_SUPPORT_TARGETS := $(foreach t,$(THEMES),$(foreach s,$(SUPPORTS),themes/$t/$s))

.PHONY: all themes theme-variants variants check clean mrproper $(THEME_SUPPORT_TARGETS)

all: themes theme-variants variants check

# --- Quatre supports x quatre themes -------------------------------------
themes: $(THEME_SUPPORT_TARGETS)

# Cible ergonomique : make themes/legacy/poly
$(THEME_SUPPORT_TARGETS):
	@t=$(word 2,$(subst /, ,$@)); s=$(word 3,$(subst /, ,$@)); \
	echo "==> themes/$$t/$$s"; \
	(cd themes/$$t && $(LATEXMK) $$s.tex >/dev/null 2>&1 || true); \
	(cd themes/$$t && $(LATEXMK) $$s.tex >/dev/null 2>&1 || true); \
	test -f themes/$$t/$$s.pdf || { echo "ÉCHEC : themes/$$t/$$s.pdf non produit"; exit 1; }

# --- Variantes par theme (fonts / boxform-* / titles-*) -------------------
theme-variants:
	@for tv in $(THEME_VARIANTS); do \
	  t=$${tv%/*}; v=$${tv#*/}; \
	  echo "==> themes/$$t/variants/$$v"; \
	  (cd themes/$$t/variants && $(LATEXMK) $$v.tex >/dev/null 2>&1 || true); \
	  (cd themes/$$t/variants && $(LATEXMK) $$v.tex >/dev/null 2>&1 || true); \
	done

# --- Variantes theme-agnostiques (lang=/solutions=/compat/hooks) ---------
variants:
	@echo "==> variants"
	@cd variants && for v in $(VARIANTS); do \
	  $(LATEXMK) -jobname=$$v $$v.tex >/dev/null 2>&1 || true; \
	  $(LATEXMK) -jobname=$$v $$v.tex >/dev/null 2>&1 || true; \
	done

check:
	@status=0; \
	for t in $(THEMES); do \
	  for s in $(SUPPORTS); do \
	    log=themes/$$t/build/$$s.log; \
	    [ -f "$$log" ] || { echo "  themes/$$t/$$s : pas de journal"; status=1; continue; }; \
	    errs=$$(grep -aE '$(ERRPAT)' "$$log" $(if $(KNOWN),| grep -vE '$(KNOWN)') || true); \
	    if [ -n "$$errs" ]; then \
	      echo "  themes/$$t/$$s : ERREUR"; echo "$$errs" | sed 's/^/      /'; status=1; \
	    else \
	      echo "  themes/$$t/$$s : ok ($$(sed -n 's/.*Output written on.*(\([0-9]*\) pages\{0,1\}.*/\1 p./p' "$$log" | tail -1))"; \
	    fi; \
	  done; \
	done; \
	for tv in $(THEME_VARIANTS); do \
	  t=$${tv%/*}; v=$${tv#*/}; \
	  log=themes/$$t/variants/build/$$v.log; \
	  [ -f "$$log" ] || { echo "  themes/$$t/variants/$$v : pas de journal"; status=1; continue; }; \
	  errs=$$(grep -aE '$(ERRPAT)' "$$log" $(if $(KNOWN),| grep -vE '$(KNOWN)') || true); \
	  if [ -n "$$errs" ]; then \
	    echo "  themes/$$t/variants/$$v : ERREUR"; echo "$$errs" | sed 's/^/      /'; status=1; \
	  else \
	    echo "  themes/$$t/variants/$$v : ok"; \
	  fi; \
	done; \
	for v in $(VARIANTS); do \
	  log=variants/build/$$v.log; \
	  [ -f "$$log" ] || { echo "  variants/$$v : pas de journal"; status=1; continue; }; \
	  errs=$$(grep -aE '$(ERRPAT)' "$$log" $(if $(KNOWN),| grep -vE '$(KNOWN)') || true); \
	  if [ -n "$$errs" ]; then \
	    echo "  variants/$$v : ERREUR"; echo "$$errs" | sed 's/^/      /'; status=1; \
	  else \
	    echo "  variants/$$v : ok"; \
	  fi; \
	done; \
	if grep -aq "multiply defined" variants/build/compat.log 2>/dev/null; then \
	  echo "  variants/compat : LABEL MULTIPLEMENT DEFINI"; \
	  grep -a "multiply defined" variants/build/compat.log | sed 's/^/      /'; status=1; \
	fi; \
	if (cd variants && latexmk -g -pdf -interaction=nonstopmode -file-line-error \
	    -emulate-aux-dir -auxdir=build -jobname=paper-preprint-workmark \
	    paper-preprint-workmark.tex >/dev/null 2>&1); then \
	  echo "  variants/paper-preprint-workmark : ERREUR (succès inattendu)"; status=1; \
	elif grep -aq "Work mark.*todo" variants/build/paper-preprint-workmark.log; then \
	  echo "  variants/paper-preprint-workmark : rejet attendu"; \
	else \
	  echo "  variants/paper-preprint-workmark : ERREUR (mauvais diagnostic)"; status=1; \
	fi; \
	for v in paper-cleveref paper-cleveref-fr; do \
	  if [ -f variants/$$v.pdf ]; then \
	    wrong=$$(./check-crefnames.sh variants/$$v.pdf 2>&1) || { \
	      echo "  variants/$$v : INTITULE DE RENVOI ERRONE"; echo "$$wrong" | sed 's/^/      /'; status=1; }; \
	  else \
	    echo "  variants/$$v : PDF non produit"; status=1; \
	  fi; \
	done; \
	if [ -f variants/build/spacing.log ]; then \
	  gaps=$$(./check-spacing.sh variants/build/spacing.log 2>&1) || { \
	    echo "  variants/spacing : ESPACEMENT ENTRE BOITES ERRONE"; echo "$$gaps" | sed 's/^/      /'; status=1; }; \
	else \
	  echo "  variants/spacing : pas de journal"; status=1; \
	fi; \
	if [ -f themes/ocots/poly.pdf ]; then \
	  lone=$$(./check-qed.sh themes/ocots/poly.pdf 2>&1) || { \
	    echo "  themes/ocots/poly : SYMBOLE DE FIN ISOLE"; echo "$$lone" | sed 's/^/      /'; status=1; }; \
	fi; \
	if [ -f variants/qed-lone.pdf ]; then \
	  if ./check-qed.sh variants/qed-lone.pdf >/dev/null 2>&1; then \
	    echo "  variants/qed-lone : ERREUR (symbole isole non detecte)"; status=1; \
	  else \
	    echo "  variants/qed-lone : rejet attendu"; \
	  fi; \
	else \
	  echo "  variants/qed-lone : PDF non produit"; status=1; \
	fi; \
	if [ -f variants/slides-qed-overlay.pdf ]; then \
	  bad=$$(./check-qed-overlays.sh variants/slides-qed-overlay.pdf 2>&1) || { \
	    echo "  variants/slides-qed-overlay : SYMBOLE DE FIN SUR UN OVERLAY INTERMEDIAIRE"; echo "$$bad" | sed 's/^/      /'; status=1; }; \
	else \
	  echo "  variants/slides-qed-overlay : PDF non produit"; status=1; \
	fi; \
	if [ -f variants/slides-appendix.pdf ]; then \
	  bad=$$(./check-appendix.sh variants/slides-appendix.pdf 2>&1) || { \
	    echo "  variants/slides-appendix : NUMEROTATION D'ANNEXE ERRONEE"; echo "$$bad" | sed 's/^/      /'; status=1; }; \
	else \
	  echo "  variants/slides-appendix : PDF non produit"; status=1; \
	fi; \
	if [ -f variants/td-numbering.pdf ]; then \
	  bad=$$(./check-td-numbering.sh variants/td-numbering.pdf 2>&1) || { \
	    echo "  variants/td-numbering : NUMEROTATION DE TD ERRONEE"; echo "$$bad" | sed 's/^/      /'; status=1; }; \
	else \
	  echo "  variants/td-numbering : PDF non produit"; status=1; \
	fi; \
	if [ -f variants/answerspace-none.pdf ] && [ -f variants/answerspace-inline.pdf ]; then \
	  bad=$$(./check-answerspace.sh variants/answerspace-none.pdf variants/answerspace-inline.pdf 2>&1) || { \
	    echo "  variants/answerspace : ESPACE DE REPONSE ERRONE"; echo "$$bad" | sed 's/^/      /'; status=1; }; \
	else \
	  echo "  variants/answerspace : PDF non produit"; status=1; \
	fi; \
	if [ -f variants/solutions-end.pdf ]; then \
	  bad=$$(./check-solutions.sh variants/solutions-end.pdf 2>&1) || { \
	    echo "  variants/solutions-end : CORRIGES REPORTES ERRONES"; echo "$$bad" | sed 's/^/      /'; status=1; }; \
	else \
	  echo "  variants/solutions-end : PDF non produit"; status=1; \
	fi; \
	if [ -f variants/solutions-headings.pdf ]; then \
	  bad=$$(./check-solution-headings.sh variants/solutions-headings.pdf 2>&1) || { \
	    echo "  variants/solutions-headings : INTERTITRES DE CORRIGES ERRONES"; echo "$$bad" | sed 's/^/      /'; status=1; }; \
	else \
	  echo "  variants/solutions-headings : PDF non produit"; status=1; \
	fi; \
	if [ -f variants/float-in-box.pdf ] && [ -f variants/build/float-in-box.log ]; then \
	  bad=$$(./check-float-in-box.sh variants/float-in-box.pdf variants/build/float-in-box.log 2>&1) || { \
	    echo "  variants/float-in-box : FLOTTANTS DIFFERES ERRONES"; echo "$$bad" | sed 's/^/      /'; status=1; }; \
	else \
	  echo "  variants/float-in-box : PDF non produit"; status=1; \
	fi; \
	if [ -f themes/ocots/poly.pdf ]; then \
	  dups=$$(./check-numbering.sh themes/ocots/poly.pdf 2>&1) || { \
	    echo "  themes/ocots/poly : DOUBLON DE NUMEROTATION"; echo "$$dups" | sed 's/^/      /'; status=1; }; \
	fi; \
	[ $$status -eq 0 ] && echo "==> harnais VERT" || { echo "==> harnais ROUGE"; exit 1; }

clean:
	@for t in $(THEMES); do \
	  (cd themes/$$t && latexmk -c -auxdir=build $(addsuffix .tex,$(SUPPORTS)) >/dev/null 2>&1); \
	  (cd themes/$$t/variants && latexmk -c -auxdir=build *.tex >/dev/null 2>&1); \
	done
	@rm -rf $(foreach t,$(THEMES),themes/$t/build themes/$t/variants/build) variants/build

mrproper: clean
	@rm -f $(foreach t,$(THEMES),$(addprefix themes/$t/,$(addsuffix .pdf,$(SUPPORTS))))
	@for tv in $(THEME_VARIANTS); do rm -f themes/$${tv%/*}/variants/$${tv#*/}.pdf; done
	@rm -f $(addprefix variants/,$(addsuffix .pdf,$(VARIANTS)))
