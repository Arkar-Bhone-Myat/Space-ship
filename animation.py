from pygame.sprite import Sprite
from pygame import FRect,Surface
from pygame import image,transform
from os.path import join


class Explosion(Sprite):

    explosion_frames:list[Surface] = [image.load(join("images","explosion",f"{i}.png")) for i in range(21)]
    
    def __init__(self, *sprite_groups) -> None:
        super().__init__(*sprite_groups)
        self.frame_index:int = 0
        self.fps:int = 30

        self.image:Surface = Explosion.explosion_frames[self.frame_index].convert_alpha()
        self.rect:FRect = self.image.get_frect()

        

    def update(self,delta_time):
        self.frame_index += self.fps * delta_time
        if self.frame_index >= (len(Explosion.explosion_frames) -1):
            self.kill()
        self.image = self.explosion_frames[int(self.frame_index)]
