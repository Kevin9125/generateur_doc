import unittest
import json
from core.Parsers import ParserPython

class Test_ParseFile_Python(unittest.TestCase):

    #TC_01 : Passage d’un fichier de code python valide contenant une classe classique
    def test_TC_01(self):
        parseur = ParserPython()
        donnees_entree = "/fichiers_test/TC_01/classe_test.py"
        fichier_verification_json = "/fichiers_test/TC_01/json_attendu.json"
        with open(fichier_verification_json) as file:
            resultat_attendu = json.load()
        assert parseur.ParseFile(donnees_entree) == resultat_attendu
    
    #TC_02 : Passage d’un fichier de code python valide contenant une classe sans attributs
    def test_TC_02(self):
        parseur = ParserPython()
        donnees_entree = "/fichiers_test/TC_02/classe_test.py"
        fichier_verification_json = "/fichiers_test/TC_02/json_attendu.json"
        with open(fichier_verification_json) as file:
            resultat_attendu = json.load()
        assert parseur.ParseFile(donnees_entree) == resultat_attendu
    
    #TC_03 : Passage d’un fichier de code python valide contenant une classe sans méthodes
    def test_TC_03(self):
        parseur = ParserPython()
        donnees_entree = "/fichiers_test/TC_03/classe_test.py"
        fichier_verification_json = "/fichiers_test/TC_03/json_attendu.json"
        with open(fichier_verification_json) as file:
            resultat_attendu = json.load()
        assert parseur.ParseFile(donnees_entree) == resultat_attendu
            
    #TC_04 : Passage d’un fichier de code python valide contenant une classe abstraite
    def test_TC_04(self):
        parseur = ParserPython()
        donnees_entree = "/fichiers_test/TC_04/classe_test.py"
        fichier_verification_json = "/fichiers_test/TC_04/json_attendu.json"
        with open(fichier_verification_json) as file:
            resultat_attendu = json.load()
        assert parseur.ParseFile(donnees_entree) == resultat_attendu
    
    #TC_05 : Passage d’un fichier de code python valide contenant plusieurs classes
    def test_TC_05(self):
        parseur = ParserPython()
        donnees_entree = "/fichiers_test/TC_05/classe_test.py"
        fichier_verification_json = "/fichiers_test/TC_05/json_attendu.json"
        with open(fichier_verification_json) as file:
            resultat_attendu = json.load()
        assert parseur.ParseFile(donnees_entree) == resultat_attendu
    
    #TC_06 : Passage d’un fichier de code python valide contenant une fonction classique
    def test_TC_06(self):
        parseur = ParserPython()
        donnees_entree = "/fichiers_test/TC_06/classe_test.py"
        fichier_verification_json = "/fichiers_test/TC_06/json_attendu.json"
        with open(fichier_verification_json) as file:
            resultat_attendu = json.load()
        assert parseur.ParseFile(donnees_entree) == resultat_attendu
    
    #TC_07 : Passage d’un fichier de code python valide contenant une fonction avec décorateur
    def test_TC_07(self):
        parseur = ParserPython()
        donnees_entree = "/fichiers_test/TC_07/classe_test.py"
        fichier_verification_json = "/fichiers_test/TC_07/json_attendu.json"
        with open(fichier_verification_json) as file:
            resultat_attendu = json.load()
        assert parseur.ParseFile(donnees_entree) == resultat_attendu
    
    #TC_08 : Passage d’un fichier de code python valide contenant plusieurs fonctions
    def test_TC_08(self):
        parseur = ParserPython()
        donnees_entree = "/fichiers_test/TC_08/classe_test.py"
        fichier_verification_json = "/fichiers_test/TC_08/json_attendu.json"
        with open(fichier_verification_json) as file:
            resultat_attendu = json.load()
        assert parseur.ParseFile(donnees_entree) == resultat_attendu
    
    #TC_09 : Passage d’un fichier de code python valide contenant une classe classique et une fonction classique
    def test_TC_09(self):
        parseur = ParserPython()
        donnees_entree = "/fichiers_test/TC_09/classe_test.py"
        fichier_verification_json = "/fichiers_test/TC_09/json_attendu.json"
        with open(fichier_verification_json) as file:
            resultat_attendu = json.load()
        assert parseur.ParseFile(donnees_entree) == resultat_attendu

if __name__ == '__main__':
    unittest.main()
