from data import fetch_songs
from update_song import save_songs
from update_song import find_song
from update_song import update_playlist_songs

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