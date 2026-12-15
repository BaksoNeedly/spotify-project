# Final Project

# Take all songs data in songs.txt.
def fetch_songs() -> list[dict[str, str]]:
    raw_songs: list[dict[str, str]] = []
    with open("songs.txt", "r") as file:
        for raw_line in file.readlines():
            raw_song_line: list[str] = raw_line.split("|")
            id = raw_song_line[0]
            title = raw_song_line[1]
            artist = raw_song_line[2]
            genre = raw_song_line[3]
            raw_songs.append(
                {
                    "id": id,
                    "title": title,
                    "artist": artist,
                    "genre": genre
                }
            )
            
    # EXAMPLE OUTPUT
    # [
    #   {
    #      'id': 'S1', 
    #      'title': 'MARIPOSA', 
    #      'artist': 'Peach Tree Rascals', 
    #      'genre': 'Indie'
    #   }
    # ]
    return raw_songs

def fetch_playlists() -> list[dict[str, str]]:
    raw_playlists: list[dict[str, str]] = []
    with open("playlists.txt", "r") as file:
        for raw_line in file.readlines():
            raw_playlist_line = raw_line.split("|")
            raw_playlists.append({
                "id": raw_playlist_line[0],
                "playlist": raw_playlist_line[1],
                "mood": raw_playlist_line[2],
            })
            
    # EXAMPLE OUTPUT
    # [
    #   {
    #      'id': 'P1', 
    #      'playlist': 'Liked Songs', 
    #      'mood': 'Happy'
    #   }
    # ]
    return raw_playlists

def fetch_listening() -> list[dict[str, str]]:
    raw_listening: list[dict[str, str]] = []
    with open("listening.txt", "r") as file:
        for _ in file.readlines():
            raw_lines = _.split("|")
            raw_listening.append({
                "song_id": raw_lines[0],
                "playcount": raw_lines[1],
                "rating": raw_lines[2]
            })
            
    # EXAMPLE OUTPUT
    # [
    #   {
    #      'SONG_id': 'S1', 
    #      'playcount': '1000', 
    #      'rating': '5'
    #   }
    # ]
    return raw_listening

def fetch_playlist_songs(playlist_id: str) -> list[str]:
    songs: list[str] = []
    with open("playlist_songs.txt", "r") as file:
        for raw_line in file.readlines():
            line = raw_line.strip().split("|", 1)
            
            # When there is an playlist_songs 'P1' without following '|...' or 'P1|S1', so skip it.
            if len(line) != 2:
                continue
            
            current_playlist_id, songs_data = line
            if not current_playlist_id or not songs_data:
                continue
            
            if current_playlist_id != playlist_id:
                continue
            
            for song in songs_data.split(";"):
                song.strip()
                if song and not song in songs:
                    songs.append(song)            
    songs.sort()
    return songs

def display_playlist():
    songs = fetch_songs()
    listening = fetch_listening()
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