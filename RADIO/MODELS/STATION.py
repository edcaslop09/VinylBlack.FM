class r_station():

    def __init__(self, name, frequency, segment_list, genre, cover=None, theme=None, is_default = False, id=None):

        self.name = name 
        self.frequency = frequency 
        self.segment_list = segment_list
        self.genre = genre
        self.cover = cover 
        self.theme = theme
        self.is_default = bool(is_default)
        self.id = id
1