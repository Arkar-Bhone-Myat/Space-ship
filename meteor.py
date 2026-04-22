import pygame
from pygame.sprite import Sprite
from pygame import image,FRect,Surface,Vector2,key,time,event
from pygame.event import Event
from pygame.key import ScancodeWrapper
from os.path import join
from random import randint,uniform
from settings import *

class Meteor(Sprite):

    res_path:str = join("images","meteor.png")
    _image:Surface = image.load(res_path)

    def __init__(self,*sprite_groups) -> None:
        super().__init__(*sprite_groups)

        #Meteor Surface and rect
        
        self.image:Surface = Meteor._image.convert_alpha()
        self.rect:FRect = self.image.get_frect()
        self.rect.x = randint(0,DISPLAY_WIDTH)
        
        #stats
        self.direction:Vector2 = Vector2(uniform(-0.5,0.5),1)
        self.speed:int = randint(300,500)




    def update(self, delta_time) -> None:
        self.rect.center += self.direction * self.speed * delta_time
        if self.rect.top > DISPLAY_HEIGHT:
            self.kill()

        