from pygame.sprite import Group

DISPLAY_WIDTH , DISPLAY_HEIGHT = 1280,720
WINDOW_NAME = "Space Ship"
BG_COLOR = "black"



"""Sprite control"""
all_sprites:Group = Group()
player_sprite:Group = Group()
laser_sprites:Group = Group()
meteor_sprites:Group = Group()