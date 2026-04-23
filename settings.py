from pygame.sprite import Group
from audio_player import Audio_Player



from os.path import join

DISPLAY_WIDTH , DISPLAY_HEIGHT = 1280,720
WINDOW_NAME = "Space Ship"
BG_COLOR = "black"



"""Sprite control"""
all_sprites:Group = Group()
player_sprite:Group = Group()
laser_sprites:Group = Group()
meteor_sprites:Group = Group()


"""Audio player"""
master_volume:float = 0.05

audio:Audio_Player = Audio_Player()
audio.set_master_volume(volume=master_volume)