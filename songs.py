import os

from data import get_next_song_id
from data import fetch_songs
from data import fetch_playlists
from data import fetch_playlist_songs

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
    while title == "" or "|" in title:
        if title == "":
            print("Title cannot be blank.")
        else:
            print("Title cannot contain '|'.")
        title = input("Song Title: ").strip()

    artist = input("Artist: ").strip()
    while artist == "" or "|" in artist:
        if artist == "":
            print("Artist cannot be blank.")
        else:
            print("Artist cannot contain '|'.")
        artist = input("Artist: ").strip()

    genre = input("Genre: ").strip()
    while genre == "" or "|" in genre:
        if genre == "":
            print("Genre cannot be blank.")
        else:
            print("Genre cannot contain '|'.")
        genre = input("Genre: ").strip()

    file = open("songs.txt", "a")
    file.write(song_id + "|" + title + "|" + artist + "|" + genre + "\n")
    file.close()

    # Add the default listening record for the new song.
    with open("listening.txt", "a") as file:
        file.write(song_id + "|0|0\n")

    print("Song " + song_id + " added successfully!")

def log_listening():
    print("Log Listening Activity")

    if not os.path.exists("songs.txt"):
        print("No songs saved yet. Add a song first.")
        return

    song_id = input("Song ID: ").strip().upper()

    song = None
    with open("songs.txt", "r") as file:
        for line in file:
            data = line.strip().split("|")
            if len(data) >= 3 and data[0].strip().upper() == song_id:
                song = data
                break

    if song is None:
        print("Song ID not found.")
        return

    print("Song: " + song[1] + " by " + song[2])

    rating = input("Rating (1-5): ").strip()
    while not rating.isdigit() or int(rating) < 1 or int(rating) > 5:
        print("Rating must be a whole number from 1 to 5.")
        rating = input("Rating (1-5): ").strip()

    listening_lines = []
    playcount = 1
    found = False
    if os.path.exists("listening.txt"):
        with open("listening.txt", "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if parts[0].strip().upper() == song_id and not found:
                    if len(parts) != 3:
                        print("Error: the existing listening record has an invalid format.")
                        return
                    try:
                        existing_playcount = int(parts[1])
                    except ValueError:
                        print("Error: the existing play count is not a valid whole number.")
                        return
                    if existing_playcount < 0:
                        print("Error: the existing play count cannot be negative.")
                        return
                    playcount = existing_playcount + 1
                    listening_lines.append(song_id + "|" + str(playcount) + "|" + rating)
                    found = True
                else:
                    listening_lines.append(line)

    if not found:
        listening_lines.append(song_id + "|1|" + rating)

    with open("listening.txt", "w") as file:
        file.write("\n".join(listening_lines) + "\n")

    print("Listening activity logged!")
    print("Total play count: " + str(playcount))
    print("Latest rating: " + rating)

#Save the whole list of songs back in to songs.txt
def save_songs(songs):
    lines = []
    for song in songs:
        #striping() removes spaces and '\n' left over from reading the file
        line =  song["id"].strip() + "|" + song["title"].strip() + "|" + song["artist"].strip() + "|" + song["genre"].strip()
        lines.append(line)

    file = open("songs.txt", "w")
    file.write("\n".join(lines)) #for one song per line,
    file.close()

#Look for a song by its ID. Returning the song or none if its not found
def find_song(songs, song_id):
    for song in songs:
        if song["id"].strip() == song_id:
            return song
    return None # None is based on Python's value for nothing

#Finding every playlist a song belongs to. Returns a list of playlist IDs
def find_song_playlist(song_id):
    playlist_ids = []
    for playlist in fetch_playlists():
        if song_id in fetch_playlist_songs(playlist["id"]):
            playlist_ids.append(playlist["id"])
    return playlist_ids

#Updating playlist_songs .txt
def update_playlist_songs(song_id, new_playlist_id):
    file = open("playlist_songs.txt", "r")
    lines = file.readlines()
    file.close()

    new_lines = []
    for line in lines:
        parts = line.strip().split("|")
        if len(parts) != 2: #To skip empty or broken lines
            continue

        playlist_id = parts[0].strip()

#Keeping every song in this line except the one we are moving or deleting
        song_ids = []
        for current_id in parts[1].split(";"):
            current_id = current_id.strip()
            if current_id != "" and current_id != song_id:
                song_ids.append(current_id)

#Keep the line if it still has songs, or if it was an empty playlist 
        if len(song_ids) > 0 or parts[1].strip() == "":
            new_lines.append(playlist_id + "|" + ";".join(song_ids))

#Add the song to its new playlist
    if new_playlist_id != "":
        new_lines.append(new_playlist_id + "|" + song_id)

    file = open("playlist_songs.txt", "w")
    file.write("\n".join(new_lines)) #no newline at the end 
    file.close()

#Ask the user for a new value. Pressing enter keeps the old one
def ask_new_value(label, old_value):
    while True:
        new_value = input("New " + label + " [" + old_value + "] (press Enter to keep): ").strip()
        if new_value == "":
            return old_value
        if "|" in new_value:
            # '|' separates the fields in the txt files, so it cant be used or not allowed
            print("Error: '|' cannot be used. Please try again.")
        else:
            return new_value

#Menu Option: Updating song details
def update_song():
    try:
        songs = fetch_songs()
        song_id = input("\nEnter the Song ID to update (e.g S1): ").strip().upper()

        song = find_song(songs, song_id)
        if song is None:
            print("Song ID", song_id, "not found.")
            return

        old_playlist = find_song_playlist(song_id)

        print("\n======CURRENT DETAILS =====")
        print("Title    :", song["title"].strip())
        print("Artist   :", song["artist"].strip())
        print("Genre    :", song["genre"].strip())
        if len(old_playlist) > 0:
            print("Playlist:",", ".join(old_playlist))
        else:
            print("Playlist: None")
        print("\nType a new value, or press Enter to keep the current one.")

        song["title"] = ask_new_value("title", song["title"].strip())
        song["artist"] = ask_new_value("artist", song["artist"].strip())
        song["genre"] = ask_new_value("genre", song["genre"].strip())

#Showing the playlist so the user can pick a valid one
        playlist_ids = []
        print("\nAvailable playlists:")
        for playlist in fetch_playlists():
            print(playlist["id"], "-", playlist["playlist"])
            playlist_ids.append(playlist["id"])

        #The song is moved to the new playlist removing the old one
        while True:
            new_playlist = input("Move to playlist ID (press Enter to keep): ").strip().upper()
            if new_playlist == "" or new_playlist in playlist_ids:
                break
            print("Invalid playlist ID. Please choose one from the list above")

        #Saving changes to the file
        save_songs(songs)
        if new_playlist != "":
            update_playlist_songs(song_id, new_playlist)

        print("Song", song_id, "updated successfully!")

    except FileNotFoundError:
        print("Error: a data file is missing. Please ensure that 'songs.txt' 'listening.txt' and playlist_songs.txt exist in the same directory as this script.")
    except IndexError:
        print("Error: a line in a text file is in the wrong format.")
    except PermissionError:
        print("Error: Cannot save. Close any program that has the .txt file open and try again.")

#Use this when running a file directly not when another file is importing it
if __name__ == "__main__":
    update_song()
    
#Removing a song record from the listening.txt
def remove_listening_record(song_id):
    file = open("listening.txt", "r")
    lines = file.readlines()
    file.close()

    new_lines = []
    for line in lines:
        if line.strip() == "": #this is for skipping the empty lines
            continue
        if line.split("|")[0].strip() != song_id: #to keep every song
            new_lines.append(line.strip())

    file = open("listening.txt", "w")
    file.write("\n".join(new_lines)) #no newlines at the end
    file.close()

#Deleting a song
def delete_song():
    try:
        songs = fetch_songs()
        song_id = input("\nEnter the song ID to delete (e.g. S1): ").strip().upper()

        song = find_song(songs, song_id)
        if song is None:
            print(f"\nSong with ID '{song_id}' not found.")
            return

        print("\nSong:", song["title"].strip(), "by", song["artist"].strip())

        #Confirming deletion
        while True:
            confirmation = input("\nAre you sure you want to delete this song? (yes/no): ").strip().lower()
            if confirmation == "yes" or confirmation == "no":
                break
            print("Invalid answer. Please enter 'yes' or 'no'.")

        if confirmation == "no":
            print("\nDeletion canceled.")
            return

        #Check the files that are existed before doing any changes, so a song is not half deleted if a file is missing
        open("listening.txt", "r").close()
        open("playlist_songs.txt", "r").close()

        songs.remove(song)                  #remove from the list of songs
        save_songs(songs)                   #songs.txt
        remove_listening_record(song_id)    #listening.txt
        update_playlist_songs(song_id, "")  #playlist_songs.txt

        print("Song", song_id, "deleted successfully.")

    except FileNotFoundError:
        print("Error: a data file is missing. Please ensure that 'songs.txt' 'listening.txt' and playlist_songs.txt exist in the same directory as this script.")
    except IndexError:
        print("Error: a line in a text file is in the wrong format.")
    except PermissionError:
        print("Error: Cannot save. Close any program that has the .txt file open and try again.")

#Use this when running a file directly not when another file is importing it
if __name__ == "__main__":
    delete_song()
