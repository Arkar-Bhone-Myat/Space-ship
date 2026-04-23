import pygame
from pygame import event,display,Clock,time,sprite,Surface,FRect,draw,Font,transform,Vector2
from pygame.event import Event
from random import randint
from os.path import join

pygame.init()

from player import Player
from star import Star
from meteor import Meteor
from Animatioin import Explosion
import settings
from audio_player import Audio_Player
from settings import DISPLAY_HEIGHT,DISPLAY_WIDTH,WINDOW_NAME,BG_COLOR



class Game():
    """Initialize the game"""



    def __init__(self) -> None:
        #Window surface setting
        self.surface:Surface = display.set_mode((DISPLAY_WIDTH,DISPLAY_HEIGHT))
        self.rect:FRect = self.surface.get_frect()
        display.set_caption(WINDOW_NAME)
        self.running = True

        #Clock
        self.FPS:int = 60
        self.clock:Clock = Clock()
        

        #Star
        self.STAR_COUNT:int = 20
        for _ in range(self.STAR_COUNT):
            star:Star = Star(settings.all_sprites)
            star.rect.center = (randint(0,DISPLAY_WIDTH),randint(0,DISPLAY_HEIGHT))


        #Meteor event
        self.meteor_spwan_event:Event = Event(event.custom_type())
        self.meteor_spwan_time:float = 0.3 #in second
        time.set_timer(self.meteor_spwan_event, int(self.meteor_spwan_time * 1000) ) # multiplied with 1000 to change from millisec to sec

        #Player
        self.player:Player = Player(settings.all_sprites,settings.player_sprite)
        self.player.rect.midbottom = self.rect.midbottom

        #Score Font
        self.score_font:Font = Font(join("images","Oxanium-Bold.ttf"),40)

    def pixel_collision(self,left,right)->bool:
        return sprite.collide_mask(left,right) is not None

    def check_collision(self) -> None:
        """Check collision to check the game end or not"""
        if pygame.sprite.spritecollide(self.player, settings.meteor_sprites,True,self.pixel_collision):
            self.running = False
        for laser in settings.laser_sprites:
            collided_sprites = sprite.spritecollide(laser,settings.meteor_sprites,True)
            if collided_sprites:
                laser.kill()
                explosion = Explosion(settings.all_sprites)
                explosion.rect.center = laser.rect.midtop
                settings.audio.explosion_sound.play()
                



    def event_loop(self)->None:
        #Event loop
        for input in event.get():
            if input.type == pygame.QUIT:
                self.running = False

            if input.type == self.meteor_spwan_event.type:
                meteor:Meteor = Meteor(settings.all_sprites,settings.meteor_sprites)
                
            if input.type == self.player.laser_shoot_event.type:
                self.player.can_shoot = True
            
    def display_score(self):
        current_time:int = int(time.get_ticks()/1000)# in secons
        score_surf:Surface = self.score_font.render(str(current_time),True,"red")
        score_rect:FRect = score_surf.get_frect(midbottom = self.rect.midbottom + Vector2(0,-10))
        box_rect:FRect = score_rect.inflate(10,7).move(0,-7)
        draw.rect(self.surface,"red",box_rect,4,5)
        self.surface.blit(score_surf,score_rect)

    def draw_image(self)->None:

        self.surface.fill(BG_COLOR)

        settings.all_sprites.draw(self.surface)

        self.display_score()

        display.update()

    def process_physics(self):
        #Fps control
        delta_time = self.clock.tick() /1000 # dividing by 1000 to unit change from miliscond to second
        settings.all_sprites.update(delta_time)
        self.check_collision()

        

    def run(self):
        settings.audio.game_sound.play(-1)
        #Game loop
        while self.running:

            self.event_loop()

            self.draw_image()

            self.process_physics()

        print("Game Overrrr",
        "Too bored to make the gave over screen",sep=" ")


if __name__ == "__main__":
    game:Game = Game()
    game.run()

    
pygame.quit()