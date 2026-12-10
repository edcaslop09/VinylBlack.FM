import random
class segment_list():

    def __init__(self, playlist = None, intros=None, current_index = 0, shuffle_mode= False):

        self.playlist = list(playlist) if playlist is not None else []
        self.intros = intros
        self.current_index = current_index
        self.shuffle_mode = shuffle_mode

    def load_playlist(self,playlist_obj):
        self.playlist = list(playlist_obj)
        self.current_index = 0 
        if self.shuffle_mode != False:
            random.shuffle(self.playlist)

    def get_current_song(self):

        if not self.playlist:
            return None 

        if self.playlist:
            return self.playlist[self.current_index]
        return None 

    def advance_to_nextTack(self):
        if not self.playlist:
            return None 
        self.current_index += 1
        if self.current_index >= len(self.playlist):
            self.current_index = 0 
            if self.shuffle_mode:
                random.shuffle(self.playlist)

        return self.get_current_song()
    

        