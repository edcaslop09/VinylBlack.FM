from pathlib import Path
import sqlite3
from RADIO.MODELS.STATION import r_station
from RADIO.MODELS.SONG import song


Path("RADIO").mkdir(parents=True, exist_ok=True)


class DB_Manager():
        def __init__(self, db_path):
                self.db_path = db_path
                self.create_tables() 

        def create_connection(self):
                return sqlite3.connect(self.db_path)

        def get_connection(self):
                connection = self.create_connection()
                connection.execute("PRAGMA foreign_keys = ON;")
                return connection

        def create_tables(self):

                with self.get_connection() as connection:
                        cursor = connection.cursor()

                        # CREATE "RADIO STATION TABLE" (MAIN TABLE) 

                        radio_stations = """CREATE TABLE IF NOT EXISTS radio_station (name TEXT NOT NULL UNIQUE,
                        frequency TEXT UNIQUE,
                        segment_list TEXT NOT NULL UNIQUE,
                        genre TEXT,
                        cover TEXT UNIQUE,
                        theme TEXT,
                        is_default INTEGER DEFAULT 0
                        radio_station_id INTEGER PRIMARY KEY AUTOINCREMENT)"""
                        cursor.execute(radio_stations)

                        # CREATE "SONG TABLE" 

                        songs = """CREATE TABLE IF NOT EXISTS song (song_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        artist TEXT DEFAULT'Unknown',
                        file_mp3 TEXT NOT NULL UNIQUE,
                        file_lyrics TEXT UNIQUE,
                        lenght INTEGER DEFAULT 0,
                        favorite  INTEGER DEFAULT 0,
                        reproduction_num INTEGER DEFAULT 0,
                        radio_station_id INTEGER, FOREIGN KEY (radio_station_id) REFERENCES radio_station(radio_station_id))"""
                        cursor.execute(songs)

        def add_station(self, station):
                with self.get_connection() as connection:
                        cursor = connection.cursor()

                        query = """INSERT OR IGNORE INTO radio_station (name, frequency, segment_list, genre, cover, theme, is_default) VALUES (?,?,?,?,?,?,?)"""

                        values =  (station.name, station.frequency, station.segment_list, station.genre, station.cover, station.theme, int(station.is_default))

                        cursor.execute (query, values)
                        return cursor.lastrowid

        def add_song(self, song, station):
                if not song.file_type():
                        return None 
                
                with self.get_connection() as connection:
                        cursor = connection.cursor()

                        query = """INSERT OR IGNORE INTO song (title, artist, file_mp3, file_lyrics, radio_station_id) VALUES (?,?,?,?,?)"""

                        values = (song.name, song.artist, song.file_mp3, song.file_lyrics, station.id)

                        cursor.execute(query, values)
                        
        def get_all_stations(self):

                stations = []
                with self.get_connection() as connection:
                        cursor = connection.cursor()

                        query = """SELECT * FROM radio_station"""
                        cursor.execute(query)
                        rows = cursor.fetchall()

                        for row in rows: 
                                station = r_station(*row)
                                stations.append(station)
                        return stations


        def get_station_by_name(self, station_name ):

                with self.get_connection() as connection:
                        cursor = connection.cursor()

                        query = """SELECT * FROM radio_station WHERE name = ?"""
                        cursor.execute(query, (station_name,))
                        row = cursor.fetchone()

                        if row is not None:
                                return r_station(*row)
                        return None


        def get_songs_by_station(self, station_id):

                songs = []
                with self.get_connection() as connection:
                        cursor = connection.cursor()

                        query = """SELECT title, artist, lenght, file_mp3, file_lyrics, radio_station_id, song_id FROM song WHERE radio_station_id = ?"""
                        cursor.execute(query,(station_id,))
                        rows = cursor.fetchall()

                        for row in rows:
                                songs.append(song(*row))
                return songs 


                        




