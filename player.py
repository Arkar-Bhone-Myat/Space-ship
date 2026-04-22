import pygame
from pygame.sprite import Sprite
from pygame import image,FRect,Surface,Vector2,key
from pygame.key import ScancodeWrapper
from os.path import join


class Player(Sprite):
    """Create a instance of player"""

    def __init__(self,sprite_group) -> None:
        super().__init__(sprite_group)

        #Sprite and rect box
        self.res_path:str = join("images","player.png")
        self.image:Surface = image.load(self.res_path).convert_alpha()
        self.rect:FRect = self.image.get_frect()


        #stats
        self.speed:int = 300
        self.direction:Vector2 = Vector2()

    #called every frame
    def update(self,delta_time=0):
        #input
        key_inputs:ScancodeWrapper = key.get_pressed()
        recent_keys = key.get_just_pressed()

        #Changing direction
        self.direction.x = int(key_inputs[pygame.K_RIGHT] ) - int(key_inputs[pygame.K_LEFT])
        self.direction.y = int(key_inputs[pygame.K_DOWN]) - int(key_inputs[pygame.K_UP])

        #Player drawing
        if self.direction:
            self.rect.center += self.direction.normalize() * self.speed * delta_time
        if recent_keys[pygame.K_SPACE]:
            print("Shoot")
        