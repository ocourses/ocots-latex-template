# Référence des commandes `ocots`

> [`README.md`](../README.md) · **commandes.md** · [`doc/notations.md`](notations.md) · [`doc/themes.md`](themes.md)

Tout ce que le template met à disposition dans un document, par thème. Les
environnements sont **définis une seule fois** : un énoncé se colle tel quel du
TD au polycopié.

Sommaire : [environnements](#environnements) · [exercices et corrigés](#exercices-et-corrigés)
· [mise en valeur](#mise-en-valeur) · [notes de travail](#notes-de-travail)
· [mathématiques](#mathématiques) · [dessins et tableaux](#dessins-et-tableaux)
· [diapositives](#diapositives) · [TD et examens](#td-et-examens)
· [page de titre](#page-de-titre-et-métadonnées) · [langue](#chaînes-de-langue)

---

## Environnements

### Résultats — une signature, trois compteurs

Les environnements de résultats acceptent une liste de clés optionnelle :
`title=`, `label=` et `note=`. Le label est posé **tel quel** : le template
n'ajoute aucun préfixe.

```latex
\begin{theorem}[title={Théorème de Cauchy-Lipschitz}, label=thm:cauchy]
    Un énoncé. Se cite par \ref{thm:cauchy}.
\end{theorem}

\begin{definition}[label=def:ouvert]
    Un énoncé sans titre supplémentaire.
\end{definition}

\begin{example}[note={Cas particulier}, label=exa:cas]
    Un exemple numéroté.
\end{example}

\begin{remark}                         % aucune clé n'est obligatoire
    Une remarque non étiquetée.
\end{remark}
```

| environnement | compteur | variante étoilée | intitulé (fr) |
|---------------|----------|------------------|---------------|
| `theorem` | `theorem`, partagé, dans la section | `theorem*` | Théorème |
| `definition` | `theorem`, partagé, dans la section | `definition*` | Définition |
| `proposition` | `theorem`, partagé, dans la section | `proposition*` | Proposition |
| `corollary` | `theorem`, partagé, dans la section | `corollary*` | Corollaire |
| `conjecture` | `theorem`, partagé, dans la section | `conjecture*` | Conjecture |
| `lemma` | `theorem`, partagé, dans la section | `lemma*` | Lemme |
| `citedtheorem` | `theorem`, partagé, dans la section | `citedtheorem*` | Théorème (cité) |
| `example` | `example`, propre, dans la section, carré blanc | `example*` | Exemple |
| `remark` | `remark`, propre, dans la section | `remark*` | Remarque |
| `exercise` | propre, dans la section (voir [Exercices](#exercices-et-corrigés)) | `exercise*` | Exercice |
| `hypothesis` | propre, H1, H2, … | — | Hypothèse |

Les **variantes étoilées** gardent l'habillage, le titre et la note, mais
n'affichent aucun numéro et **n'incrémentent aucun compteur** : les énoncés
numérotés qui suivent gardent leur numéro. Une clé `label=` posée sur une
variante étoilée n'aurait rien à désigner : elle est ignorée, avec un
avertissement. La forme (cadre, filet, aplat…) vient du thème. Les familles
`assumption`, `openquestion` et `difficulty` conservent leurs compteurs propres.

Dans un **TD ou un sujet d'examen**, ces numéros ne portent pas le préfixe de
section (« Remarque 1 », « Théorème 2 »), comme les exercices : un TD n'a en
général pas de `\section`, et un sujet n'en numérote aucune. Les compteurs
restent remis à zéro à chaque section.

#### Pourquoi trois compteurs — ne pas revenir à un compteur unique

Des diapositives reprennent un polycopié et **doivent numéroter ses sections
et ses résultats exactement comme lui**, mais elles n'en reprennent pas tous
les exemples ni toutes les remarques. Avec un compteur unique pour tous les
énoncés, chaque exemple ou remarque omis décale tous les résultats qui
suivent :

| polycopié (compteur unique) | diapositives (compteur unique) |
|-----------------------------|--------------------------------|
| Définition 2.1.1 | Définition 2.1.1 |
| Remarque 2.1.2 | *(omise)* |
| Proposition 2.1.3 | Proposition 2.1.**2** ✗ |

Avec des compteurs séparés, les résultats ne dépendent que des résultats : la
proposition reste 2.1.2 dans les deux documents, que la remarque soit reprise
ou non. Pour reprendre une seule remarque (ou un seul exemple, un seul
exercice) sans les autres, on utilise sa variante étoilée : `remark*` affiche
la remarque sans numéro, ce qui évite un numéro qui ne correspondrait pas à
celui du polycopié.

Le compteur partagé `theorem` reste, lui, indispensable : entre deux résultats
d'une même section, un numéro ne doit désigner qu'un seul objet.
`examples/check-numbering.sh` vérifie cette propriété famille par famille sur
le PDF rendu (`make check`).

### Introduction de chapitre — retrait configurable par le thème

À l'ouverture d'un chapitre, composer le texte d'introduction dans `chapterintro` plutôt
que de détourner `quote` ou `quotation` :

```latex
\chapter{Théorie de la mesure}
\minitoc
\begin{chapterintro}
    Ce chapitre présente les notions nécessaires à la définition de l'intégrale.
\end{chapterintro}
```

L'environnement n'ajoute ni guillemets ni titre : son retrait et ses espacements
sont fournis par le thème via le style `chapterintro`.

### Blocs étiquetés — filet latéral ou simple retrait

| environnement | étiquette | étoilé |
|---------------|-----------|--------|
| `assumption` | H1, H2, … | `assumption*` (non étiqueté) |
| `openquestion` | Q1, Q2, … | `openquestion*` |
| `difficulty` | D1, D2, … | `difficulty*` |

Une seule fabrique interne les produit : en ajouter une quatrième tient en une
ligne (`\ocots@taggedenv` dans `ocots-env.sty`).

### Preuves

```latex
\begin{proof}                         % marqueur ▷ en tête, ∎ en fin
\end{proof}

\begin{proof}[Démonstration de la proposition~\ref{prop:x}]   % marqueur remplacé
\end{proof}
```

Un titre donné en argument est suivi d'un point, comme le titre de `\newstep` :
`\begin{proof}[Idée]` affiche « *Idée.* ». Le point n'est pas ajouté si le
titre se termine déjà par une ponctuation forte (`[Idée.]`, `[Idée :]`). Le
titre par défaut (marqueur ▷, ou nom de la preuve dans le thème `paper`) reste
sans point. Même règle pour `proofbegin`.

Preuve étalée sur plusieurs diapositives — seul `proofend` pose le carré final :

```latex
\begin{proofbegin} … \end{proofbegin}
\begin{proofmiddle} … \end{proofmiddle}
\begin{proofend} … \end{proofend}
```

| macro | effet |
|-------|-------|
| `\newstep[titre]` | ouvre une nouvelle étape de preuve : nouveau paragraphe espacé, titre facultatif en italique suivi d'un point (voir ci-dessous) |
| `\QEDA` | `\hfill∎` (carré noir) |
| `\QEDB` | `\hfill□` (carré blanc) |

`\newstep` est une commande de **structure** : elle termine le paragraphe en
cours et en ouvre un nouveau, légèrement espacé. Son argument facultatif est le
titre de l'étape, composé en italique et suivi d'un point, qu'il ne faut donc
pas taper. Il n'y a ni numérotation automatique ni symbole. En tout début de
preuve, elle ne coupe pas le paragraphe, pour que le titre suive directement le
marqueur ▶.

```latex
\begin{proof}
    \newstep[Existence] Soit $x_0 \in \R$...
    \newstep[Unicité] Supposons qu'il existe deux solutions...
\end{proof}
```

Sans titre, `\newstep` marque seulement un nouveau paragraphe d'étape : on
l'écrit seul sur sa ligne ou en tête du paragraphe, le rendu est le même.

**Terminer une preuve ou un exemple sur une liste ou une équation.** Le symbole
de fin (■ pour `proof`, □ pour `example`) est posé à `\end{…}`. Si la boîte se
termine par une liste, il se retrouve donc seul sur une nouvelle ligne. On
écrit alors `\qedhere` à l'endroit où il doit apparaître : dans le dernier
`\item`, il se place en fin de ligne ; dans une équation hors texte, il se place
dans la marge, comme une étiquette. **Ne pas compenser par un `\vspace` négatif.**

Pour repérer les symboles isolés dans un document déjà compilé :
`template/examples/check-qed.sh main.pdf` liste chaque ■ ou □ seul sur sa ligne,
avec sa page (numéro physique dans le PDF) et la ligne qui le précède.

```latex
\begin{proof}
    \begin{enumerate}
        \item premier point ;
        \item second point. \qedhere
    \end{enumerate}
\end{proof}

\begin{proof}
    On conclut par
    \[ x = 1. \qedhere \]
\end{proof}
```

**Symbole de fin sous beamer.** Une boîte découpée en `\only<1>{…}`,
`\only<2>{…}` ou en `\onslide<k->{…}` pose son symbole de fin **sur la dernière
diapositive de la boîte seulement** : aucune commande à écrire, aucun numéro
d'overlay à tenir à jour. `\qedhere` reste utilisable (placé dans un
`\onslide<k->`, il n'apparaît qu'au bon overlay) et `\pause` seul est inchangé.
Les autres supports ne sont pas concernés. La reproduction
`examples/variants/slides-qed-overlay.tex` est contrôlée par
`examples/check-qed-overlays.sh` (une page = un overlay).

**Note de bas de page dans un énoncé.** Dans une boîte, on appelle la note par
`\footnotemark` et on pose son texte par `\footnotetext` juste après la boîte,
même si une preuve suit : l'espace entre l'énoncé et la preuve n'en est pas
modifié. **Ne pas compenser par un `\vspace` négatif**, ni repousser le
`\footnotetext` après la preuve.

```latex
\begin{proposition}
    Les applications $\limsup_n f_n$\footnotemark{} ... sont mesurables.
\end{proposition}
\footnotetext{Rappelons que ...}
\begin{proof}
    ...
\end{proof}
```

### Renvoi vers une ressource en ligne

```latex
\begin{web}[Documentation en ligne du cours]
    Texte du renvoi, précédé du pictogramme ⎋.
\end{web}
```

### Numérotation de problèmes

```latex
\begin{equation}
    \min_u \int_0^{t_f} \ell(x,u)\,\dif t   \problemtag      % (P₁), (P₂)…
\end{equation}
```

---

## Exercices et corrigés

```latex
\ocotscollectsolutions                    % début de partie (mode end)
                                          % [headings=chapter] : un intertitre par chapitre

\begin{exercise}[label=matrices, points=4]
    Énoncé.
\solution
    Corrigé.
\end{exercise}

\ocotsprintsolutions                      % où les corrigés doivent paraître
```

| clé de `\begin{exercise}[…]` | effet |
|------------------------------|-------|
| `label=<nom>` | pose `\label{<nom>}` tel quel |
| `points=<n>` | affiche `(n points)` après le numéro |
| `note={<nom>}` | nomme l'exercice : « Exercice 3.6.7 (<nom>) (solution p. 46) : », repris dans l'en-tête du corrigé ; sans note, pas de parenthèse (`title=` remplacerait tout l'en-tête) |
| `nosolution` | exclut ce corrigé quel que soit le mode |

- **`\solution` est une commande, pas un environnement** (`\begin{solution}`
  ouvrirait un groupe et la séparation haut/bas d'une `tcolorbox` doit se faire
  au premier niveau).
- L'option `solutions=none|inline|end` du paquet décide du reste. En `none` et
  `inline`, `\ocotscollectsolutions` / `\ocotsprintsolutions` sont des
  instructions vides : **le document ne change pas d'un mode à l'autre**.
- **Tous les corrigés en fin de polycopié** : un seul
  `\ocotscollectsolutions[headings=chapter]` au début du corps et un seul
  `\ocotsprintsolutions` à la fin (par exemple dans un `\chapter*{Corrigés
  des exercices}`). Chaque chapitre qui a un exercice corrigé reçoit un
  intertitre « Chapitre n  Titre » (« Annexe A  Titre » pour une annexe), avec
  une entrée de table des matières et la marque de l'en-tête de page ; un
  chapitre sans exercice corrigé n'en a pas. Le titre est le titre court du
  chapitre s'il est donné. L'intertitre est composé par
  `\ocotssolutionheading{<Chapitre n>}{<titre>}`, qu'un document peut
  redéfinir (`\RenewDocumentCommand`). Défaut : `headings=none`, aucun
  intertitre, comme avant. Classes à chapitres seulement (`ocots-book`).
- **`exercise*`** : même habillage, sans numéro et sans incrément du compteur
  des exercices (utile pour reprendre un seul exercice du polycopié dans des
  diapositives). Accepte `points=`. Sans numéro, son corrigé ne peut pas être
  reporté en fin de partie : il n'est composé qu'en mode `inline`, et ignoré
  en `none` et `end`.

### Questions

| environnement / macro | effet |
|-----------------------|-------|
| `question` | numérotée dans l'exercice (1., 2., …), remet les sous-questions à zéro |
| `subquestion` | 2.1., 2.2., … |
| `\newquestion` | force le passage à la question suivante (corrigé rédigé à part) |
| `\exercisenotext` | avale la ligne vide quand l'énoncé n'a pas de texte d'intro |

Une question ou une sous-question se cite par `\label`/`\ref`. Le renvoi rend
le numéro tel qu'il est affiché : « 2.2 » et « 2.2.1 » dans un TD ou un sujet,
où le numéro d'exercice préfixe celui de la question ; « 2 » et « 2.1 » dans le
polycopié, où la question se lit dans son exercice (« question~\ref{q:x} de
l'Exercice~\ref{ex:y} »).

```latex
\begin{question}\label{q:borne}
    Montrer que $(f_n)$ est bornée.
\end{question}
…
D'après la question~\ref{q:borne}, …
```

### Espace de réponse (sujet à compléter)

Quand l'étudiant répond **sur le sujet**, une question laisse sous elle la
place d'écrire. Cette place n'existe que dans le sujet distribué
(`solutions=none`) : dès que les corrigés sont composés (`inline`, `end`), le
document n'est plus celui que l'étudiant remplit, et aucun espace n'est
posé, qu'il y ait une correction ou non.

| réglage | portée |
|---------|--------|
| `\setanswerspace{3cm}` | valeur par défaut des `question` qui suivent (`0pt` pour l'arrêter ; défaut : `0pt`) |
| `\begin{exercise}[answerspace=4cm]` | valeur par défaut dans cet exercice |
| `\begin{question}[space=6cm]` | valeur propre à une question (`space=0pt` : aucune place) |
| `\begin{subquestion}[space=2cm]` | une sous-question n'a d'espace qu'explicite |
| `\answerspace`, `\answerspace[5cm]` | espace isolé, hors question (valeur en vigueur par défaut) |

Priorité : `space=` de la question, puis `answerspace=` de l'exercice, puis
`\setanswerspace`. La valeur par défaut ne s'applique pas aux sous-questions :
une question découpée aurait sinon un blanc entre son énoncé et ses
sous-questions.

```latex
\begin{docpart}Cette partie est à répondre sur le sujet\end{docpart}
\setanswerspace{3cm}
\begin{exercise}
    \begin{question} … \end{question}             % 3cm dans le sujet
    \begin{correction} … \end{correction}         % le corrigé, lui, n'a pas de blanc
    \begin{question}[space=6cm] … \end{question}
\end{exercise}
\setanswerspace{0pt}
```

Une question qui a une place forme, énoncé et place ensemble, un **bloc
insécable** : si le tout ne tient pas en bas de page, la question entière passe
à la page suivante — l'énoncé n'est jamais coupé, la place ne disparaît pas à
une coupure. Une telle question doit donc tenir sur une page. La place d'une
question découpée en sous-questions vient après tout son contenu.
**Ne pas la remplacer par un `\vspace`**, qui s'appliquerait aussi au corrigé.
L'option `[space=…]` se lit collée à `\begin{question}` : un énoncé qui
commence par un crochet, à la ligne, reste du texte.

### Correction hors boîte (TD, examen)

```latex
\begin{correction}       % ▷ + texte coloré ; disparaît en solutions=none
\end{correction}
```

Une correction peut commencer par une liste (`itemize`, `enumerate`) : sa
première ligne se place sur celle du marqueur, la première puce alignée sur
les suivantes, comme pour une `proof`. **Ne pas compenser par un `\vspace`
négatif.**

---

## Mise en valeur

| macro | rendu |
|-------|-------|
| `\keyword{…}` | terme important (gras + couleur d'accent) — redéfinissable |
| `\emphA{…}` `\emphB{…}` `\emphC{…}` `\emphD{…}` | les quatre couleurs du thème |
| `\emphLink{…}` | couleur des liens |
| `\cmark` `\xmark` | ✓ ✗ |
| `\handwrite` | ✍ (main, couleur d'accent) — précédait les exercices en v0 |
| `\point` | puce colorée, avec espacement supérieur réglable |
| `\newpoint` | alias de compatibilité de `\point` |
| `\breakline` | saut de ligne sans alinéa (`~\\ \vspace{-\baselineskip}`) |
| `\HRule` | filet pleine largeur, fin |
| `\myurl{…}` | `\href{url}{url}` |
| `\ie` `\cf` `\resp` | abréviations localisées (i.e., cf., resp.), avec espacement automatique |

### Sommaire des slides

`\slidetoc` compose le sommaire avec un espace régulier entre les sections
(au lieu du `\vfill` de beamer, qui étire un sommaire court). Réglage global
avec `\tocsetup{gap=1em}` (défaut `0.5em`), ou ponctuel avec `\slidetoc[gap=0.7em]`.

### Points de texte

`\point` pose une puce colorée et termine le paragraphe précédent. L'espace
supérieur vaut `0pt` par défaut et se règle globalement avec `\pointsetup` :

```latex
\pointsetup{top=0.5em}
\point Un premier point.
\point Un deuxième point.
```

Un réglage ponctuel surcharge la valeur globale :

```latex
\point[top=1em] Un point davantage séparé du précédent.
```

La commande conserve la syntaxe historique sans argument obligatoire : le texte
qui suit la commande appartient au point jusqu'à la fin du paragraphe. `\newpoint`
reste un alias de compatibilité ; les nouveaux documents doivent utiliser
`\point`.

### Guillemets

Utiliser `\enquote{…}` pour des guillemets adaptés à la langue déclarée par
`lang=`. Le paquet `csquotes` est chargé par le template avec `autostyle=true` :

```latex
\enquote{un texte cité, avec \enquote{une citation imbriquée}}
```

La même source produit des guillemets français avec `lang=fr` et anglais avec
`lang=en`.

### Blocs annexes

| macro | rendu (fr) |
|-------|------------|
| `\supplement{…}` | *Supplément : …* (vert) |
| `\reminder{…}` | *Rappels : …* (rouge) |

### Noms de logiciels

`\lib{…}` `\vrb{…}` `\cmd{…}` (police machine à écrire), et les raccourcis
`\matlab` `\octave` `\fortran` `\python` `\julia`.

### Numérotation des équations

`\leqnomode` / `\reqnomode` : numéro à gauche / à droite.

---

## Notes de travail

Avec `ocots-paper`, elles sont visibles en `mode=draft` et provoquent une erreur
en `mode=preprint`. Le drapeau historique `draft` conserve son comportement sur
les autres supports.

| macro / env | rendu |
|-------------|-------|
| `\notework{…}` | *Note : …* au fil du texte |
| `\noteinmargin{…}` | note en marge |
| `\worktodo{…}` ou `\todo{…}` | *À FAIRE : …* |
| `\workopen{…}` ou `\open{…}` | *OUVERT : …* |
| `worknotes` (env) | bloc entier de travail |
| `\marginnote[décalage]{l\|r}{texte}` | note encadrée en marge, avec pointeur (toujours affichée) |

### Code source

`lstlisting` est préréglé : `breaklines`, coloration syntaxique qui suit la
palette (commentaires en vert italique, mots-clés en gras). L'**habillage**
(cadre ou liseré, numéros de ligne) vient du thème — `card` (liseré en équerre,
numéros en marge) pour `ocots`, `framed` (cadre complet) pour `legacy` ;
`listing=card|framed` surcharge.

```latex
\begin{lstlisting}[language=Python, caption={Une méthode d'Euler}]
def euler(f, t0, x0, tf, n):
    ...
\end{lstlisting}
```

---

## Mathématiques

Les modules mathématiques sont chargés **à la carte** par l'option `math=` ;
`base` est chargé par défaut sur les supports pédagogiques. `math=none`, défaut
de `ocots-paper`, ne définit aucune macro mathématique du template. Les noms,
signatures, rendus et exemples sont référencés dans la fiche dédiée
[`doc/notations.md`](notations.md).

```latex
\usepackage[lang=fr, math={analysis,measure}]{ocots}
```

La fiche couvre notamment les ensembles (`\R`, `\Rpos`, `\Sphere`), les
constructions (`\norm`, `\abs`, `\inner`, `\setst`, `\functiondef`), les
intervalles (`\intervalcc`, `\intervaloo`), les opérateurs localisés (`\rank`,
`\spanop`, `\graph`) et les modules `analysis`, `control` et `measure`.

Les options `setfont=bb|rm` et `calfont=custom|scr|cal` règlent respectivement la
police des ensembles de nombres et des familles calligraphiques. Le mode
`custom` est le défaut : il compose `\Neighborhoods`, `\TimeInterval`,
`\AllMaps`, `\GenericNorm`, `\FlowDomain`, `\Reachable` et `\MatrixSpace` en
mathcaligraphique, tout en conservant le choix
historique pour les autres familles. Les anciens
noms sont conservés par `ocots-compat.sty` pour la migration, mais tout nouveau
document doit utiliser les noms de [`notations.md`](notations.md).

---

## Dessins et tableaux

### Fenêtre de tracé TikZ

Options sur `tikzpicture` : `xmin`, `xmax`, `ymin`, `ymax` (défaut ±3).

| macro | effet |
|-------|-------|
| `\grille` | grille `help lines` de la fenêtre |
| `\fenetre` | `\clip` sur la fenêtre |
| `\axes{$x$}{$y$}` | axes fléchés gris + étiquettes |
| `\axesDown{$t$}{$x$}` | idem, axe vertical vers le bas |
| `\gettikzxy{(nœud)}{\x}{\y}` | récupère les coordonnées d'un nœud |

### Annotation d'une image bitmap

```latex
\begin{tikzgraphics}{6cm}{2546}{552}{logo-insa}   % largeur, W px, H px, fichier
    \pxnode[anchor=west]{2600}{276}{repère}{$\leftarrow$ ici}
\end{tikzgraphics}
```

### Tableaux

| macro | effet |
|-------|-------|
| `C{3cm}` `L{3cm}` | colonnes `p{}` centrée / alignée à gauche, largeur fixe |
| `\Tstrut` `\Bstrut` | cales verticales haut / bas de cellule |
| `\smallhrule` `\medhrule` `\bighrule` | filets d'épaisseurs graduées (`specialrule`) |
| `\striperow` | en début de ligne : fond `table-stripe` du thème pour cette ligne |
| `\stripedrows[n]` | une ligne sur deux colorée à partir de la ligne `n` (défaut `2`, l'en-tête reste blanc), jusqu'à la fin du groupe |

Les deux marchent sur tous les supports, diapositives comprises.
`\stripedrows` repose sur `\rowcolors`, que `xcolor` (≥ 3.0) fournit dès que
`colortbl` est chargé — le template le charge. Le fond suit le thème ; pour le
réutiliser ailleurs : `\ocotscolor{table-stripe}`.

### Figure ou tableau dans une boîte

Une figure ou un tableau peut s'écrire dans une boîte (preuve, remarque,
énoncé, exemple…), à l'endroit où il sert :

```latex
\begin{proof}
    \newstep[Perturbation] …
    \begin{figure}[ht!]
        \centering
        \input{figures/perturbation}
        \caption{…}\label{fig:perturbation}
    \end{figure}
    …
\end{proof}
```

Une boîte compose son contenu dans une boîte TeX, où LaTeX refuse les
flottants (« Not in outer par mode ») : `figure`, `figure*`, `table` et
`table*` y sont donc mis en file, puis posés **juste après la boîte la plus
externe**, comme des flottants ordinaires (placement, numéro, `\label`). Un
renvoi fonctionne avant comme après la boîte. Plusieurs flottants d'une même
boîte gardent leur ordre, et l'espacement avec la boîte suivante ne change pas.

En diapositives, beamer rend déjà les flottants non flottants : ils restent à
leur place dans la boîte.

---

## Diapositives

Support déduit de la classe `beamer`, rien à déclarer.

```latex
\slidechapter{5}{Équations différentielles linéaires}   % pose le n° de chapitre
\slideappendix{2}{Intégrale et dérivée}                  % ou : annexe B
\slidetitlepage                                         % page de titre standard
% ou, avec un contenu additionnel sous auteur/date/logos :
\slidetitlepage[{\includegraphics[height=5em]{qr-code-cours.pdf}}]

\begin{slide}{Titre}                       … \end{slide}
\begin{slide}{Section}{Titre}              … \end{slide}   % « sourcil » + titre
\begin{slide}[\ocotscolor{slide2}]{Titre}  … \end{slide}   % couleur ponctuelle
\begin{slide}                              … \end{slide}   % sans titre
```

`slide` est l'environnement unique pour une diapositive. Son titre est
optionnel : avec un titre, le template ajoute le bandeau, le filet et le
compteur ; sans titre, il conserve le rendu d'un `frame` nu, sans bandeau ni
filet. La couleur entre crochets reste une surcharge ponctuelle, et
`\slidecolor{…}` règle la couleur des diapositives suivantes. `frame` reste
valide comme environnement natif de beamer pendant la migration progressive
des cours.

Un **second groupe** accolade après le titre pose un « sourcil » : son contenu
(typiquement le nom de la section) est composé en petit, gris neutre, sur une
ligne au-dessus du titre, qui garde sa taille. C'est la forme à préférer pour
rappeler la section : `\begin{slide}{Signe quelconque}{Définition}` évite de
devoir rogner le titre quand le nom de section est long. Un seul groupe garde
le rendu historique — le sourcil est opt-in, diapositive par diapositive.

Le titre est détecté par la présence d'un groupe `{…}` immédiatement après
`\begin{slide}` (ou son option de couleur) : le premier groupe accolade
rencontré est toujours pris pour le titre, sans exception. Un `slide` sans
titre dont le corps commence lui-même par un groupe brut — `{\small …}` pour
une portée locale, par exemple — serait donc pris pour un titre,
silencieusement si ce groupe ne contient pas de saut de paragraphe (sinon
LaTeX signale une erreur « Paragraph ended before \ocots@slidetitle was
complete »). Dans ce cas précis, remplacer le groupe accolade par
`\begingroup … \endgroup`, qui ne déclenche pas la détection.

`\slidetitlepage` coupe la diapositive en deux : un bandeau pleine largeur,
sans cadre, collé au bord supérieur, porte le titre (`\title`) et, si
`\slidechapter` a été appelé, « Chapitre N » puis le titre du chapitre, en
couleurs `titlebox-back` et `titlebox-text` du thème ; auteur, date et logos
sont centrés dans la partie blanche en dessous. Le bandeau occupe la moitié de
la hauteur et s'agrandit si le titre du chapitre est long.

`\slideappendix{n}{Titre}` remplace `\slidechapter` pour les transparents d'une
annexe du polycopié : le rang `n` est affiché en lettre (`2` donne B), dans le
bandeau (« Annexe B »), les sections (B.1) et les numéros des boîtes (B.1.1), qui
reprennent ainsi ceux du polycopié.

L'argument optionnel de `\slidetitlepage` est vide par défaut. Lorsqu'il est
renseigné, son contenu est placé sous le bloc auteur/date/logos, dans le même
centrage. Les appels existants sans argument restent donc inchangés. Lorsque le
contenu contient lui-même des crochets optionnels, comme ceux de
`\includegraphics`, on le groupe entre accolades dans l'argument externe.

| macro | effet |
|-------|-------|
| `\slidecolor{…}` | change la couleur d'en-tête pour toutes les diapos suivantes |
| `\slidecounter` | le numéro cerclé en haut à droite, disponible pour un usage explicite et posé automatiquement par `slide` titré |

Les diapositives utilisent les couleurs du thème pour `\alert`, les liens
internes (`\href`, `\hyperref`), les URL (`\url`, `\myurl`) et les entrées de
table des matières. Le thème `ocots` est le défaut, mais les autres thèmes
(`legacy`, `charter`, `slate`) restent utilisables explicitement.

Les preuves fractionnées (`proofbegin`/`proofmiddle`/`proofend`) et la remise à
zéro des compteurs entre deux `\pause` sont gérées par le support.

---

## Articles de recherche

La classe `ocots-paper` repose sur `amsart` et conserve son API de métadonnées :

```latex
\documentclass[11pt]{ocots-paper}
\usepackage[mode=draft]{ocots}

\title[Titre court]{Titre long}
\author{Ada Author}
\address{Department of Mathematics, Example University}
\email{ada@example.org}
```

Ses défauts sont `mode=preprint`, `lang=en` et `math=none`. Le mode est un
profil, pas un thème : `draft` choisit `theme=ocots` et montre les marques de
travail; `preprint` choisit `theme=paper` et refuse toute marque. Une option
`theme=` explicite remplace uniquement le choix visuel du mode.

Les environnements `hypothesis` (compteur H1, H2, …) et `citedtheorem`
(compteur partagé des résultats) complètent l'API commune pour les manuscrits.
Le même corps passe d'un rendu à l'autre en changeant seulement `mode=`.

### Titres, table des matières, date

`ocots-paper` redessine ce qu'`amsart` laisse très discret. Chaque `\part`
ouvre une page (« Part I », titre en grand, filet) ; les sections,
sous-sections et sous-sous-sections font 17, 14 et 12 pt, leur numéro aux
couleurs du thème ; les `\paragraph` sont en gras. La table des matières
(`titletoc`) donne une colonne de numéros par niveau, des points de conduite,
des sections en gras. Le titre et l'auteur sont en grand, et la date s'affiche
sous l'auteur : `\today` par défaut, `\date{...}` la remplace, `\date{}` la
supprime. Un `\textsc` dans un titre en gras reste en petites capitales.

### Index des notions

```latex
... la \idxdef{matrice de masse} est ...   % page en gras : la définition
... la \idx{méthode de Newton} ...          % usage ; \idx[clé]{texte} pour une autre clé
\index{adjoint!second ordre}                % entrée seule, sous-entrée avec « ! »
\printindex                                 % en fin de document, deux colonnes
```

Un index des **notions** seulement (les symboles sont dans la section
Notation). `\idxdef` marque l'endroit où la notion est définie, `\idx` ses
usages importants. Il faut lancer `makeindex`, par exemple avec `latexmk` :
`$makeindex = 'makeindex %O -o %D %S';` dans le `.latexmkrc`. L'index figure
dans la table des matières. `\idx` ne se met pas dans un titre de section ni
dans une légende (l'argument est mobile).

### Renvois `cleveref`

`cleveref` n'est pas chargé par le template : c'est au document de le faire, et
**après** `ocots`.

```latex
\usepackage[mode=preprint, lang=fr]{ocots}
\usepackage{cleveref}          % nu : la langue est déjà passée par lang=
```

Trois choses en découlent.

**La langue suit `lang=`.** Le fichier de langue fait un
`\PassOptionsToPackage{french}{cleveref}`, si bien que `\cref{lem:a,lem:b}`
compose « Lemmes 1.2 et 1.3 » et non « … and … ». Inutile de répéter la langue
dans les options de `cleveref` ; c'est même le seul ordre qui marche, puisque
l'option doit être posée avant le chargement.

**Les intitulés viennent de la table des chaînes**, pas de ceux que `cleveref`
déduit tout seul — sa déduction a lieu au chargement du paquet, avant que la
langue ne soit fixée. Ce sont des *défauts* : un `\crefname` posé par le
document gagne. C'est ce qu'il faut pour `citedtheorem`, dont la boîte
s'intitule « Théorème (cité) » là où un article veut y renvoyer par « d'après
le Théorème 2.8 » :

```latex
\crefname{citedtheorem}{Théorème}{Théorèmes}
\Crefname{citedtheorem}{Théorème}{Théorèmes}
```

Ce `\crefname` se pose **en clair dans le préambule**, jamais dans un
`\AtBeginDocument` : `cleveref` fige ses formats dans son propre crochet de
`\begin{document}`, et tout `\crefname` exécuté après est ignoré en silence —
on obtient un `??` dans le PDF pour seul diagnostic.

**Les étiquettes peuvent contenir « : »** même en français, où `babel` rend ce
caractère actif. Le template neutralise les caractères actifs le temps de la
lecture des étiquettes par `cleveref` ; sans cela, `\cref{def:a}` part en
« Missing `\endcsname` inserted ».

---

## TD et examens

Classes `ocots-td` et `ocots-exam`. Métadonnées portées par les en-têtes :

| macro | rôle |
|-------|------|
| `\title{…}` / `\shorttitle{…}` | titre long / titre des pages suivantes |
| `\numero{…}` | référence du document |
| `\date{…}` | année |
| `\discipline{…}` | matière |
| `\promotion{…}` | public |

Sur `ocots-td` et `ocots-exam`, `\maketitle` compose le titre sous un
en-tête de première page (`plain`) : les logos sont à gauche, la promotion et
la discipline au centre, la date et la référence à droite. Les pages suivantes
conservent leur en-tête court.

Pour `ocots-exam`, les champs renseignés sont ensuite composés dans l'ordre
`\duree`, `\documents`, `\calculatrice`, puis `\examnote` :

```latex
\duree{1h30}
\documents{deux feuilles A4 recto-verso manuscrites}
\calculatrice{interdite}
\examnote{Les parties sont indépendantes.}
```

Un champ absent n'ajoute ni ligne vide ni libellé. `\examnote` est le hook libre
pour les consignes qui ne correspondent à aucun champ standard. `\maketitle`
appelle automatiquement `\printinstructions` pour un examen ; cette commande
peut aussi être appelée explicitement si l'auteur veut placer le bloc ailleurs.
Les anciennes formes `instruction` et `instructions` restent valides ; elles
permettent la migration progressive et ne sont pas composées automatiquement si
aucun nouveau champ n'est renseigné.

Les environnements propres sont `instruction`, `instructions` (non numérotés) et
`docpart` (Partie 1, 2, …). Chaque `points=<n>` d'un `exercise` alimente le
barème de la partie courante et le total du sujet. Le total de chaque partie est
imprimé avant la partie suivante, et le total général à la fin du sujet :

```latex
\begin{docpart}
    Analyse
\end{docpart}
\begin{exercise}[points=8]
    Énoncé.
\end{exercise}
```

Le barème est la somme des clés `points=` ; il n'est pas normalisé sur 20 et ne
doit pas être recopié en prose. Un exercice sans `points=` reste valide, mais ne
contribue pas au total calculé.

---

## Page de titre et métadonnées

### Polycopié (`ocots-book`)

```latex
\title{…}   \author{Prénom \textsc{Nom}}   \date{\today}
\subtitle{…}                    % facultatif
\department{…}                 % affiliation facultative
\makeindex                      % si un index est voulu
\begin{document}
\maketitle
\tableofcontents
```

### Logos

`\ocotslogos[hauteur]` compose les logos de page de titre demandés par
l'option `institution=` (`n7`, `inp`, `insa`, `tse`, `uftmp` ; plusieurs valeurs entre
accolades). Pour un en-tête de TD ou d'examen, le support utilise
`\ocotslogosheader[hauteur]` : tous les établissements sont alignés sur une
seule ligne à une hauteur commune, y compris `uftmp`. La disposition spéciale
de `uftmp` (grand à gauche, établissements empilés à droite) reste réservée
aux pages de titre. Ajouter un établissement = déposer l'image dans
`assets/logos/` + une ligne dans `ocots-institution.sty`.

Les pages de titre des polycopiés et des diapositives ne sont pas concernées
par le placement des logos dans l'en-tête article.

---

## Chaînes de langue

`\ocotsstring{<clef>}` compose une chaîne dans la langue courante (`lang=fr|en`).
Une chaîne absente donne `?clef?` et un avertissement, pas une erreur.

Clefs : `theorem` `definition` `proposition` `corollary` `conjecture` `lemma`
`example` `remark` `assumption` `chapter-label` · `exercise` `solution`
`correction` `question` `part` `instruction` `instructions` `points`
`page-abbr` `solution-at` `solution-of` · `supplement` `reminder` `note` `todo`
· `op-rank` `op-minimize` `op-graph`.

Ajouter une langue = copier `tex/lang/ocots-lang-fr.def`, traduire, `lang=<code>`.

---

## Compatibilité v0

Les noms de la v0 (`mytheorem`, `myexercisecb<étiquette>`, `\solutioncb`,
`\myemph`, `no solution`, `\cblue`, `\tagProblem`…) restent définis par
`tex/ocots-compat.sty`
— pour migrer au fil de l'eau, pas en bloc. Les anciens noms d'environnement
produisent un avertissement de compilation, une seule fois par run, lorsqu'ils
sont utilisés. **Rien de neuf ne doit les utiliser** ; chaque ligne supprimée
de ce fichier est une migration terminée.
