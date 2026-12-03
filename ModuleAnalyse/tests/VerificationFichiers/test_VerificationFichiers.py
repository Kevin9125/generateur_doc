import unittest

from core.AnalyseurCode import AnalyseurCode
from core.Parsers import ParserPython, ParserC, ParserRust

class Test_VerificationFichiers(unittest.TestCase):

    #TC_01 : Passage d’un fichier de code python valide
    def test_TC_01(self):
        analyseur = AnalyseurCode()
        donnees_entrees = ["/tests/fichiers_test/test.py"]
        resultat = analyseur.VerificationFichiers(donnees_entrees)
        resultat_attendu = ([],[],[(“test.py”, ParserPython()))
        self.assertEquals(resultat, resultat_attendu)

    #TC_02 : Passage d’un fichier de code rust valide
    def test_TC_02(self):
        analyseur = AnalyseurCode()
        donnees_entrees = ["/tests/fichiers_test/test.rs"]
        resultat = analyseur.VerificationFichiers(donnees_entrees)
        resultat_attendu = ([],[],[(“test.rs”, ParserRust()))
        self.assertEquals(resultat, resultat_attendu)

    #TC_03 : Passage d’un fichier de code c valide
    def test_TC_03(self):
        analyseur = AnalyseurCode()
        donnees_entrees = ["/tests/fichiers_test/test.c"]
        resultat = analyseur.VerificationFichiers(donnees_entrees)
        resultat_attendu = ([],[],[(“test.c”, ParserC()))
        self.assertEquals(resultat, resultat_attendu)

    #TC_04 : Passage d’une liste vide
    def test_TC_04(self):
        analyseur = AnalyseurCode()
        donnees_entrees = []
        self.assertRaises(ValueError, analyseur.VerificationFichiers(donnees_entrees))

    #TC_05 : Passage de deux fichiers de code valide
    def test_TC_05(self):
        analyseur = AnalyseurCode()
        donnees_entrees = ["/tests/fichiers_test/test.py", "/tests/fichiers_test/test.rs"]
        resultat = analyseur.VerificationFichiers(donnees_entrees)
        resultat_attendu = ([],[],[(“test.py”, ParserPython), (“test.rs”, ParserRust())])
        self.assertEquals(resultat, resultat_attendu)

    #TC_06 : Passage d’un fichier de code valide et d’un fichier de code non-existant
    def test_TC_06(self):
        analyseur = AnalyseurCode()
        donnees_entrees = ["/tests/fichiers_test/test.py", "fichier_nonexistant.py"]
        resultat = analyseur.VerificationFichiers(donnees_entrees)
        resultat_attendu = ([],[“fichier_nonexistant.py”],[(“test.py”, ParserPython()))
        self.assertEquals(resultat, resultat_attendu)

    #TC_07: Passage d’un fichier de code valide et d’un fichier d’un format pas accepté par l’analyseur
    def test_TC_07(self):
        analyseur = AnalyseurCode()
        donnees_entrees = ["/tests/fichiers_test/test.py", "/tests/fichiers_test/test.txt"]
        resultat = analyseur.VerificationFichiers(donnees_entrees)
        resultat_attendu = ([“test.txt”],[],[(“test.py”, ParserPython()))
        self.assertEquals(resultat, resultat_attendu)

    #TC_08 : Passage d’une liste avec des éléments n’ayant pas le type attendu
    def test_TC_08(self):
        analyseur = AnalyseurCode()
        donnees_entrees = [3, 4]
        self.assertRaises(ValueError, analyseur.VerificationFichiers(donnees_entrees))

if __name__ == '__main__':
    unittest.main()
