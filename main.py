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

    print("\n===== PLAYLISTS =====")

    for playlist in playlists:
        print(playlist["id"], "-", playlist["playlist"])

    playlist_id = input("\nEnter playlist ID: ")

    selected_songs = fetch_playlist_songs(playlist_id)

    if not selected_songs:
        print("No songs found in this playlist.")
        return

    songs.sort(key=lambda song: song["title"])

    print("\n===== PLAYLIST =====")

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

def main():
    while True:
        print("\n===== MUSIC PLAYLIST MANAGER =====")
        print("1. Display Playlist")

        choice = input("\nEnter your choice: ")

        match choice:
            case "1":
                display_playlist()

                while True:
                    continue_choice = input(
                        "\nDo you want to continue? (yes/no): "
                    )

                    if continue_choice.lower() == "yes":
                        break

                    elif continue_choice.lower() == "no":
                        print("Goodbye! Thanks for listening!")
                        return

                    else:
                        print("Invalid answer. Please enter yes or no.")

            case _:
                print("Invalid choice. Please enter 1.")


main()