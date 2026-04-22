from pygame.sprite import Sprite
from pygame import image,FRect,Surface
from os.path import join
from random import randint


class Star(Sprite):
    """Create an instance of a star"""

    def __init__(self,*sprite_groups) -> None:
        super().__init__(*sprite_groups)

        #Sprite and rect box
        self.sprite_groups = sprite_groups
        self.res_path:str = join("images","star.png")
        self.image:Surface = image.load(self.res_path).convert_alpha()
        self.rect:FRect = self.image.get_frect()

    
