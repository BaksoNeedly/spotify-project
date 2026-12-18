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

    playcount = input("Playcount: ")
    rating = input("Rating: ")

    with open("listening.txt", "a") as file:
        file.write("\n" + f"{song_id}|{playcount}|{rating}")

    print(f"Initial play count: {playcount}")
    print(f"Initial rating: {rating}")

    print("Song " + song_id + " added successfully!")
add_song()