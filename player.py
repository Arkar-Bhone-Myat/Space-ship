import pygame
from pygame.sprite import Sprite
from pygame import image,FRect,Surface,Vector2,key,time,event
from pygame.event import Event
from pygame.key import ScancodeWrapper
from os.path import join
import settings


class Player(Sprite):
    """Create a instance of player"""

    res_path:str = join("images","player.png")
    _image:Surface = image.load(res_path)

    def __init__(self,*sprite_groups) -> None:
        super().__init__(*sprite_groups)

        #Sprite and rect box
        
        self.image:Surface = Player._image.convert_alpha()
        self.rect:FRect = self.image.get_frect()


        #stats
        self.speed:int = 300
        self.direction:Vector2 = Vector2()

        #laser_shoot_event
        self.can_shoot:bool = True
        self.laser_shoot_event:Event = Event(event.custom_type())
        self.laser_shoot_cooldown_time:float = 0.5 #in second
        


    #called every frame
    def update(self,delta_time=0) -> None:
        #input
        key_inputs:ScancodeWrapper = key.get_pressed()
        recent_keys:ScancodeWrapper = key.get_just_pressed()

        #Changing direction
        self.direction.x = int(key_inputs[pygame.K_RIGHT] ) - int(key_inputs[pygame.K_LEFT])
        self.direction.y = int(key_inputs[pygame.K_DOWN]) - int(key_inputs[pygame.K_UP])

        #Player drawing
        if self.direction:
            self.rect.center += self.direction.normalize() * self.speed * delta_time
        
        if recent_keys[pygame.K_SPACE] and self.can_shoot:
            laser:Laser = Laser(settings.all_sprites,settings.laser_sprites)
            laser.rect.midbottom = self.rect.midtop
            self.can_shoot = False
            time.set_timer(self.laser_shoot_event,int(self.laser_shoot_cooldown_time * 1000),1) #multiplied with 1000 to convert milisec to sec

        if self.rect.right > settings.DISPLAY_WIDTH:
            self.rect.right = settings.DISPLAY_WIDTH
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > settings.DISPLAY_HEIGHT:
            self.rect.bottom = settings.DISPLAY_HEIGHT

class Laser(Sprite):

    """Initialize a laser"""

    res_path:str = join("images","laser.png")
    _image:Surface = image.load(res_path)

    def __init__(self, *sprite_groups) -> None:
        super().__init__(*sprite_groups)
        self.image:Surface = Laser._image.convert_alpha()
        self.rect:FRect = self.image.get_frect()
        settings.audio.laser_sound.play()

    def update(self, delta_time)-> None:
        self.rect.centery -= 400 * delta_time
        if self.rect.bottom < 0:
            self.kill()