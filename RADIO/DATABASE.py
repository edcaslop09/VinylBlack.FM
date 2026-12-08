from pathlib import Path
import sqlite3

Path("RADIO").mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect("RADIO/DATABASE.db")

cursor = connection.cursor()


# CREATE "RADIO STATION TABLE" (MAIN TABLE) 

radio_station = """CREATE TABLE IF NOT EXISTS radio_station (radio_station_id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL UNIQUE ,
frequency TEXT UNIQUE,
gender TEXT)"""
cursor.execute(radio_station)

# CREATE "SONG TABLE" 

song = """CREATE TABLE IF NOT EXISTS song (song_id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT NOT NULL,
artist TEXT DEFAULT'Unknown',
file_path TEXT NOT NULL UNIQUE,
lenght INTEGER DEFAULT 0,
favorite  INTEGER DEFAULT 0,
reproduction_num INTEGER DEFAULT 0,
radio_station_id INTEGER, FOREIGN KEY (radio_station_id) REFERENCES radio_station(radio_station_id)
        )"""
cursor.execute(song)

connection.commit()
connection.close()