from pygame.sprite import Sprite
from pygame import image,FRect,Surface,Vector2,key
from pygame.key import ScancodeWrapper
from os.path import join
from random import randint


class Star(Sprite):
    """Create an instance of a star"""

    def __init__(self,sprite_group) -> None:
        super().__init__(sprite_group)

        #Sprite and rect box
        self.res_path:str = join("images","star.png")
        self.image:Surface = image.load(self.res_path).convert_alpha()
        self.rect:FRect = self.image.get_frect()

    
