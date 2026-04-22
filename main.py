import pygame
from pygame import event,display,image,Clock,time
from pygame.sprite import Group
from pygame.event import Event
from os.path import join
from random import randint

from player import Player
from star import Star


pygame.init()

#Window surface settings
DISPLAY_WIDTH , DISPLAY_HEIGHT = 1280,720
display_surface = display.set_mode((DISPLAY_WIDTH,DISPLAY_HEIGHT))
display_rect = display_surface.get_frect()
display.set_caption("Space Ship")
running = True

#Clock
FPS:int = 60
clock:Clock = Clock()

"""Sprite control"""
all_sprites:Group = Group()


#Star
STAR_COUNT:int = 20
for _ in range(STAR_COUNT):
    star:Star = Star(all_sprites)
    star.rect.center = (randint(0,DISPLAY_WIDTH),randint(0,DISPLAY_HEIGHT))


#Meteor event
meteor_event:Event = Event(event.custom_type())
meteor_spwan_time = 2 #in second
time.set_timer(meteor_event, meteor_spwan_time * 1000 ) # multiplied with 1000 to change from millisec to sec

#Meteor
meteor_res_path = join("images","meteor.png")
meteor_sruf = image.load(meteor_res_path).convert_alpha()
meteor_rect = meteor_sruf.get_frect()
meteor_rect.center = display_rect.center


#Player
player:Player = Player(all_sprites)
player.rect.center = display_rect.center

#Game loop
while running:
    
    #Fps control
    delta_time = clock.tick() /1000 # dividing by 1000 to unit change from miliscond to second

    #Event loop
    for input in event.get():
        if input.type == pygame.QUIT:
            running = False
        if input.type == meteor_event.type:
            pass
        if input.type == player.laser_shoot_event.type:
            player.can_shoot = True

    all_sprites.update(delta_time)

    #Display drawing
    display_surface.fill("gray")

    all_sprites.draw(display_surface)


    display.update()
    

pygame.quit()