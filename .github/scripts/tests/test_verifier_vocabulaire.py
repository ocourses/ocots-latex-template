"""Tests de .github/scripts/verifier-vocabulaire : vocabulaire.json confronté à tex/.

    python3 -m unittest discover -s .github/scripts/tests

Un vérificateur qui ne signale jamais rien ressemble à un vérificateur qui marche :
chaque sorte d'incohérence a ici un témoin, une copie de vocabulaire.json altérée
d'un seul point, que le script doit refuser. Les témoins portent sur les vraies
sources de tex/ ; les tests de lecture des sources, sur des fichiers écrits ici.
"""

import copy
import importlib.machinery
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "verifier-vocabulaire"
chargeur = importlib.machinery.SourceFileLoader("verifier_vocabulaire", str(SCRIPT))
spec = importlib.util.spec_from_loader("verifier_vocabulaire", chargeur)
vv = importlib.util.module_from_spec(spec)
chargeur.exec_module(vv)

RACINE = vv.RACINE
VOCAB = json.loads((RACINE / "vocabulaire.json").read_text(encoding="utf-8"))


def premier(predicat):
    """Le premier environnement de vocabulaire.json qui vérifie `predicat`."""
    return next(n for n, e in sorted(VOCAB["environnements"].items()) if predicat(n, e))


class Depot(unittest.TestCase):
    def test_vocabulaire_du_depot_conforme(self):
        self.assertEqual(vv.verifier(VOCAB), [])

    def test_commande_sort_0_et_resume(self):
        r = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn(f"{len(VOCAB['environnements'])} environnements, conforme à tex/", r.stdout)


class Temoins(unittest.TestCase):
    """Chaque altération de vocabulaire.json est signalée, et elle seule."""

    def setUp(self):
        self.vocab = copy.deepcopy(VOCAB)
        self.envs = self.vocab["environnements"]

    def erreurs(self):
        return vv.verifier(self.vocab)

    def assertUneErreur(self, *fragments):
        erreurs = self.erreurs()
        self.assertEqual(len(erreurs), 1, erreurs)
        for f in fragments:
            self.assertIn(f, erreurs[0])

    def test_schema_inconnu(self):
        self.vocab["schema"] = 2
        self.assertUneErreur("schéma 2", "schéma 1")

    def test_environnement_defini_mais_absent(self):
        nom = premier(lambda n, e: "alias_de" not in e and "ancienne_syntaxe" not in e
                      and not any(a.get("alias_de") == n for a in self.envs.values()))
        del self.envs[nom]
        self.assertUneErreur(f"{nom} : défini dans tex/, absent de vocabulaire.json")

    def test_environnement_liste_mais_defini_nulle_part(self):
        self.envs["inexistant"] = {"famille": "remarque"}
        self.assertUneErreur("inexistant : listé, mais défini nulle part")

    def test_famille_non_declaree(self):
        nom = premier(lambda n, e: "famille" in e)
        self.envs[nom]["famille"] = "inconnue"
        self.assertUneErreur(f"{nom} : famille 'inconnue' non déclarée")

    def test_alias_vers_un_alias(self):
        a, b = [n for n, e in sorted(self.envs.items()) if "alias_de" in e][:2]
        self.envs[a]["alias_de"] = b
        erreurs = self.erreurs()
        self.assertTrue(any(f"{a} : alias de {b}, qui n'est pas un environnement listé" in e
                            for e in erreurs), erreurs)

    def test_alias_qui_contredit_ocotsaliasenv(self):
        nom = premier(lambda n, e: "alias_de" in e and vv.definis()[n][1] is not None)
        cible = self.envs[nom]["alias_de"]
        autre = premier(lambda n, e: "alias_de" not in e and n != cible)
        self.envs[nom]["alias_de"] = autre
        self.assertUneErreur(f"\\ocotsaliasenv le relie à {cible}, vocabulaire.json à {autre}")

    def test_alias_avec_une_famille(self):
        nom = premier(lambda n, e: "alias_de" in e)
        self.envs[nom]["famille"] = "remarque"
        self.assertUneErreur(f"{nom} : un alias hérite de la famille de sa cible")

    def test_symbole_de_fin_retire(self):
        nom = premier(lambda n, e: e.get("symbole_de_fin"))
        del self.envs[nom]["symbole_de_fin"]
        self.assertUneErreur(f"{nom} : symbole_de_fin=False", "pose de symbole de fin")

    def test_symbole_de_fin_ajoute(self):
        nom = premier(lambda n, e: "famille" in e and not e.get("symbole_de_fin")
                      and n in vv.definis())
        self.envs[nom]["symbole_de_fin"] = True
        self.assertUneErreur(f"{nom} : symbole_de_fin=True", "ne pose pas")

    def test_prefixe_faux(self):
        nom = premier(lambda n, e: "ancienne_syntaxe" in e)
        vrai = self.envs[nom]["ancienne_syntaxe"]["prefixe"]
        self.envs[nom]["ancienne_syntaxe"]["prefixe"] = "zz:"
        self.assertUneErreur(f"{nom} : sa définition ajoute le préfixe {vrai!r}",
                             "déclare 'zz:'")

    def test_prefixe_oublie(self):
        # Régression : KeyError au lieu du message (ancienne_syntaxe absente).
        nom = premier(lambda n, e: "ancienne_syntaxe" in e)
        vrai = self.envs[nom]["ancienne_syntaxe"]["prefixe"]
        del self.envs[nom]["ancienne_syntaxe"]
        self.assertUneErreur(f"{nom} : sa définition ajoute le préfixe {vrai!r}", "déclare None")

    def test_environnement_a_prefixe_absent(self):
        # Régression : KeyError au lieu du message (environnement non listé).
        nom = premier(lambda n, e: "ancienne_syntaxe" in e
                      and not any(a.get("alias_de") == n for a in self.envs.values()))
        del self.envs[nom]
        erreurs = self.erreurs()
        self.assertIn(f"{nom} : défini dans tex/, absent de vocabulaire.json", erreurs)
        self.assertTrue(any(f"{nom} : sa définition ajoute le préfixe" in e for e in erreurs),
                        erreurs)

    def test_sans_doublon_faux(self):
        nom = premier(lambda n, e: e.get("ancienne_syntaxe", {}).get("sans_doublon") is True)
        self.envs[nom]["ancienne_syntaxe"]["sans_doublon"] = False
        self.assertUneErreur(f"{nom} : sans_doublon=False", "saute le préfixe")

    def test_support_d_une_classe_faux(self):
        self.vocab["supports"]["classes"]["ocots-td"] = "book"
        self.assertUneErreur("classe ocots-td : support 'td' dans tex/, 'book' dans vocabulaire.json")

    def test_support_par_defaut_faux(self):
        self.vocab["supports"]["defaut"] = "td"
        self.assertUneErreur("classe (autre)")


class LectureDesSources(unittest.TestCase):
    """definis() et supports_des_classes() sur des sources écrites ici."""

    def setUp(self):
        self.racine = pathlib.Path(tempfile.mkdtemp(prefix="vocab-test-"))
        self.addCleanup(shutil.rmtree, self.racine, True)
        (self.racine / "tex").mkdir()
        self.addCleanup(setattr, vv, "RACINE", vv.RACINE)
        vv.RACINE = self.racine

    def source(self, nom, texte):
        (self.racine / "tex" / nom).write_text(texte, encoding="utf-8")

    def test_definitions_reconnues(self):
        self.source("a.sty", "\n".join([
            r"\NewDocumentEnvironment{un}{}{}{}",
            r"\newenvironment{deux}{}{}",
            r"\newtheorem*{trois}{Trois}",
            r"\NewTColorBox{quatre}{}{}",
            r"\ocotsaliasenv{cinq}{un}",
            r"\ocots@taggedenv{six}{x}",
            r"\expandafter\NewDocumentEnvironment{sept}{}{}{}",
        ]))
        trouves = vv.definis()
        self.assertEqual(sorted(trouves), ["cinq", "deux", "quatre", "sept", "six", "six*",
                                           "trois", "un"])
        self.assertEqual(trouves["cinq"][1], "un")
        self.assertIsNone(trouves["un"][1])

    def test_noms_internes_et_commentaires_ignores(self):
        self.source("a.sty", "\\newenvironment{ocots@interne}{}{}\n"
                             "% \\newenvironment{commente}{}{}\n"
                             "\\newenvironment{vrai}{}{} % \\newenvironment{apres}{}{}\n"
                             "\\def\\x{100\\%} \\newenvironment{echappe}{}{}\n")
        self.assertEqual(sorted(vv.definis()), ["echappe", "vrai"])

    def test_le_bloc_suit_les_lignes_indentees(self):
        self.source("a.sty", "\\newenvironment{preuve}\n  {debut}\n  {\\popQED}\n"
                             "\\newenvironment{autre}{}{}\n")
        trouves = vv.definis()
        self.assertIn("\\popQED", trouves["preuve"][2])
        self.assertNotIn("\\popQED", trouves["autre"][2])

    def test_seules_les_sources_tex_sont_lues(self):
        self.source("a.def", "\\newenvironment{def}{}{}\n")
        self.source("b.cls", "\\newenvironment{cls}{}{}\n")
        self.source("c.tex", "\\newenvironment{tex}{}{}\n")
        self.assertEqual(sorted(vv.definis()), ["cls", "def"])

    def test_detection_des_diapositives_introuvable(self):
        self.source("ocots-td.cls", "\\def\\ocots@carrier{td}\n")
        erreurs = vv.verifier({"schema": 1, "familles": {}, "environnements": {},
                               "supports": {"classes": {"ocots-td": "td"}, "defaut": "book"}})
        self.assertTrue(any("détection des diapositives" in e for e in erreurs), erreurs)


if __name__ == "__main__":
    unittest.main()
