from pygame.mixer import Sound
from os.path import join

class Audio_Player():

    _laser_sound:Sound = Sound(join('audio',"laser.wav"))
    _explosion_sound:Sound = Sound(join('audio',"explosion.wav"))
    _game_sound:Sound = Sound(join('audio',"game_music.wav"))

    def __init__(self) -> None:

        self.laser_sound:Sound = Audio_Player._laser_sound
        self.explosion_sound:Sound = Audio_Player._explosion_sound
        self.game_sound:Sound = Audio_Player._game_sound

    def set_master_volume(self,volume:float):
        self.laser_sound.set_volume(volume)
        self.explosion_sound.set_volume(volume)
        self.game_sound.set_volume(volume)


        
    

    


