import pygame

class Objectif():

    def __init__(self, image: str, vie: int, objet_x: int, objet_y: int):
        self.image = pygame.image.load(image).convert()
        self.vie : int = vie
        self.objet_x : int = objet_x
        self.objet_y : int = objet_y
    
    def is_take(self):
        self.image = pygame.image.load("image/coffre/coffre_a_defendre_ouvert.png").convert()
        self.image = pygame.transform.scale(self.image, (80,80))
        self.image.set_colorkey((0,0,0))
        return self.image
        
    def get_image(self) -> None:
        return self.image

    def get_X(self) -> int:
        return self.objet_x

    def get_Y(self) -> int:
        return self.objet_y




