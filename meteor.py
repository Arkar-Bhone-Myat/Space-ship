from pygame.sprite import Sprite
from pygame import image,FRect,Surface,Vector2,transform
from os.path import join
from random import randint,uniform
from settings import DISPLAY_WIDTH,DISPLAY_HEIGHT

class Meteor(Sprite):

    res_path:str = join("images","meteor.png")
    _image:Surface = image.load(res_path)

    def __init__(self,*sprite_groups) -> None:
        super().__init__(*sprite_groups)

        #Meteor Surface and rect
        
        self.image:Surface = Meteor._image.convert_alpha()
        self.image_copy:Surface = self.image.copy() #used for roation process
        self.rect:FRect = self.image.get_frect()
        self.rect.x = randint(0,DISPLAY_WIDTH)
        
        #stats
        self.direction:Vector2 = Vector2(uniform(-0.5,0.5),1)
        self.speed:int = randint(300,500)
        self.rotation_speed:int = randint(50,100)
        self.rotation_angle:float = 0




    def update(self, delta_time) -> None:
  
        self.rotation_angle += self.rotation_speed * delta_time


        self.image = transform.rotozoom(self.image_copy,self.rotation_angle,1)
        self.rect = self.image.get_frect(center = self.rect.center)

        self.rect.center += self.direction * self.speed * delta_time
        if self.rect.top > DISPLAY_HEIGHT:
            self.kill()

        