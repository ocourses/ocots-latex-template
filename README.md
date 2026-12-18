# Template `ocots`

Template LaTeX pour **articles de recherche, polycopiés, diapositives, TD et
sujets d'examen**, avec une seule API : un énoncé se colle tel quel d'un support
à l'autre. L'apparence est pilotée par des **thèmes** interchangeables
(`paper` est sobre pour les préprints, `ocots` privilégie le travail visuel,
`legacy`, `charter` et `slate` fournissent d'autres rendus).

- **[`doc/commandes.md`](doc/commandes.md)** — toutes les commandes et
  environnements, par thème.
- **[`doc/notations.md`](doc/notations.md)** — la référence exhaustive des
  notations mathématiques et de leurs modules.
- **[`doc/themes.md`](doc/themes.md)** — choisir, régler ou écrire un thème
  (partie utilisateur + partie développeur).
- **[`examples/`](examples/)** — un document compilable par support, plus les
  variantes d'options.

---

## Installation

Le template est un jeu de fichiers `.sty` / `.cls` trouvés par `TEXINPUTS`. Il
n'y a **rien à compiler** ni à configurer côté template ; trois façons de le
rendre visible à LaTeX :

### A. Sous-module git (recommandé pour un cours)

```bash
git submodule add https://github.com/ocots/latex-template template
```

puis, dans le `.latexmkrc` du document (ou du dépôt) :

```perl
$ENV{'TEXINPUTS'} = '../template/tex//:../template/assets//:' . ($ENV{'TEXINPUTS'} // '');
```

Chaque cours **épingle une version** du template ; marche sur Overleaf ; se met
à jour par `git -C template pull` + un commit du pointeur.
[`examples/Makefile`](examples/Makefile) montre le réglage `TEXINPUTS` côté
`make`.

### B. Installation locale (`TEXMFHOME`)

Pour raccourcir les préambules sur un poste, sans casser Overleaf ni les
co-auteurs :

```bash
mkdir -p ~/texmf/tex/latex
ln -s /chemin/vers/latex-template/tex ~/texmf/tex/latex/ocots
```

`\usepackage{ocots}` fonctionne alors sans `TEXINPUTS`. (Les logos de
`assets/` restent à couvrir séparément si un document en a besoin.)

### C. Overleaf

Overleaf clone les sous-modules : la méthode A fonctionne telle quelle. À
défaut, copier `tex/` et `assets/` dans le projet et pointer `TEXINPUTS`
dessus via un `latexmkrc`.

### Prérequis

- **TeX Live complet** (`scheme-full`) ou MacTeX — le template charge une
  quarantaine de paquets (`tcolorbox` avec `skins`/`breakable`, `beamer`,
  `circuitikz`, `titlesec`, `stackengine`…) ;
- `latexmk`.

---

## Prise en main

Un polycopié :

```latex
\documentclass[11pt,twoside]{ocots-book}
\usepackage[lang=fr, theme=ocots, solutions=end, math=analysis]{ocots}

\title{Calcul différentiel et équations différentielles}
\author{Prénom \textsc{Nom}}

\begin{document}
\maketitle
\tableofcontents
\end{document}
```

`theme=` est facultatif : sans lui, le thème `ocots` est utilisé sur papier comme
en diapositives.

Des diapositives — le support est déduit de la classe, rien à déclarer :

```latex
\documentclass[9pt,t]{beamer}
\usepackage[lang=fr, theme=ocots]{ocots}

\begin{slide}{Une diapositive titrée} … \end{slide}
\begin{slide}                       … \end{slide} % transition sans titre
```

`slide` accepte un titre optionnel : la forme titrée reçoit le bandeau et le
compteur du template, tandis que la forme sans titre conserve le rendu d'un
`frame` nu. `frame` reste disponible comme environnement natif de beamer. Le
titre est détecté par un groupe `{…}` en premier ; si le corps d'un `slide`
sans titre doit commencer par un groupe brut, voir la mise en garde dans
[`doc/commandes.md`](doc/commandes.md#diapositives).

`\slidetitlepage` accepte un contenu optionnel placé sous le bloc
auteur/date/logos, tout en restant vide par défaut.

Un TD ou un sujet d'examen :

```latex
\documentclass[11pt]{ocots-td}     % ou ocots-exam
\usepackage[lang=fr, solutions=none, institution={n7}]{ocots}
```

Un article de recherche :

```latex
\documentclass[11pt]{ocots-paper}
\usepackage[mode=draft]{ocots}

\title{A research paper}
\author{Ada Author}
\address{Department of Mathematics, Example University}
\email{ada@example.org}
```

`ocots-paper` repose sur `amsart`. Ses défauts sont `mode=preprint`, `lang=en`
et `math=none`. Le mode `draft` sélectionne le thème `ocots` et affiche les
marques de travail; `preprint` sélectionne le thème sobre `paper` et refuse de
compiler si une marque subsiste. Un `theme=` explicite surcharge le thème choisi
par le mode sans modifier le contenu.

---

## Options

| Option | Valeurs | Défaut | Effet |
|--------|---------|--------|-------|
| `lang` | `fr`, `en` | `fr` (`en` pour `ocots-paper`) | langue des intitulés et de la typographie |
| `mode` | `draft`, `preprint` | `preprint` pour `ocots-paper` | profil de travail ou de diffusion |
| `theme` | `paper`, `ocots`, `legacy`, `charter`, `slate` | selon le mode pour `ocots-paper`, sinon `ocots` | palette + formes + titres |
| `boxform` | `plain`, `bracket`, `framed`, `sidebar`, `shaded` | (le thème décide) | **surcharge** la forme des boîtes à titre |
| `titles` | `plain`, `rules`, `bignum` | (le thème décide) | **surcharge** le dessin des titres |
| `mathbox` | `highlight`, `flat`, `rule`, `none` | (le thème décide) | **surcharge** l'encadré de formule (`\tcbhighmath`) |
| `listing` | `card`, `framed`, `lines`, `shade` | (le thème décide) | **surcharge** l'habillage des blocs de code |
| `solutions` | `none`, `inline`, `end` | `end` | sort des corrigés |
| `math` | `none`, `base`, `analysis`, `control`, `measure` | `base` (`none` pour `ocots-paper`) | modules de macros chargés |
| `setfont` | `bb`, `rm` | `bb` | police des ensembles de nombres |
| `calfont` | `custom`, `scr`, `cal` | `custom` | police des familles calligraphiques |
| `institution` | `n7`, `inp`, `insa`, `tse`, `uftmp` | `n7` | logos de la page de titre et des en-têtes TD/examen |
| `author` | texte | vide | métadonnée `pdfauthor` |
| `draft` | drapeau | absent | affiche les notes de travail |
| `binding` | longueur | `0mm` | décalage de reliure pour l'impression |

`math` et `institution` acceptent plusieurs valeurs séparées par une virgule —
**entourer alors la valeur d'accolades** : `institution={n7,inp}`, jamais
`institution=insa,n7` (la virgule non protégée est vue par `\usepackage[...]`
avant d'atteindre l'option, qui ne reçoit alors que la première valeur, sans
erreur ni avertissement).

Chaque valeur se résout en un nom de fichier : `theme=ocots` charge
`tex/theme/ocots-theme-ocots.sty`, `boxform=sidebar` charge
`tex/theme/form/ocots-form-sidebar.sty`. **Ajouter un thème, une forme, une
langue ou un module de macros, c'est ajouter un fichier** — le noyau n'est pas
touché.

Le détail des commandes est dans [`doc/commandes.md`](doc/commandes.md), les
notations mathématiques dans [`doc/notations.md`](doc/notations.md), et les
thèmes dans [`doc/themes.md`](doc/themes.md).

---

## Organisation

```
tex/
  ocots.sty              point d'entrée : options et orchestration
  ocots-kernel.sty       registres (chaînes, couleurs, styles, presets) + détection du support
  ocots-packages.sty     les \RequirePackage, et rien d'autre
  ocots-env.sty          les environnements — définis une seule fois
  ocots-exercise.sty     exercices et corrigés
  ocots-text.sty         mise en valeur, notes de travail, coloration du code
  ocots-graphics.sty     aides TikZ, tableaux
  ocots-institution.sty  logos
  ocots-compat.sty       alias des noms v0
  ocots-book.cls  ocots-paper.cls  ocots-td.cls  ocots-exam.cls
  carrier/               supports : book, paper, slides, article, td, exam
  theme/                 thèmes : paper, ocots, legacy, charter, slate, + socle
    theme/form/            formes de boîte : plain, bracket, framed, sidebar, shaded
    theme/siderule/        filets latéraux : bar, soft, none
    theme/title/           dessin des titres : plain, rules, bignum
    theme/mathbox/         encadré de formule : highlight, flat, rule, none
    theme/listing/         habillage du code : card, framed, lines, shade
  lang/                  chaînes : fr, en
  math/                  macros : base, analysis, control, measure
  third-party/           tikzgraphicx (B. Kellermann, GPL)
assets/logos/
doc/                     commandes.md, themes.md
examples/                un document par support, plus les variantes d'options
vocabulaire.json         les environnements publics, par famille, pour les outils
```

**Trois couches, une règle** : le noyau définit les environnements, le support
fournit la structure, le thème fournit l'apparence. Un environnement ne teste
jamais son support ni son thème. Les retouches propres à un médium (remise à
zéro des compteurs entre deux `\pause`, par exemple) sont enregistrées par le
support, après coup.

**Étendre** :
- une **langue** — copier `tex/lang/ocots-lang-fr.def`, traduire, `lang=<code>` ;
- un **module de macros maths** — un fichier `tex/math/ocots-math-<nom>.sty`,
  chargé par `math=<nom>` ;
- un **thème** ou un **preset** — voir [`doc/themes.md`](doc/themes.md) ;
- un **établissement** — image dans `assets/logos/` + une ligne dans
  `tex/ocots-institution.sty` ;
- un **environnement** — le déclarer aussi dans
  [`vocabulaire.json`](vocabulaire.json), avec sa famille (voir ci-dessous).

**Vocabulaire pour les outils.** [`vocabulaire.json`](vocabulaire.json) liste
chaque environnement public : sa **famille** (`resultat`, `definition`,
`exemple`, `remarque`, `preuve`, `question`, `corrige`…, chacune marquée boîte ou non),
s'il pose un symbole de fin, ou l'environnement dont il est un **alias
déprécié** (noms v0), et, pour l'ancienne syntaxe d'étiquette
(`{titre}{clé}`, `<clé>`), le **préfixe** que le template ajoute au label. Il dit aussi quel support chaque classe choisit.
[`ocots-lint`](https://github.com/ocourses/lint) le lit dans le
`template/` du cours au lieu de coder les noms en dur : un environnement
ajouté ici est vu par ses règles dès que le cours monte de version. La CI
(`.github/scripts/verifier-vocabulaire`) le confronte à `tex/` dans les deux
sens : tout environnement défini est listé, tout environnement listé est
défini, et les symboles de fin, alias et supports concordent.

---

## Versions

Le template suit [SemVer](https://semver.org/lang/fr/). L'interface publique,
c'est **ce qu'un document écrit** : classes, options, environnements,
commandes et macros mathématiques documentés dans [`doc/`](doc/).

| | Ce qui la fait monter |
|---|---|
| **majeur** | un document qui compilait ne compile plus, ou doit changer ses sources : environnement, commande, macro ou option retiré ou renommé sans alias ; retrait des alias v0 de `ocots-compat.sty` |
| **mineur** | ajout (environnement, commande, option, thème, module) ; renommage qui garde l'ancien nom en alias déprécié ; changement de rendu voulu |
| **correctif** | rendu corrigé sans toucher aux sources des documents |

`vocabulaire.json` suit la même règle (ajouter un environnement, c'est un
mineur) ; son format a en plus son propre numéro, `schema`, qui ne monte que
si un outil qui le lit doit changer.

Un cours épingle un **tag** plutôt qu'un commit :
`git -C template checkout v1.2.0`, puis un commit du pointeur.

Publier une version :

1. une PR `chore(release): vX.Y.Z` où la section « Non publié » de
   [`CHANGELOG.md`](CHANGELOG.md) devient `## vX.Y.Z — date` ;
2. sa fusion suffit : le workflow `release.yml` (l'action commune
   `ocots/agent-rules/actions/release`) pose le tag sur le commit de merge et crée la release GitHub, avec la section du CHANGELOG pour notes.
   Aucun tag à la main.

---

## Migrer un document v0

Deux lignes de préambule :

```latex
% avant
\documentclass[11pt,onecolumn,twoside]{../template/book}
\newcommand{\relativePath}{../template}
\usepackage[correction, relativePath=\relativePath]{\relativePath/book}

% après
\documentclass[11pt,twoside]{ocots-book}
\usepackage[lang=fr, solutions=end, math=analysis]{ocots}
```

Le **corps n'est pas retouché** : `mytheorem`, `myexercisecb<étiquette>`,
`\solutioncb`, `\myemph`, `no solution`… restent définis par
[`tex/ocots-compat.sty`](tex/ocots-compat.sty). Voir
[`examples/variants/compat.tex`](examples/variants/compat.tex), écrit
entièrement avec les noms de la v0. Ces alias sont destinés à disparaître :
chaque ligne supprimée de `ocots-compat.sty` est une migration terminée.

---

## Compilation des exemples

```bash
cd examples && make        # les quatre supports + les variantes d'options ; doit être VERT
```

## Licence

[MIT](LICENSE). Exception : `tex/third-party/tikzgraphicx.sty` garde sa propre licence (GPL-3), indiquée dans son en-tête.
