from abc import ABC, abstractmethod
import json


class Parsers(ABC):
    
    def __init__(self):
        pass

    def ParseFiles(self, contenu: str):
        
        #Initialisation
        tree = self.parseur.parse(bytes(contenu, "utf8"))
        cursor = tree.walk()
        dict_module = {}

        #Creation du dictionnaire
        for child in cursor.node.children:
            dict_module = self.RegisterClass(child)

        #transformation du dictionnaire en json
        if type(dict_module) == dict:
            json_module = json.dumps(dict_module, indent=4)
        else:
            raise TypeError("probleme de type lors de la transformation en json")

        return json_module

    @abstractmethod
    def RegisterClass(self):
        pass

    @abstractmethod
    def RegisterFunction(self):
        pass

    @abstractmethod
    def RegisterAttributs(self):
        pass

    @abstractmethod
    def RegisterReturn(self):
        pass




