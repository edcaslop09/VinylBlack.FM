class song():

    def __init__(self, name, artist, lenght, file_mp3, file_lyrics):
        self.name = name 
        self.artist = artist
        self.lenght = lenght
        self.file_mp3 = file_mp3
        self.file_lyrics = file_lyrics

    def file_type(self):
        return self.file_mp3.lower().endswith(".mp3")