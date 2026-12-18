from data import fetch_playlists
from data import fetch_playlist_songs
# from data import fetch_listenings
from data import fetch_songs
from data import fetch_songs
from data import fetch_listenings

# def generate_listening_summary():
#     playlists = fetch_playlists()
    
#     print("=== LISTENING SUMMARY ===")
#     print("Total Songs per Playlist:")
#     for playlist in playlists:
#         playlist_id = playlist.get("id", None)
#         playlist_name = playlist.get("playlist", None)
#         playlist_mood = playlist.get("mood", None)
        
#         if not playlist_id or not playlist_name or not playlist_mood:
#             continue
        
#         playlist_songs = fetch_playlist_songs(playlist_id)
#         print(f"- {playlist_name} ({playlist_id}): {len(playlist_songs)} song(s)")

#     most_played_song = None
#     print(f"Most-Played Song:")
#     for listening in fetch_listenings():
#         song_id = listening.get("song_id", None)
#         playcount = listening.get("playcount", None)
#         rating = listening.get("rating", None)
        
#         if not song_id or not playcount or not rating:
#             continue
        
#         last_paycount = None
#         if not last_paycount:
#             last_paycount = playcount
#             continue
        
        
#         if last_paycount:
#             if playcount >= last_paycount:
#                 most_played_song = listening
        
        
#         print(f"- {fetch_song(most_played_song.get("song_id")).get("song_name") }" if most_played_song is not None else "")
def display_playlist():
    songs =     fetch_songs()
    listening = fetch_listenings()
    playlists = fetch_playlists()

    print("\n[PLAYLITS]")

    for playlist in playlists:
        print(playlist["id"], "-", playlist["playlist"])

    playlist_id = input("\nEnter playlist ID: ")

    selected_songs = fetch_playlist_songs(playlist_id)

    if not selected_songs:
        print("No songs found in this playlist.")
        return

    songs.sort(key=lambda song: song["title"])

    print("\n[PLAYLIST]")

    for song in songs:

        if song["id"] not in selected_songs:
            continue

        playcount = "0"
        rating = "0"

        for record in listening:
            if record["song_id"] == song["id"]:
                playcount = record["playcount"]
                rating = record["rating"]

        print("Title:", song["title"])
        print("Artist:", song["artist"])
        print("Genre:", song["genre"])
        print("Play Count:", playcount)
        print("Rating:", rating)
        print("--------------------")

# Import the playlist menu from display.py
from display import playlists_menu


# Main program
def main():

    # Keep showing the main menu until the user exits
    while True:

        # Display the main menu
        print("\n[MUSIC PLAYLIST MANAGER]")
        print("1. Songs")
        print("2. Playlists")
        print("3. Listening Log")
        print("4. Listening Summary")
        print("5. Export Summary")
        print("6. Exit")

        # Ask the user to choose an option
        choice = input("\nEnter your choice: ")

        match(choice):
            case "1":
                print("Songs menu")
            case "2":
                playlists_menu()
            case "3":
                print("Listening Log menu")
            case "4":
                print("Listening Summary menu")
            case "5":
                print("Export Summary")
            case "6":
                print("Goodbye! Thanks for listening!")
                break
            case _:
                print("Invalid choice. Please enter 1-6.")


# Start the program
main()

import os

from data import get_next_song_id

def add_song():
    print("Add a new Song")

    song_id = get_next_song_id()

    found = False
    if os.path.exists("songs.txt"):
        file = open("songs.txt", "r")
        for line in file:
            data = line.split("|")
            if data[0] == song_id:
                found = True
        file.close()

    if found == True:
        print("This song ID already exists.")
        return

    title = input("Song Title: ").strip()
    while title == "":
        print("Title cannot be blank.")
        title = input("Song Title: ").strip()

    artist = input("Artist: ").strip()
    while artist == "":
        print("Artist cannot be blank.")
        artist = input("Artist: ").strip()

    genre = input("Genre: ").strip()
    while genre == "":
        print("Genre cannot be blank.")
        genre = input("Genre: ").strip()

    playlist_id = input("Playlist ID: ").strip().upper()
    while playlist_id == "":
        print("Playlist ID cannot be blank.")
        playlist_id = input("Playlist ID: ").strip().upper()

    file = open("songs.txt", "a")
    file.write("\n" + song_id + "|" + title + "|" + artist + "|" + genre)
    file.close()
    print("Song " + song_id + " added successfully!")

def Log_Listening():
    print("Log Listening Activity")

    if not os.path.exists("songs.txt"):
        print("No songs saved yet. Add a song first.")
        return

    song_id = input("Song ID: ").strip().upper()

    file = open("songs.txt", "r")
    lines = file.readlines()
    file.close()

    position = -1
    for i in range(len(lines)):
        data = lines[i].strip().split("|")
        if data[0] == song_id:
            position = i

    if position == -1:
        print("Song ID not found.")
        return

    data = lines[position].strip().split("|")
    print("Song: " + data[1] + " by " + data[2])

    rating = input("Rating (1-5): ").strip()
    while not rating.isdigit() or int(rating) < 1 or int(rating) > 5:
        print("Rating must be a whole number from 1 to 5.")
        rating = input("Rating (1-5): ").strip()

    data[5] = str(int(data[5]) + 1)
    data[6] = rating
    lines[position] = "|".join(data) + "\n"

    file = open("songs.txt", "w")
    for line in lines:
        file.write(line)
    file.close()

    print("Listening activity logged!")
    print("Total play count: " + data[5])
    print("Latest rating: " + data[6])