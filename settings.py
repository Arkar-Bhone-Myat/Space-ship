from pygame.sprite import Group
from pygame.font import Font
from pygame import font



from os.path import join

DISPLAY_WIDTH , DISPLAY_HEIGHT = 1280,720
WINDOW_NAME = "Space Ship"
BG_COLOR = "black"



"""Sprite control"""
all_sprites:Group = Group()
player_sprite:Group = Group()
laser_sprites:Group = Group()
meteor_sprites:Group = Group()


text_font:Font = Font(join("images","Oxanium-Bold.ttf"),40)
