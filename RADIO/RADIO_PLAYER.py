import pygame 
from pathlib import Path
import time 


class RadioPlayer():

    def __init__(self, current_song_index=0, volume=0.7, is_it_paused = False, current_station= None, playlist = None, is_muted = False, running = False ):

        pygame.mixer.init()
        

        self.current_song_index = current_song_index
        self.volume = volume 
        self.is_it_paused = is_it_paused
        self.current_station = current_station
        self.playlist = list(playlist) if playlist is not None else []
        self.is_muted = is_muted
        self.running = running

        pygame.mixer.music.set_volume(self.volume)

    def tuneStation (self,station):
        self.current_station = station 
        pygame.mixer.music.stop()
        seconds = self.get_seconds_ofDay()

        current_song, offset= station.segment_list.get_live_track(seconds)

        if current_song is  not None:
            self.play_song(current_song, start_pos= offset)

    def play_song (self, song, start_pos = 0.0):

        if song is None:
            return None 
        
        if Path(song.file_mp3).exists():
            pygame.mixer.music.load(song.file_mp3)
            pygame.mixer.music.play(start=float(start_pos))

            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.play()
            self.running = True
            return song
    
    def set_volume (self, level):

        if level <= 1.0 and level>= 0.0 :
            self.volume = level 
            self.is_muted = False
            pygame.mixer.music.set_volume(self.volume)

    def set_muted (self):

        if self.is_muted:
            self.set_volume(self.volume)
    
        else:
            self.is_muted = True 
            pygame.mixer.music.set_volume(0.0)

    def update( self ):

        if self.running and self.current_station is not None and not self.is_it_paused and not pygame.mixer.music.get_busy():
            next_song = self.current_station.segment_list.advance_to_nextTrack()
            self.play_song(next_song)

    def stop ( self):
        self.running = False 
        pygame.mixer.music.stop()


    def get_seconds_ofDay( self):
        seconds_RN = time.localtime()

        total = (seconds_RN.tm_hour *3600) +(seconds_RN.tm_min *60) + seconds_RN.tm_sec

        return total

    

