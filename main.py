from data import fetch_listening, fetch_playlists, get_top_genre_song
from data import fetch_playlist_songs
# from data import fetch_listenings
from data import fetch_song
from data import fetch_songs
from data import fetch_listenings
from songs import log_listening

def generate_listening_summary():
    playlists = fetch_playlists()
    
    print("[ LISTENING SUMMARY ]")
    print("Total Songs per Playlist:")
    for playlist in playlists:
        playlist_id = playlist.get("id", None)
        playlist_name = playlist.get("playlist", None)
        playlist_mood = playlist.get("mood", None)
        
        if not playlist_id or not playlist_name or not playlist_mood:
            continue
        
        playlist_songs = fetch_playlist_songs(playlist_id)
        print(f"- {playlist_name} ({playlist_id}): {len(playlist_songs)} song(s)")

    most_played_listening = None
    for listening in fetch_listenings():
        song_id = listening.get("song_id", None)
        playcount = listening.get("playcount", None)
        rating = listening.get("rating", None)
        
        if not song_id or not playcount or not rating:
            continue
        
        if not most_played_listening:
            most_played_listening = listening
        elif int(most_played_listening.get("playcount", 0)) < int(playcount):
            most_played_listening = listening

    print(f"Most-Played Song:")
    desc_most_played_song = None
    
    if most_played_listening:
        most_played_song_id = most_played_listening.get("song_id", None)
        most_played_playcount = most_played_listening.get("playcount")
        if most_played_song_id and most_played_playcount:
            most_played_song = fetch_song(most_played_song_id)
            if most_played_song:
                most_played_song_title = most_played_song.get("title")
                most_played_song_artist = most_played_song.get("artist")
                if most_played_song_title and most_played_song_artist:
                    desc_most_played_song = f"{most_played_song_title} by {most_played_song_artist} ({most_played_playcount} plays)"
                    
    print("- " + str(desc_most_played_song if not None else "None"))
    
    print("Most Played Genre:")
    top_genre = get_top_genre_song()
    if top_genre:
        top_genre_name = top_genre[0]
        total_playcount = 0
        for genre_song in top_genre[1]:
            genre_song_id = genre_song.get("id")
            if genre_song_id:
                genre_listening_song = fetch_listening(genre_song_id)
                if genre_listening_song:
                    playcount = genre_listening_song.get("playcount")
                    if playcount:
                        total_playcount += int(playcount)
        print(f"- {top_genre_name} ({str(total_playcount)} plays)")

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
from display import playlists_menu, songs_menu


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
                songs_menu()
            case "2":
                playlists_menu()
            case "3":
                log_listening()
            case "4":
                generate_listening_summary()
            case "5":
                print("Export Summary")
            case "6":
                print("Goodbye! Thanks for listening!")
                break
            case _:
                print("Invalid choice. Please enter 1-6.")


# Start the program
main()