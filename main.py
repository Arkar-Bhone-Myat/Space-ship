import pygame
from pygame import event,display,Clock,time,sprite
from pygame.sprite import Group
from pygame.event import Event
from os.path import join
from random import randint

from player import Player
from star import Star
from meteor import Meteor
import settings
from settings import DISPLAY_HEIGHT,DISPLAY_WIDTH,WINDOW_NAME,BG_COLOR



pygame.init()

#Window surface settings

display_surface = display.set_mode((DISPLAY_WIDTH,DISPLAY_HEIGHT))
display_rect = display_surface.get_frect()
display.set_caption(WINDOW_NAME)
running = True

#Clock
FPS:int = 60
clock:Clock = Clock()




#Star
STAR_COUNT:int = 20
for _ in range(STAR_COUNT):
    star:Star = Star(settings.all_sprites)
    star.rect.center = (randint(0,DISPLAY_WIDTH),randint(0,DISPLAY_HEIGHT))



#Meteor event
meteor_spwan_event:Event = Event(event.custom_type())
meteor_spwan_time:float = 0.3 #in second
time.set_timer(meteor_spwan_event, int(meteor_spwan_time * 1000) ) # multiplied with 1000 to change from millisec to sec

#Player
player:Player = Player(settings.all_sprites,settings.player_sprite)
player.rect.midbottom = display_rect.midbottom

#Game loop
while running:
    
    #Fps control
    delta_time = clock.tick() /1000 # dividing by 1000 to unit change from miliscond to second

    #Event loop
    for input in event.get():
        if input.type == pygame.QUIT:
            running = False

        if input.type == meteor_spwan_event.type:
            meteor:Meteor = Meteor(settings.all_sprites,settings.meteor_sprites)
            

        if input.type == player.laser_shoot_event.type:
            player.can_shoot = True

    settings.all_sprites.update(delta_time)
    sprite.groupcollide(settings.laser_sprites,settings.meteor_sprites,True,True)



    #Display drawing
    display_surface.fill(BG_COLOR)

    settings.all_sprites.draw(display_surface)


    display.update()
    

pygame.quit()