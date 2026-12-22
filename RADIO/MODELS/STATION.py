from RADIO.MODELS.SEGMENT_LIST import segment_list

class station_obj():


    def __init__(self, name, frequency, genre, is_default = False, id=None):

        self.name = name 
        self.frequency = frequency 
        self.genre = genre 

        self.is_default = bool(is_default)
        self.id = id
        self.segment_list = segment_list()
