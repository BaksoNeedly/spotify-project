from data import fetch_listening, fetch_playlists, get_top_genre_song
from data import fetch_playlist_songs
from data import fetch_song
from data import fetch_listenings

def export_summary() -> None:
    with open("summary.txt", "w") as file:
        file.write(generate_listening_summary())

def generate_listening_summary() -> str:
    playlists = fetch_playlists()
    
    total_songs_str = "None"
    for playlist in playlists:
        playlist_id = playlist.get("id", None)
        playlist_name = playlist.get("playlist", None)
        playlist_mood = playlist.get("mood", None)
        
        if not playlist_id or not playlist_name or not playlist_mood:
            continue
        
        total_songs_str = ""
        playlist_songs = fetch_playlist_songs(playlist_id)
        total_songs_str += (f"- {playlist_name} ({playlist_id}): {len(playlist_songs)} song(s)\n")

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
                    
    
    desc_most_played_genre = None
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
        desc_most_played_genre = f"{top_genre_name} ({total_playcount} plays)"
        
    return (
        "[ LISTENING SUMMARY ]\n"
        "Total Songs per Playlist\n"
        f"{total_songs_str.rstrip()}\n\n"
        "Most-Played Song:\n"
        f"- {desc_most_played_song if desc_most_played_song is not None else 'None'}\n\n"
        "Most-Played Genre:\n"
        f"- {desc_most_played_genre if desc_most_played_genre is not None else 'None'}"
    )
        
# def display_playlist():
#     songs =     fetch_songs()
#     listening = fetch_listenings()
#     playlists = fetch_playlists()

#     print("\n[PLAYLITS]")

#     for playlist in playlists:
#         print(playlist["id"], "-", playlist["playlist"])

#     playlist_id = input("\nEnter playlist ID: ")

#     selected_songs = fetch_playlist_songs(playlist_id)

#     if not selected_songs:
#         print("No songs found in this playlist.")
#         return

#     songs.sort(key=lambda song: song["title"])

#     print("\n[PLAYLIST]")

#     for song in songs:

#         if song["id"] not in selected_songs:
#             continue

#         playcount = "0"
#         rating = "0"

#         for record in listening:
#             if record["song_id"] == song["id"]:
#                 playcount = record["playcount"]
#                 rating = record["rating"]

#         print("Title:", song["title"])
#         print("Artist:", song["artist"])
#         print("Genre:", song["genre"])
#         print("Play Count:", playcount)
#         print("Rating:", rating)
#         print("--------------------")