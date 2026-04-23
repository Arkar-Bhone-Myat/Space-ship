import pygame
from pygame import event,display,Clock,time,sprite,Surface,FRect,draw
from pygame.event import Event
from random import randint

pygame.init()

from player import Player
from star import Star
from meteor import Meteor
import settings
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


    def check_collision(self) -> None:
        """Check collision to check the game end or not"""
        if pygame.sprite.spritecollide(self.player, settings.meteor_sprites,True):
            pass
        sprite.groupcollide(settings.laser_sprites,settings.meteor_sprites,True,True)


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
        text_surf:Surface = settings.text_font.render(str(current_time),True,"red")
        text_rect:FRect = text_surf.get_frect(midbottom = self.rect.midbottom)
        draw.rect(self.surface,"red",text_rect,2,5)
        self.surface.blit(text_surf,text_rect)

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
        #Game loop
        while self.running:

            self.event_loop()

            self.draw_image()

            self.process_physics()



if __name__ == "__main__":
    game:Game = Game()
    game.run()

    
pygame.quit()