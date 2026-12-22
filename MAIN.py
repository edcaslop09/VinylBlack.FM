from RADIO.DATABASE import DB_Manager
from RADIO.RADIO_PLAYER import RadioPlayer
from RADIO.MODELS.STATION import station_obj
from RADIO.MODELS.MENU import menu_obj
from RADIO.MODELS.SONG import song_obj

import time 
from pathlib import Path
import pygame 
import threading
import json 

#----- BASIC / MAIN PATHS -----
BASE = Path(__file__).resolve().parent
DB_dir= BASE / "RADIO" / "DATABASE.db" 
default_station_dir = BASE / "ASSETS" / "DEFAULT_STATIONS"


#----- START THE RADIO PLAYER -----
player = RadioPlayer()

# ----- CREATING DATA BASE OBJECT -----
Data_Base = DB_Manager(DB_dir)


def init_default_radio(Data_Base):

    #----- CHECKS DATA BASE / READS .JSON FILES OF EVERY STATION / REGISTER EACH STATION WITH IDs IN SQLite -----
    if Data_Base.get_all_stations() or not default_station_dir.exists():
        return 
    
    for station in sorted(default_station_dir.iterdir()):

        metadata_dir = station / "METADATA.json"

        if metadata_dir.is_file():

            with metadata_dir.open("r", encoding="utf-8") as archivo:
                metadata = json.load(archivo)
                
                current_station = station_obj(**metadata["station"], is_default= True )

            current_stationID = Data_Base.add_station(current_station)

            if not current_stationID:
                current_stationID = Data_Base.get_station_by_name(current_station.name)
                if current_stationID == None:
                    continue 

            
                current_stationID = current_stationID.id

            current_station.id = current_stationID

            #----- GET SONGS METADATA / CHECKS EACH .MP3 FILE OF 'CURRENT STATION' / GETS ITS LENGHT IN SECONDS / CREATES 'SONG_OBJ' / SAVES SONGS IN DB BY 'ADD SONG' FUNCTION -----
            songs_metadata = metadata.get("songs", {})

            for file in sorted(station.iterdir()):

                song_info = songs_metadata.get(file.name, {})

                if file.is_file() and file.suffix.lower() == ".mp3":
                    song_lenght = int(pygame.mixer.Sound(str(file)).get_length())
                    
                    current_songOBJ = song_obj(
                        title = song_info.get("title", file.stem),
                        artist = song_info.get("artist", "Unknown"),
                        lenght = song_lenght,
                        file_mp3 = str(file.relative_to(BASE)),
                        station_id = current_station.id,
                        )
                    Data_Base.add_song(current_songOBJ, current_station)




            


