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
    print("SEARCHED PATH: ", default_station_dir, "EXISTS: ", default_station_dir.exists())
    if Data_Base.get_all_stations() or not default_station_dir.exists():
        return 
    
    for station in sorted(default_station_dir.iterdir()):

        print("CHEKING FOLDER: ", station)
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



def tune_in_aux( Data_Base, player, station):

    station_songs = Data_Base.get_songs_by_station(station.id)

    if not station_songs:
        return 

    for track in station_songs:
        if not Path(track.file_mp3).is_absolute():
            track.file_mp3 = str(BASE / track.file_mp3)

    station.segment_list.load_playlist(station_songs)
    player.tuneStation(station)
    current = player.current_station.segment_list.get_current_song()

    if current is not None:
        print(f"{station.frequency} - {station.name} - {current.title}")


#----- DAEMON FUNCTION FOR ASKING USER FOR PREFERENCES WITHOUT STOPING RADIO -----
def dontStop():
    while True:
        player.update()
        time.sleep(0.5)

#----- FILLING THE 'RADIO' WITH ACTUAL STATIONS (DEFAULT) -----
init_default_radio(Data_Base)

#----- STATING 'DONTSTOP' AS A DAEMON FUNCTION -----
dontStop = threading.Thread(target=dontStop, daemon = True)


dontStop.start()

while True:


    #----- STARTS MAIN MENU -----
    main_options = ["Tune in station","Now Playing","Change volume"]

    main_menu = menu_obj("VINYL BLACK.FM", main_options)

    user_answer = main_menu.ask_user()



    if user_answer == 0:
        stations = Data_Base.get_all_stations()
        if not stations:
            print(">>>>> NO STATIONS ON-AIR >>>>>")
            continue
        labels = []
        for station in stations:
            label =(f"{station.frequency} - {station.name}")
            labels.append(label)
        sub_menu = menu_obj ("ON-AIR STATIONS", labels)

        selection = sub_menu.ask_user()

        if selection is not None: 
            tune_in_aux(Data_Base, player, stations[selection])
        
        


    elif user_answer == 1:
        if player.current_station is None:
            print(">>>>> NOT TUNING ANY STATION")
            continue

        current_song = player.current_station.segment_list.get_current_song()
        currentStation_name = player.current_station.name
        current_frequency = player.current_station.frequency

        if current_song is not None:
            print(f"{current_frequency} - {currentStation_name} - {current_song.title} - by {current_song.artist}")
        input("Press ENTER to continue...")
        

    elif user_answer == 2:
        volume_options = [f"ACTUAL VOLUME: {player.volume} / CHANGE VOLUME LEVEL TO...",f"MUTE STATUS: {player.is_muted}"]

        volume_subMenu = menu_obj("VOLUME", volume_options)

        v_selection = volume_subMenu.ask_user()

        if v_selection == 0:
            try:
                user_volume = float(input("Enter the value for volume [1.0 - 0.0]"))
            except ValueError:
                print("Enter a value between 1.0 and 0.0")
                continue
            if user_volume> 1.0 or user_volume < 0.0:
                print("Enter a value between 1.0 and 0.0")
                continue

            player.set_volume(user_volume)
        elif v_selection == 1: 
            player.set_muted()
            print(f"MUTE STATUS: {player.is_muted}")

                    

    elif user_answer is None:
        print("Thanks for tuning !")
        player.stop()
        break
        


    



    

    


