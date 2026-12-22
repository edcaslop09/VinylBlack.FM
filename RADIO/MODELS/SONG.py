class song_obj():

    def __init__(self, title, artist, lenght, file_mp3, song_id = None, station_id= None):
        self.title = title 
        self.artist = artist
        self.lenght = lenght
        self.file_mp3 = file_mp3
        self.station_id = station_id 
        self.song_id = song_id

    def file_type(self):
        return self.file_mp3.lower().endswith(".mp3")