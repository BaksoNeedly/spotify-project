# Import functions from data.py
# These functions allow us to get information from the text files.
from data import fetch_playlists
from data import fetch_playlist_songs
from data import fetch_songs
from data import fetch_listenings
from main import export_summary, generate_listening_summary
from songs import add_song, delete_song, log_listening, update_song

# Main program
def main_menu():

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
                songs_menu()
            case "2":
                playlists_menu()
            case "3":
                log_listening()
            case "4":
                display_listening_summary()
            case "5":
                export_summary()
                print("Successfully exported the listening summary into 'summary.txt'.")
            case "6":
                print("Goodbye! Thanks for listening!")
                break
            case _:
                print("Invalid choice. Please enter 1-6.")

def songs_menu():
    print("[SONG MENU]")
    print("1. Add Song")
    print("2. Delete Song")
    print("3. Update Song")
    print("4. Return to Menu")
    
    choice = input("\nEnter your choice: ")
    match choice:
        case "1":
            add_song()
        case "2":
            delete_song()
        case "3":
            update_song()
        case "4":
            return
        case _:
            return

# Display all songs inside a selected playlist
def display_playlist(playlist_id):

    # Get all songs from songs.txt
    songs = fetch_songs()

    # Get listening information from listening.txt
    listening = fetch_listenings()

    # Get the song IDs belonging to the selected playlist
    selected_songs = fetch_playlist_songs(playlist_id)

    print("\n[ PLAYLIST ]")

    # Check if the playlist has no songs
    if not selected_songs:
        print("No songs found in this playlist.")
        return

    # Go through every song
    for song in songs:
        song_id = song.get("id")
        if not song_id:
            continue

        # Only display songs that belong to this playlist
        if song["id"] in selected_songs:

            # Default play count and rating
            playcount = "0"
            rating = "0"

            # Find the listening information for this song
            for record in listening:

                # Check if the listening record belongs to this song
                if record["song_id"] == song["id"]:
                    playcount = record["playcount"]
                    rating = record["rating"]

            # Display the song information
            print("Song ID:", song["id"])
            print("Title:", song["title"])
            print("Artist:", song["artist"])
            print("Genre:", song["genre"])
            print("Play Count:", playcount)
            print("Rating:", rating)
            print("--------------------")



# Display all available playlists
def view_playlists():

    # Get all playlists from playlists.txt
    playlists = fetch_playlists()

    print("\n[ YOUR PLAYLISTS ]")

    # Check if there are no playlists
    if not playlists:
        print("No playlists available.")
        return

    # Display each playlist
    for playlist in playlists:
        print(
            playlist["id"],
            "-",
            playlist["playlist"],
            "-",
            playlist["mood"]
        )

    # Ask the user which playlist they want to view
    playlist_id = input("\nEnter playlist ID: ")

    # Check whether the playlist ID exists
    for playlist in playlists:

        if playlist["id"] == playlist_id:

            # Display the songs in the selected playlist
            display_playlist(playlist_id)

            return

    # This runs when the playlist ID does not exist
    print("Invalid playlist ID.")


# Add a new playlist
def add_playlist():

    # Get the existing playlists
    playlists = fetch_playlists()

    print("\n[ADD PLAYLIST]")

    # Ask the user for the playlist name
    name = input("Enter playlist name: ")
    while name == "" or "|" in name:
        if name == "":
            print("Playlist name cannot be blank.")
        else:
            print("Playlist name cannot contain '|'.")
        name = input("Enter playlist name: ")

    # Ask the user for the playlist genre
    genre = input("Enter playlist genre: ")
    while genre == "" or "|" in genre:
        if genre == "":
            print("Playlist genre cannot be blank.")
        else:
            print("Playlist genre cannot contain '|'.")
        genre = input("Enter playlist genre: ")

    # Create a new playlist ID
    new_id = "P" + str(len(playlists) + 1)

    # Add the new playlist to playlists.txt
    with open("playlists.txt", "a") as file:
        file.write(new_id + "|" + name + "|" + genre + "\n")

    # Tell the user that the playlist was created
    print("Playlist added successfully!")
    print("Playlist ID:", new_id)


# Add an existing song to an existing playlist
def add_song_to_playlist():

    # Get all playlists
    playlists = fetch_playlists()

    # Get all existing songs
    songs = fetch_songs()

    print("\n[ ADD SONG TO PLAYLIST ]")

    # Ask the user for the playlist ID
    playlist_id = input("Enter playlist ID: ")

    # Check whether the playlist exists
    playlist_exists = False

    for playlist in playlists:

        if playlist["id"] == playlist_id:
            playlist_exists = True

    # Stop if the playlist does not exist
    if not playlist_exists:
        print("Playlist not found.")
        return

    # Ask the user for the existing song ID
    song_id = input("Enter song ID: ")

    # Check whether the song exists
    song_exists = False

    for song in songs:

        if song["id"] == song_id:
            song_exists = True

    # Stop if the song does not exist
    if not song_exists:
        print("Song not found.")
        return

    # Get songs that are already inside the playlist
    selected_songs = fetch_playlist_songs(playlist_id)

    # Check if the song is already in the playlist
    if song_id in selected_songs:
        print("Song is already in this playlist.")
        return

    with open("playlist_songs.txt", "a") as file:
        file.write("\n" + playlist_id + "|" + song_id)

    # Tell the user the song was added
    print("Song added to playlist successfully!")


# Ask the user whether they want to continue
def continue_or_exit():

    while True:

        # Ask the user whether they want to continue
        choice = input("\nDo you want to continue? (yes/no): ")

        # Continue using the program
        if choice.lower() == "yes":
            return True

        # Exit the program
        elif choice.lower() == "no":
            print("Goodbye! Thanks for listening!")
            return False

        # Handle invalid answers
        else:
            print("Invalid answer. Please enter yes or no.")


# Playlist menu
def playlists_menu():

    while True:

        # Display the playlist menu
        print("\n[PLAYLIST MENU]")
        print("1. View Your Playlists")
        print("2. Add a Playlist")
        print("3. Add Song to Playlist")
        print("4. Return to Main Menu")

        # Ask the user to choose an option
        choice = input("Enter your choice: ")

        match choice:

            # View playlists
            case "1":
                view_playlists()

            # Add a playlist
            case "2":
                add_playlist()

            # Add an existing song to a playlist
            case "3":
                add_song_to_playlist()

            # Return to the main menu
            case "4":
                return

            # Handle invalid menu choices
            case _:
                print("Invalid choice. Please enter 1-4.")
                
                
def display_listening_summary() -> None:
    print(generate_listening_summary())
